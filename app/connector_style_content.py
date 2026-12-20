"""Starter copy for the REC style directory and the original imported style records.

Circular examples come from REC's RMS, RB, RPT, DDK, custom D38999, Weipu and
hermetic ranges. D-shaped examples and the Micro-D picture come from
https://learn.airborn.com/d-shaped-connectors and REC's Inotec/Encitech assets.
"""

from .models import ConnectorStyle, ConnectorStyleTranslation, Manufacturer, ProductLine, db


def page(title, summary, body, features, applications):
    return {
        "title": title,
        "short_description": summary,
        "main_description": body,
        "key_features": features,
        "applications": applications,
        "seo_title": title,
        "seo_description": summary,
    }


STYLES = {
    "mil-c-5015": {
        "name": "MIL-C-5015",
        "standard_code": "MIL-C-5015",
        "sort_order": 10,
        "image": "RMS/RMS featured.png",
        "en": page(
            "MIL-C-5015",
            "Circular connectors for power and control. Compare threaded and reverse bayonet couplings.",
            "REC RMS and DDK D/MS use a threaded coupling like the MS310 family. The related REC RB range uses a reverse bayonet coupling to VG95234 and cannot mate with a threaded plug or receptacle.\n\n"
            "Check the insert arrangement as well as the shell size. The second number in the code identifies the layout. For example, the D/MS 18-10 arrangement has four contacts.",
            "Threaded coupling on RMS and D/MS\nStraight and right-angle plugs\nSolder or crimp contacts",
            "Industrial machinery\nTransport equipment\nPower and control panels",
        ),
        "it": page(
            "MIL-C-5015",
            "Connettori circolari di potenza e comando con accoppiamento filettato o a baionetta inversa.",
            "Le serie REC RMS e DDK D/MS hanno un accoppiamento filettato come la famiglia MS310. La serie REC RB usa invece una baionetta inversa di tipo VG95234 e non si accoppia con spine o prese filettate.\n\n"
            "Oltre alla misura del guscio, controlla la disposizione dei contatti. Ad esempio, l’inserto D/MS 18-10 ha quattro contatti. Il secondo numero del codice identifica la configurazione dell’inserto.",
            "Accoppiamento filettato per RMS e D/MS\nSpine diritte e a 90°\nContatti a saldare o a crimpare",
            "Macchinari industriali\nMezzi di trasporto\nQuadri di potenza e comando",
        ),
    },
    "26482-i": {
        "name": "26482 series 1",
        "standard_code": "26482",
        "sort_order": 15,
        "image": "RPT/New RPT/Mauro first attempt/RPT16.png",
        "series": ("rpt",),
        "en": page(
            "MIL-DTL-26482 Series 1",
            "Miniature circular connectors with bayonet coupling for compact equipment and control panels.",
            "The REC RPT range includes the RPT16 straight cable plug and the RPT12 box-mount receptacle. Their corresponding shell style references are MS3116 and MS3112.\n\n"
            "An RPT connector with a 10-6 insert has six size 20 contacts. To identify its mating half, check the insert orientation and whether the existing connector has pins or sockets.",
            "Bayonet coupling\nRPT layouts with up to 61 contacts\nSolder or crimp terminations",
            "Control equipment\nCompact electronics\nDefence equipment",
        ),
        "it": page(
            "MIL-DTL-26482 Serie 1",
            "Connettori circolari miniaturizzati con innesto a baionetta per strumenti e quadri di comando.",
            "Nella gamma REC RPT, la spina diritta da cavo RPT16 corrisponde al modello MS3116. Per il montaggio a pannello, la presa RPT12 corrisponde al modello MS3112.\n\n"
            "Un connettore RPT con inserto 10-6 ha sei contatti di misura 20. Per individuare la controparte, controlla l’orientamento dell’inserto e verifica se i contatti del connettore esistente sono maschio o femmina.",
            "Innesto a baionetta\nInserti RPT fino a 61 contatti\nTerminazioni a saldare o a crimpare",
            "Apparecchiature di controllo\nElettronica compatta\nApparecchiature per la difesa",
        ),
    },
    "mil-dtl-38999": {
        "name": "MIL-DTL-38999",
        "standard_code": "MIL-DTL-38999",
        "sort_order": 20,
        "image": "D38999/bronze d38999.png",
        "en": page(
            "MIL-DTL-38999",
            "Rugged circular connectors with a high density of contacts in a compact shell.",
            "The series number matters when identifying a D38999 connector. REC has made double-flange receptacles for printed circuit boards in Series I and III, and a Series III version with an RJ45 insert.\n\n"
            "For a custom installation, a drawing showing the mounting holes and rear clearance helps REC check how the shell and contacts will fit. Include the full reference of the mating connector if available.",
            "High-density contact layouts\nCustom inserts for specific interfaces\nMarine bronze and stainless steel shell options",
            "Panel-mounted electronics\nData connections\nHigh-current connections",
        ),
        "it": page(
            "MIL-DTL-38999",
            "Connettori circolari robusti con un’elevata densità di contatti in un guscio compatto.",
            "Per identificare un connettore D38999 è importante conoscere la serie. REC ha realizzato prese a doppia flangia per circuiti stampati nelle serie I e III e una versione della serie III con inserto RJ45.\n\n"
            "Per un montaggio su misura, un disegno con i fori di fissaggio e lo spazio disponibile sul retro aiuta REC a verificare gli ingombri del guscio e dei contatti. Se disponibile, indica anche il codice completo del connettore da accoppiare.",
            "Inserti ad alta densità di contatti\nInserti su misura per interfacce specifiche\nGusci in bronzo marino o acciaio inox",
            "Elettronica da pannello\nTrasmissione dati\nCollegamenti ad alta corrente",
        ),
    },
    "jis-c-5432": {
        "name": "JIS-C-5432",
        "standard_code": "JIS-C-5432",
        "sort_order": 30,
        "image": "DDK JM/jm-series.png",
        "en": page(
            "JIS-C-5432",
            "Lightweight miniature circular connectors with keyed mating for instruments and control equipment.",
            "The DDK/Fujikura JM series follows the Japanese JIS-C-5432 standard. Five keyways guide the plug into the receptacle and help prevent incorrect alignment.\n\n"
            "Standard JM contacts take soldered wires. For a panel with a printed circuit board directly behind it, some box-mount receptacles have terminals that solder directly to the board.",
            "Five guide keyways\nPCB terminals on selected receptacles\nPlastic or metal hoods",
            "Measuring instruments\nControl panels\nCompact industrial equipment",
        ),
        "it": page(
            "JIS-C-5432",
            "Connettori circolari miniaturizzati e leggeri con innesto polarizzato per strumenti e quadri di comando.",
            "La serie JM di DDK/Fujikura segue la norma giapponese JIS-C-5432. Cinque scanalature guidano la spina nella presa e aiutano a evitare errori di orientamento.\n\n"
            "Nella versione standard i fili si saldano ai contatti del connettore JM. Se la scheda si trova subito dietro il pannello, alcune prese hanno terminali da saldare direttamente al circuito stampato.",
            "Cinque scanalature di guida\nTerminali per circuito stampato su alcune prese\nCappucci in plastica o metallo",
            "Strumenti di misura\nQuadri di comando\nApparecchiature industriali compatte",
        ),
    },
    "waterproof-circular": {
        "name": "Waterproof circular",
        "sort_order": 40,
        "image": "Chogori/chogori standard featured.png",
        "series": ("sp", "sy", "sf", "wa22", "wl52"),
        "manufacturers": ("chogori",),
        "en": page(
            "Waterproof circular connectors",
            "Sealed cable and panel connections for outdoor equipment, with threaded, bayonet or push-pull locking.",
            "The coupling determines how you connect the cable. On a Weipu SP connector you turn a threaded ring, on an SY you twist a bayonet ring, and on an SF you push the two halves together until they latch.\n\n"
            "Check the cable diameter against the sealing range of the gland. If the equipment is exposed to water while disconnected, check whether the receptacle also needs a protective cap.",
            "Cable plugs and panel receptacles\nPower and signal arrangements\nCable seals sized to the outer jacket",
            "Outdoor lighting\nMobile machinery\nOutdoor sensors and displays",
        ),
        "it": page(
            "Connettori circolari impermeabili",
            "Collegamenti a tenuta per cavo e pannello con chiusura filettata, a baionetta o push-pull.",
            "Il sistema di chiusura determina il modo di collegare il cavo. Nella serie Weipu SP si avvita una ghiera, nella SY si ruota la baionetta e nella SF si spingono le due metà fino allo scatto.\n\n"
            "Verifica che il diametro esterno del cavo rientri nel campo di serraggio del pressacavo. Se la presa rimane esposta all’acqua quando il cavo è scollegato, controlla se occorre un tappo di protezione.",
            "Spine da cavo e prese da pannello\nConfigurazioni di potenza e segnale\nGuarnizioni per diversi diametri di cavo",
            "Illuminazione esterna\nMacchine mobili\nSensori e display da esterno",
        ),
    },
    "hermetic": {
        "name": "Hermetic",
        "sort_order": 50,
        "image": "Hermetic/IMG_3414_副本.jpg",
        "series": ("hermetic-connectors",),
        "en": page(
            "Hermetic connectors",
            "Electrical feedthroughs carry signals or power through a sealed wall while limiting gas leakage.",
            "A hermetic feedthrough seals the space around each conductor where it crosses the enclosure. A separate joint seals the body to the panel. Both interfaces matter when a device has to maintain a vacuum or a controlled atmosphere.\n\n"
            "Start with the panel drawing, the contact arrangement and the required leak rate. REC examples include circular receptacles and rectangular headers with contacts on both sides.",
            "Sealed contact feedthroughs\nCircular and rectangular formats\nPanel and housing mounting options",
            "Vacuum instruments\nSealed sensor housings\nPressure measurement equipment",
        ),
        "it": page(
            "Connettori ermetici",
            "Passanti elettrici per portare segnali o alimentazione attraverso una parete limitando le fughe di gas.",
            "In un passante ermetico ogni conduttore è sigillato nel punto in cui attraversa la parete. Una seconda giunzione assicura la tenuta tra il corpo e il pannello. Entrambe sono importanti per mantenere il vuoto o un’atmosfera controllata.\n\n"
            "Per la scelta servono il disegno del pannello, la disposizione dei contatti e il tasso di perdita richiesto. Tra gli esempi REC figurano prese circolari e passanti rettangolari con contatti su entrambi i lati.",
            "Passanti con contatti sigillati\nFormati circolari e rettangolari\nMontaggio a pannello o sul contenitore",
            "Strumenti per il vuoto\nCustodie ermetiche per sensori\nStrumenti per la misura della pressione",
        ),
    },
    "d-sub": {
        "name": "D-Sub",
        "sort_order": 60,
        "image": "Inotec/inotec m.png",
        "manufacturers": ("inotec", "encitech"),
        "en": page(
            "D-Sub",
            "D-shaped connectors with a choice of cable hoods for routing and shielding signal cables.",
            "The metal shell guides the mating halves together. On the cable side, the hood covers the terminations and clamps the cable so that pulling on the jacket puts less strain on the contacts.\n\n"
            "Check the shell size, number of contact rows and fixing hardware. An angled cable exit can save space behind a panel, while a metal hood can continue the cable shielding up to the connector.",
            "D-shaped metal shell\nStraight or angled cable entry\nShielded and unshielded hoods",
            "Industrial controls\nSerial communication ports\nTest and measurement equipment",
        ),
        "it": page(
            "D-Sub",
            "Connettori con guscio a D e calotte per orientare e schermare i cavi di segnale.",
            "Il guscio metallico guida l’accoppiamento tra spina e presa. Sul lato del cavo, la calotta copre le terminazioni e blocca la guaina per ridurre la trazione sui contatti.\n\n"
            "Controlla la misura del guscio, il numero di file di contatti e il sistema di fissaggio. Un’uscita angolata riduce l’ingombro dietro al pannello, mentre una calotta metallica può mantenere la continuità della schermatura.",
            "Guscio metallico a D\nUscita cavo diritta o angolata\nCalotte schermate e non schermate",
            "Controlli industriali\nPorte di comunicazione seriale\nStrumenti di prova e misura",
        ),
    },
    "micro-d": {
        "name": "Micro-D",
        "sort_order": 70,
        "image": "Airborn/micro-d.png",
        "manufacturers": ("airborn", "armsto", "comtronic"),
        "en": page(
            "Micro-D",
            "Miniature D-shaped connectors with a 1.27 mm contact pitch for compact boards and harnesses.",
            "Micro-D connectors fit several signal lines into a small panel opening. The AirBorn M Series and the ARMSTO M83513 range are examples of this format.\n\n"
            "For a cable assembly, specify the contact count, wire length and fixing hardware. For a board connection, compare the mounting direction and terminal pattern with the PCB drawing.",
            "1.27 mm contact pitch\nPre-wired cable versions\nStraight and right-angle board connections",
            "Avionics\nPortable test equipment\nCompact electronic modules",
        ),
        "it": page(
            "Micro-D",
            "Connettori miniaturizzati a D con passo di 1,27 mm per schede e cablaggi compatti.",
            "I connettori Micro-D portano più linee di segnale attraverso un’apertura ridotta del pannello. La serie M di AirBorn e la gamma M83513 di ARMSTO sono esempi di questo formato.\n\n"
            "Per un cablaggio, indica il numero di contatti, la lunghezza dei fili e il sistema di fissaggio. Per il montaggio su scheda, confronta l’orientamento e la disposizione dei terminali con il disegno del circuito stampato.",
            "Passo di 1,27 mm\nVersioni precablate\nMontaggio su scheda diritto o a 90°",
            "Avionica\nStrumenti di prova portatili\nModuli elettronici compatti",
        ),
    },
    "nano-d": {
        "name": "Nano-D",
        "sort_order": 80,
        "image": "Airborn N.png",
        "manufacturers": ("airborn",),
        "en": page(
            "Nano-D",
            "Compact board and cable connectors with a 0.635 mm contact pitch, half the pitch of Micro-D.",
            "AirBorn’s N Series uses the Nano-D interface for small cable and board connections. With the same number of contacts, the closer spacing reduces the length of the contact row.\n\n"
            "Micro-D and Nano-D connectors can look similar in a photograph. Measure the spacing between adjacent contact centres in one row, then check the shell drawing and screw positions before choosing the mating half.",
            "0.635 mm contact pitch\nCable and printed circuit board versions\nCompact mounting hardware",
            "Miniature instruments\nAirborne electronics\nSpace-constrained sensor modules",
        ),
        "it": page(
            "Nano-D",
            "Connettori compatti da scheda e da cavo con passo di 0,635 mm, la metà di quello dei Micro-D.",
            "La serie N di AirBorn utilizza l’interfaccia Nano-D per collegamenti compatti su cavo e su scheda. A parità di numero di contatti, il passo ridotto accorcia la fila.\n\n"
            "In fotografia i Micro-D e i Nano-D possono sembrare simili. Misura la distanza tra i centri di due contatti adiacenti della stessa fila, poi controlla il disegno del guscio e la posizione delle viti prima di scegliere la controparte.",
            "Passo di 0,635 mm\nVersioni da cavo e circuito stampato\nFissaggi compatti",
            "Strumenti miniaturizzati\nElettronica di bordo\nModuli sensore con spazio limitato",
        ),
    },
}

