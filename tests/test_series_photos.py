import unittest
from pathlib import Path
from uuid import uuid4

from app import create_app
from app.migrations import replace_retired_series_photos
from app.models import ProductLine, ProductLineTranslation, db
from app.rb_content import RB_SHELL_STYLES_EN, RB_SHELL_STYLES_IT
from app.series_photos import SERIES_PHOTOS


class SeriesPhotoTests(unittest.TestCase):
    def test_rb_banner_and_shell_photos_exist(self):
        assets = Path(__file__).resolve().parents[1] / "assets"
        banner = {code: path for code, path, *_ in SERIES_PHOTOS["rb"]}
        for rows in (RB_SHELL_STYLES_EN, RB_SHELL_STYLES_IT):
            photos = {}
            for row in rows.splitlines():
                _, code, _, _, _, path = (field.strip() for field in row.split("|"))
                photos[code] = path
                if path:
                    self.assertTrue((assets / path).is_file(), path)
            self.assertEqual(photos["RB3100"], "")
            for code, path in banner.items():
                self.assertEqual(photos[code], path)

    def test_retirement_keeps_custom_photos_and_shell_fields(self):
        app = create_app()
        self.assertTrue(app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgresql"))
        with app.app_context():
            try:
                series = ProductLine(
                    name="Test series", slug=uuid4().hex,
                    preview_image_path="/assets/images/products/RB/Removed%20BG/RB3106-removebg-preview.png",
                    hero_image_path="images/custom-banner.png",
                    translations=[
                        ProductLineTranslation(
                            language=language,
                            shell_styles=(
                                "A | RPT18 | Custom text | Yes | MS3118 | images/products/RPT/RPT18.png\n"
                                "B | RB3100 | Other | Yes | - | images/custom.png"
                            ),
                        )
                        for language in ("en", "it")
                    ],
                )
                db.session.add(series)
                db.session.flush()
                for _ in range(2):
                    replace_retired_series_photos()
                    self.assertEqual(series.preview_image_path, "images/products/RB/enhanced/rb3106.webp")
                    self.assertEqual(series.hero_image_path, "images/custom-banner.png")
                    for translation in series.translations:
                        self.assertEqual(
                            translation.shell_styles,
                            "A | RPT18 | Custom text | Yes | MS3118 |\n"
                            "B | RB3100 | Other | Yes | - | images/custom.png",
                        )
            finally:
                db.session.rollback()
