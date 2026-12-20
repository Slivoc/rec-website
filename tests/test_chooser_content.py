"""Ordering-code checks. These functions do not open a database connection."""

import unittest

from app.chooser_content import missing_values
from app.public import is_chooser_placeholder


class ChooserContentTests(unittest.TestCase):
    def test_dms_layout_is_not_its_contact_count(self):
        result = missing_values("D/MS3106B20-16P(R1)", "", {})
        self.assertEqual(result["layout"], "20-16")
        self.assertEqual(result["contact_count"], "9")
        self.assertEqual(result["backshell"], "Split")
        self.assertEqual(result["contact_gender"], "Pin")

    def test_unverified_10sl_combination_stays_at_family_level(self):
        result = missing_values("D/MS3106A10SL-3P(R1)", "", {})
        self.assertEqual(set(result), {"manufacturer", "series", "connector_style"})
        valid = missing_values("D/MS3106A10SL-3S(R1)", "", {})
        self.assertEqual(valid["contact_count"], "3")

    def test_rec_class_and_finish_do_not_imply_adapter(self):
        result = missing_values("RB4106F20-29P-22", "", {"series": "RB"})
        self.assertEqual(result["contact_termination"], "Crimp")
        self.assertEqual(result["plating"], "green zinc cobalt")
        self.assertNotIn("ip_rating", result)
        self.assertNotIn("backshell", missing_values("RMS3102A14S-5P-22", "", {"series": "RMS"}))
        self.assertFalse(missing_values("RMS3106A18-19S-624", "", {"series": "RMS"}))

    def test_weipu_layout_keeps_variant_excludes_cable_size(self):
        for number, series, contacts, expected in [
            ("SP2110/P5BII-1C", "SP", "5", "SP21-5B"),
            ("SY1310/PI2C", "SY", "2", "SY13-2"),
            ("SY2110/P5CII1N", "SY", "5", "SY21-5C"),
            ("WA22K7Z1", "WA22", "7", "6+PE"),
        ]:
            with self.subTest(number=number):
                attrs = {"series": series, "contact_count": contacts}
                self.assertEqual(missing_values(number, "", attrs)["layout"], expected)

    def test_vg_reference_does_not_imply_a_manufacturer(self):
        result = missing_values("VG95328M14-19PN", "GLEVG95328M1419PN", {})
        self.assertEqual(result["contact_count"], "19")
        self.assertNotIn("manufacturer", result)

    def test_zero_is_ignored_only_for_counts_and_current(self):
        self.assertTrue(is_chooser_placeholder("contact_count", "0"))
        self.assertTrue(is_chooser_placeholder("max_amperage", "0"))
        self.assertFalse(is_chooser_placeholder("layout", "0"))
