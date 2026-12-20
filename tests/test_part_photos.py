import unittest
from types import SimpleNamespace

from app import create_app
from app.ddk_series_content import DMS_SHELLS_EN
from app.models import ProductLine, ProductLineTranslation
from app.public import part_page_photo
from app.rb_content import RB_SHELL_STYLES_EN
from app.rpt_content import RPT_SHELL_STYLES_EN
from app.weipu_series_content import WA22_SHELL_STYLES_EN


def part(number, slug, rows="", preview="", public=True):
    series = ProductLine(
        name=slug.upper(), slug=slug, public_enabled=public, preview_image_path=preview,
        translations=[ProductLineTranslation(language="en", shell_styles=rows)],
    )
    return SimpleNamespace(product_line=series, normalized_part_number=number)


class PartPhotoTests(unittest.TestCase):
    def setUp(self):
        context = create_app().test_request_context("/")
        context.push()
        self.addCleanup(context.pop)

    def test_code_precedes_another_shell_with_same_description(self):
        for item, code in (
            (part("RPT16A102P05", "rpt", RPT_SHELL_STYLES_EN), "RPT16"),
            (part("DMS3106B12S3PR1", "d-ms", DMS_SHELLS_EN), "D/MS3106B"),
            (part("WA22K4ZE2", "wa22", WA22_SHELL_STYLES_EN), "WA22KZE2"),
        ):
            with self.subTest(code=code):
                photo = part_page_photo(item, {"shell_style": "in-line receptacle" if code == "WA22KZE2" else "straight plug"}, "en")
                self.assertFalse(photo["series_only"])
                self.assertIn(code, photo["caption"])

    def test_rms_pin_socket_and_staff_override(self):
        row = "Plugs | RMS3106 | Straight plug | Yes | MS3106 | "
        item = part("RMS4106A10SL3P", "rec-rms", row + "images/products/RMS/New squared/RMS3106 b.png")
        attrs = {"shell_style": "straight plug", "contact_gender": "Pin"}
        self.assertIn("RMS3106%20b.png", part_page_photo(item, attrs, "en")["url"])
        attrs["contact_gender"] = "Socket"
        self.assertIn("RMS%20featured.png", part_page_photo(item, attrs, "it")["url"])
        item.product_line.translations[0].shell_styles = row + "images/products/RMS/RMS3106.png"
        self.assertTrue(part_page_photo(item, attrs, "it")["url"].endswith("/RMS3106.png"))

    def test_crimp_angle_uses_correct_series_and_shell(self):
        item = part("RB4108A10S2P", "rb", RB_SHELL_STYLES_EN)
        photo = part_page_photo(item, {"shell_style": "90 deg plug"}, "it")
        self.assertTrue(photo["url"].endswith("/RB/enhanced/rb3108.webp"))
        self.assertFalse(photo["series_only"])
        self.assertIn("finitura", photo["note"])

    def test_different_shell_and_group_shots_are_labelled(self):
        wall = part("RB3100A10S2P", "rb", RB_SHELL_STYLES_EN)
        attrs = {"series": "RB", "shell_style": "wall mount receptacle"}
        for language, label in (("en", "RB series example"), ("it", "Esempio della serie RB")):
            photo = part_page_photo(wall, attrs, language)
            self.assertTrue(photo["series_only"])
            self.assertIn(label, photo["caption"])
            self.assertIn("RB3102", photo["caption"])
        jm = part("JMR1303FD", "jm", preview="images/products/DDK JM/jm-series.png")
        photo = part_page_photo(jm, {"series": "JM"}, "en")
        self.assertTrue(photo["series_only"])
        self.assertIn("JM series example", photo["caption"])

    def test_unavailable_or_unrelated_assets_are_omitted(self):
        for item in (
            SimpleNamespace(product_line=None),
            part("RB3106", "rb", RB_SHELL_STYLES_EN, public=False),
            part("SY2110", "sy"),
            part("RMS3100", "rec-rms", "Plugs | RMS3106 | Straight plug | | | images/products/RMS/RMS3106.png"),
            part("JM", "jm", preview="images/products/DDK JM/missing.png"),
            part("JM", "jm", preview="https://example.org/unknown.png"),
            part("JM", "jm", preview="../private.png"),
        ):
            self.assertIsNone(part_page_photo(item, {"shell_style": "wall mount receptacle"}, "en"))
