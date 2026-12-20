"""One-time additions from the original REC product menus and portfolio."""

from . import (
    legacy_accessory_series,
    legacy_board_series,
    legacy_circular_series,
    legacy_market_series,
    legacy_rectangular_series,
)
from .legacy_styles import STYLES
from .models import (
    ConnectorStyle,
    ConnectorStyleTranslation,
    Manufacturer,
    ManufacturerTranslation,
    ProductLine,
    ProductLineTranslation,
    RecBrandedProductsPage,
    db,
)


SERIES = {
    **legacy_accessory_series.SERIES,
    **legacy_board_series.SERIES,
    **legacy_circular_series.SERIES,
    **legacy_market_series.SERIES,
    **legacy_rectangular_series.SERIES,
}

# Use the old specification labels for identification, without changing the
# style names used by the existing part-number filters.
STANDARDS = {
    "d-sub": "MIL-DTL-24308",
    "micro-d": "MIL-DTL-83513",
    "nano-d": "MIL-DTL-32139",
}


def fill_translations(item, model, spec):
    translations = {translation.language: translation for translation in item.translations}
    for language in ("en", "it"):
        translation = translations.get(language)
        if translation is None:
            translation = model(language=language)
            item.translations.append(translation)
        values = spec[language].copy()
        if "shell_styles" in spec:
            values["shell_styles"] = spec["shell_styles"][language]
        if values["seo_title"] == values["title"]:
            values["seo_title"] += " | REC Connectors"
        for field, value in values.items():
            if not getattr(translation, field):
                setattr(translation, field, value)


def add_portfolio_pages():
    manufacturers = {item.slug: item for item in Manufacturer.query.all()}
    styles = {item.slug: item for item in ConnectorStyle.query.all()}
    series = {item.slug: item for item in ProductLine.query.all()}

    for slug, spec in legacy_accessory_series.MANUFACTURERS.items():
        item = manufacturers.get(slug) or next(
            (m for m in manufacturers.values() if m.name.casefold() == spec["name"].casefold()), None
        )
        if item is None:
            item = Manufacturer(
                name=spec["name"], slug=slug, logo_path=spec["logo_path"],
                website_url=spec["website_url"], sort_order=200,
            )
            db.session.add(item)
        fill_translations(item, ManufacturerTranslation, spec)
        manufacturers[slug] = item

    for order, (slug, spec) in enumerate(STYLES.items(), start=9):
        item = styles.get(slug) or next(
            (s for s in styles.values() if s.name.casefold() == spec["name"].casefold()), None
        )
        if item is None:
            item = ConnectorStyle(name=spec["name"], slug=slug, sort_order=order * 10)
            db.session.add(item)
        if not item.preview_image_path:
            item.preview_image_path = "images/products/" + spec["image"]
        fill_translations(item, ConnectorStyleTranslation, spec)
        styles[slug] = item

    for slug, code in STANDARDS.items():
        if slug in styles and not styles[slug].standard_code:
            styles[slug].standard_code = code

    for order, (slug, spec) in enumerate(SERIES.items(), start=10):
        maker = manufacturers.get(spec["manufacturer"])
        item = series.get(slug) or next(
            (line for line in series.values()
             if line.name.casefold() == spec["name"].casefold() and line.manufacturer is maker),
            None,
        )
        if item is None:
            item = ProductLine(name=spec["name"], slug=slug, sort_order=order * 10)
            db.session.add(item)
        if item.manufacturer is None:
            item.manufacturer = maker
        if item.connector_style is None:
            item.connector_style = styles.get(spec["style"])
        if spec["image"] and not item.preview_image_path:
            item.preview_image_path = "images/products/" + spec["image"]
        fill_translations(item, ProductLineTranslation, spec)
        series[slug] = item

    if "rh80" in series and series["rh80"].connector_style is None:
        series["rh80"].connector_style = styles["wire-to-board"]
    if "custom-d38999" in series and not series["custom-d38999"].preview_image_path:
        series["custom-d38999"].preview_image_path = "images/products/D38999/RRRJ45 squared.png"

    # Expand only the two original demo selections. Leave custom lists alone.
    branded = RecBrandedProductsPage.query.first()
    if branded is not None:
        selected = {item.slug for item in branded.product_lines}
        original = {"rec-rms", "custom-d38999", "rh80", "rk-18-10", "modular-adapter-test-system"}
        if selected in (original, original | {"rb", "rpt"}):
            for slug in ("rb", "rpt", "rec-d-sub-hoods"):
                if slug in series and series[slug] not in branded.product_lines:
                    branded.product_lines.append(series[slug])
