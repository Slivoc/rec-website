"""Weipu manufacturer content migrated from the old REC portfolio export.

Source files:
- docs/migration/source_pages/en-portfolio-rec-weipu-connectors-waterproof.md
- docs/migration/source_pages/en-portfolio-rec-weipu-connectors-waterproof.json

The source export contains only the page title. The normalized description is
therefore based on the existing imported Weipu catalogue records and current
official Weipu specifications for the SP, SY and WA22 families.
"""

from .models import Manufacturer, ManufacturerTranslation, ProductLine, db


WEIPU_CONTENT = {
    "en": {
        "title": "Weipu waterproof connectors",
        "short_description": "Waterproof circular connectors for reliable power and signal connections in industrial, outdoor and harsh-environment applications.",
        "main_description": "REC supplies Weipu waterproof circular connectors for industrial equipment, outdoor installations and other applications requiring secure, environmentally protected connections. The REC website currently covers the SP, SY, SF, WA22 and WL52 Series, with pin and socket variants, several shell styles and solder, crimp or screw termination options.\n\nSP combines threaded coupling with IP68 protection, while SY uses quick-locking bayonet coupling with IP67 protection and anti-vibration performance. SF provides a compact metal push-pull option, WA22 is a medium-size threaded IP67 range, and WL52 supports larger 19-contact, higher-current connections. Select a Series below to review its specifications and available REC catalogue records.",
        "seo_title": "Weipu waterproof circular connectors from REC",
        "seo_description": "Explore Weipu SP, SY, SF, WA22 and WL52 waterproof circular connector Series supplied by REC for demanding industrial applications.",
    },
    "it": {
        "title": "Connettori impermeabili Weipu",
        "short_description": "Connettori circolari impermeabili per collegamenti affidabili di potenza e segnale in applicazioni industriali, esterne e in ambienti gravosi.",
        "main_description": "REC fornisce connettori circolari impermeabili Weipu per apparecchiature industriali, installazioni esterne e altre applicazioni che richiedono connessioni sicure e protette dagli agenti ambientali. Il sito REC comprende attualmente le Serie SP, SY, SF, WA22 e WL52, con varianti maschio e femmina, diversi tipi di corpo e terminazioni a saldare, crimpare o vite.\n\nSP combina accoppiamento filettato e protezione IP68, mentre SY utilizza un accoppiamento rapido a baionetta con protezione IP67 e resistenza alle vibrazioni. SF offre una soluzione metallica compatta push-pull, WA22 è una gamma filettata IP67 di medie dimensioni e WL52 supporta connessioni più grandi a 19 contatti e alta corrente. Selezionare una Serie qui sotto per consultare le specifiche e i dati disponibili nel catalogo REC.",
        "seo_title": "Connettori circolari impermeabili Weipu da REC",
        "seo_description": "Scopri le Serie di connettori circolari impermeabili Weipu SP, SY, SF, WA22 e WL52 fornite da REC per applicazioni industriali gravose.",
    },
}


SERIES_SUMMARIES = {
    "sp": {
        "en": (
            "Weipu SP waterproof connectors",
            "IP68 circular connectors with threaded coupling and solder, crimp or screw termination options.",
        ),
        "it": (
            "Connettori impermeabili Weipu SP",
            "Connettori circolari IP68 con accoppiamento filettato e terminazioni a saldare, crimpare o vite.",
        ),
    },
    "sy": {
        "en": (
            "Weipu SY waterproof connectors",
            "IP67 circular connectors with quick-locking bayonet coupling for secure, vibration-resistant connections.",
        ),
        "it": (
            "Connettori impermeabili Weipu SY",
            "Connettori circolari IP67 con accoppiamento rapido a baionetta per connessioni sicure e resistenti alle vibrazioni.",
        ),
    },
    "wa22": {
        "en": (
            "Weipu WA22 waterproof connectors",
            "Medium-size IP67 threaded connectors in 3+PE and 6+PE arrangements with solder or screw termination.",
        ),
        "it": (
            "Connettori impermeabili Weipu WA22",
            "Connettori filettati IP67 di medie dimensioni, nelle configurazioni 3+PE e 6+PE, con terminazione a saldare o vite.",
        ),
    },
}


def apply_weipu_manufacturer_content():
    manufacturer = Manufacturer.query.filter_by(slug="weipu").first()
    if manufacturer is None:
        raise RuntimeError("Canonical Weipu manufacturer record is missing.")

    manufacturer.name = "Weipu"
    manufacturer.logo_path = "images/manufacturers/squared/weipu.png"
    manufacturer.website_url = "https://www.weipu-group.com/"
    manufacturer.public_enabled = True
    manufacturer.show_in_list = True
    manufacturer.sort_order = 30

    translations = {
        translation.language: translation
        for translation in manufacturer.translations
    }
    for language, values in WEIPU_CONTENT.items():
        translation = translations.get(language)
        if translation is None:
            translation = ManufacturerTranslation(
                manufacturer=manufacturer,
                language=language,
            )
            db.session.add(translation)
        for field_name, value in values.items():
            setattr(translation, field_name, value)

    for slug, summaries in SERIES_SUMMARIES.items():
        series = ProductLine.query.filter_by(slug=slug).first()
        if series is None or series.manufacturer_id != manufacturer.id:
            raise RuntimeError(f"Canonical Weipu Series record is missing: {slug}")
        for language, (title, short_description) in summaries.items():
            translation = series.translation(language)
            if translation is None:
                raise RuntimeError(
                    f"Canonical Weipu Series translation is missing: {slug}/{language}"
                )
            translation.title = title
            translation.short_description = short_description

    return manufacturer
