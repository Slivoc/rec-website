"""Bilingual starter pages. The website links point to the manufacturers' own ranges."""

from .catalogue import normalize_manufacturer_name
from .models import Manufacturer, ManufacturerTranslation, db
from .weipu_content import WEIPU_CONTENT


def page(title, summary, description):
    return {
        "title": title,
        "short_description": summary,
        "main_description": description,
        "seo_title": f"{title} | REC Connectors",
        "seo_description": summary,
    }


MANUFACTURERS = {
    "amphenol": {
        "name": "Amphenol",
        "sort_order": 10,
        "logo_path": "images/manufacturers/squared/amphenol.png",
        "website_url": "https://amphenol-industrial.com/",
        "en": page(
            "Amphenol connectors",
            "Circular and rectangular connectors, contacts and backshells for aerospace, defence and industrial equipment.",
            "Amphenol’s circular connector families include the threaded 5015 range and MIL-DTL-38999 Series I, II and III. The range covers both cable plugs and panel receptacles.\n\n"
            "When matching an existing connector, the full part number identifies details such as the shell size, insert arrangement and contact type. A photo of the mating face can also help REC identify the right counterpart.",
        ),
        "it": page(
            "Connettori Amphenol",
            "Connettori circolari e rettangolari, contatti e backshell per applicazioni aerospaziali, militari e industriali.",
            "Tra i connettori circolari Amphenol figurano la gamma 5015 con accoppiamento filettato e le serie I, II e III della famiglia MIL-DTL-38999. Sono disponibili sia spine da cavo sia prese da pannello.\n\n"
            "Per individuare il connettore da accoppiare, il codice completo permette di risalire alla dimensione del guscio, alla configurazione dell’inserto e al tipo di contatti. Anche una foto del lato di accoppiamento può aiutare REC nella ricerca.",
        ),
    },
    "ddk": {
        "name": "DDK/Fujikura",
        "sort_order": 15,
        "logo_path": "images/manufacturers/squared/fujikura.png",
        "website_url": "https://www.connector.fujikura.com/English/",
        "en": page(
            "DDK/Fujikura connectors",
            "Fujikura’s DDK range includes miniature JM and threaded D/MS circular connectors for industrial equipment.",
            "The JM series fits a high density of contacts into a small, lightweight circular shell. It suits instruments and control panels where space is limited.\n\n"
            "The D/MS series uses a threaded 5015-style interface with a choice of shell sizes and contact arrangements. Open either series below for drawings, specifications and catalogues.",
        ),
        "it": page(
            "Connettori DDK/Fujikura",
            "La gamma DDK di Fujikura comprende connettori circolari miniaturizzati JM e connettori filettati D/MS per impianti industriali.",
            "La serie JM riunisce numerosi contatti in un guscio circolare compatto e leggero. È adatta a strumenti e pannelli di controllo con poco spazio disponibile.\n\n"
            "La serie D/MS ha un’interfaccia filettata di tipo 5015, con diverse dimensioni del guscio e disposizioni dei contatti. Seleziona una delle serie qui sotto per consultare disegni, specifiche e cataloghi.",
        ),
    },
    "airborn": {
        "name": "AirBorn",
        "sort_order": 20,
        "logo_path": "images/manufacturers/squared/airborn.png",
        "website_url": "https://learn.airborn.com/d-shaped-connectors",
        "en": page(
            "AirBorn Micro-D and Nano-D connectors",
            "Miniature connectors for compact circuit boards and cable harnesses in aerospace and defence electronics.",
            "AirBorn, part of Molex, makes the M Series Micro-D and N Series Nano-D connector families. Both use a D-shaped interface, with the Nano-D range offering a smaller contact pitch.\n\n"
            "The choice depends on the number of signals, the space available on the board and whether the cable needs to exit straight or at an angle.",
        ),
        "it": page(
            "Connettori Micro-D e Nano-D AirBorn",
            "Connettori miniaturizzati per schede compatte e cablaggi in apparecchiature elettroniche aerospaziali e militari.",
            "AirBorn, parte del gruppo Molex, produce i connettori Micro-D della serie M e Nano-D della serie N. Entrambe le famiglie hanno un’interfaccia a D, con un passo tra i contatti più ridotto nella gamma Nano-D.\n\n"
            "La scelta dipende dal numero di segnali, dallo spazio sulla scheda e dalla necessità di un’uscita cavo diritta o angolata.",
        ),
    },
    "carlisle": {
        "name": "Carlisle",
        "sort_order": 22,
        "logo_path": "images/manufacturers/squared/carlisle.png",
        "website_url": "https://www.amphenol-cit.com/",
        "en": page(
            "Carlisle Interconnect Technologies",
            "RF connectors, high-speed data connections and cable assemblies for aircraft and avionics.",
            "Carlisle Interconnect Technologies now operates as Amphenol CIT. Its products include coaxial connectors and cable assemblies for radio-frequency signals, along with copper and fibre-optic links for aircraft data networks.\n\n"
            "For an existing installation, send REC the Carlisle reference on the drawing or cable label so we can check the corresponding product.",
        ),
        "it": page(
            "Carlisle Interconnect Technologies",
            "Connettori RF, collegamenti dati ad alta velocità e cavi assemblati per aeromobili e sistemi avionici.",
            "Carlisle Interconnect Technologies opera oggi con il nome Amphenol CIT. La gamma comprende connettori coassiali e cavi assemblati per segnali a radiofrequenza, oltre a collegamenti in rame e fibra ottica per le reti dati di bordo.\n\n"
            "Per un impianto esistente, invia a REC il codice Carlisle riportato sul disegno o sull’etichetta del cavo per verificare il prodotto corrispondente.",
        ),
    },
    "jonhon": {
        "name": "JONHON",
        "sort_order": 25,
        "logo_path": "images/manufacturers/squared/jonhon.png",
        "website_url": "https://www.jonhon-ev.com/",
        "en": page(
            "JONHON connectors",
            "Power, signal and data connectors for rail vehicles, electric vehicles and charging equipment.",
            "JONHON’s rail range includes circular and rectangular motor connectors and M12 connectors for onboard networks.\n\n"
            "For electric vehicles, JONHON makes high-voltage cable assemblies, signal connectors and charging interfaces. The voltage, current and mounting position help narrow the choice for each connection.",
        ),
        "it": page(
            "Connettori JONHON",
            "Connettori di potenza, segnale e dati per il settore ferroviario, i veicoli elettrici e i sistemi di ricarica.",
            "La gamma ferroviaria JONHON comprende connettori circolari e rettangolari per motori e connettori M12 per le reti di bordo.\n\n"
            "Per i veicoli elettrici JONHON produce cablaggi ad alta tensione, connettori di segnale e interfacce di ricarica. Tensione, corrente e posizione di montaggio aiutano a individuare la versione adatta.",
        ),
    },
    "weipu": {
        "name": "Weipu",
        "sort_order": 30,
        "logo_path": "images/manufacturers/squared/weipu.png",
        "website_url": "https://www.weipu-group.com/",
        **WEIPU_CONTENT,
    },
    "eumax": {
        "name": "EUMAX",
        "sort_order": 40,
        "logo_path": "images/manufacturers/squared/eumax.png",
        "website_url": "https://www.eumax.tw/",
        "en": page(
            "EUMAX automation connectors",
            "Connectors, servo cables and interface modules for machine tools, robotics and factory automation.",
            "EUMAX makes XMS 5015 circular connectors and dedicated servo connectors for industrial machinery. Its cable assemblies link drives, motors and programmable controllers.\n\n"
            "The range also includes EtherCAT cables and interface modules for routing signals between a controller and the wiring in a control cabinet.",
        ),
        "it": page(
            "Connettori EUMAX per l’automazione",
            "Connettori, cavi per servomotori e moduli di interfaccia per macchine utensili, robotica e automazione industriale.",
            "EUMAX produce connettori circolari XMS 5015 e connettori dedicati ai servomotori delle macchine industriali. I suoi cablaggi collegano azionamenti, motori e controllori programmabili.\n\n"
            "La gamma comprende anche cavi EtherCAT e moduli di interfaccia per il collegamento dei segnali tra il controllore e il cablaggio del quadro elettrico.",
        ),
    },
    "chogori": {
        "name": "Chogori",
        "sort_order": 50,
        "logo_path": "images/manufacturers/squared/chogori.png",
        "website_url": "https://www.chogori-tech.com/product/list.aspx",
        "en": page(
            "Chogori waterproof connectors",
            "Sealed circular connectors for outdoor lighting, displays and equipment that needs both power and signal connections.",
            "Chogori’s Mini and Standard families offer different connector sizes for outdoor installations. Versions that combine power and signal contacts let a single cable carry both the supply and the control signals.\n\n"
            "For an outdoor LED installation, useful details include the current per contact, cable diameter and whether the connector mounts on a panel or joins two cables.",
        ),
        "it": page(
            "Connettori impermeabili Chogori",
            "Connettori circolari a tenuta per illuminazione esterna, display e apparecchiature con collegamenti di potenza e segnale.",
            "Le famiglie Mini e Standard di Chogori offrono connettori di diverse dimensioni per installazioni all’aperto. Le versioni con contatti misti consentono di portare alimentazione e segnali di comando in un unico cavo.\n\n"
            "Per un impianto LED da esterno è utile indicare la corrente per contatto, il diametro del cavo e il tipo di collegamento, a pannello o tra due cavi.",
        ),
    },
    "comoss": {
        "name": "COMOSS",
        "sort_order": 60,
        "logo_path": "images/products/Comoss.png",
        "website_url": "https://www.comoss.com/en-us",
        "en": page(
            "COMOSS connectors and cable assemblies",
            "Custom copper cables, industrial connectors and plastic optical fibre components for machine vision and automation.",
            "COMOSS makes cable assemblies that connect industrial cameras to control and image processing equipment. Its range includes flexible cables for moving machinery and longer runs between devices.\n\n"
            "COMOSS also offers plastic optical fibre components for carrying data as light between electronic devices.",
        ),
        "it": page(
            "Connettori e cavi assemblati COMOSS",
            "Cablaggi in rame su misura, connettori industriali e componenti in fibra ottica plastica per visione artificiale e automazione.",
            "COMOSS realizza cablaggi per collegare le telecamere industriali ai sistemi di controllo ed elaborazione delle immagini. La gamma comprende cavi flessibili per organi in movimento e cavi per collegamenti a lunga distanza.\n\n"
            "COMOSS offre anche componenti in fibra ottica plastica per trasmettere dati sotto forma di segnali luminosi tra dispositivi elettronici.",
        ),
    },
    "inotec": {
        "name": "Inotec",
        "sort_order": 70,
        "logo_path": "images/manufacturers/squared/inotec.png",
        "website_url": "https://www.inotec-electronics.com/en/",
        "en": page(
            "Inotec shielded connectors",
            "Metal D-Sub hoods and shielded connector systems for industrial equipment exposed to electromagnetic interference.",
            "An Inotec metal hood connects the cable shield to the D-Sub connector housing. This helps maintain shielding where the conductors leave the cable jacket and terminate at the connector.\n\n"
            "The Inotec range also includes DIN 41612 and M12 systems for industrial electronics and automation.",
        ),
        "it": page(
            "Connettori schermati Inotec",
            "Calotte metalliche D-Sub e sistemi di connessione schermati per apparecchiature industriali esposte a interferenze elettromagnetiche.",
            "La calotta metallica Inotec collega lo schermo del cavo al guscio del connettore D-Sub. In questo modo la schermatura prosegue anche nel tratto in cui i conduttori escono dalla guaina e raggiungono i contatti.\n\n"
            "La gamma Inotec comprende anche sistemi DIN 41612 e M12 per l’elettronica industriale e l’automazione.",
        ),
    },
    "ieh": {
        "name": "IEH",
        "sort_order": 80,
        "logo_path": "images/manufacturers/squared/ieh.png",
        "website_url": "https://www.iehcorp.com/",
        "en": page(
            "IEH hyperboloid connectors",
            "Board connectors and mixed power and signal connectors for equipment subject to shock and vibration.",
            "An IEH hyperboloid socket uses a set of angled wires around the mating pin. Each wire touches the pin along its length, creating several electrical paths that help maintain contact during vibration.\n\n"
            "IEH uses these sockets in printed circuit board connectors and in hybrid designs that carry power and signals through one interface.",
        ),
        "it": page(
            "Connettori IEH con contatti iperboloidi",
            "Connettori per circuito stampato e connettori misti di potenza e segnale per apparecchiature soggette a urti e vibrazioni.",
            "Nel contatto femmina iperboloide IEH, una serie di fili inclinati avvolge il contatto maschio. Ogni filo aderisce al perno lungo un tratto della sua superficie, creando più percorsi elettrici che aiutano a mantenere la continuità in presenza di vibrazioni.\n\n"
            "IEH impiega questi contatti nei connettori per circuiti stampati e nelle versioni ibride che riuniscono potenza e segnali in un’unica interfaccia.",
        ),
    },
    "encitech": {
        "name": "Encitech",
        "sort_order": 90,
        "logo_path": "images/manufacturers/squared/enchitech.png",
        "website_url": "https://encitech.com/",
        "en": page(
            "Encitech D-Sub hoods and accessories",
            "D-Sub backshells with straight or angled cable entries for control panels, instruments and industrial cabling.",
            "Encitech offers D-Sub hoods in plastic, metallised plastic and die-cast zinc. The housing protects the cable terminations and provides a mounting point for the cable clamp.\n\n"
            "An angled cable exit can make room behind a panel when the enclosure is shallow. The D-Sub shell size and the cable diameter determine which hood and clamp will fit.",
        ),
        "it": page(
            "Calotte e accessori D-Sub Encitech",
            "Calotte D-Sub con uscita cavo diritta o angolata per quadri di comando, strumenti e cablaggi industriali.",
            "Encitech propone calotte D-Sub in plastica, plastica metallizzata e zinco pressofuso. La calotta protegge le terminazioni e ospita il fermacavo.\n\n"
            "Un’uscita angolata riduce lo spazio necessario dietro il pannello nei contenitori poco profondi. La dimensione del guscio D-Sub e il diametro del cavo determinano la scelta della calotta e del fermacavo.",
        ),
    },
    "electronic-links": {
        "name": "Electronic Links",
        "sort_order": 100,
        "logo_path": "images/products/electronic links.png",
        "website_url": "https://electronic-links.com/",
        "en": page(
            "Electronic Links cables and connectors",
            "Copper and fibre-optic cable assemblies, active optical cables and adapters for data and video connections.",
            "Electronic Links International makes active optical cables with HDMI and USB interfaces. Electronics inside the cable ends convert electrical signals to light and back again, allowing a longer run between devices.\n\n"
            "For a display or camera installation, specify the interfaces at both ends, cable length and required data rate.",
        ),
        "it": page(
            "Cavi e connettori Electronic Links",
            "Cablaggi in rame e fibra ottica, cavi ottici attivi e adattatori per la trasmissione di dati e video.",
            "Electronic Links International produce cavi ottici attivi con interfacce HDMI e USB. I circuiti integrati alle estremità del cavo convertono i segnali elettrici in luce e viceversa, consentendo collegamenti a maggiore distanza.\n\n"
            "Per collegare un display o una telecamera, indica le interfacce alle due estremità, la lunghezza del cavo e la velocità di trasmissione richiesta.",
        ),
    },
    "air-electro": {
        "name": "Air Electro",
        "sort_order": 110,
        "logo_path": "images/manufacturers/squared/air electro.png",
        "website_url": "https://www.airelectro.com/",
        "en": page(
            "Air Electro connectors and contacts",
            "Circular connector assemblies, custom contacts and accessories for aircraft wiring and industrial electronics.",
            "Air Electro distributes and assembles circular connectors, including MIL-DTL-38999 configurations. Its AEI Manufacturing division also produces contacts for specific wiring and circuit board applications.\n\n"
            "For a board-mounted connector, the contact tail length and diameter are important details to include alongside the connector reference.",
        ),
        "it": page(
            "Connettori e contatti Air Electro",
            "Connettori circolari assemblati, contatti su misura e accessori per cablaggi aeronautici ed elettronica industriale.",
            "Air Electro distribuisce e assembla connettori circolari, comprese le versioni MIL-DTL-38999. La divisione AEI Manufacturing produce anche contatti su misura per cablaggi e circuiti stampati.\n\n"
            "Per il montaggio su scheda è utile indicare, oltre al codice del connettore, la lunghezza e il diametro del terminale di ciascun contatto.",
        ),
    },
    "ametek": {
        "name": "AMETEK",
        "sort_order": 120,
        "logo_path": "images/manufacturers/squared/ametek.png",
        "website_url": "https://www.ametekinterconnect.com/our-brands/sealtron",
        "en": page(
            "AMETEK hermetic connectors",
            "SEALTRON circular connectors with glass-to-metal seals for aerospace, defence and industrial equipment.",
            "AMETEK’s SEALTRON connectors carry electrical signals through the wall of a sealed enclosure. Glass insulates the contacts from the metal shell and seals the spaces around them.\n\n"
            "The range includes 5015-style circular connectors. Shell dimensions, termination type and plating can vary to suit the way the connector fits into the enclosure.",
        ),
        "it": page(
            "Connettori ermetici AMETEK",
            "Connettori circolari SEALTRON con sigillatura vetro-metallo per applicazioni aerospaziali, militari e industriali.",
            "I connettori SEALTRON di AMETEK permettono il passaggio dei segnali elettrici attraverso la parete di un contenitore ermetico. Il vetro isola i contatti dal guscio metallico e sigilla gli spazi circostanti.\n\n"
            "La gamma comprende connettori circolari di tipo 5015. Dimensioni del guscio, terminazioni e finiture possono variare in base alle esigenze di montaggio.",
        ),
    },
    "armsto": {
        "name": "ARMSTO",
        "sort_order": 130,
        "logo_path": "images/manufacturers/armsto.svg",
        "website_url": "https://www.armsto.com.tr/en",
        "en": page(
            "ARMSTO Micro-D connectors",
            "Metal-shell Micro-D connectors for compact cable harnesses and printed circuit boards in aerospace and defence systems.",
            "ARMSTO’s M83513 Micro-D range includes pre-wired plugs and receptacles. Each wire is already crimped to its contact, ready to be incorporated into the harness.\n\n"
            "Board-mount versions connect directly to a printed circuit board. The mounting orientation and contact layout determine how the connector fits along the board edge.",
        ),
        "it": page(
            "Connettori Micro-D ARMSTO",
            "Connettori Micro-D con guscio metallico per cablaggi compatti e circuiti stampati nei sistemi aerospaziali e di difesa.",
            "La gamma Micro-D M83513 di ARMSTO comprende spine e prese precablate. Ogni filo è già crimpato sul proprio contatto ed è pronto per essere integrato nel cablaggio.\n\n"
            "Le versioni da circuito stampato si montano direttamente sulla scheda. L’orientamento di montaggio e la disposizione dei contatti determinano l’ingombro lungo il bordo della scheda.",
        ),
    },
    "comtronic": {
        "name": "Comtronic",
        "sort_order": 140,
        "logo_path": "images/manufacturers/comtronic.jpg",
        "website_url": "https://www.comtronic-gmbh.de/en/microcom.html",
        "en": page(
            "Comtronic miniature connectors",
            "Shielded MicroCom circular connectors and Micro-D connectors for sensors, test equipment and compact electronics.",
            "Comtronic Verbindungstechnik makes the MicroCom CMR series for applications such as sensor wiring in crash tests. A keyed interface helps align the plug and receptacle.\n\n"
            "The smaller CMRM series fits tighter spaces. The CMRH series accommodates larger wires for use in harsh environments.",
        ),
        "it": page(
            "Connettori miniaturizzati Comtronic",
            "Connettori circolari schermati MicroCom e connettori Micro-D per sensori, strumenti di prova ed elettronica compatta.",
            "Comtronic Verbindungstechnik produce la serie MicroCom CMR per applicazioni come il cablaggio dei sensori nelle prove d’urto. Una chiave di guida facilita l’allineamento tra spina e presa.\n\n"
            "La serie CMRM ha dimensioni ridotte per gli spazi più stretti. La serie CMRH accetta conduttori di sezione maggiore per impieghi in ambienti gravosi.",
        ),
    },
    "jowo": {
        "name": "JOWO",
        "sort_order": 150,
        "logo_path": "images/manufacturers/jowo.png",
        "website_url": "https://jowo.ag/en/home/",
        "en": page(
            "JOWO marine and subsea connectors",
            "Electrical and fibre-optic connections for underwater instruments, offshore installations and marine equipment.",
            "JOWO Systemtechnik supplies connectors and cable assemblies for installations ranging from shallow water to deep immersion. Its subsea range includes circular connectors with two O-rings sealing the mating interface.\n\n"
            "For a subsea application, include the operating depth, immersion time and whether the connection is made above or below water.",
        ),
        "it": page(
            "Connettori marini e subacquei JOWO",
            "Connessioni elettriche e in fibra ottica per strumentazione subacquea, impianti offshore e apparecchiature navali.",
            "JOWO Systemtechnik fornisce connettori e cablaggi per installazioni in acque poco profonde e per immersioni in profondità. La gamma subacquea comprende connettori circolari con due O-ring di tenuta sull’interfaccia di accoppiamento.\n\n"
            "Per un’applicazione subacquea, indica la profondità di esercizio, la durata dell’immersione e se l’accoppiamento avviene in superficie o sott’acqua.",
        ),
    },
    "wain": {
        "name": "WAIN",
        "sort_order": 160,
        "logo_path": "images/manufacturers/wain.png",
        "website_url": "https://www.wainelectric.com/",
        "en": page(
            "WAIN industrial connectors",
            "Heavy-duty rectangular connectors and modular inserts for machinery, control cabinets and production lines.",
            "WAIN’s HM modular inserts let machine builders combine power, signal and data connections in one housing. The range also includes fibre-optic and pneumatic modules.\n\n"
            "On a removable machine section, a single connector can carry the electrical circuits and compressed air lines that need to disconnect together.",
        ),
        "it": page(
            "Connettori industriali WAIN",
            "Connettori rettangolari per impieghi gravosi e inserti modulari per macchinari, quadri elettrici e linee di produzione.",
            "Gli inserti modulari HM di WAIN permettono di riunire collegamenti di potenza, segnale e dati in un’unica custodia. La gamma comprende anche moduli in fibra ottica e pneumatici.\n\n"
            "Su una sezione rimovibile di una macchina, un solo connettore può raggruppare i circuiti elettrici e le linee di aria compressa da scollegare insieme.",
        ),
    },
}


