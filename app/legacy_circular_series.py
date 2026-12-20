"""Circular connector ranges and related REC portfolio pages."""

from .connector_style_content import page


SERIES = {
    # https://rec-connectors.com/en/portfolio/m-series-connectors/
    # https://rec-connectors.com/en/project-cat/industrial-circular/
    "m12": {
        "name": "M12",
        "manufacturer": None,
        "style": "metric",
        "image": "Metric/max-m12.png",
        "en": page(
            "M12 circular connectors",
            "Metric connectors for sensor cables, industrial data links and panel ports.",
            "M12 describes the coupling thread. A-coded connectors are common on sensors and actuators. D-coded and X-coded versions are used for industrial Ethernet, with different contact arrangements.\n\n"
            "For a replacement lead, check the code and pin count at both ends, then note the cable length and outlet angle. For a panel port, compare the cut-out and mounting direction.",
            "12 mm thread\nCoding for different interfaces\nCordsets and panel receptacles",
            "Sensor connections\nMachine networks\nDistributed I/O",
        ),
        "it": page(
            "Connettori circolari M12",
            "Connettori metrici per sensori, collegamenti dati industriali e porte a pannello.",
            "La sigla M12 indica la filettatura di accoppiamento. La codifica A è frequente su sensori e attuatori. Le versioni D e X servono per Ethernet industriale e hanno disposizioni dei contatti diverse.\n\n"
            "Per sostituire un cavo controlla la codifica e il numero di poli su entrambe le estremità, la lunghezza e l’angolo di uscita. Per una presa verifica la foratura e il verso di montaggio.",
            "Filetto da 12 mm\nCodifiche per interfacce diverse\nCavi assemblati e prese a pannello",
            "Collegamento di sensori\nReti di macchina\nI/O distribuiti",
        ),
    },
    # https://rec-connectors.com/en/portfolio/d38999-series-iii-connectors/
    "d38999-series-iii": {
        "name": "D38999 Series III",
        "manufacturer": None,
        "style": "mil-dtl-38999",
        "image": "D38999/38999 plug squared.png",
        "shell_styles": {
            "en": "| /20 | Square flange receptacle | | | images/products/D38999/d3899920.png\n"
                  "| /24 | Jam-nut receptacle | | | images/products/D38999/d3899924.png\n"
                  "| /26 | Straight plug | | | images/products/D38999/d3899926.png",
            "it": "| /20 | Presa a flangia quadrata | | | images/products/D38999/d3899920.png\n"
                  "| /24 | Presa con fissaggio a dado | | | images/products/D38999/d3899924.png\n"
                  "| /26 | Spina diritta | | | images/products/D38999/d3899926.png",
        },
        "en": page(
            "MIL-DTL-38999 Series III",
            "Threaded circular connectors with removable crimp contacts and a choice of panel mountings.",
            "A D38999 reference starts by identifying the shell style. A /26 plug can mate with a suitable /20 square-flange or /24 jam-nut receptacle. The insert layout, contacts and keying must match the mating half.\n\n"
            "The backshell is selected separately. Include the diameter of the cable bundle, the exit angle and how the shield terminates when specifying the assembly. For qualified parts, provide the full required designation.",
            "Threaded coupling\nRecessed contacts\nSeparate backshell selection",
            "Aircraft harnesses\nAvionics enclosures\nEquipment panels",
        ),
        "it": page(
            "MIL-DTL-38999 Serie III",
            "Connettori circolari filettati con contatti a crimpare estraibili e vari fissaggi a pannello.",
            "La prima parte del codice D38999 identifica lo shell style. Una spina /26 si può accoppiare con una presa a flangia quadrata /20 o con fissaggio a dado /24. Inserto, contatti e polarizzazione devono corrispondere alla controparte.\n\n"
            "Il backshell si sceglie separatamente. Indica il diametro del fascio cavi, l’angolo di uscita e come termina la schermatura. Per i componenti qualificati occorre la designazione completa.",
            "Accoppiamento filettato\nContatti arretrati\nScelta separata del backshell",
            "Cablaggi aeronautici\nContenitori avionici\nPannelli di apparecchiature",
        ),
    },
    # https://rec-connectors.com/en/portfolio/motor/
    "eumax-servo": {
        "name": "Servo",
        "manufacturer": "eumax",
        "style": "industrial-circular",
        "image": "",
        "en": page(
            "EUMAX servo connectors and cables",
            "Motor power and feedback cables for industrial drives and machine tools.",
            "A servo harness can use different connectors at the motor and drive. The power lead carries motor current, while the feedback cable returns position information from the encoder.\n\n"
            "REC’s motor range covers applications such as Mitsubishi, Panasonic and Yaskawa drives. For a replacement, send both equipment references, the cable markings and length, and whether the cable runs in a moving chain.",
            "Motor and drive interfaces\nEncoder and power leads\nHarnesses with different cable exits",
            "Servo drives\nCNC equipment\nMotion control systems",
        ),
        "it": page(
            "Connettori e cavi EUMAX per servomotori",
            "Cavi di potenza e di retroazione per azionamenti industriali e macchine utensili.",
            "Un cablaggio per servomotore può avere connettori diversi sul motore e sull’azionamento. Il cavo di potenza alimenta il motore, mentre il cavo di retroazione riporta il segnale di posizione dell’encoder.\n\n"
            "Le applicazioni comprendono azionamenti Mitsubishi, Panasonic e Yaskawa. Per un ricambio indica i codici delle due apparecchiature, la sigla e la lunghezza del cavo e l’eventuale posa in catena portacavi.",
            "Interfacce lato motore e azionamento\nCavi encoder e di potenza\nDiverse direzioni di uscita cavo",
            "Servoazionamenti\nMacchine CNC\nSistemi di controllo del movimento",
        ),
    },
    # https://rec-connectors.com/en/portfolio/carlisle-contacts/
    "carlisle-tri-star": {
        "name": "Tri-Star",
        "manufacturer": "carlisle",
        "style": "rf-coaxial",
        "image": "Carlisle.png",
        "en": page(
            "Carlisle Tri-Star contacts",
            "Coaxial, signal and power contacts for multipole connectors and aircraft wiring.",
            "A coaxial contact carries both the centre conductor and the screen through a single insert cavity. The Tri-Star range includes versions for selected 38999 and ARINC interfaces alongside crimp and thermocouple contacts.\n\n"
            "To identify a contact, match the cavity size to the connector insert and check the cable reference. Include both the conductor and shield dimensions for a coaxial termination.",
            "Coaxial, twinax and triax versions\nCrimp contact options\nContacts for temperature sensing",
            "Aircraft wiring\nRF signal links\nEngine monitoring",
        ),
        "it": page(
            "Contatti Carlisle Tri-Star",
            "Contatti coassiali, di segnale e di potenza per connettori multipolari e cablaggi aeronautici.",
            "Un contatto coassiale porta il conduttore centrale e lo schermo attraverso una sola cavità dell’inserto. La gamma Tri-Star comprende versioni per alcune interfacce 38999 e ARINC, oltre a contatti a crimpare e per termocoppie.\n\n"
            "Per identificare il contatto confronta la misura della cavità con l’inserto e controlla il codice del cavo. Per un coassiale indica le dimensioni del conduttore e dello schermo.",
            "Versioni coassiali, twinax e triax\nOpzioni a crimpare\nContatti per la misura della temperatura",
            "Cablaggi aeronautici\nCollegamenti RF\nMonitoraggio motori",
        ),
    },
    # https://rec-connectors.com/en/rec-branded-products/
    "rec-d-sub-hoods": {
        "name": "REC D-Sub hoods",
        "manufacturer": "rec-connectors",
        "style": "d-sub",
        "image": "",
        "en": page(
            "REC D-Sub hoods",
            "Cable covers that protect the wiring behind a D-Sub connector and support the cable at its exit.",
            "A hood fits around the rear of the connector after the wires are terminated. The cable clamp grips the outer jacket to reduce the load on the individual connections.\n\n"
            "Measure the shell width and cable diameter, then check the space behind the panel. A photo showing the fixing screws and cable exit helps REC identify a suitable hood.",
            "Protection for rear terminations\nCable strain relief\nFixing hardware matched to the panel",
            "Control cabinets\nInstrument cables\nTest harnesses",
        ),
        "it": page(
            "Calotte REC per D-Sub",
            "Coperture che proteggono il cablaggio dietro il connettore D-Sub e sostengono il cavo in uscita.",
            "La calotta si monta sulla parte posteriore del connettore dopo aver terminato i fili. Il serracavo blocca la guaina esterna e riduce lo sforzo sulle singole connessioni.\n\n"
            "Misura la larghezza del guscio e il diametro del cavo, poi controlla lo spazio dietro il pannello. Una foto delle viti di fissaggio e dell’uscita cavo aiuta REC a individuare la calotta adatta.",
            "Protezione delle terminazioni posteriori\nScarico della trazione\nFissaggi in funzione del pannello",
            "Quadri di comando\nCavi per strumentazione\nCablaggi di collaudo",
        ),
    },
    # https://rec-connectors.com/en/project-cat/air-electro/
    # https://www.airelectro.com/downloads/AE40-Catalog.pdf
    "ae40": {
        "name": "AE40",
        "manufacturer": "air-electro",
        "style": "mil-dtl-38999",
        "image": "",
        "en": page(
            "Air Electro AE40",
            "A 38999 Series III type interface with options for terminating directly on a circuit board.",
            "An AE40 board receptacle brings the circular interface through a panel and routes the contacts to the board behind it. The contact tails must line up with the board footprint at the installed depth.\n\n"
            "Start with the insert layout and mounting pattern. For a board version, include the distance from the panel to the board and the required contact tail diameter and length.",
            "Threaded circular interface\nPC tail options\nPanel mounting variants",
            "Avionics modules\nElectronic control units\nPanel-to-board connections",
        ),
        "it": page(
            "Air Electro AE40",
            "Interfaccia tipo 38999 Serie III anche con terminazioni dirette su circuito stampato.",
            "La presa AE40 da scheda porta l’interfaccia circolare attraverso il pannello e collega i contatti al circuito stampato retrostante. I terminali devono corrispondere alla foratura della scheda alla profondità di montaggio prevista.\n\n"
            "Parti dalla disposizione dell’inserto e dai fori di fissaggio. Per la versione da scheda indica la distanza dal pannello e il diametro e la lunghezza dei terminali.",
            "Interfaccia circolare filettata\nTerminali per circuito stampato\nDiversi fissaggi a pannello",
            "Moduli avionici\nCentraline elettroniche\nCollegamenti tra pannello e scheda",
        ),
    },
    # https://rec-connectors.com/wp-content/uploads/2020/07/esc10ye.pdf
    "esc10-ye": {
        "name": "ESC 10 YE",
        "manufacturer": "ametek",
        "style": "en2997-83723-esc10",
        "image": "AMETEK/esc10ye.png",
        "en": page(
            "SEALTRON ESC 10 YE",
            "Hermetic circular receptacles for instrumentation around aircraft engines.",
            "Glass seals each conductor where it passes through the metal header. This lets signals cross a sealed enclosure while maintaining a barrier around the contacts.\n\n"
            "Record the complete ESC 10 designation, including the class, when matching an installed receptacle. Check the flange, contact arrangement and rear terminations against the equipment drawing.",
            "Glass-to-metal feedthroughs\nCircular mating interface\nMultiple insert layouts",
            "Engine instrumentation\nAircraft sensor housings\nSealed electronic assemblies",
        ),
        "it": page(
            "SEALTRON ESC 10 YE",
            "Prese circolari ermetiche per la strumentazione di motori aeronautici.",
            "Il vetro sigilla ogni conduttore nel punto in cui attraversa la base metallica. I segnali possono così passare attraverso un involucro chiuso mantenendo la tenuta attorno ai contatti.\n\n"
            "Per identificare una presa esistente annota la sigla ESC 10 completa di classe. Confronta la flangia, la disposizione dei contatti e le terminazioni posteriori con il disegno dell’apparecchiatura.",
            "Passanti vetro-metallo\nInterfaccia circolare\nDiverse configurazioni dell’inserto",
            "Strumentazione motore\nCustodie per sensori aeronautici\nModuli elettronici ermetici",
        ),
    },
    # https://rec-connectors.com/en/project-cat/ddk/
    # Photo sources under https://www.connector.fujikura.com/English/products/circular/
    "cmv1": {
        "name": "CMV1",
        "manufacturer": "ddk",
        "style": "industrial-circular",
        "image": "DDK/cmv1.jpg",
        "en": page(
            "DDK CMV1 compact circular connectors",
            "Metal circular plugs that lock with a push and release with a turn.",
            "The CMV1 locking ring lets an operator connect the plug along its axis without rotating the cable. An angled version routes the cable along the equipment surface.\n\n"
            "The ten-contact plug includes a ground contact that mates first and separates last. Include the full suffix when asking about a replacement because some CMV1 references have been retired.",
            "Push-on locking\nMetal shell\nLow-profile angled plug option",
            "Machine wiring\nIndustrial controls\nCompact drive assemblies",
        ),
        "it": page(
            "Connettori circolari compatti DDK CMV1",
            "Spine metalliche che si bloccano a pressione e si sganciano con una rotazione.",
            "La ghiera CMV1 consente l’innesto assiale senza ruotare il cavo. La versione angolata permette di disporre il cavo lungo la superficie dell’apparecchiatura.\n\n"
            "Nella spina a dieci poli il contatto di terra si innesta per primo e si separa per ultimo. Per un ricambio indica anche il suffisso completo perché alcuni codici CMV1 sono fuori produzione.",
            "Blocco a pressione\nGuscio metallico\nOpzione angolata a basso profilo",
            "Cablaggi di macchinari\nControlli industriali\nAzionamenti compatti",
        ),
    },
    "cm10": {
        "name": "CM10",
        "manufacturer": "ddk",
        "style": "industrial-circular",
        "image": "",
        "en": page(
            "DDK CM10 servo connectors",
            "Quick-lock circular connectors used on servo equipment including Yaskawa Sigma-V systems.",
            "The plug pushes into place and releases when the operator turns the locking ring. A right-angle plug keeps the cable close to the motor when clearance is limited.\n\n"
            "For a replacement harness, identify the motor model, contact count and cable outlet direction. The ten-position connector uses position 10 for ground.",
            "Metal housing\nPush-on coupling\nAngled plug option",
            "Servo motors\nMachine axes\nDrive cabling",
        ),
        "it": page(
            "Connettori DDK CM10 per servomotori",
            "Connettori circolari a innesto rapido per servoazionamenti, compresi i sistemi Yaskawa Sigma-V.",
            "La spina si blocca a pressione e si sgancia ruotando la ghiera. Una spina a 90° mantiene il cavo vicino al motore quando lo spazio è limitato.\n\n"
            "Per sostituire il cablaggio identifica il modello del motore, il numero di contatti e la direzione di uscita del cavo. Nella versione a dieci poli la posizione 10 è riservata alla terra.",
            "Corpo metallico\nInnesto a pressione\nOpzione con spina angolata",
            "Servomotori\nAssi di macchine utensili\nCablaggi di azionamenti",
        ),
    },
    "ce01": {
        "name": "CE01",
        "manufacturer": "ddk",
        "style": "industrial-circular",
        "image": "DDK/ce01.jpg",
        "en": page(
            "DDK CE01 bayonet connectors",
            "Sealed circular connectors based on JIS B 6015 for machinery exposed to oil, moisture and dust.",
            "Five keys guide the plug into the receptacle. A short turn engages the bayonet and an O-ring seals the mated interface.\n\n"
            "The crimp contacts can be removed individually with an extraction tool. For a repair, identify the shell size, layout and wire size before choosing the replacement contact.",
            "Five-key alignment\nRemovable crimp contacts\nEarly-mating earth contact",
            "Machine tools\nFactory equipment\nIndustrial cable assemblies",
        ),
        "it": page(
            "Connettori DDK CE01 a baionetta",
            "Connettori circolari a tenuta basati sulla JIS B 6015 per macchine esposte a olio, umidità e polvere.",
            "Cinque chiavi guidano la spina nella presa. Una breve rotazione blocca la baionetta e un O-ring assicura la tenuta a connettore accoppiato.\n\n"
            "Un utensile di estrazione consente di rimuovere i singoli contatti a crimpare. Prima della riparazione identifica misura del guscio, configurazione dell’inserto e sezione del filo.",
            "Cinque chiavi di guida\nContatti a crimpare estraibili\nContatto di terra anticipato",
            "Macchine utensili\nImpianti di produzione\nCablaggi industriali",
        ),
    },
    "ce05": {
        "name": "CE05",
        "manufacturer": "ddk",
        "style": "mil-c-5015",
        "image": "DDK/ce05.gif",
        "en": page(
            "DDK CE05 threaded connectors",
            "A 5015-style machine connector with a dedicated protective earth contact.",
            "The earth contact connects before the other contacts and disconnects after them. The insert and shell seal the mated connection against industrial contaminants.\n\n"
            "When comparing CE05 with a D/MS connector, check the earth position as well as the insert arrangement. Include the full suffix so REC can check the production status of the version required.",
            "Threaded circular shell\nFirst-mate, last-break earth contact\nSealed mating interface",
            "Industrial machinery\nMotor connections\nPower distribution panels",
        ),
        "it": page(
            "Connettori filettati DDK CE05",
            "Connettori per macchinari in stile 5015 con contatto di terra di protezione dedicato.",
            "Il contatto di terra si collega prima degli altri contatti e si scollega dopo di essi. Inserto e guscio proteggono la connessione accoppiata dagli agenti contaminanti industriali.\n\n"
            "Nel confronto tra CE05 e D/MS verifica la posizione della terra oltre alla configurazione dell’inserto. Indica il suffisso completo per consentire a REC di controllare se la versione è ancora in produzione.",
            "Guscio circolare filettato\nTerra a innesto anticipato e disinnesto ritardato\nTenuta sull’interfaccia accoppiata",
            "Macchinari industriali\nCollegamenti motore\nQuadri di distribuzione",
        ),
    },
    # The old chooser lists SY, but the exported portfolio only had a summary.
    # https://www.weipu-group.com/product/circular-connector/sy-series/sy-series-bayont-couplingplastic-shellip67/
    "sy": {
        "name": "SY",
        "manufacturer": "weipu",
        "style": "waterproof-circular",
        "image": "",
        "en": page(
            "Weipu SY waterproof connectors",
            "Bayonet locking for circular cable joints and panel connections in outdoor equipment.",
            "A short turn of the coupling ring locks an SY plug in place. The SY13, SY17 and SY21 ranges include cable connectors and receptacles for different panel and cable arrangements.\n\n"
            "Compare the outer diameter of the cable with the gland range. Solder terminations are available across these sizes and selected SY17 versions accept crimp contacts.",
            "Bayonet coupling\nCable and panel versions\nSolder or selected crimp terminations",
            "Outdoor lighting\nEquipment enclosures\nField wiring",
        ),
        "it": page(
            "Connettori impermeabili Weipu SY",
            "Chiusura a baionetta per giunzioni circolari da cavo e collegamenti a pannello all’aperto.",
            "Una breve rotazione della ghiera blocca la spina SY. Le gamme SY13, SY17 e SY21 comprendono connettori da cavo e prese per diverse configurazioni di montaggio.\n\n"
            "Confronta il diametro esterno del cavo con il campo di serraggio del pressacavo. Sono previste terminazioni a saldare per tutte e tre le misure e contatti a crimpare per alcune versioni SY17.",
            "Accoppiamento a baionetta\nVersioni da cavo e da pannello\nTerminazioni a saldare e alcune versioni a crimpare",
            "Illuminazione esterna\nContenitori per apparecchiature\nCablaggi in campo",
        ),
    },
}
