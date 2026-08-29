"""Content migrated from the REC source-page exports not represented elsewhere.

Source files:
- docs/migration/source_pages/en-portfolio-r-e-c-rh80-connectors.md/.json
- docs/migration/source_pages/en-portfolio-rec-rk-18-10-series.md/.json
- docs/migration/source_pages/it-portfolio-r-e-c-modular-adapter-connector-test-system.md/.json
- docs/migration/source_pages/en-backshells.md/.json

The source copy has been cleaned up, translated where a source language was
missing, and fitted to the structured Series and standard-page models.
"""

from .models import (
    ConnectorStyle,
    Manufacturer,
    ProductLine,
    ProductLineTranslation,
    RecBrandedProductsPage,
    StandardPage,
    StandardPageTranslation,
    db,
)


SERIES_CONTENT = {
    "rh80": {
        "name": "RH80",
        "preview_image_path": "images/products/RH80/RH80-removebg-preview (1).png",
        "connector_style_slug": None,
        "sort_order": 40,
        "translations": {
            "en": {
                "title": "REC RH80 high-density connectors",
                "short_description": "Compact 2 mm pitch connectors with up to 50 contacts for demanding, high-vibration environments.",
                "main_description": "REC RH80 connectors combine a compact 2 mm pitch with configurations of up to 50 contacts. They are designed for demanding applications, particularly military equipment and other installations exposed to high vibration.\n\nThe range is intermateable and interchangeable with compatible Harwin M80 and Nicomatic versions, making it suitable for replacement and cross-reference requirements.",
                "key_features": "2 mm contact pitch\nUp to 50 contacts\nDesigned for high-vibration environments\nSignal and coaxial hybrid layouts available\nPCB or crimp contact termination\nMultiple fixing options\nIntermateable with compatible Harwin M80 and Nicomatic versions",
                "applications": "Military equipment\nHigh-vibration electronic systems\nCompact signal and coaxial interconnects\nPCB and cable-mounted assemblies",
                "overview_specs": "Contact pitch | 2 mm\nMaximum contacts | 50\nContact types | Signal and coaxial\nTermination | PCB or crimp\nCompatibility | Harwin M80 and compatible Nicomatic versions",
                "feature_sections": "Hybrid signal and coaxial layouts | Hybrid configurations combining signal and coaxial contacts are an REC speciality, supporting compact mixed-signal connection requirements. | images/products/RH80/RH80 contacts.png",
                "seo_title": "REC RH80 high-density 2 mm pitch connectors",
                "seo_description": "REC RH80 high-density connectors with 2 mm pitch, up to 50 contacts, hybrid signal and coaxial layouts, and PCB or crimp termination.",
            },
            "it": {
                "title": "Connettori ad alta densità REC RH80",
                "short_description": "Connettori compatti con passo 2 mm e fino a 50 contatti per ambienti gravosi e ad alta vibrazione.",
                "main_description": "I connettori REC RH80 combinano un passo compatto di 2 mm con configurazioni fino a 50 contatti. Sono progettati per applicazioni gravose, in particolare apparecchiature militari e installazioni soggette a forti vibrazioni.\n\nLa gamma è interaccoppiabile e intercambiabile con versioni compatibili Harwin M80 e Nicomatic, risultando adatta anche a esigenze di sostituzione e cross-reference.",
                "key_features": "Passo contatti 2 mm\nFino a 50 contatti\nProgettati per ambienti ad alta vibrazione\nConfigurazioni ibride segnale e coassiale\nTerminazione dei contatti PCB o a crimpare\nDiverse opzioni di fissaggio\nInteraccoppiabili con versioni compatibili Harwin M80 e Nicomatic",
                "applications": "Apparecchiature militari\nSistemi elettronici soggetti a vibrazioni\nInterconnessioni compatte di segnali e coassiali\nAssemblaggi su PCB e cablati",
                "overview_specs": "Passo contatti | 2 mm\nNumero massimo contatti | 50\nTipi di contatto | Segnale e coassiale\nTerminazione | PCB o crimpare\nCompatibilità | Harwin M80 e versioni Nicomatic compatibili",
                "feature_sections": "Configurazioni ibride segnale e coassiale | Le configurazioni ibride che combinano contatti di segnale e coassiali sono una specialità REC e supportano connessioni miste in spazi ridotti. | images/products/RH80/RH80 contacts.png",
                "seo_title": "Connettori REC RH80 ad alta densità passo 2 mm",
                "seo_description": "Connettori REC RH80 con passo 2 mm, fino a 50 contatti, configurazioni ibride segnale e coassiale e terminazione PCB o crimpare.",
            },
        },
    },
    "rk-18-10": {
        "name": "RK 18-10",
        "preview_image_path": "images/products/RK18-10/RK18.png",
        "connector_style_slug": "mil-c-5015",
        "sort_order": 50,
        "translations": {
            "en": {
                "title": "REC RK 18-10 connectors",
                "short_description": "MIL-C-5015-style circular connectors with IP67 protection and first-mate, last-break protective grounding.",
                "main_description": "REC RK 18-10 connectors are based on the MIL-C-5015 style and can mate with conventional compatible MS connectors. They combine a robust metal body with water, oil and dust protection for industrial machinery and demanding equipment.\n\nA synthetic-rubber insert helps protect the receptacle with pin contacts even while unmated. The design conforms with relevant EN 60204-1 electrical machinery requirements and uses a UL 94 V-0 rigid plastic insert.",
                "key_features": "MIL-C-5015-style interface\nMates with compatible conventional MS connectors\nIP67 protection against water, oil and dust\nFirst-mate, last-break protective earth contact\nAnti-rotation and fixed mating position\nSolder or crimp contacts\nRoHS-compliant plating options",
                "applications": "Industrial machinery\nEquipment exposed to cutting fluid, water or dust\nProtective-earth connection systems\nStraight and right-angle cable installations",
                "overview_specs": "Connector style | MIL-C-5015\nEnvironmental protection | IP67 when mated\nSafety reference | EN 60204-1\nInsert material | UL 94 V-0 rigid plastic\nTermination | Solder or crimp\nProtective contact | First mate, last break",
                "feature_sections": "Straight or right-angle use | A single connector arrangement supports straight and right-angle cable routing, simplifying installation and stock requirements. | images/products/RK18-10/RK18.png\nFirst mate, last break | A pre-mating grounding contact connects to the shell before the other contacts and disconnects last. An earth lug can also be attached to the metal body. | images/products/RK18-10/first-mate-last-break.png",
                "seo_title": "REC RK 18-10 IP67 MIL-C-5015-style connectors",
                "seo_description": "REC RK 18-10 circular connectors with IP67 protection, compatible MS mating, solder or crimp contacts, and first-mate last-break grounding.",
            },
            "it": {
                "title": "Connettori REC RK 18-10",
                "short_description": "Connettori circolari in stile MIL-C-5015 con protezione IP67 e contatto di terra first-mate, last-break.",
                "main_description": "I connettori REC RK 18-10 sono basati sullo stile MIL-C-5015 e possono accoppiarsi con connettori MS convenzionali compatibili. Uniscono un robusto corpo metallico alla protezione da acqua, olio e polvere per macchinari industriali e apparecchiature gravose.\n\nUn inserto in gomma sintetica contribuisce a proteggere la presa con contatti maschio anche quando non accoppiata. Il progetto è conforme ai requisiti applicabili della norma EN 60204-1 e utilizza un inserto rigido in plastica UL 94 V-0.",
                "key_features": "Interfaccia in stile MIL-C-5015\nAccoppiamento con connettori MS convenzionali compatibili\nProtezione IP67 da acqua, olio e polvere\nContatto di terra first-mate, last-break\nPosizione di accoppiamento fissa e antirotazione\nContatti a saldare o crimpare\nFiniture conformi RoHS disponibili",
                "applications": "Macchinari industriali\nApparecchiature esposte a liquidi da taglio, acqua o polvere\nSistemi con collegamento di terra protettivo\nInstallazioni cavo diritte o a 90 gradi",
                "overview_specs": "Stile connettore | MIL-C-5015\nProtezione ambientale | IP67 quando accoppiato\nNorma di sicurezza | EN 60204-1\nMateriale inserto | Plastica rigida UL 94 V-0\nTerminazione | Saldare o crimpare\nContatto protettivo | First mate, last break",
                "feature_sections": "Uso diritto o a 90 gradi | Un'unica configurazione del connettore supporta il passaggio del cavo diritto o a 90 gradi, semplificando installazione e scorte. | images/products/RK18-10/RK18.png\nFirst mate, last break | Un contatto di terra anticipato si collega al corpo prima degli altri contatti e si scollega per ultimo. È inoltre possibile fissare un capocorda di terra al corpo metallico. | images/products/RK18-10/first-mate-last-break.png",
                "seo_title": "Connettori REC RK 18-10 IP67 stile MIL-C-5015",
                "seo_description": "Connettori circolari REC RK 18-10 con protezione IP67, accoppiamento MS compatibile, contatti a saldare o crimpare e terra anticipata.",
            },
        },
    },
    "modular-adapter-test-system": {
        "name": "Modular Adapter Test System",
        "preview_image_path": "images/products/ModularAdapter/test-system.png",
        "connector_style_slug": None,
        "sort_order": 60,
        "translations": {
            "en": {
                "title": "REC Modular Adapter Connector Test System",
                "short_description": "A lightweight, reusable modular connector test system rated for 5,000 mating cycles.",
                "main_description": "The REC Modular Adapter Connector Test System is designed for repeated production and inspection work, with a rated life of 5,000 mating cycles. The standard model is supplied with 500 contacts.\n\nIt is compatible with CK technology and DIT-MCO systems. Its ABS polymer body reduces weight, while REC's patented easy-crimp system allows contacts to be reused.",
                "key_features": "Rated for 5,000 mating cycles\nStandard model supplied with 500 contacts\nCompatible with CK technology\nCompatible with DIT-MCO systems\nLightweight ABS polymer body\nPatented easy-crimp system\nReusable contacts",
                "applications": "Connector production testing\nCable and harness test systems\nRepeated inspection and validation\nModular test-adapter installations",
                "overview_specs": "Mating life | 5,000 cycles\nStandard contact supply | 500 contacts\nBody material | ABS polymer\nSystem compatibility | CK and DIT-MCO\nContact system | Patented reusable easy-crimp design",
                "feature_sections": "Patented reusable contact system | REC's easy-crimp design enables contacts to be reused, helping reduce consumable use during repeated connector testing. | images/products/ModularAdapter/reusable-contact-system.png",
                "seo_title": "REC Modular Adapter Connector Test System",
                "seo_description": "Lightweight REC modular connector test system rated for 5,000 mating cycles, compatible with CK and DIT-MCO systems, with reusable contacts.",
            },
            "it": {
                "title": "Sistema di test con adattatore modulare REC",
                "short_description": "Sistema modulare leggero e riutilizzabile per il test dei connettori, progettato per 5.000 cicli di accoppiamento.",
                "main_description": "Il sistema di test con adattatore modulare REC è progettato per attività ripetute di produzione e collaudo, con una durata nominale di 5.000 cicli di accoppiamento. Il modello standard viene fornito con 500 contatti.\n\nÈ compatibile con la tecnologia CK e con i sistemi DIT-MCO. Il corpo in polimero ABS riduce il peso, mentre il sistema di crimpatura facilitata brevettato REC consente di riutilizzare i contatti.",
                "key_features": "Durata nominale di 5.000 cicli di accoppiamento\nModello standard fornito con 500 contatti\nCompatibile con tecnologia CK\nCompatibile con sistemi DIT-MCO\nCorpo leggero in polimero ABS\nSistema di crimpatura facilitata brevettato\nContatti riutilizzabili",
                "applications": "Test di produzione dei connettori\nSistemi di prova per cavi e cablaggi\nCollaudo e validazione ripetuti\nInstallazioni con adattatori di test modulari",
                "overview_specs": "Durata di accoppiamento | 5.000 cicli\nDotazione standard | 500 contatti\nMateriale corpo | Polimero ABS\nCompatibilità sistemi | CK e DIT-MCO\nSistema contatti | Design brevettato riutilizzabile a crimpatura facilitata",
                "feature_sections": "Sistema di contatti riutilizzabile brevettato | Il sistema di crimpatura facilitata REC permette di riutilizzare i contatti, riducendo il consumo di materiali durante i test ripetuti. | images/products/ModularAdapter/reusable-contact-system.png",
                "seo_title": "Sistema di test con adattatore modulare REC",
                "seo_description": "Sistema modulare REC per test con 5.000 cicli di accoppiamento, compatibile con CK e DIT-MCO, corpo leggero e contatti riutilizzabili.",
            },
        },
    },
}


