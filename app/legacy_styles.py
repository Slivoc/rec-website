"""Connector families identified in the old REC product and market menus."""

from .connector_style_content import page


STYLES = {
    # https://rec-connectors.com/en/portfolio/m-series-connectors/
    "metric": {
        "name": "Metric",
        "image": "Metric/max-m12.png",
        "en": page(
            "Metric connectors (M8, M12 and M23)",
            "Threaded circular connectors for sensors, actuators and industrial networks.",
            "The number after M gives the nominal thread diameter in millimetres. A small sensor may have an M8 port, while an industrial network cable often ends in an M12 plug. Other sizes in the range include M5, M9, M10.5 and M23.\n\n"
            "Two plugs with the same thread can have different keys and contact layouts. Check the coding on the mating face, the contact count and whether the cable needs a straight or angled exit.",
            "Metric coupling thread\nKeyed contact inserts\nCable and panel versions",
            "Proximity sensors\nMachine wiring\nIndustrial Ethernet",
        ),
        "it": page(
            "Connettori metrici (M8, M12 e M23)",
            "Connettori circolari filettati per sensori, attuatori e reti industriali.",
            "Il numero dopo la M indica il diametro nominale della filettatura in millimetri. Un piccolo sensore può avere una presa M8, mentre un cavo di rete industriale termina spesso con una spina M12. Altre misure includono M5, M9, M10,5 e M23.\n\n"
            "Due spine con lo stesso filetto possono avere chiavi e disposizioni dei contatti diverse. Verifica la codifica sul lato di accoppiamento, il numero di contatti e la direzione di uscita del cavo.",
            "Filettatura metrica\nInserti polarizzati\nVersioni da cavo e da pannello",
            "Sensori di prossimità\nCablaggi di macchinari\nEthernet industriale",
        ),
    },
    # The old menu groups these references. They are distinct specifications.
    "en2997-83723-esc10": {
        "name": "EN2997 / 83723 / ESC10",
        "image": "AMETEK/esc10ye.png",
        "en": page(
            "EN2997, MIL-DTL-83723 and ESC10",
            "Circular connectors for aircraft engines and equipment exposed to heat and vibration.",
            "These specifications cover several interfaces. Start with the designation on the shell or equipment drawing. The specification, series and class together help identify the version in use.\n\n"
            "For a hermetic receptacle, compare the panel mounting, rear termination and insert layout with the drawing. Check the exact mating plug before substituting one reference for another.",
            "Distinct aerospace specifications\nHermetic receptacle options\nMultiple mounting formats",
            "Engine instrumentation\nAircraft sensors\nSealed equipment housings",
        ),
        "it": page(
            "EN2997, MIL-DTL-83723 ed ESC10",
            "Connettori circolari per motori aeronautici e apparecchiature esposte a calore e vibrazioni.",
            "Le tre specifiche comprendono interfacce diverse. Parti dalla sigla sul guscio o dal disegno dell’apparecchiatura. La specifica, la serie e la classe permettono di identificare la versione in uso.\n\n"
            "Per una presa ermetica confronta il fissaggio a pannello, le terminazioni posteriori e la disposizione dei contatti con il disegno. Prima di sostituire un modello verifica il codice della spina di accoppiamento.",
            "Specifiche aeronautiche distinte\nVersioni con presa ermetica\nDiversi tipi di fissaggio",
            "Strumentazione motore\nSensori di bordo\nInvolucri a tenuta",
        ),
    },
    # https://rec-connectors.com/en/project-cat/wire-to-board/
    "wire-to-board": {
        "name": "Wire-to-board",
        "image": "RH80/RH80-removebg-preview (1).png",
        "en": page(
            "Wire-to-board connectors",
            "Connect individual wires or a flat ribbon cable to a printed circuit board.",
            "The cable half carries the wires and the header stays on the board. Crimp contacts let you terminate each wire separately. An insulation displacement socket terminates a row of ribbon cable conductors together.\n\n"
            "Compare the pitch, row count and key position on the header. On a crowded board, allow room for the cable bend and for releasing the latch.",
            "Crimp and insulation displacement options\nSingle and multiple contact rows\nStraight and angled board entries",
            "Internal wiring harnesses\nControl boards\nRibbon cable assemblies",
        ),
        "it": page(
            "Connettori filo-scheda",
            "Collegano fili singoli o un cavo piatto a un circuito stampato.",
            "La parte cablata si innesta nel connettore fissato alla scheda. I contatti a crimpare permettono di terminare ogni filo separatamente. Una presa a perforazione d’isolante collega insieme i conduttori di un cavo piatto.\n\n"
            "Confronta passo, numero di file e posizione della chiave sul connettore da scheda. Su una scheda affollata lascia spazio per la curvatura del cavo e per lo sgancio.",
            "Crimpatura o perforazione d’isolante\nContatti su una o più file\nInnesto diritto o angolato",
            "Cablaggi interni\nSchede di controllo\nCablaggi con cavo piatto",
        ),
    },
    # https://rec-connectors.com/en/project-cat/industrial-circular/
    "industrial-circular": {
        "name": "Industrial circular",
        "image": "DDK/cmv1.jpg",
        "en": page(
            "Industrial circular connectors",
            "Panel and cable connectors for servo motors, drives and machine tools.",
            "On a servo axis the motor power and encoder leads often run side by side. Identify the function of the cable first, then compare the connector marking and the locking mechanism at each end.\n\n"
            "An angled plug can bring the cable close to a motor housing. Check the direction of the outlet against the key position so the cable clears adjacent parts.",
            "Metal shell options\nQuick locking mechanisms\nStraight or angled cable exits",
            "Servo drives\nCNC machine tools\nIndustrial robots",
        ),
        "it": page(
            "Connettori circolari industriali",
            "Spine e prese per servomotori, azionamenti e macchine utensili.",
            "Su un asse servoassistito il cavo di alimentazione del motore e quello dell’encoder corrono spesso affiancati. Identifica la funzione del cavo, poi confronta sigla e chiusura dei connettori alle due estremità.\n\n"
            "Una spina angolata permette di far passare il cavo vicino al motore. Controlla la direzione di uscita rispetto alla chiave per evitare interferenze con le parti vicine.",
            "Versioni con guscio metallico\nSistemi a innesto rapido\nUscita cavo diritta o angolata",
            "Servoazionamenti\nMacchine utensili CNC\nRobot industriali",
        ),
    },
    "board-to-board": {
        "name": "Board-to-board",
        "image": "Airborn/versi featured.png",
        "en": page(
            "Board-to-board connectors",
            "Join two printed circuit boards in a stack or at a right angle.",
            "For parallel boards, the mated height sets the spacing between the two boards. On a right-angle connection, the position of the board edge determines where the mating faces meet.\n\n"
            "Check both footprints, the orientation of pin 1 and the clearance for components between the boards. For a compression contact, the mounting hardware also sets the working gap.",
            "Parallel and right-angle layouts\nMultiple contact pitches\nMating or compression interfaces",
            "Daughtercards\nBackplanes\nTest fixtures",
        ),
        "it": page(
            "Connettori scheda-scheda",
            "Collegano due circuiti stampati paralleli o disposti ad angolo retto.",
            "Con due schede parallele, l’altezza dei connettori accoppiati determina la distanza fra le schede. In un collegamento a 90° la posizione del bordo della scheda determina il punto di innesto.\n\n"
            "Controlla le due impronte, la posizione del pin 1 e lo spazio per i componenti tra le schede. Per un contatto a compressione anche il fissaggio determina la distanza di lavoro.",
            "Montaggio parallelo o a 90°\nDiversi passi dei contatti\nInterfacce a innesto o a compressione",
            "Schede di espansione\nBackplane\nAttrezzature di collaudo",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh/
    "hyperboloid": {
        "name": "Hyperboloid",
        "image": "IEH HBH.png",
        "en": page(
            "Hyperboloid connectors",
            "A cage of spring wires makes several contact points around each mating pin.",
            "The wires inside a hyperboloid socket flex around the pin as it enters. The resulting contact points help maintain electrical continuity when the assembly vibrates or cycles frequently.\n\n"
            "IEH uses these sockets in several connector families. For a replacement, compare the row spacing, signal and power positions, mounting hardware and board termination.",
            "Multiple contact points per pin\nLow contact resistance\nPower and signal configurations",
            "Avionics\nEquipment racks\nElectronic test systems",
        ),
        "it": page(
            "Connettori iperboloidi",
            "Una gabbia di fili elastici crea più punti di contatto attorno a ciascun pin.",
            "I fili all’interno della presa iperboloide si flettono attorno al pin durante l’inserimento. I diversi punti di contatto aiutano a mantenere la continuità elettrica in presenza di vibrazioni o di innesti frequenti.\n\n"
            "IEH utilizza queste prese in diverse famiglie. Per una sostituzione confronta il passo tra le file, la disposizione dei contatti di segnale e potenza, il fissaggio e le terminazioni.",
            "Più punti di contatto per pin\nBassa resistenza di contatto\nConfigurazioni di potenza e segnale",
            "Avionica\nRack per apparecchiature\nSistemi di collaudo elettronico",
        ),
    },
    "waterproof-data": {
        "name": "Waterproof data",
        "image": "Chogori/chogori USB featured.png",
        "en": page(
            "Waterproof data connectors",
            "Sealed USB and Ethernet ports for equipment used outdoors or in damp areas.",
            "The connector housing protects the data interface at the panel. A locking collar holds the cable in place and a seal closes the gap between the mating halves.\n\n"
            "Check the interface version and data rate as well as the enclosure rating. A port exposed between service visits may need a cap when the cable is removed.",
            "Sealed panel ports\nMatching cable assemblies\nProtective caps for unused ports",
            "Outdoor displays\nMaintenance ports\nRemote monitoring",
        ),
        "it": page(
            "Connettori dati impermeabili",
            "Porte USB ed Ethernet a tenuta per apparecchiature all’aperto o in ambienti umidi.",
            "L’involucro protegge l’interfaccia dati sul pannello. Una ghiera blocca il cavo in posizione e una guarnizione chiude lo spazio tra le due metà accoppiate.\n\n"
            "Controlla la versione dell’interfaccia, la velocità di trasmissione e il grado di protezione. Una porta esposta tra gli interventi di manutenzione può richiedere un tappo quando il cavo viene scollegato.",
            "Porte a pannello con tenuta\nCablaggi dedicati\nTappi per porte inutilizzate",
            "Display per esterni\nPorte di manutenzione\nMonitoraggio remoto",
        ),
    },
    "photovoltaic": {
        "name": "Photovoltaic",
        "image": "Helios.png",
        "en": page(
            "Photovoltaic connectors",
            "DC cable connections between solar modules and string wiring.",
            "A photovoltaic connector combines a metal contact, an insulating housing and a rear cable seal. The conductor cross-section sets the contact size, while the outer cable diameter determines the seal.\n\n"
            "For an existing installation, record the markings on both mating halves. Check the approved pairing and cable specifications with the manufacturer before selecting replacement components.",
            "Cable-mounted contacts\nInsulated locking housings\nSeals for solar cable",
            "Solar modules\nString wiring\nPreassembled DC leads",
        ),
        "it": page(
            "Connettori fotovoltaici",
            "Collegamenti in corrente continua tra moduli solari e cavi di stringa.",
            "Un connettore fotovoltaico comprende un contatto metallico, un involucro isolante e una guarnizione posteriore. La sezione del conduttore determina la misura del contatto, mentre il diametro esterno del cavo determina la guarnizione.\n\n"
            "Per un impianto esistente annota le sigle su entrambe le metà. Prima di scegliere un ricambio verifica con il produttore l’abbinamento previsto e le specifiche del cavo.",
            "Contatti da cavo\nInvolucri isolanti con blocco\nGuarnizioni per cavi solari",
            "Moduli solari\nCablaggi di stringa\nCavi in corrente continua preassemblati",
        ),
    },
    # https://rec-connectors.com/en/portfolio/connectors-for-telecommunications/
    "rf-coaxial": {
        "name": "RF coaxial",
        "image": "NQ connectors.png",
        "en": page(
            "RF coaxial connectors",
            "Screened connections for radio signals, antennas and measurement equipment.",
            "A coaxial connector carries the centre conductor and the surrounding screen through the interface. A coaxial contact can also sit inside a multipole insert alongside separate signal contacts.\n\n"
            "For a cable assembly, identify the interface at each end, the cable type and length, the system impedance and the highest operating frequency.",
            "Screened signal path\nCable and panel connections\nCoaxial inserts for multipole connectors",
            "Antenna leads\nTelecommunications equipment\nRF measurements",
        ),
        "it": page(
            "Connettori coassiali RF",
            "Collegamenti schermati per segnali radio, antenne e strumenti di misura.",
            "Il connettore coassiale mantiene il conduttore centrale e lo schermo che lo circonda lungo l’interfaccia. Un contatto coassiale può anche occupare una sede di un inserto multipolare accanto a contatti di segnale separati.\n\n"
            "Per un cavo assemblato indica le interfacce alle estremità, il tipo e la lunghezza del cavo, l’impedenza del sistema e la frequenza massima di lavoro.",
            "Percorso del segnale schermato\nConnessioni da cavo e pannello\nInserti coassiali per connettori multipolari",
            "Cavi per antenne\nApparecchiature per telecomunicazioni\nMisure RF",
        ),
    },
}
