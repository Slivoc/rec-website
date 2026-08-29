"""Structured DDK Series content migrated from REC portfolio exports.

Source files:
- docs/migration/source_pages/en-portfolio-ddk-jm-series-connectors.md/.json
- docs/migration/source_pages/en-portfolio-ddk-d-ms-series-connectors.md/.json
"""

from .models import (
    ConnectorStyle,
    Manufacturer,
    ProductLine,
    ProductLineTranslation,
    db,
)


DMS_LAYOUTS = """20-2 |  | 1 |  | - | - | - | -
10SL-4 |  | 1 |  | - | - | - | -
12S-3 |  | 2 |  | 70 | 145 | 215 | 290
14S-9 |  | 2 |  | 70 | 145 | 215 | 290
20-23 |  | 2 |  | 35 | 110 | 250 | 325
32-5 |  | 2 |  | 35 | 110 | 250 | 325
10SL-3 |  | 2 |  | - | - | - | -
14S-1 |  | 2 |  | - | - | - | -
14S-7 |  | 2 |  | 90 | 180 | 270 | -
16S-5 |  | 3 |  | 70 | 145 | 215 | 290
16-10 |  | 3 |  | 90 | 180 | 270 | -
18-5 |  | 3 |  | 80 | 110 | 250 | 280
18-21 |  | 3 |  | - | - | - | -
18-22 |  | 3 |  | 70 | 145 | 215 | 290
22-2 |  | 3 |  | 70 | 145 | 215 | 290
28-6 |  | 3 |  | 70 | 145 | 215 | 290
36-4 |  | 3 |  | 70 | 145 | 215 | 290
14S-2 |  | 3 |  | - | 120 | 240 | -
18-4 |  | 3 |  | 35 | 110 | 250 | 325
18-10 |  | 4 |  | - | 120 | 240 | -
20-4 |  | 4 |  | 45 | 110 | 250 | -
22-10 |  | 4 |  | 35 | 120 | 250 | 325
22-22 |  | 4 |  | - | 110 | 250 | -
24-22 |  | 4 |  | 45 | 110 | 250 | -
32-17 |  | 4 |  | 45 | 110 | 250 | -
36-5 |  | 4 |  | - | 120 | 240 | -
14S-5 |  | 4 |  | - | 110 | - | -
16S-8 |  | 5 |  | - | 170 | 265 | -
18-11 |  | 5 |  | - | 170 | 265 | -
18-20 |  | 5 |  | 90 | 180 | 270 | -
32-1 |  | 5 |  | 80 | 110 | 250 | 280
32-2 |  | 5 |  | 70 | 145 | 215 | 290
14S-6 |  | 5 |  | - | - | - | -
18-12 |  | 6 |  | 80 | - | - | 280
20-17 |  | 6 |  | 90 | 180 | 270 | -
20-22 |  | 6 |  | 80 | - | - | 280
36-3 |  | 6 |  | 70 | 145 | 215 | 290
16S-1 |  | 6 |  | 80 | - | - | 280
20-15 |  | 7 |  | 80 | - | - | 280
22-28 |  | 7 |  | 80 | - | - | 280
24-2 |  | 7 |  | 80 | - | - | 280
24-10 |  | 7 |  | 80 | - | - | 280
28-10 |  | 7 |  | 80 | 110 | 250 | 280
18-8 |  | 7 |  | 70 | - | - | 290
20-7 |  | 8 |  | 80 | 110 | 250 | 280
22-23 |  | 8 |  | 35 | - | - | -
20-16 |  | 8 |  | 80 | 110 | 250 | 280
20-18 |  | 9 |  | 35 | 110 | 250 | 325
24-11 |  | 9 |  | 35 | 110 | 250 | 325
18-1 |  | 10 |  | 70 | 145 | 215 | 290
18-19 |  | 10 |  | - | 120 | 240 | -
24-20 |  | 11 |  | 80 | 110 | 250 | 280
20-27 |  | 11 |  | 35 | 110 | 250 | 325
22-19 |  | 14 |  | 80 | 110 | 250 | 280
28-20 |  | 14 |  | 80 | 110 | 250 | 280
32-9 |  | 14 |  | 80 | 110 | 250 | 280
24-5 |  | 16 |  | 80 | 110 | 250 | 280
24-7 |  | 16 |  | 80 | 110 | 250 | 280
20-29 |  | 17 |  | 80 | - | - | 280
22-14 |  | 19 |  | 80 | 110 | 250 | 280
28-16 |  | 20 |  | 80 | 110 | 250 | 280
28-11 |  | 22 |  | 80 | 110 | 250 | 280
24-28 |  | 24 |  | 80 | 110 | 250 | 280
28-12 |  | 26 |  | 90 | 180 | 270 | -
32-8 |  | 30 |  | 80 | 125 | 235 | 280
36-9 |  | 31 |  | 80 | 125 | 235 | 280
28-15 |  | 35 |  | 80 | 110 | 250 | 280
32-7 |  | 35 |  | 80 | 125 | 235 | 280
28-21 |  | 37 |  | 80 | 110 | 250 | 280
36-10 |  | 48 |  | 80 | 125 | 235 | 280
32-414 |  | 52 |  | 80 | 110 | 250 | 280
32A-10 |  | 54 |  | - | - | - | -
36-73 |  | 73 |  | 80 | 110 | 250 | 280"""