BACKSHELL_CONTENT = {
    "en": {
        "nav_label": "Backshells",
        "title": "REC backshells",
        "short_description": "Standard, cross-referenced and custom backshell solutions manufactured by REC.",
        "main_description": "REC manufactures backshells for its core 5015 and MIL-C-26482 Series I connector ranges and for many other connector families and operating environments. Standard materials, finishes, interfaces and styles are available, alongside custom designs for requirements that do not fit an existing part number.\n\nOur team can cross-reference products from military specifications and manufacturers including Polamco/TE, Glenair and Amphenol, then provide a compatible replacement or develop an improved solution.",
        "content_sections": "Cross-referencing | We can work from an existing military or manufacturer part number, including M85049 and compatible commercial ranges, to identify or build a drop-in replacement. | images/products/Backshells/turbo-banding.png\nProviding solutions | REC EGM adapters can combine EMI/RFI shielding, ingress protection and strain relief without tools, straps or heat-shrink boots, reducing assembly time and cost. | images/products/Backshells/egm-exploded.png\nCost reduction | REC alternatives help control cost and lead time when established manufacturer pricing or availability becomes difficult. | images/products/Backshells/phm.png\nCustom design | We can develop backshells around the required size, shape, connector interface and material when a standard design is not suitable. | images/products/Backshells/ms3057.png\nMaterials and finishes | Available materials include aluminium, bronze and stainless steel. Finish options include olive-drab cadmium, electroless nickel, black zinc nickel, zinc cobalt and black anodised finishes. | \nStyles and interfaces | Styles include MS3057 cable clamps, PG, EGM, PHM and CG banding adapters, heat-shrink boot adapters, EMI/RFI designs and thread adapters. Interfaces include 5015, MIL-DTL-26482 Series I and II, MIL-DTL-38999 Series I to IV, and MIL-DTL-83723 Series I and III. | ",
        "seo_title": "REC backshells, adapters and custom solutions",
        "seo_description": "REC standard and custom backshells with cross-referencing, EMI/RFI shielding, strain relief and interfaces for 5015, 26482, 38999 and 83723 connectors.",
    },
    "it": {
        "nav_label": "Backshell",
        "title": "Backshell REC",
        "short_description": "Soluzioni backshell standard, intercambiabili e personalizzate prodotte da REC.",
        "main_description": "REC produce backshell per le proprie gamme principali di connettori 5015 e MIL-C-26482 Serie I e per numerose altre famiglie di connettori e ambienti operativi. Sono disponibili materiali, finiture, interfacce e stili standard, oltre a progetti personalizzati per requisiti che non corrispondono a un codice esistente.\n\nIl nostro team può effettuare il cross-reference di prodotti basati su specifiche militari e di produttori come Polamco/TE, Glenair e Amphenol, fornendo un ricambio compatibile o sviluppando una soluzione migliorata.",
        "content_sections": "Cross-reference | Possiamo partire da un codice militare o di un produttore esistente, inclusi M85049 e gamme commerciali compatibili, per individuare o costruire un ricambio intercambiabile. | images/products/Backshells/turbo-banding.png\nSoluzioni applicative | Gli adattatori REC EGM possono combinare schermatura EMI/RFI, protezione dall'ingresso e antistrappo senza utensili, fascette o boots termorestringenti, riducendo tempi e costi di assemblaggio. | images/products/Backshells/egm-exploded.png\nRiduzione dei costi | Le alternative REC aiutano a controllare costi e tempi di consegna quando prezzi o disponibilità dei produttori tradizionali diventano problematici. | images/products/Backshells/phm.png\nProgettazione personalizzata | Possiamo sviluppare backshell in base a dimensioni, forma, interfaccia del connettore e materiale richiesti quando un design standard non è adatto. | images/products/Backshells/ms3057.png\nMateriali e finiture | I materiali disponibili includono alluminio, bronzo e acciaio inox. Le finiture comprendono cadmio olive drab, nichelatura chimica, zinco-nichel nero, zinco-cobalto e anodizzazione nera. | \nStili e interfacce | Gli stili includono serracavi MS3057, adattatori PG, EGM, PHM e CG, adattatori per boots termorestringenti, soluzioni EMI/RFI e adattatori filettati. Le interfacce includono 5015, MIL-DTL-26482 Serie I e II, MIL-DTL-38999 Serie I-IV e MIL-DTL-83723 Serie I e III. | ",
        "seo_title": "Backshell, adattatori e soluzioni personalizzate REC",
        "seo_description": "Backshell REC standard e personalizzati con cross-reference, schermatura EMI/RFI, antistrappo e interfacce per connettori 5015, 26482, 38999 e 83723.",
    },
}