def ensure_manufacturer_pages():
    """Fill gaps in existing records without replacing staff copy or catalogue links."""
    existing = Manufacturer.query.all()
    by_slug = {item.slug: item for item in existing}
    by_name = {normalize_manufacturer_name(item.name): item for item in existing}
    pages = {}
    for slug, spec in MANUFACTURERS.items():
        item = by_slug.get(slug) or by_name.get(normalize_manufacturer_name(spec["name"]))
        if item is None:
            item = Manufacturer(name=spec["name"], slug=slug, sort_order=spec["sort_order"])
            db.session.add(item)
        elif slug == "ddk" and item.sort_order == 100 and not item.website_url:
            # The catalogue backfill left a title-only DDK record at the default rank.
            item.sort_order = spec["sort_order"]

        if not item.logo_path:
            item.logo_path = spec["logo_path"]
        if not item.website_url:
            item.website_url = spec["website_url"]

        translations = {t.language: t for t in item.translations}
        for language in ("en", "it"):
            translation = translations.get(language)
            if translation is None:
                translation = ManufacturerTranslation(language=language)
                item.translations.append(translation)
            if slug == "ddk" and language == "it" and translation.title == "DDK/Fujikura connectors":
                translation.title = spec["it"]["title"]
            for field, value in spec[language].items():
                if not getattr(translation, field):
                    setattr(translation, field, value)
        pages[slug] = item
    return pages