DMS_SHELLS_EN = """Plugs | D/MS3106A | Straight plug | Yes | MS3106 | images/products/DDK DMS/dms3106.png
Plugs | D/MS3106B | Split-shell straight plug | Yes | MS3106 | images/products/DDK DMS/dms3106b.png
Plugs | D/MS3108B | Split-shell 90-degree plug | Yes | MS3108 | images/products/DDK DMS/dms3108.png
Receptacles | D/MS3100 | Wall-mount receptacle | Yes | MS3100 | images/products/DDK DMS/dms3100.png
Receptacles | D/MS3101 | In-line receptacle | Yes | MS3101 | images/products/DDK DMS/dms3101.png
Receptacles | D/MS3102 | Box-mount receptacle | No | MS3102 | images/products/DDK DMS/dms3102.png"""


DMS_SHELLS_IT = """Spine | D/MS3106A | Spina diritta | Sì | MS3106 | images/products/DDK DMS/dms3106.png
Spine | D/MS3106B | Spina diritta con corpo divisibile | Sì | MS3106 | images/products/DDK DMS/dms3106b.png
Spine | D/MS3108B | Spina a 90 gradi con corpo divisibile | Sì | MS3108 | images/products/DDK DMS/dms3108.png
Prese | D/MS3100 | Presa da parete | Sì | MS3100 | images/products/DDK DMS/dms3100.png
Prese | D/MS3101 | Presa volante | Sì | MS3101 | images/products/DDK DMS/dms3101.png
Prese | D/MS3102 | Presa da pannello | No | MS3102 | images/products/DDK DMS/dms3102.png"""


