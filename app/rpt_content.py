"""Structured RPT page content migrated from the old REC portfolio export.

Source files:
- docs/migration/source_pages/en-portfolio-rec-rpt-series.md
- docs/migration/source_pages/en-portfolio-rec-rpt-series.json
"""

from .models import Industry, ProductLine, ProductLineIndustry, ProductLineTranslation, db


RPT_LAYOUTS = """8-2 | I | 2 | 20 | 58 | 122 | - | -
8-3 | I | 3 | 20 | 60 | 210 | - | -
8-4 | I | 4 | 20 | 45 | - | - | -
8-33 | I | 3 | 20 | 90 | - | - | -
10-2 | II | 2 | 16 | - | - | - | -
10-6 | I | 6 | 20 | 90 | - | - | -
10-7 | I | 7 | 20 | - | - | - | -
10-8* | I | 8 | 20 | - | - | - | -
12-3 | II | 3 | 16 | - | - | 180 | -
12-8 | I | 8 | 20 | 90 | 112 | 203 | 292
12-10 | I | 10 | 20 | 60 | 155 | 270 | 295
12-14 | I | 14 | 20 | 60 | 155 | 270 | 295
14-5* | II | 5 | 16 | 40 | 92 | 184 | 273
14-12* | I | 4-8 | 16-20 | 43 | 90 | - | -
14-15 | I | 1-14 | 16-20 | 17 | 110 | 155 | 234
14-19 | I | 19 | 20 | 30 | 165 | 315 | -
16-8 | II | 8 | 16 | 54 | 152 | 180 | 331
16-23 | I | 1-22 | 16-20 | 158 | 270 | - | -
16-26 | I | 26 | 20 | 60 | - | 275 | 338
18-11 | II | 11 | 16 | 62 | 119 | 241 | 240
18-32 | I | 32 | 20 | 85 | 138 | 222 | 265
20-16 | II | 16 | 16 | 238 | 318 | 333 | 347
20-27 | I | 27 | 20 | 72 | 144 | 216 | 288
20-41 | I | 41 | 20 | 45 | 126 | 225 | -
22-21 | II | 21 | 16 | 16 | 135 | 175 | 349
22-55 | I | 55 | 20 | 30 | 142 | 226 | 314
24-31* | I | 31 | 16 | - | - | - | -
24-61 | I | 61 | 20 | 90 | 180 | 270 | 324"""


RPT_SHELL_STYLES_EN = """Plugs | RPT16 | Straight plug | Yes | MS3116 | images/products/RPT/New RPT/Mauro first attempt/RPT16.png
Plugs | RPT15 | Straight plug | Yes | MS3115 | images/products/RPT/New RPT/Mauro first attempt/RPT15.png
Plugs | RPT18 | 90 degree plug | Yes | MS3118 |
Receptacles | RPT10 | Wall mount receptacle | Yes | MS3110 | images/products/RPT/New RPT/Mauro first attempt/RPT10.png
Receptacles | RPT11 | In-line receptacle | Yes | MS3111 | images/products/RPT/New RPT/Mauro first attempt/RPT11.png
Receptacles | RPT12 | Box mount receptacle | No | MS3112 | images/products/RPT/New RPT/Mauro first attempt/RPT12.png
Receptacles | RPT17 | Jam nut receptacle | No | MS3114 | images/products/RPT/New RPT/Mauro first attempt/RPT17.png"""


RPT_SHELL_STYLES_IT = """Spine | RPT16 | Spina diritta | Sì | MS3116 | images/products/RPT/New RPT/Mauro first attempt/RPT16.png
Spine | RPT15 | Spina diritta | Sì | MS3115 | images/products/RPT/New RPT/Mauro first attempt/RPT15.png
Spine | RPT18 | Spina a 90 gradi | Sì | MS3118 |
Prese | RPT10 | Presa da parete | Sì | MS3110 | images/products/RPT/New RPT/Mauro first attempt/RPT10.png
Prese | RPT11 | Presa volante | Sì | MS3111 | images/products/RPT/New RPT/Mauro first attempt/RPT11.png
Prese | RPT12 | Presa da pannello | No | MS3112 | images/products/RPT/New RPT/Mauro first attempt/RPT12.png
Prese | RPT17 | Presa jam nut | No | MS3114 | images/products/RPT/New RPT/Mauro first attempt/RPT17.png"""


