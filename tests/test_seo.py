"""Regression checks for public URLs and bilingual metadata against PostgreSQL."""

import json
import unittest
from html.parser import HTMLParser
from types import SimpleNamespace
from unittest.mock import patch
from uuid import uuid4
from xml.etree import ElementTree

from app import create_app
from app.models import Part, db
from app.public import chooser_query
from app.seo import published_languages
from app.seo_content import replace_default


class Head(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.meta = {}
        self.links = {}
        self.schemas = []
        self.in_schema = False
        self.feed(response.get_data(as_text=True).partition("</head>")[0])

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link":
            self.links[attrs.get("hreflang", attrs.get("rel"))] = attrs["href"]
        if tag == "meta" and "content" in attrs:
            self.meta[attrs.get("property", attrs.get("name"))] = attrs["content"]
        self.in_schema = tag == "script" and attrs.get("type") == "application/ld+json"

    def handle_endtag(self, tag):
        self.in_schema = False

    def handle_data(self, data):
        if self.in_schema:
            self.schemas.append(json.loads(data))


class SearchTests(unittest.TestCase):
    origin = "https://rec.example"

    @classmethod
    def setUpClass(cls):
        cls.app = create_app()
        cls.app.config.update(TESTING=True, PUBLIC_BASE_URL=cls.origin)
        assert cls.app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgresql")
        cls.client = cls.app.test_client()

    @classmethod
    def tearDownClass(cls):
        with cls.app.app_context():
            db.engine.dispose()

    def get(self, path):
        return self.client.get(path, base_url="http://proxy.example")

    def test_localized_links_and_previews_use_one_public_origin(self):
        for path in ("/en/manufacturers", "/it/produttori"):
            response = self.get(path + "?utm_source=example")
            self.assertEqual(response.status_code, 200)
            self.assertNotIn("X-Robots-Tag", response.headers)
            head = Head(response)
            self.assertEqual(head.links["canonical"], self.origin + path)
            self.assertEqual(head.links["en"], self.origin + "/en/manufacturers")
            self.assertEqual(head.links["it"], self.origin + "/it/produttori")
            self.assertEqual(head.links["x-default"], head.links["en"])
            self.assertEqual(head.meta["og:url"], head.links["canonical"])
            self.assertEqual(head.meta["description"], head.meta["og:description"])
            self.assertTrue(head.meta["og:image"].startswith(self.origin + "/"))
            self.assertEqual(head.schemas[0]["@type"], "BreadcrumbList")

    def test_mixed_language_and_legacy_paths(self):
        for old, new in (
            ("/it/manufacturers/", "/it/produttori"),
            ("/en/portfolio/rec-rms-series-5015-threaded/", "/en/series/rec-rms"),
            ("/it/product-finder/?series=RB", "/it/selettore-connettori?series=RB"),
        ):
            response = self.get(old)
            self.assertEqual(response.status_code, 301)
            self.assertEqual(response.location, new)
        self.assertEqual(self.get("/en/portfolio/unknown/").status_code, 404)

    def test_private_and_preview_responses(self):
        for host in ("http://127.0.0.1:5000", "https://rec-demo.sproutt.io"):
            response = self.client.get("/en", base_url=host)
            self.assertEqual(response.headers["X-Robots-Tag"], "noindex")
        self.assertEqual(self.get("/admin/login").headers["X-Robots-Tag"], "noindex")

    def test_filtered_pages_keep_search_out_of_canonical_and_hreflang(self):
        response = self.get("/en/connector-chooser?q=example")
        head = Head(response)
        self.assertIn("noindex", head.meta["robots"])
        self.assertEqual(head.links["canonical"], self.origin + "/en/connector-chooser")
        self.assertEqual(head.links["it"], self.origin + "/it/selettore-connettori")
        self.assertIn('href="/it/selettore-connettori?q=example"', response.get_data(as_text=True))

    def test_sitemap_index_uses_public_origin(self):
        index = ElementTree.fromstring(self.get("/sitemap.xml").data)
        links = [loc.text for loc in index.findall(".//{*}loc")]
        self.assertIn(self.origin + "/sitemap-pages.xml", links)
        self.assertTrue(all(url.startswith(self.origin + "/") for url in links))
        self.assertIn(self.origin + "/sitemap.xml", self.get("/robots.txt").get_data(as_text=True))
        self.assertEqual(self.get("/sitemap-products-it-0.xml").status_code, 404)

    def test_part_pagination_and_schema(self):
        with self.app.app_context():
            try:
                prefix = uuid4().hex.upper()
                for suffix in ("A", "B"):
                    number = prefix + suffix
                    db.session.add(Part(display_part_number=number, normalized_part_number=number,
                                        public_enabled=True))
                db.session.flush()
                catalogue = chooser_query(prefix, {})
                with patch("app.public.CHOOSER_PAGE_SIZE", 1), patch(
                    "app.public.chooser_query", return_value=catalogue
                ):
                    response = self.get("/en/connector-chooser?page=2")
                    head = Head(response)
                    self.assertEqual(head.links["canonical"], self.origin + "/en/connector-chooser?page=2")
                    self.assertEqual(head.links["it"], self.origin + "/it/selettore-connettori?page=2")
                    self.assertNotIn("noindex", head.meta["robots"])
                    self.assertIn(prefix + "B", response.get_data(as_text=True))
                    self.assertEqual(self.get("/en/connector-chooser?page=3").status_code, 404)
                part = Head(self.get("/it/codici-parte/" + number))
                product = next(item for item in part.schemas if item["@type"] == "Product")
                self.assertEqual(product["url"], part.links["canonical"])
                self.assertEqual(product["mpn"], number)
            finally:
                db.session.rollback()

    def test_language_fallback_and_editor_copy(self):
        row = SimpleNamespace(language="en", title="My title", seo_title="Written by REC")
        page = SimpleNamespace(translations=[row])
        self.assertEqual(published_languages(page), ("en",))
        replace_default(row, "seo_title", "REC Connectors", "Default update")
        self.assertEqual(row.seo_title, "Written by REC")
