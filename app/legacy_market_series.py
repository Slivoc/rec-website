"""Bilingual starter pages for the application ranges in REC’s original portfolio."""

from .connector_style_content import page


SERIES = {
    # https://www.rec-connectors.com/wp-content/uploads/2020/07/Amphenol-Helios.pdf
    # https://www.amphenol-industrial.com/wp-content/uploads/2024/02/helios-h4-panel-connector-ian-69.pdf
    "amphenol-helios": {
        "name": "Helios H4",
        "manufacturer": "amphenol",
        "style": "photovoltaic",
        "image": "Helios.png",
        "en": page(
            "Amphenol Helios H4 photovoltaic connectors",
            "Connectors for the DC cables between solar modules, combiner boxes and inverters.",
            "Helios H4 inline connectors link solar modules in a string. At the inverter or combiner box, a panel connector gives the string cable a mating point on the enclosure.\n\n"
            "For a cable connector, check the conductor cross-section and the outside diameter of the cable. For a panel connector, the H4 range includes M12 and M14 mounting threads.",
            "Inline and panel versions\nCrimp contacts for solar cable\nY-branch connectors",
            "Photovoltaic strings\nDC combiner boxes\nSolar inverters",
        ),
        "it": page(
            "Connettori fotovoltaici Amphenol Helios H4",
            "Connettori per i cavi in corrente continua tra moduli fotovoltaici, quadri di stringa e inverter.",
            "I connettori volanti Helios H4 collegano i moduli di una stringa fotovoltaica. Sull’inverter o sul quadro di stringa, il cavo si innesta direttamente nel connettore da pannello.\n\n"
            "Per il connettore da cavo, verifica la sezione del conduttore e il diametro esterno del cavo. Per il montaggio a pannello, la gamma H4 comprende versioni con filettatura M12 e M14.",
            "Versioni da cavo e da pannello\nContatti a crimpare per cavi solari\nConnettori di derivazione a Y",
            "Stringhe fotovoltaiche\nQuadri di stringa in corrente continua\nInverter fotovoltaici",
        ),
    },
    # https://rec-connectors.com/en/portfolio/amphenol-alden-pulse-lok-connectors/
    # https://www.amphenolalden.com/solutions/pulse-lok-medical-connectors
    "amphenol-alden-pulse-lok": {
        "name": "Alden Pulse-Lok",
        "manufacturer": "amphenol",
        "style": None,
        "image": "Amphenol Alden.png",
        "en": page(
            "Amphenol Alden Pulse-Lok medical connectors",
            "Circular connectors with an automatic latch for medical instruments and detachable cables.",
            "The latch clicks into place when the plug engages. On equipment with several similar sockets, colour coding helps users identify the right one and mechanical keys guide the plug into place.\n\n"
            "The compact Pulse-Lok 500 series accommodates up to 14 contacts in a handheld instrument. The 900 series carries up to 52 contacts in cable and panel versions.",
            "Audible and tactile latch feedback\nColour coding and mechanical keying\nHigh-density contact layouts",
            "Patient monitors\nMedical imaging equipment\nElectrosurgical instruments",
        ),
        "it": page(
            "Connettori medicali Amphenol Alden Pulse-Lok",
            "Connettori circolari a bloccaggio automatico per strumenti medicali e cavi rimovibili.",
            "Uno scatto segnala il completo inserimento della spina. Sulle apparecchiature con più prese simili, i colori aiutano a individuare quella corretta e le chiavi meccaniche guidano l’innesto.\n\n"
            "La serie compatta Pulse-Lok 500 ospita fino a 14 contatti in uno strumento portatile. La serie 900 arriva a 52 contatti nelle versioni da cavo e da pannello.",
            "Scatto percepibile al tatto e all’udito\nCodifica a colori e chiavi meccaniche\nInserti ad alta densità di contatti",
            "Monitor per pazienti\nApparecchiature di diagnostica per immagini\nStrumenti elettrochirurgici",
        ),
    },
    # https://rec-connectors.com/en/project-cat/automotive/
    # https://www.amphenol-sine.com/at-series
    "amphenol-a": {
        "name": "A Series",
        "manufacturer": "amphenol",
        "style": None,
        "image": "",
        "en": page(
            "Amphenol A Series automotive connectors",
            "Sealed multipin connectors for wiring harnesses in vehicles and agricultural machinery.",
            "The AT range within Amphenol’s A Series uses a latch moulded into the housing to hold the plug and receptacle together. Seals protect both the mating face and the wire entry.\n\n"
            "Inside each housing, a wedge keeps the contacts aligned. When identifying a replacement, count the cavities and check the wire size to match the contacts and seals.",
            "Integrated latch\nSecondary contact locks\nAT layouts include 2, 3, 4, 6, 8 and 12 positions",
            "Vehicle wiring harnesses\nAgricultural machinery\nConstruction equipment",
        ),
        "it": page(
            "Connettori Amphenol serie A per veicoli",
            "Connettori multipolari a tenuta per cablaggi di veicoli e macchine agricole.",
            "Nella gamma AT della serie A di Amphenol, una linguetta integrata nel corpo tiene unite spina e presa. Le guarnizioni proteggono sia il lato di accoppiamento sia l’ingresso dei fili.\n\n"
            "Un fermo a cuneo mantiene allineati i contatti all’interno del connettore. Per individuare un ricambio, conta le cavità e verifica la sezione dei fili per scegliere i contatti e le guarnizioni adatti.",
            "Linguetta di aggancio integrata\nFermo secondario dei contatti\nVersioni AT a 2, 3, 4, 6, 8 e 12 vie",
            "Cablaggi per veicoli\nMacchine agricole\nMacchine movimento terra",
        ),
    },
    # https://rec-connectors.com/en/portfolio/chogori-standard-series/
    # https://rec-connectors.com/wp-content/uploads/2020/07/Chogori-standard.pdf
    "chogori-standard": {
        "name": "Standard",
        "manufacturer": "chogori",
        "style": "waterproof-circular",
        "image": "Chogori/chogori standard featured.png",
        "en": page(
            "Chogori Standard circular connectors",
            "Waterproof cable and panel connectors for outdoor lighting and LED displays.",
            "The Standard range includes three-pin plugs and a mixed 2+4 layout. Two power contacts and four signal contacts in the same plug let one cable carry both the supply and the control signals to a display module.\n\n"
            "To match an existing socket, check how the collar locks. Standard connectors come with threaded, bayonet and push-lock couplings, so the contact count alone cannot identify the mating plug.",
            "Power and signal layouts\nThree coupling options\nStraight and right-angle cable exits",
            "Outdoor LED displays\nArchitectural lighting",
        ),
        "it": page(
            "Connettori circolari Chogori Standard",
            "Connettori impermeabili da cavo e da pannello per illuminazione esterna e schermi LED.",
            "La gamma Standard comprende spine a tre poli e una configurazione mista 2+4. Due contatti di potenza e quattro di segnale nella stessa spina permettono di portare alimentazione e segnali di comando al modulo LED con un solo cavo.\n\n"
            "Per abbinare la spina a una presa esistente, controlla anche il sistema di bloccaggio. A parità di numero di contatti, l’innesto può essere filettato, a baionetta o a scatto.",
            "Configurazioni di potenza e segnale\nTre sistemi di accoppiamento\nUscita del cavo diritta o a 90°",
            "Schermi LED da esterno\nIlluminazione architettonica",
        ),
    },
    # https://rec-connectors.com/en/project-cat/waterproof-connectors/
    # https://www.chogori-tech.com/product/details.aspx?lcid=71
    # Photo from https://www.chogori-tech.com/uploadfiles/2025/12/20251202150411543.jpg?TGFyZ2Xlr7zlm74uanBn
    # https://www.wagneronline.com.au/attachments/Chogori/ChogoriCAT.pdf
    "chogori-large": {
        "name": "Large",
        "manufacturer": "chogori",
        "style": "waterproof-circular",
        "image": "Chogori/chogori-large.jpg",
        "en": page(
            "Chogori Large circular connectors",
            "Waterproof circular connectors for industrial equipment with multiple power and signal circuits.",
            "The Large series includes mixed layouts such as 3+9 and 3+11. These combine three power contacts with nine or eleven signal contacts in one housing.\n\n"
            "A panel receptacle brings the connection to the equipment enclosure. For an extension lead, an inline connector joins the two cables without a mounting panel.",
            "Mixed power and signal contacts\nPanel and inline connections\nBayonet and push-lock versions",
            "Industrial robots\nMobile equipment\nLED lighting systems",
        ),
        "it": page(
            "Connettori circolari Chogori Large",
            "Connettori circolari impermeabili per apparecchiature industriali con più circuiti di potenza e segnale.",
            "La serie Large comprende configurazioni miste come la 3+9 e la 3+11. In un solo corpo, tre contatti di potenza si affiancano a nove o undici contatti di segnale.\n\n"
            "La presa da pannello porta il punto di connessione sull’involucro dell’apparecchiatura. Per una prolunga, il connettore volante permette di unire i due cavi senza un supporto di montaggio.",
            "Contatti misti di potenza e segnale\nVersioni da pannello e volanti\nInnesto a baionetta o a scatto",
            "Robot industriali\nMacchinari mobili\nImpianti di illuminazione a LED",
        ),
    },
    # https://rec-connectors.com/en/project-cat/waterproof-connectors/
    # https://rec-connectors.com/wp-content/uploads/2020/07/Chogori-standard.pdf#page=3
    # https://www.wagneronline.com.au/attachments/Chogori/ChogoriCAT.pdf#page=24
    "chogori-500": {
        "name": "500",
        "manufacturer": "chogori",
        "style": "waterproof-circular",
        "image": "",
        "en": page(
            "Chogori 500 series waterproof connectors",
            "Compact push-lock connectors for outdoor equipment with limited space around the cable entry.",
            "The Chogori 500 series pairs a front-mounted panel socket with a cable plug that locks as it slides into place. A right-angle moulded plug routes the cable along the panel where a straight lead would project too far.\n\n"
            "For cables cut to length on site, the straight field-assembly plug uses solder contacts. Check the cable’s outside diameter against the range of the rear seal.",
            "Push-lock coupling\nSolder contacts for field assembly\nStraight and right-angle moulded plugs",
            "Outdoor lighting\nCompact equipment panels",
        ),
        "it": page(
            "Connettori impermeabili Chogori serie 500",
            "Connettori compatti a scatto per apparecchiature da esterno con poco spazio all’ingresso del cavo.",
            "Nella serie Chogori 500 la spina da cavo si blocca a scatto nella presa a montaggio frontale. Quando lo spazio davanti al pannello è ridotto, la spina costampata a 90° permette di far passare il cavo lungo la superficie.\n\n"
            "Per i cavi tagliati a misura sul posto, la spina diritta da assemblare usa contatti a saldare. Verifica che il diametro esterno del cavo rientri nell’intervallo previsto per la guarnizione posteriore.",
            "Innesto a scatto\nContatti a saldare per il montaggio sul posto\nSpine costampate diritte e a 90°",
            "Illuminazione esterna\nPannelli di apparecchiature compatte",
        ),
    },
    # https://rec-connectors.com/en/project-cat/data-waterproof/
    # https://www.rec-connectors.com/wp-content/uploads/2020/07/Chogori-USB.pdf
    # https://www.chogori-tech.com/product/list.aspx
    "chogori-usb": {
        "name": "USB / RJ45",
        "manufacturer": "chogori",
        "style": "waterproof-data",
        "image": "Chogori/chogori USB featured.png",
        "en": page(
            "Chogori waterproof USB and RJ45 connectors",
            "Sealed data ports for service access and Ethernet connections on industrial enclosures.",
            "A Chogori USB Type-A panel socket gives technicians access to equipment without opening the cabinet. A hinged cover protects the unused port on selected versions. The RJ45 series serves Ethernet connections.\n\n"
            "The USB range includes threaded and bayonet cable plugs. To match a panel socket, check the locking collar at the front and the circuit board connection behind the panel.",
            "USB Type-A and RJ45 interfaces\nUSB sockets with PCB terminals\nProtective covers on selected sockets",
            "Machine service ports\nIndustrial Ethernet networks\nAutomation cabinets",
        ),
        "it": page(
            "Connettori impermeabili Chogori USB e RJ45",
            "Porte dati a tenuta per la manutenzione delle macchine e i collegamenti Ethernet sui quadri industriali.",
            "Una presa Chogori USB di tipo A da pannello consente ai tecnici di accedere alla macchina senza aprire il quadro. Su alcune versioni un coperchio a cerniera protegge la porta inutilizzata. Per Ethernet, Chogori propone la serie RJ45.\n\n"
            "La gamma USB comprende spine da cavo filettate e a baionetta. Per scegliere la presa, controlla la ghiera di bloccaggio sul lato frontale e il collegamento al circuito stampato dietro il pannello.",
            "Interfacce USB di tipo A e RJ45\nPrese USB con terminali per circuito stampato\nCoperchio di protezione su alcune prese",
            "Porte di servizio per macchinari\nReti Ethernet industriali\nQuadri di automazione",
        ),
    },
    # https://rec-connectors.com/en/portfolio/jonhon-e-bike-solutions/
    # https://www.rec-connectors.com/wp-content/uploads/2020/07/JONHON-E-bike-connector-2016.pdf
    "jonhon-e-bike": {
        "name": "E-bike",
        "manufacturer": "jonhon",
        "style": None,
        "image": "EBIKE.png",
        "en": page(
            "JONHON e-bike connectors and cable assemblies",
            "Power and signal connections between the battery, motor, display and lights of an electric bicycle.",
            "JONHON’s EB-A, EB-B and EB-C connectors link the battery to the display or lights. Each family includes two, three and four-contact layouts in a different shell diameter.\n\n"
            "The EB-339 connector combines two power contacts and four signal contacts on the motor cable. For a replacement harness, identify each branch by its destination, length and connector layout.",
            "Compact display connectors\nMixed power and signal motor connectors\nWiring harnesses with multiple branches",
            "Battery-to-motor cables\nHandlebar displays\nFront and rear lights",
        ),
        "it": page(
            "Connettori e cablaggi JONHON per e-bike",
            "Collegamenti di potenza e segnale tra batteria, motore, display e luci della bicicletta elettrica.",
            "I connettori JONHON EB-A, EB-B ed EB-C collegano la batteria al display o alle luci. Le tre famiglie hanno gusci di diametro diverso e ciascuna comprende versioni a due, tre e quattro contatti.\n\n"
            "Sul cavo del motore, il connettore EB-339 riunisce due contatti di potenza e quattro di segnale. Per sostituire un cablaggio, indica per ogni ramo la destinazione, la lunghezza e la disposizione dei contatti.",
            "Connettori compatti per display\nContatti misti di potenza e segnale per il motore\nCablaggi a più diramazioni",
            "Cavi tra batteria e motore\nDisplay sul manubrio\nLuci anteriori e posteriori",
        ),
    },
}