def apply_remaining_source_page_content():
    manufacturer = Manufacturer.query.filter_by(slug="rec-connectors").first()
    if manufacturer is None:
        raise RuntimeError("REC Connectors manufacturer is missing.")

    migrated_series = []
    for slug, spec in SERIES_CONTENT.items():
        series = ProductLine.query.filter_by(slug=slug).first()
        if series is None:
            series = ProductLine(slug=slug)
            db.session.add(series)
        migrated_series.append(series)
        series.name = spec["name"]
        series.manufacturer = manufacturer
        style_slug = spec["connector_style_slug"]
        series.connector_style = (
            ConnectorStyle.query.filter_by(slug=style_slug).first()
            if style_slug
            else None
        )
        series.preview_image_path = spec["preview_image_path"]
        series.public_enabled = True
        series.show_in_list = True
        series.sort_order = spec["sort_order"]
        translations = {item.language: item for item in series.translations}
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

    backshells = StandardPage.query.filter_by(slug="backshells").first()
    if backshells is None:
        backshells = StandardPage(slug="backshells")
        db.session.add(backshells)
    backshells.hero_image_path = "images/products/Backshells/egm-exploded.png"
    backshells.public_enabled = True
    backshells.show_in_navigation = True
    backshells.sort_order = 35
    translations = {item.language: item for item in backshells.translations}
    for language, values in BACKSHELL_CONTENT.items():
        translation = translations.get(language)
        if translation is None:
            translation = StandardPageTranslation(
                standard_page=backshells,
                language=language,
            )
            db.session.add(translation)
        for field_name, value in values.items():
            setattr(translation, field_name, value)

    branded_page = RecBrandedProductsPage.query.first()
    if branded_page is not None:
        selected_ids = {item.id for item in branded_page.product_lines if item.id}
        for series in migrated_series:
            if series.id is None:
                db.session.flush()
            if series.id not in selected_ids:
                branded_page.product_lines.append(series)
                selected_ids.add(series.id)

    return len(SERIES_CONTENT), backshells