CONNECTOR_CLASSES_EN = """A | Plain shell with exposed solder buckets and no grommet
E | Insert and grommet with grommet nut
F | As class E, with strain-relief clamp on the grommet nut
J | As class E, with resilient gland seal and nut for unscreened jacketed cable
A...SR | Backshell with sleeve and cable clamp; no grommet supplied
E...SR | Sealing grommet, cable clamp and rubber cable-protection sleeve
A...CGM | For shielded or unshielded cables
A...PG | Adapter for a PG cable clamp
W | Backshell with metal sleeve and gland seal; no grommet supplied
G | Sealing grommet and backshell for heat-shrink sleeves
M | Backshell for terminating shielded cable; suitable for heat-shrink boots
Omitted | Connector without backshell"""


CONNECTOR_CLASSES_IT = """A | Corpo semplice con terminali a saldare esposti e senza gommino
E | Inserto e gommino con dado di serraggio
F | Come classe E, con serracavo antistrappo sul dado del gommino
J | Come classe E, con tenuta elastica e dado per cavo rivestito non schermato
A...SR | Backshell con manicotto e serracavo; gommino non fornito
E...SR | Gommino di tenuta, serracavo e manicotto in gomma per protezione cavo
A...CGM | Per cavi schermati o non schermati
A...PG | Adattatore per pressacavo PG
W | Backshell con manicotto metallico e tenuta; gommino non fornito
G | Gommino di tenuta e backshell per guaine termorestringenti
M | Backshell per terminazione di cavi schermati; adatto a boots termorestringenti
Omitted | Connettore senza backshell"""


PLATINGS_EN = """Standard | Cadmium olive drab
22 | Cadmium-free zinc-cobalt plating, olive drab finish
23 | Electrolytic nickel-plated hardware, RoHS compliant
24 | Cadmium-free zinc-cobalt plating, black finish, RoHS compliant"""


PLATINGS_IT = """Standard | Cadmio olive drab
22 | Placcatura zinco-cobalto senza cadmio, finitura olive drab
23 | Hardware nichelato elettrolitico, conforme RoHS
24 | Placcatura zinco-cobalto senza cadmio, finitura nera, conforme RoHS"""