DDK_SERIES = {
    "jm": {
        "name": "JM",
        "style_slug": "jis-c-5432",
        "sort_order": 10,
        "preview_image_path": "images/products/DDK JM/jm-series.png",
        "hero_image_path": "",
        "translations": {
            "en": {
                "title": "DDK JM miniature circular connectors",
                "short_description": "Miniature lightweight circular connectors conforming to JIS-C-5432, with solder or PCB termination options.",
                "main_description": "The DDK JM Series is a miniature, lightweight circular connector family conforming to the JIS-C-5432 Japanese Industrial Standard. Five keyways help prevent mismating, while straightforward solder termination supports efficient assembly.\n\nSolder contacts are standard, with PCB versions available for box-mount receptacles. Plastic and metal hoods are available, and black trivalent chromium RoHS-compliant plating is standard. The Series is UL approved under file E72124.",
                "key_features": "Conforms to JIS-C-5432\nMiniature and lightweight construction\nSolder termination, with PCB versions for box-mount receptacles\nFive keyways to prevent mismating\nPlastic and metal hoods available\nBlack trivalent chromium RoHS-compliant plating\nUL approved, file E72124",
                "applications": "Compact industrial equipment\nControl and instrumentation\nPanel-mounted electronic equipment\nApplications requiring keyed miniature circular connectors",
                "overview_specs": "Rated voltage | 250 V AC RMS or 350 V DC\nRated current, size 20 contact | 5 A per contact\nRated current, size 16 contact | 10 A per contact\nDielectric withstand voltage | 1,000 V AC RMS for 1 minute\nInsulation resistance | 1,000 MΩ minimum at 500 V DC\nContact resistance | 5 mΩ maximum\nOperating temperature | -25 °C to +85 °C",
                "downloads": "Download DDK JM catalogue | /assets/documents/catalogues/ddk-jm.pdf\nDDK product information | https://www.fujikura.co.uk/products/ddk-connectors/ddk/",
                "seo_title": "DDK JM miniature JIS-C-5432 connectors",
                "seo_description": "DDK JM miniature lightweight circular connectors conforming to JIS-C-5432, with solder or PCB termination and keyed mating.",
            },
            "it": {
                "title": "Connettori circolari miniaturizzati DDK JM",
                "short_description": "Connettori circolari miniaturizzati e leggeri conformi a JIS-C-5432, con terminazioni a saldare o PCB.",
                "main_description": "La Serie DDK JM è una famiglia di connettori circolari miniaturizzati e leggeri conforme allo standard industriale giapponese JIS-C-5432. Cinque chiavette aiutano a prevenire accoppiamenti errati, mentre la semplice terminazione a saldare facilita l'assemblaggio.\n\nI contatti a saldare sono standard, con versioni PCB disponibili per le prese da pannello. Sono disponibili cappucci in plastica e metallo e la finitura nera al cromo trivalente conforme RoHS è standard. La Serie è approvata UL con file E72124.",
                "key_features": "Conforme a JIS-C-5432\nCostruzione miniaturizzata e leggera\nTerminazione a saldare, con versioni PCB per prese da pannello\nCinque chiavette per prevenire accoppiamenti errati\nCappucci in plastica e metallo disponibili\nFinitura nera al cromo trivalente conforme RoHS\nApprovazione UL, file E72124",
                "applications": "Apparecchiature industriali compatte\nControllo e strumentazione\nApparecchiature elettroniche da pannello\nApplicazioni che richiedono connettori circolari miniaturizzati polarizzati",
                "overview_specs": "Tensione nominale | 250 V AC RMS o 350 V DC\nCorrente nominale, contatto misura 20 | 5 A per contatto\nCorrente nominale, contatto misura 16 | 10 A per contatto\nRigidità dielettrica | 1.000 V AC RMS per 1 minuto\nResistenza di isolamento | Minimo 1.000 MΩ a 500 V DC\nResistenza di contatto | Massimo 5 mΩ\nTemperatura operativa | Da -25 °C a +85 °C",
                "downloads": "Scarica il catalogo DDK JM | /assets/documents/catalogues/ddk-jm.pdf\nInformazioni prodotti DDK | https://www.fujikura.co.uk/products/ddk-connectors/ddk/",
                "seo_title": "Connettori miniaturizzati DDK JM JIS-C-5432",
                "seo_description": "Connettori circolari miniaturizzati e leggeri DDK JM conformi a JIS-C-5432, con terminazioni a saldare o PCB e accoppiamento polarizzato.",
            },
        },
    },
    "d-ms": {
        "name": "D/MS",
        "style_slug": "mil-c-5015",
        "sort_order": 20,
        "preview_image_path": "images/products/DDK DMS/dms-series.png",
        "hero_image_path": "",
        "translations": {
            "en": {
                "title": "DDK D/MS 5015 threaded connectors",
                "short_description": "MIL-C-5015-style threaded circular connectors intermateable with compatible MS310 and commercial 5015 ranges.",
                "main_description": "DDK D/MS connectors are threaded circular connectors based on the MIL-C-5015 style. They are compatible and intermateable with corresponding military-standard and commercial 5015 threaded connectors.\n\nBarriers between the contacts extend creepage distance and improve dielectric withstand performance. REC normally stocks the black RoHS-compliant finish, while green olive-drab plating is available on request. Both solder and crimp contact termination options are available.",
                "key_features": "MIL-C-5015-style threaded interface\nIntermateable with compatible MS310 and commercial 5015 connectors\nSolder or crimp contact termination\nContact barriers increase creepage distance\nImproved dielectric withstand performance\nBlack RoHS-compliant finish stocked by REC\nGreen olive-drab finish available on request",
                "applications": "Industrial automation\nMilitary and defence equipment\nHeavy machinery\nPower and control connections\nReplacement of compatible 5015 threaded connectors",
                "overview_specs": "Contact termination | Solder or crimp\nMating style | Threaded\nMIL equivalent | MS310\nContact material | Copper alloy with silver or gold plating\nInsert | Blue diallyl phthalate resin\nShell | Aluminium alloy with black trivalent-chromium zinc finish\nRetaining ring | Nickel-plated copper alloy\nGasket | Nitrile synthetic rubber",
                "shell_styles": DMS_SHELLS_EN,
                "layouts": DMS_LAYOUTS,
                "platings": "Standard | Black trivalent-chromium zinc plating, RoHS compliant\nOptional | Green olive-drab finish available on request",
                "downloads": "Download D/MS datasheet | /assets/documents/datasheets/ddk-dms.pdf",
                "seo_title": "DDK D/MS MIL-C-5015-style threaded connectors",
                "seo_description": "DDK D/MS threaded circular connectors compatible with MS310 and commercial 5015 ranges, with solder or crimp termination and 73 layouts.",
            },
            "it": {
                "title": "Connettori filettati DDK D/MS stile 5015",
                "short_description": "Connettori circolari filettati in stile MIL-C-5015, interaccoppiabili con gamme MS310 ed equivalenti commerciali compatibili.",
                "main_description": "I connettori DDK D/MS sono connettori circolari filettati basati sullo stile MIL-C-5015. Sono compatibili e interaccoppiabili con i corrispondenti connettori filettati 5015 militari e commerciali.\n\nLe barriere tra i contatti aumentano la distanza di dispersione e migliorano la rigidità dielettrica. REC mantiene normalmente a stock la finitura nera conforme RoHS, mentre la finitura verde olive drab è disponibile su richiesta. Sono disponibili terminazioni dei contatti a saldare e crimpare.",
                "key_features": "Interfaccia filettata in stile MIL-C-5015\nInteraccoppiabili con connettori MS310 ed equivalenti commerciali compatibili\nTerminazione contatti a saldare o crimpare\nBarriere tra i contatti per aumentare la distanza di dispersione\nMigliore rigidità dielettrica\nFinitura nera conforme RoHS disponibile a stock REC\nFinitura verde olive drab disponibile su richiesta",
                "applications": "Automazione industriale\nApparecchiature militari e difesa\nMacchinari pesanti\nConnessioni di potenza e controllo\nSostituzione di connettori filettati 5015 compatibili",
                "overview_specs": "Terminazione contatti | Saldare o crimpare\nTipo accoppiamento | Filettato\nEquivalente MIL | MS310\nMateriale contatti | Lega di rame con placcatura argento o oro\nInserto | Resina diallilftalato blu\nCorpo | Lega di alluminio con finitura nera zinco-cromo trivalente\nAnello di ritenuta | Lega di rame nichelata\nGuarnizione | Gomma sintetica nitrilica",
                "shell_styles": DMS_SHELLS_IT,
                "layouts": DMS_LAYOUTS,
                "platings": "Standard | Placcatura nera zinco-cromo trivalente, conforme RoHS\nOpzionale | Finitura verde olive drab disponibile su richiesta",
                "downloads": "Scarica la scheda tecnica D/MS | /assets/documents/datasheets/ddk-dms.pdf",
                "seo_title": "Connettori filettati DDK D/MS stile MIL-C-5015",
                "seo_description": "Connettori circolari filettati DDK D/MS compatibili con MS310 e gamme commerciali 5015, con terminazioni a saldare o crimpare e 73 configurazioni.",
            },
        },
    },
}