# Match original demo fields individually so a partial staff edit survives the upgrade.
ORIGINAL_FIELDS = {
    "mil-c-5015": {
        "en": page(
            "MIL-C-5015 style connectors",
            "Rugged circular connectors for power and signal applications.",
            "MIL-C-5015 style connectors are widely used where robust coupling, reliable contacts, and established layouts are required.",
            "Established insert arrangements\nRugged threaded coupling\nPower and signal configurations",
            "Industrial equipment\nRail and transport\nDefence systems",
        ),
        "it": page(
            "Connettori stile MIL-C-5015",
            "Connettori circolari robusti per applicazioni di potenza e segnale.",
            "I connettori stile MIL-C-5015 sono utilizzati quando servono accoppiamento robusto, contatti affidabili e configurazioni consolidate.",
            "Configurazioni inserti consolidate\nAccoppiamento filettato robusto\nVersioni potenza e segnale",
            "Apparecchiature industriali\nFerroviario e trasporti\nSistemi difesa",
        ),
    },
    "mil-dtl-38999": {
        "en": page(
            "MIL-DTL-38999 style connectors",
            "High-reliability circular connectors for military and harsh environment applications.",
            "MIL-DTL-38999 style connectors are used where compact, rugged, high-density circular connector performance is required.",
            "High-reliability circular connector platform\nSeries I, II, and III customization options\nSuitable for harsh environment requirements",
            "Military systems\nAerospace equipment\nMarine and rugged industrial applications",
        ),
        "it": page(
            "Connettori stile MIL-DTL-38999",
            "Connettori circolari ad alta affidabilita per applicazioni militari e ambienti severi.",
            "I connettori stile MIL-DTL-38999 sono utilizzati dove servono prestazioni compatte, robuste e ad alta densita.",
            "Piattaforma circolare ad alta affidabilita\nOpzioni custom per Serie I, II e III\nAdatti ad ambienti severi",
            "Sistemi militari\nApparecchiature aerospaziali\nApplicazioni marine e industriali robuste",
        ),
    },
    "26482-i": {
        "en": {"title": "Page for 26482", "seo_title": "26482"},
        "it": {"title": "Pagina per 26482"},
    },
    "jis-c-5432": {
        "en": {"title": "JIS-C-5432"},
        "it": {"title": "JIS-C-5432"},
    },
}


