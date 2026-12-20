"""Integration checks against the local PostgreSQL schema, rolled back after each test."""

import unittest
from uuid import uuid4

from app import create_app
from app.models import Manufacturer, Part, PartAttribute, ProductLine, ProductLineTranslation, db
from app.public import chooser_query


class ChooserFiltersTests(unittest.TestCase):
    def setUp(self):
        app = create_app()
        self.assertTrue(app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgresql"))
        self.client = app.test_client()
        context = app.app_context()
        context.push()
        self.addCleanup(db.engine.dispose)
        self.addCleanup(context.pop)
        self.addCleanup(db.session.rollback)
        self.prefix = uuid4().hex.upper()
        self.add_part("1", series="A", contact_count="2", material="metal")
        self.add_part("2", series="A", contact_count="10", material="plastic")
        self.add_part("3", series="B", contact_count="2", material="metal")
        self.add_part("4", series="C", contact_count="2")
        self.add_part("5", series="Hidden", contact_count="2", material="metal", public=False)
        db.session.flush()

    def add_part(self, suffix, public=True, **fields):
        number = self.prefix + suffix
        db.session.add(Part(
            display_part_number=number, normalized_part_number=number, public_enabled=public,
            attributes=[PartAttribute(attribute_key=k, raw_value=v) for k, v in fields.items()],
        ))

    def test_each_dropdown_only_ignores_its_own_selection(self):
        parts, options, any_counts, total = chooser_query(self.prefix, {"series": "A", "contact_count": "2"})
        self.assertEqual(parts.count(), 1)
        self.assertEqual(total, 1)
        self.assertEqual(any_counts["series"], 3)
        self.assertEqual(any_counts["contact_count"], 2)
        self.assertEqual(options["contact_count"], {"2": 1, "10": 1})
        self.assertEqual(list(options["series"]), ["A", "B", "C"])
        self.assertEqual(list(options["contact_count"]), ["2", "10"])
        self.assertEqual(list(options["material"]), ["metal"])
        self.assertEqual(list(options["plating"]), [])

    def test_missing_attribute_cannot_satisfy_selection(self):
        parts, options, any_counts, total = chooser_query(self.prefix, {"material": "metal"})
        self.assertEqual(parts.count(), 2)
        self.assertEqual(any_counts["material"], 4)
        self.assertEqual(options["material"], {"metal": 2, "plastic": 1})
        self.assertEqual(list(options["series"]), ["A", "B"])
        self.assertEqual(list(options["material"]), ["metal", "plastic"])

    def test_conflicting_filters_offer_ways_to_recover(self):
        parts, options, any_counts, total = chooser_query(self.prefix, {"series": "B", "material": "plastic"})
        self.assertEqual(parts.count(), 0)
        self.assertEqual(total, 0)
        self.assertEqual(any_counts["series"], 1)
        self.assertEqual(any_counts["material"], 1)
        self.assertEqual(list(options["series"]), ["A"])
        self.assertEqual(list(options["material"]), ["metal"])
        self.assertEqual(list(options["contact_count"]), [])

    def test_search_restricts_every_dropdown_even_after_clearing_filters(self):
        parts, options, any_counts, total = chooser_query(self.prefix + "2", {})
        self.assertEqual(parts.count(), 1)
        self.assertEqual(list(options["series"]), ["A"])
        self.assertEqual(list(options["contact_count"]), ["10"])
        self.assertEqual(list(options["material"]), ["plastic"])

    def test_manufacturers_use_linked_name_then_raw_value(self):
        maker = Manufacturer(name=self.prefix, slug=self.prefix.lower())
        first = Part.query.filter_by(display_part_number=self.prefix + "1").one()
        first.manufacturer = maker
        first.attributes.append(PartAttribute(attribute_key="manufacturer", raw_value="Alias"))
        self.add_part("6", series="A", manufacturer="Legacy")
        self.add_part("7", series="A", manufacturer=self.prefix)
        self.add_part("8", series="A", manufacturer="Hidden", public=False)
        db.session.flush()
        parts, options, any_counts, total = chooser_query(
            self.prefix, {"manufacturer": self.prefix, "series": "A"}
        )
        self.assertEqual(total, 2)
        self.assertEqual(parts.count(), total)
        self.assertEqual(any_counts["manufacturer"], 4)
        self.assertEqual(options["manufacturer"], {self.prefix: 2, "Legacy": 1, "Not specified": 1})
        self.assertEqual(options["series"], {"A": 2})

    def test_part_without_attributes_still_contributes_to_any(self):
        self.add_part("6")
        db.session.flush()
        _, options, any_counts, total = chooser_query(self.prefix, {"manufacturer": "Not specified"})
        self.assertEqual(total, 5)
        self.assertEqual(any_counts["series"], 5)
        self.assertEqual(options["series"], {"A": 2, "B": 1, "C": 1})

    def test_result_photos_label_series_examples_and_skip_missing_photos(self):
        series = ProductLine(
            name="A", slug=self.prefix.lower(),
            translations=[ProductLineTranslation(
                language="en",
                shell_styles="Receptacles | A02 | Box mount receptacle | | | images/products/DDK DMS/dms3102.png",
            )],
        )
        for suffix, style in (("1", "Box mount receptacle"), ("2", "Wall mount receptacle")):
            part = Part.query.filter_by(display_part_number=self.prefix + suffix).one()
            part.product_line = series
            part.attributes.append(PartAttribute(attribute_key="shell_style", raw_value=style))
        db.session.flush()

        for path, caption in (("/en/connector-chooser", "A series example"),
                              ("/it/selettore-connettori", "Esempio della serie A")):
            response = self.client.get(path, query_string={"q": self.prefix})
            self.assertEqual(response.status_code, 200)
            rows = response.get_data(as_text=True).split("<tbody>")[1].split("</tbody>")[0].split("<tr>")[1:]
            self.assertEqual(len(rows), 4)
            self.assertIn('dms3102.png"', rows[0])
            self.assertNotIn("<small>", rows[0])
            self.assertIn('dms3102.png"', rows[1])
            self.assertIn(f"<small>{caption} · A02</small>", rows[1])
            self.assertNotIn("<img", rows[2] + rows[3])

        text = self.client.get("/en/connector-chooser", query_string={"q": self.prefix + "3"}).get_data(as_text=True)
        self.assertNotIn("chooser-table--photos", text)
        self.assertNotIn("Photos are examples", text)