def apply_ddk_series_content():
    manufacturer = Manufacturer.query.filter_by(slug="ddk").first()
    if manufacturer is None:
        raise RuntimeError("Canonical DDK/Fujikura manufacturer record is missing.")

    migrated = []
    for slug, spec in DDK_SERIES.items():
        style = ConnectorStyle.query.filter_by(slug=spec["style_slug"]).first()
        if style is None:
            raise RuntimeError(
                f"Required connector style is missing: {spec['style_slug']}"
            )
        series = ProductLine.query.filter_by(slug=slug).first()
        if series is None:
            series = ProductLine(name=spec["name"], slug=slug)
            db.session.add(series)
        series.name = spec["name"]
        series.manufacturer = manufacturer
        series.connector_style = style
        series.preview_image_path = spec["preview_image_path"]
        series.hero_image_path = spec["hero_image_path"]
        series.hero_image_position = "center center"
        series.hero_overlay_strength = 62
        series.public_enabled = True
        series.show_in_list = True
        series.sort_order = spec["sort_order"]

        translations = {
            translation.language: translation for translation in series.translations
        }
        for language, values in spec["translations"].items():
            translation = translations.get(language)
            if translation is None:
                translation = ProductLineTranslation(
                    product_line=series,
                    language=language,
                )
                db.session.add(translation)
            for field_name, value in values.items():
                setattr(translation, field_name, value)
        migrated.append(series)
    return migrated