RPT_CONTENT = {
    "en": {
        "title": "REC RPT 26482 Series 1 connectors",
        "short_description": "Miniature bayonet-coupling circular connectors compatible with MIL-C-26482 Series 1 and MS311/MS312 part numbers.",
        "main_description": "REC RPT connectors are miniature circular connectors with bayonet coupling, built to MIL-C-26482 Series 1 requirements. They are designed to intermate with compatible Series 1 and Series 2 connectors, including MS311 and MS312 military part numbers and commercial equivalents such as Amphenol PT, Cannon KPT, Glenair IPT and Souriau 851.\n\nThe range covers standard 26482 shell sizes and insert layouts with up to 61 contacts. Multiple backshell and plating options support shielding, strain relief, environmental protection and RoHS-compliant configurations.",
        "key_features": "MIL-C-26482 Series 1 compatible\nBayonet coupling\nIntermateable with MS311 and MS312 connector families\nStandard shell sizes and layouts with up to 61 contacts\nSolder or industrial crimp termination\nMultiple backshell and RoHS-compliant plating options",
        "applications": "Military and defence equipment\nIndustrial control equipment\nCompact electronic systems\nApplications requiring shielding, strain relief or environmental protection",
        "overview_specs": "Contact termination | Solder or industrial crimp\nMating style | Bayonet\nIP rating | IP67 with PHM adapter\nMIL equivalent | MS311\nVG equivalent | VG95328\nMaximum contacts | 61",
        "shell_styles": RPT_SHELL_STYLES_EN,
        "connector_classes": CONNECTOR_CLASSES_EN,
        "layouts": RPT_LAYOUTS,
        "platings": PLATINGS_EN,
        "downloads": "Download RPT catalogue | https://www.rec-connectors.com/wp-content/uploads/2020/07/RPT.pdf",
        "seo_title": "REC RPT MIL-C-26482 Series 1 connectors",
        "seo_description": "REC RPT miniature bayonet circular connectors compatible with MIL-C-26482 Series 1, MS311 and MS312 connector families.",
    },
    "it": {
        "title": "Connettori REC RPT 26482 Serie 1",
        "short_description": "Connettori circolari miniaturizzati con accoppiamento a baionetta compatibili con MIL-C-26482 Serie 1 e codici MS311/MS312.",
        "main_description": "I connettori REC RPT sono connettori circolari miniaturizzati con accoppiamento a baionetta, costruiti secondo i requisiti MIL-C-26482 Serie 1. Sono progettati per interaccoppiarsi con connettori compatibili Serie 1 e Serie 2, inclusi i codici militari MS311 e MS312 e gli equivalenti commerciali Amphenol PT, Cannon KPT, Glenair IPT e Souriau 851.\n\nLa gamma copre le misure standard 26482 e le configurazioni inserto fino a 61 contatti. Diverse opzioni di backshell e finitura permettono schermatura, antistrappo, protezione ambientale e configurazioni conformi RoHS.",
        "key_features": "Compatibili con MIL-C-26482 Serie 1\nAccoppiamento a baionetta\nInteraccoppiabili con famiglie MS311 e MS312\nMisure e configurazioni standard fino a 61 contatti\nTerminazione a saldare o crimpare industriale\nDiverse opzioni backshell e finiture conformi RoHS",
        "applications": "Apparecchiature militari e difesa\nApparecchiature di controllo industriale\nSistemi elettronici compatti\nApplicazioni che richiedono schermatura, antistrappo o protezione ambientale",
        "overview_specs": "Terminazione contatti | Saldare o crimpare industriale\nTipo accoppiamento | Baionetta\nGrado IP | IP67 con adattatore PHM\nEquivalente MIL | MS311\nEquivalente VG | VG95328\nNumero massimo contatti | 61",
        "shell_styles": RPT_SHELL_STYLES_IT,
        "connector_classes": CONNECTOR_CLASSES_IT,
        "layouts": RPT_LAYOUTS,
        "platings": PLATINGS_IT,
        "downloads": "Scarica il catalogo RPT | https://www.rec-connectors.com/wp-content/uploads/2020/07/RPT.pdf",
        "seo_title": "Connettori REC RPT MIL-C-26482 Serie 1",
        "seo_description": "Connettori circolari miniaturizzati REC RPT a baionetta compatibili con MIL-C-26482 Serie 1 e famiglie MS311 e MS312.",
    },
}


def add_rpt_industry_badges():
    """Add RPT applications once, preserving existing badges and staff captions."""
    rpt = ProductLine.query.filter_by(slug="rpt").first()
    if rpt is None:
        return

    badges = [
        ("defence", "Defence", "MS311 and MS312", "MS311 e MS312"),
        ("industrial-equipment", "Industrial equipment", "Control systems", "Sistemi di controllo"),
        ("compact-electronics", "Compact electronics", "Up to 61 contacts", "Fino a 61 contatti"),
        ("harsh-environments", "Harsh environments", "IP67 with PHM adapter", "IP67 con adattatore PHM"),
    ]
    linked = {link.industry.slug for link in rpt.industry_links}
    for index, (slug, name, en, it) in enumerate(badges, start=1):
        if slug in linked:
            continue
        industry = Industry.query.filter_by(slug=slug).first()
        if industry is None:
            industry = Industry(
                slug=slug,
                name=name,
                icon_path=f"images/industries/outline/{slug}.svg",
                sort_order=index * 10,
            )
            db.session.add(industry)
        rpt.industry_links.append(ProductLineIndustry(
            industry=industry, sort_order=index * 10, tagline_en=en, tagline_it=it,
        ))


def apply_rpt_series_content():
    series = ProductLine.query.filter_by(slug="rpt").first()
    if series is None:
        raise RuntimeError("Canonical RPT Series record is missing.")

    series.name = "RPT"
    series.preview_image_path = (
        "images/products/RPT/New RPT/Mauro first attempt/RPT16.png"
    )
    series.public_enabled = True
    series.show_in_list = True
    series.sort_order = 30

    translations = {
        translation.language: translation
        for translation in series.translations
    }
    for language, values in RPT_CONTENT.items():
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
