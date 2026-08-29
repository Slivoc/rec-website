"""Structured RB Series content migrated from the old REC portfolio export.

Source files:
- docs/migration/source_pages/en-portfolio-5015-reverse-bayonet-connectors-rb.md
- docs/migration/source_pages/en-portfolio-5015-reverse-bayonet-connectors-rb.json
"""

from .models import ProductLine, ProductLineTranslation, db


RB_LAYOUTS = """10S-2 | A | 1 | 16: 1
10SL-3 | A | 3 | 16: 3
10SL-4 | A | 2 | 16: 2
14S-2 | Inst. | 4 | 16: 4
14S-4 | D | 1 | 16: 1
14S-5 | Inst. | 5 | 16: 5
14S-6 | Inst. | 6 | 16: 6
14S-7 | A | 3 | 16: 3
14S-9 | A | 2 | 16: 2
16S-1 | A | 7 | 16: 7
16S-4 | D | 2 | 16: 2
16S-5 | A | 3 | 16: 3
16S-8 | A | 5 | 16: 5
16-9 | A | 4 | 12: 2, 16: 2
16-10 | A | 3 | 12: 3
16-11 | A | 2 | 12: 2
16-12 | A | 1 | 4: 1
16-13 | A | 2 | 12: 2
18-1 | A/Inst. | 10 | 16: 10
18-3 | D | 2 | 12: 2
18-4 | D | 4 | 16: 4
18-5 | D | 3 | 12: 2, 16: 1
18-8 | A | 8 | 12: 1, 16: 7
18-10 | A | 4 | 12: 4
18-11 | A | 5 | 12: 5
18-12 | A | 6 | 16: 6
20-3 | D | 3 | 12: 3
20-4 | D | 4 | 12: 4
20-7 | D/A | 8 | 16: 8
20-14 | D | 5 | 8: 2, 12: 3
20-15 | A | 7 | 12: 7
20-17 | A | 6 | 12: 5, 16: 1
20-18 | A | 9 | 12: 3, 16: 6
20-19 | A | 3 | 8: 3
20-23 | A | 2 | 8: 2
20-27 | A | 14 | 16: 14
20-29 | A | 17 | 16: 17
20-33 | A | 11 | 16: 11
22-2 | D | 3 | 8: 3
22-7 | E | 1 | 16: 1
22-9 | E | 3 | 12: 3
22-10 | E | 4 | 16: 4
22-14 | A | 19 | 16: 19
22-18 | D/A | 8 | 16: 8
22-19 | A | 14 | 16: 14
22-20 | A | 9 | 16: 9
22-22 | A | 4 | 8: 4
22-23 | D/A | 8 | 12: 8
22-33 | D/A | 7 | 16: 7
22-34 | D | 5 | 12: 3, 16: 2
24-2 | D | 7 | 12: 7
24-5 | A | 16 | 16: 16
24-9 | A | 2 | 4: 2
24-10 | A | 7 | 8: 7
24-11 | A | 9 | 8: 3, 12: 6
24-12 | A | 5 | 4: 2, 12: 3
24-22 | D | 4 | 8: 4
24-27 | E | 7 | 16: 7
24-28 | Inst. | 24 | 16: 24
28-3 | E | 3 | 8: 3
28-10 | D/A | 7 | 4: 2, 8: 2, 12: 3
28-11 | A | 22 | 12: 4, 16: 18
28-12 | A | 26 | 16: 26
28-15 | A | 35 | 16: 35
28-16 | A | 20 | 16: 20
28-18 | C/D/A/Inst. | 12 | 16: 12
28-20 | A | 14 | 12: 10, 16: 4
28-21 | A | 37 | 16: 37
28-22 | D | 6 | 4: 3, 16: 3"""


RB_SHELL_STYLES_EN = """Plugs | RB3106 | Straight plug | Yes | - | images/products/RB/Removed BG/RB3106-removebg-preview.png
Plugs | RB3108 | 90-degree plug | Yes | - | images/products/RB/Removed BG/RB3108-removebg-preview.png
Receptacles | RB3100 | Wall-mount receptacle | Yes | - | images/products/RB/Removed BG/RB3100-removebg-preview.png
Receptacles | RB3101 | In-line receptacle | Yes | - | images/products/RB/Removed BG/RB3101-removebg-preview.png
Receptacles | RB3102 | Box-mount receptacle | No | - | images/products/RB/Removed BG/RB3102-removebg-preview.png"""


RB_SHELL_STYLES_IT = """Spine | RB3106 | Spina diritta | Sì | - | images/products/RB/Removed BG/RB3106-removebg-preview.png
Spine | RB3108 | Spina a 90 gradi | Sì | - | images/products/RB/Removed BG/RB3108-removebg-preview.png
Prese | RB3100 | Presa da parete | Sì | - | images/products/RB/Removed BG/RB3100-removebg-preview.png
Prese | RB3101 | Presa volante | Sì | - | images/products/RB/Removed BG/RB3101-removebg-preview.png
Prese | RB3102 | Presa da pannello | No | - | images/products/RB/Removed BG/RB3102-removebg-preview.png"""


RB_CLASSES_EN = """A | Includes a backshell for a cable clamp
F | Includes an insulating grommet, backshell and class A MS3057 cable clamp
R | Includes an insulating grommet and backshell for use with individual wires
CGM | CGM cable clamp for shielded or unshielded cable; no grommet supplied
PHM | Adapter for IP68 environmental sealing
Omitted | Connector without backshell"""


RB_CLASSES_IT = """A | Include un backshell per serracavo
F | Include gommino isolante, backshell e serracavo classe A MS3057
R | Include gommino isolante e backshell per l'uso con fili singoli
CGM | Serracavo CGM per cavi schermati o non schermati; gommino non fornito
PHM | Adattatore per protezione ambientale IP68
Omitted | Connettore senza backshell"""


