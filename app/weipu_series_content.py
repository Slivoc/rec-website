"""Structured Weipu Series content migrated from REC portfolio exports.

Source files:
- docs/migration/source_pages/en-portfolio-weipu-wa22-series-connectors.md/.json
- docs/migration/source_pages/en-portfolio-weipu-sp-series.md/.json
- docs/migration/source_pages/en-portfolio-weipu-sf-series.md/.json
- docs/migration/source_pages/en-portfolio-weipu-wl52-series.md/.json
"""

from .models import Manufacturer, ProductLine, ProductLineTranslation, db


WA22_SHELL_STYLES_EN = """Plugs | WA22J4TK | 3+PE straight plug with pin contacts, short backshell and screw termination |  |  | images/products/Weipu/WA22/WA22J4TK-2.png
Plugs | WA22J7TK1 | 6+PE straight plug with pin contacts, short backshell and solder termination |  |  | images/products/Weipu/WA22/WA22J7TK1.png
Plugs | WA22K4TK2 | 3+PE straight plug with socket contacts, short backshell and screw termination |  |  | images/products/Weipu/WA22/WA22K4TK2.png
Plugs | WA22K7TK1 | 6+PE straight plug with socket contacts, short backshell and solder termination |  |  | images/products/Weipu/WA22/WA22K7TK1.png
Plugs | WA22J4TL2 | 3+PE 90-degree plug with pin contacts and screw termination |  |  | images/products/Weipu/WA22/WA22J4TL2.png
Plugs | WA22J7TL1 | 6+PE 90-degree plug with pin contacts and solder termination |  |  | images/products/Weipu/WA22/WA22J7TL1.png
Plugs | WA22K4TL2 | 3+PE 90-degree plug with socket contacts and screw termination |  |  | images/products/Weipu/WA22/WA22K4TL2.png
Plugs | WA22K7TL1 | 6+PE 90-degree plug with socket contacts and solder termination |  |  | images/products/Weipu/WA22/WA22K7TL1.png
Plugs | WA22J4TE2 | 3+PE straight plug with pin contacts, long backshell and screw termination |  |  | images/products/Weipu/WA22/WA22J4TE2.png
Plugs | WA22J7TE1 | 6+PE straight plug with pin contacts, long backshell and solder termination |  |  | images/products/Weipu/WA22/WA22J7TE1.png
Receptacles | WA22K4Z2 | 3+PE two-hole flange receptacle with socket contacts and screw termination |  |  | images/products/Weipu/WA22/WA22K4Z2-1.png
Receptacles | WA22K7Z1 | 6+PE two-hole flange receptacle with socket contacts and solder termination |  |  | images/products/Weipu/WA22/WA22K7Z1-1.png
Receptacles | WA22KZE2 | 3+PE in-line receptacle with socket contacts, long backshell and screw termination |  |  | images/products/Weipu/WA22/WA22KZE2.png
Receptacles | WA22K7ZE1 | 6+PE in-line receptacle with socket contacts, long backshell and solder termination |  |  | images/products/Weipu/WA22/WA22K7ZE1-1.png
Receptacles | WA22J4Z2 | 3+PE two-hole flange receptacle with pin contacts and screw termination |  |  | images/products/Weipu/WA22/WA22J4Z2-1.png
Receptacles | WA22J7Z1 | 6+PE two-hole flange receptacle with pin contacts and solder termination |  |  | images/products/Weipu/WA22/WA22J7Z1-1.png"""