def new_connector_style(slug):
    spec = STYLES[slug]
    item = ConnectorStyle(
        name=spec["name"],
        standard_code=spec.get("standard_code", ""),
        slug=slug,
        sort_order=spec["sort_order"],
    )
    fill_style_fields(item, slug)
    return item


def fill_style_fields(item, slug):
    spec = STYLES[slug]
    if not item.preview_image_path:
        item.preview_image_path = "images/products/" + spec["image"]

    translations = {t.language: t for t in item.translations}
    for language in ("en", "it"):
        translation = translations.get(language)
        if translation is None:
            translation = ConnectorStyleTranslation(language=language)
            item.translations.append(translation)
        original = ORIGINAL_FIELDS.get(slug, {}).get(language, {})
        values = spec[language].copy()
        values["seo_title"] += " | REC Connectors"
        for field, value in values.items():
            current = getattr(translation, field)
            if not current or current == original.get(field):
                setattr(translation, field, value)


def ensure_connector_style_pages():
    existing = ConnectorStyle.query.all()
    by_slug = {style.slug: style for style in existing}
    by_name = {style.name.casefold(): style for style in existing}
    manufacturers = {item.slug: item for item in Manufacturer.query.all()}
    styles = {}
    for slug, spec in STYLES.items():
        style = by_slug.get(slug) or by_name.get(spec["name"].casefold())
        if style is None:
            style = new_connector_style(slug)
            db.session.add(style)
        else:
            if slug in ("26482-i", "jis-c-5432") and style.sort_order == 100:
                style.sort_order = spec["sort_order"]
            fill_style_fields(style, slug)

        if "manufacturers" in spec and not style.related_manufacturers:
            style.related_manufacturers = [
                manufacturers[key] for key in spec["manufacturers"] if key in manufacturers
            ]
        if "series" in spec:
            unassigned = ProductLine.query.filter(
                ProductLine.slug.in_(spec["series"]), ProductLine.connector_style_id.is_(None)
            )
            for series in unassigned:
                series.connector_style = style
        styles[slug] = style
    return styles