RB_PLATINGS_EN = """Standard | Cadmium olive drab
22 | Cadmium-free zinc-cobalt plating, olive drab finish, RoHS compliant
23 | Electrolytic nickel-plated hardware, RoHS compliant
24 | Cadmium-free zinc-cobalt plating, black finish, RoHS compliant"""


RB_PLATINGS_IT = """Standard | Cadmio olive drab
22 | Placcatura zinco-cobalto senza cadmio, finitura olive drab, conforme RoHS
23 | Hardware nichelato elettrolitico, conforme RoHS
24 | Placcatura zinco-cobalto senza cadmio, finitura nera, conforme RoHS"""


RB_CONTENT = {
    "en": {
        "title": "REC RB 5015 reverse-bayonet connectors",
        "short_description": "Rugged reverse-bayonet circular connectors compatible with VG95234 and commercial 5015-style equivalents.",
        "main_description": "REC RB connectors are the reverse-bayonet counterpart to the threaded RMS range. They are compatible with VG95234 connectors and with compatible commercial equivalents from manufacturers including Amphenol, Glenair and ITT Cannon.\n\nA broad choice of accessories, contact arrangements and shell materials supports demanding applications. Copper-alloy solder or crimp contacts are available with silver or gold plating, alongside thermocouple contacts. Standard aluminium shells can be complemented by marine-bronze and stainless-steel options.",
        "key_features": "Fast reverse-bayonet coupling\nCompatible with VG95234 and commercial equivalents\nIP68 protection with PHM adapter\nSolder or crimp copper-alloy contacts\nSilver, gold and thermocouple contact options\nAluminium, marine-bronze or stainless-steel shells\nRoHS-compliant plating options",
        "applications": "Military and defence equipment\nHeavy industrial machinery\nTransportation and mobile equipment\nHarsh environments requiring secure rapid coupling\nApplications requiring thermocouple contacts",
        "overview_specs": "Contact termination | Solder or crimp\nMating style | Reverse bayonet\nIP rating | IP68 with PHM adapter\nVG equivalent | VG95234\nMIL relationship | 5015-style interface; MS310 specification covers threaded coupling\nShell materials | Aluminium, marine bronze or stainless steel",
        "shell_styles": RB_SHELL_STYLES_EN,
        "connector_classes": RB_CLASSES_EN,
        "layouts": RB_LAYOUTS,
        "platings": RB_PLATINGS_EN,
        "seo_title": "REC RB 5015 reverse-bayonet connectors",
        "seo_description": "REC RB reverse-bayonet circular connectors compatible with VG95234, with IP68 sealing, solder or crimp contacts and multiple shell materials.",
    },
    "it": {
        "title": "Connettori REC RB 5015 a baionetta inversa",
        "short_description": "Robusti connettori circolari a baionetta inversa compatibili con VG95234 ed equivalenti commerciali in stile 5015.",
        "main_description": "I connettori REC RB sono la versione con accoppiamento a baionetta inversa della gamma RMS filettata. Sono compatibili con connettori VG95234 e con equivalenti commerciali compatibili di produttori tra cui Amphenol, Glenair e ITT Cannon.\n\nUn'ampia scelta di accessori, configurazioni contatti e materiali del corpo supporta applicazioni gravose. Sono disponibili contatti in lega di rame a saldare o crimpare, con placcatura argento o oro, oltre a contatti per termocoppia. Ai corpi standard in alluminio si affiancano opzioni in bronzo marino e acciaio inox.",
        "key_features": "Accoppiamento rapido a baionetta inversa\nCompatibili con VG95234 ed equivalenti commerciali\nProtezione IP68 con adattatore PHM\nContatti in lega di rame a saldare o crimpare\nOpzioni contatti argento, oro e termocoppia\nCorpi in alluminio, bronzo marino o acciaio inox\nFiniture conformi RoHS",
        "applications": "Apparecchiature militari e difesa\nMacchinari industriali pesanti\nTrasporti e apparecchiature mobili\nAmbienti gravosi che richiedono accoppiamento rapido e sicuro\nApplicazioni con contatti per termocoppia",
        "overview_specs": "Terminazione contatti | Saldare o crimpare\nTipo accoppiamento | Baionetta inversa\nGrado IP | IP68 con adattatore PHM\nEquivalente VG | VG95234\nRelazione MIL | Interfaccia in stile 5015; la specifica MS310 copre l'accoppiamento filettato\nMateriali corpo | Alluminio, bronzo marino o acciaio inox",
        "shell_styles": RB_SHELL_STYLES_IT,
        "connector_classes": RB_CLASSES_IT,
        "layouts": RB_LAYOUTS,
        "platings": RB_PLATINGS_IT,
        "seo_title": "Connettori REC RB 5015 a baionetta inversa",
        "seo_description": "Connettori circolari REC RB a baionetta inversa compatibili con VG95234, protezione IP68, contatti a saldare o crimpare e diversi materiali.",
    },
}


def apply_rb_series_content():
    series = ProductLine.query.filter_by(slug="rb").first()
    if series is None:
        raise RuntimeError("Canonical RB Series record is missing.")

    series.name = "RB"
    series.preview_image_path = (
        "images/products/RB/Removed BG/RB3106-removebg-preview.png"
    )
    series.public_enabled = True
    series.show_in_list = True
    series.sort_order = 20

    translations = {
        translation.language: translation for translation in series.translations
    }
    for language, values in RB_CONTENT.items():
        translation = translations.get(language)
        if translation is None:
            translation = ProductLineTranslation(
                product_line=series,
                language=language,
            )
            db.session.add(translation)
        for field_name, value in values.items():
            setattr(translation, field_name, value)
    return series