WA22_SHELL_STYLES_IT = """Spine | WA22J4TK | Spina diritta 3+PE con contatti maschio, backshell corto e terminazione a vite |  |  | images/products/Weipu/WA22/WA22J4TK-2.png
Spine | WA22J7TK1 | Spina diritta 6+PE con contatti maschio, backshell corto e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22J7TK1.png
Spine | WA22K4TK2 | Spina diritta 3+PE con contatti femmina, backshell corto e terminazione a vite |  |  | images/products/Weipu/WA22/WA22K4TK2.png
Spine | WA22K7TK1 | Spina diritta 6+PE con contatti femmina, backshell corto e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22K7TK1.png
Spine | WA22J4TL2 | Spina a 90 gradi 3+PE con contatti maschio e terminazione a vite |  |  | images/products/Weipu/WA22/WA22J4TL2.png
Spine | WA22J7TL1 | Spina a 90 gradi 6+PE con contatti maschio e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22J7TL1.png
Spine | WA22K4TL2 | Spina a 90 gradi 3+PE con contatti femmina e terminazione a vite |  |  | images/products/Weipu/WA22/WA22K4TL2.png
Spine | WA22K7TL1 | Spina a 90 gradi 6+PE con contatti femmina e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22K7TL1.png
Spine | WA22J4TE2 | Spina diritta 3+PE con contatti maschio, backshell lungo e terminazione a vite |  |  | images/products/Weipu/WA22/WA22J4TE2.png
Spine | WA22J7TE1 | Spina diritta 6+PE con contatti maschio, backshell lungo e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22J7TE1.png
Prese | WA22K4Z2 | Presa flangiata a due fori 3+PE con contatti femmina e terminazione a vite |  |  | images/products/Weipu/WA22/WA22K4Z2-1.png
Prese | WA22K7Z1 | Presa flangiata a due fori 6+PE con contatti femmina e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22K7Z1-1.png
Prese | WA22KZE2 | Presa volante 3+PE con contatti femmina, backshell lungo e terminazione a vite |  |  | images/products/Weipu/WA22/WA22KZE2.png
Prese | WA22K7ZE1 | Presa volante 6+PE con contatti femmina, backshell lungo e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22K7ZE1-1.png
Prese | WA22J4Z2 | Presa flangiata a due fori 3+PE con contatti maschio e terminazione a vite |  |  | images/products/Weipu/WA22/WA22J4Z2-1.png
Prese | WA22J7Z1 | Presa flangiata a due fori 6+PE con contatti maschio e terminazione a saldare |  |  | images/products/Weipu/WA22/WA22J7Z1-1.png"""


WEIPU_SERIES = {
    "sp": {
        "name": "SP",
        "sort_order": 10,
        "preview_image_path": "images/products/Weipu/SP/sp-header.jpg",
        "hero_image_path": "images/products/Weipu/SP/sp-header.jpg",
        "translations": {
            "en": {
                "title": "Weipu SP waterproof connectors",
                "short_description": "Compact IP68 plastic circular connectors with threaded coupling and flexible termination options.",
                "main_description": "The Weipu SP Series provides compact waterproof circular connections for outdoor and industrial equipment. Threaded coupling creates a secure connection, while the plastic shell keeps the connector practical for applications where environmental protection and straightforward installation are important.\n\nThe family includes several shell sizes and contact arrangements. The source page highlights SP11, the smallest model in the range, with an 11 mm shell diameter and two to five gold-plated contacts.",
                "key_features": "Waterproof circular connector family\nThreaded coupling\nPlastic shell construction\nGold-plated contacts\nSolder, crimp and screw termination options across the range\nCompact SP11 model with 11 mm shell diameter",
                "applications": "Outdoor electrical equipment\nIndustrial control and automation\nLighting and display systems\nCompact equipment requiring an IP68 connection",
                "overview_specs": "Environmental protection | IP68\nCoupling | Threaded\nShell material | Plastic\nFeatured model | SP11\nSP11 shell diameter | 11 mm\nSP11 contacts | 2 to 5\nSP11 rated current | 3 A to 5 A\nSP11 rated voltage | 125 V to 180 V",
                "downloads": "Download SP catalogue | /assets/documents/catalogues/weipu-sp.pdf\nOfficial Weipu SP information | https://www.weipu-group.com/sp-series/",
                "seo_title": "Weipu SP IP68 waterproof connectors",
                "seo_description": "Weipu SP compact waterproof circular connectors with IP68 protection, threaded coupling, plastic shells and multiple termination options.",
            },
            "it": {
                "title": "Connettori impermeabili Weipu SP",
                "short_description": "Connettori circolari compatti IP68 in plastica, con accoppiamento filettato e diverse opzioni di terminazione.",
                "main_description": "La Serie Weipu SP offre connessioni circolari impermeabili e compatte per apparecchiature industriali ed esterne. L'accoppiamento filettato crea una connessione sicura, mentre il corpo in plastica rende il connettore pratico nelle applicazioni in cui sono importanti protezione ambientale e semplicità di installazione.\n\nLa famiglia comprende diverse dimensioni e configurazioni dei contatti. La pagina sorgente evidenzia SP11, il modello più piccolo della gamma, con diametro del corpo di 11 mm e da due a cinque contatti placcati oro.",
                "key_features": "Famiglia di connettori circolari impermeabili\nAccoppiamento filettato\nCorpo in plastica\nContatti placcati oro\nTerminazioni a saldare, crimpare e vite nella gamma\nModello compatto SP11 con diametro 11 mm",
                "applications": "Apparecchiature elettriche esterne\nControllo e automazione industriale\nSistemi di illuminazione e display\nApparecchiature compatte che richiedono una connessione IP68",
                "overview_specs": "Protezione ambientale | IP68\nAccoppiamento | Filettato\nMateriale corpo | Plastica\nModello evidenziato | SP11\nDiametro corpo SP11 | 11 mm\nContatti SP11 | Da 2 a 5\nCorrente nominale SP11 | Da 3 A a 5 A\nTensione nominale SP11 | Da 125 V a 180 V",
                "downloads": "Scarica il catalogo SP | /assets/documents/catalogues/weipu-sp.pdf\nInformazioni ufficiali Weipu SP | https://www.weipu-group.com/sp-series/",
                "seo_title": "Connettori impermeabili Weipu SP IP68",
                "seo_description": "Connettori circolari impermeabili compatti Weipu SP con protezione IP68, accoppiamento filettato, corpo in plastica e diverse terminazioni.",
            },
        },
    },
    "sf": {
        "name": "SF",
        "sort_order": 30,
        "preview_image_path": "images/products/Weipu/SF/sf-header.jpg",
        "hero_image_path": "images/products/Weipu/SF/sf-header.jpg",
        "translations": {
            "en": {
                "title": "Weipu SF push-pull connectors",
                "short_description": "Compact waterproof push-pull connectors with chrome-plated brass shells and up to eight contacts.",
                "main_description": "Weipu SF connectors combine compact dimensions with quick push-pull coupling. Their chrome-plated brass shells provide a durable metal interface, while the range offers waterproof protection up to IP67.\n\nWith an 8 mm panel cut-out, up to eight contacts and ratings from 3 A to 5 A, SF connectors suit compact equipment that needs rapid connection and disconnection without a threaded coupling.",
                "key_features": "Quick push-pull coupling\nChrome-plated brass shell\n8 mm panel cut-out\nUp to 8 contacts\nRated current from 3 A to 5 A\nEnvironmental protection up to IP67",
                "applications": "Compact instrumentation\nPortable electrical equipment\nEquipment requiring frequent connection and disconnection\nWater-resistant signal and low-power connections",
                "overview_specs": "Environmental protection | Up to IP67\nCoupling | Push-pull\nShell material | Chrome-plated brass\nPanel cut-out | 8 mm\nMaximum contacts | 8\nRated current | 3 A to 5 A",
                "downloads": "Download SF catalogue | /assets/documents/catalogues/weipu-sf.pdf",
                "seo_title": "Weipu SF waterproof push-pull connectors",
                "seo_description": "Weipu SF compact push-pull connectors with chrome-plated brass shells, up to eight contacts and waterproof protection up to IP67.",
            },
            "it": {
                "title": "Connettori push-pull Weipu SF",
                "short_description": "Connettori push-pull impermeabili compatti con corpo in ottone cromato e fino a otto contatti.",
                "main_description": "I connettori Weipu SF combinano dimensioni compatte e accoppiamento rapido push-pull. Il corpo in ottone cromato offre un'interfaccia metallica robusta, mentre la gamma garantisce una protezione ambientale fino a IP67.\n\nCon foro pannello da 8 mm, fino a otto contatti e corrente nominale da 3 A a 5 A, i connettori SF sono adatti ad apparecchiature compatte che richiedono collegamento e scollegamento rapidi senza accoppiamento filettato.",
                "key_features": "Accoppiamento rapido push-pull\nCorpo in ottone cromato\nForo pannello da 8 mm\nFino a 8 contatti\nCorrente nominale da 3 A a 5 A\nProtezione ambientale fino a IP67",
                "applications": "Strumentazione compatta\nApparecchiature elettriche portatili\nApparecchiature con collegamenti frequenti\nConnessioni di segnale e bassa potenza resistenti all'acqua",
                "overview_specs": "Protezione ambientale | Fino a IP67\nAccoppiamento | Push-pull\nMateriale corpo | Ottone cromato\nForo pannello | 8 mm\nNumero massimo contatti | 8\nCorrente nominale | Da 3 A a 5 A",
                "downloads": "Scarica il catalogo SF | /assets/documents/catalogues/weipu-sf.pdf",
                "seo_title": "Connettori impermeabili push-pull Weipu SF",
                "seo_description": "Connettori compatti push-pull Weipu SF con corpo in ottone cromato, fino a otto contatti e protezione fino a IP67.",
            },
        },
    },
    "wa22": {
        "name": "WA22",
        "sort_order": 40,
        "preview_image_path": "images/products/Weipu/WA22/wa22-series.png",
        "hero_image_path": "images/products/Weipu/WA22/wa22-series.png",
        "translations": {
            "en": {
                "title": "Weipu WA22 waterproof connectors",
                "short_description": "Medium-size IP67 threaded nylon connectors in 3+PE and 6+PE arrangements.",
                "main_description": "The Weipu WA22 Series is a popular medium-size waterproof connector range and a drop-in replacement for compatible Amphenol C016 configurations. Threaded coupling and a nylon 66 shell provide a robust interface for equipment requiring reliable environmental protection.\n\nThe range supports screw and solder termination, straight and 90-degree plugs, in-line receptacles and two-hole flange receptacles. Both pin and socket contact versions are available in 3+PE and 6+PE arrangements.",
                "key_features": "IP67 environmental protection when mated\nThreaded coupling\nNylon 66 plastic shell\n3+PE and 6+PE arrangements\nScrew or solder termination\nStraight and 90-degree plugs\nIn-line and two-hole flange receptacles\nUp to 16 A",
                "applications": "Industrial machinery\nOutdoor and humid environments\nPower and control connections\nReplacement of compatible Amphenol C016 configurations",
                "overview_specs": "Environmental protection | IP67\nCoupling | Threaded\nShell material | Nylon 66\nContact arrangements | 3+PE or 6+PE\nMaximum contacts | 7 including earth\nTermination | Screw or solder\nMaximum current | 16 A\nCompatibility | Compatible Amphenol C016 configurations",
                "shell_styles": WA22_SHELL_STYLES_EN,
                "downloads": "Official Weipu WA22 information | https://www.weipuconnector.com/products/wa22/",
                "seo_title": "Weipu WA22 IP67 threaded connectors",
                "seo_description": "Weipu WA22 medium-size IP67 nylon connectors with threaded coupling, 3+PE or 6+PE arrangements and screw or solder termination.",
            },
            "it": {
                "title": "Connettori impermeabili Weipu WA22",
                "short_description": "Connettori filettati IP67 in nylon di medie dimensioni, nelle configurazioni 3+PE e 6+PE.",
                "main_description": "La Serie Weipu WA22 è una popolare gamma di connettori impermeabili di medie dimensioni e rappresenta un ricambio intercambiabile per configurazioni Amphenol C016 compatibili. L'accoppiamento filettato e il corpo in nylon 66 offrono un'interfaccia robusta per apparecchiature che richiedono una protezione ambientale affidabile.\n\nLa gamma supporta terminazioni a vite e a saldare, spine diritte e a 90 gradi, prese volanti e prese flangiate a due fori. Sono disponibili versioni con contatti maschio o femmina nelle configurazioni 3+PE e 6+PE.",
                "key_features": "Protezione ambientale IP67 quando accoppiato\nAccoppiamento filettato\nCorpo in nylon 66\nConfigurazioni 3+PE e 6+PE\nTerminazione a vite o saldare\nSpine diritte e a 90 gradi\nPrese volanti e flangiate a due fori\nFino a 16 A",
                "applications": "Macchinari industriali\nAmbienti esterni e umidi\nConnessioni di potenza e controllo\nSostituzione di configurazioni Amphenol C016 compatibili",
                "overview_specs": "Protezione ambientale | IP67\nAccoppiamento | Filettato\nMateriale corpo | Nylon 66\nConfigurazioni contatti | 3+PE o 6+PE\nNumero massimo contatti | 7 incluso terra\nTerminazione | Vite o saldare\nCorrente massima | 16 A\nCompatibilità | Configurazioni Amphenol C016 compatibili",
                "shell_styles": WA22_SHELL_STYLES_IT,
                "downloads": "Informazioni ufficiali Weipu WA22 | https://www.weipuconnector.com/products/wa22/",
                "seo_title": "Connettori filettati Weipu WA22 IP67",
                "seo_description": "Connettori Weipu WA22 IP67 in nylon, di medie dimensioni, con accoppiamento filettato, configurazioni 3+PE o 6+PE e terminazione a vite o saldare.",
            },
        },
    },
    "wl52": {
        "name": "WL52",
        "sort_order": 50,
        "preview_image_path": "images/products/Weipu/WL52/wl52-header.png",
        "hero_image_path": "images/products/Weipu/WL52/wl52-header.png",
        "translations": {
            "en": {
                "title": "Weipu WL52 high-current connectors",
                "short_description": "Large aluminium-shell threaded connectors with 19 contacts, ratings up to 25 A and protection up to IP67.",
                "main_description": "The Weipu WL52 Series is a large waterproof circular connector range for higher-current multi-contact connections. Its 52 mm aluminium shell uses threaded coupling to create a secure mechanical connection.\n\nWL52 connectors provide 19 contacts with a rated current of 25 A. The source specification lists ratings of 700 V DC and 500 V AC, with environmental protection up to IP67.",
                "key_features": "Threaded coupling\nAluminium shell\n52 mm shell diameter\n19 contacts\n25 A rated current\n700 V DC or 500 V AC rating\nEnvironmental protection up to IP67",
                "applications": "Higher-current industrial equipment\nMulti-contact power and control connections\nLarge equipment requiring a secure threaded interface\nInstallations requiring water-resistant connectivity",
                "overview_specs": "Environmental protection | Up to IP67\nCoupling | Threaded\nShell material | Aluminium\nShell diameter | 52 mm\nContacts | 19\nRated current | 25 A\nRated voltage | 700 V DC / 500 V AC",
                "downloads": "Download WL52 catalogue | /assets/documents/catalogues/weipu-wl52.pdf",
                "seo_title": "Weipu WL52 19-contact high-current connectors",
                "seo_description": "Weipu WL52 threaded aluminium connectors with 19 contacts, 25 A rating, 52 mm shell and environmental protection up to IP67.",
            },
            "it": {
                "title": "Connettori ad alta corrente Weipu WL52",
                "short_description": "Grandi connettori filettati con corpo in alluminio, 19 contatti, portata fino a 25 A e protezione fino a IP67.",
                "main_description": "La Serie Weipu WL52 è una gamma di grandi connettori circolari impermeabili per connessioni multipolari ad alta corrente. Il corpo in alluminio da 52 mm utilizza un accoppiamento filettato per creare una connessione meccanica sicura.\n\nI connettori WL52 offrono 19 contatti con corrente nominale di 25 A. La specifica sorgente indica tensioni nominali di 700 V DC e 500 V AC, con protezione ambientale fino a IP67.",
                "key_features": "Accoppiamento filettato\nCorpo in alluminio\nDiametro corpo 52 mm\n19 contatti\nCorrente nominale 25 A\nTensione nominale 700 V DC o 500 V AC\nProtezione ambientale fino a IP67",
                "applications": "Apparecchiature industriali ad alta corrente\nConnessioni multipolari di potenza e controllo\nGrandi apparecchiature che richiedono un'interfaccia filettata sicura\nInstallazioni che richiedono connessioni resistenti all'acqua",
                "overview_specs": "Protezione ambientale | Fino a IP67\nAccoppiamento | Filettato\nMateriale corpo | Alluminio\nDiametro corpo | 52 mm\nContatti | 19\nCorrente nominale | 25 A\nTensione nominale | 700 V DC / 500 V AC",
                "downloads": "Scarica il catalogo WL52 | /assets/documents/catalogues/weipu-wl52.pdf",
                "seo_title": "Connettori Weipu WL52 a 19 contatti ad alta corrente",
                "seo_description": "Connettori filettati Weipu WL52 in alluminio con 19 contatti, portata 25 A, corpo da 52 mm e protezione fino a IP67.",
            },
        },
    },
}


def apply_weipu_series_content():
    manufacturer = Manufacturer.query.filter_by(slug="weipu").first()
    if manufacturer is None:
        raise RuntimeError("Canonical Weipu manufacturer record is missing.")

    migrated = []
    for slug, spec in WEIPU_SERIES.items():
        series = ProductLine.query.filter_by(slug=slug).first()
        if series is None:
            series = ProductLine(slug=slug)
            db.session.add(series)
        series.name = spec["name"]
        series.manufacturer = manufacturer
        series.connector_style = None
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

    sy = ProductLine.query.filter_by(
        slug="sy", manufacturer_id=manufacturer.id
    ).first()
    if sy is not None:
        sy.sort_order = 20
    return migrated
