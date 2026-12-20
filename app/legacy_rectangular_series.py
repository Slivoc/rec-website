"""Rectangular connectors and D-Sub hoods from the REC portfolio."""

from .connector_style_content import page


# https://rec-connectors.com/en/project-cat/airborn/
# https://rec-connectors.com/en/portfolio/ieh/
SERIES = {
    # https://www.inotec-electronics.com/en/products/d-sub-interconnection-systems/d-sub-full-metal-hoods-for-slide-locks-and-automatic-slide-locks
    # https://www.inotec-electronics.com/en/technical-information
    "inotec-d-sub-hoods": {
        "name": "Inotec metal D-Sub hoods",
        "manufacturer": "inotec",
        "style": "d-sub",
        "image": "Inotec/inotec m.png",
        "en": page(
            "Inotec metal D-Sub hoods",
            "Shielded metal hoods with slide locks or quick-release fasteners for frequently disconnected cables.",
            "Inotec’s metal hoods carry the cable shield through to the D-Sub shell. A slide lock lets the operator secure the connector where there is little room to turn a screw.\n\n"
            "The M2 hood is 15 mm longer than the M1, leaving room for a filter or a small circuit board. The M5 has a push-on lock for nine-way D-Sub connections.",
            "Metal housing for electromagnetic shielding\nM1 and M2 slide locks\nM5 quick release for nine-way connectors",
            "Test benches\nModular controllers\nPortable diagnostic equipment",
        ),
        "it": page(
            "Calotte metalliche D-Sub Inotec",
            "Calotte schermate con blocco a slitta o a sgancio rapido per cavi da scollegare spesso.",
            "Le calotte metalliche Inotec assicurano la continuità della schermatura tra il cavo e il guscio D-Sub. Il blocco a slitta permette di fissare il connettore anche dove c’è poco spazio per serrare le viti.\n\n"
            "La calotta M2 è più lunga di 15 mm rispetto alla M1 e può alloggiare un filtro o un piccolo circuito stampato. La M5 si blocca a scatto sui connettori D-Sub a nove poli.",
            "Guscio metallico per la schermatura elettromagnetica\nBlocco a slitta su M1 e M2\nSgancio rapido M5 per connettori a nove poli",
            "Banchi di prova\nControllori modulari\nStrumenti portatili di diagnostica",
        ),
    },
    # https://rec-connectors.com/en/portfolio/encitech-d-sub-hoods/
    # https://encitech.com/products/d-sub/d-sub-hoods
    "encitech-d-sub-hoods": {
        "name": "Encitech D-Sub hoods",
        "manufacturer": "encitech",
        "style": "d-sub",
        "image": "Enchitech.png",
        "en": page(
            "Encitech D-Sub hoods",
            "Straight, angled and multiple cable entries for D-Sub connectors in five shell sizes.",
            "Encitech offers plastic hoods for unshielded cables and metallised plastic or die-cast zinc hoods for shielded connections. The hood encloses the termination and holds the cable clamp.\n\n"
            "A side entry routes the cable along a shallow panel. For two cables sharing one connector, choose a hood with separate entries and check the diameter of each cable.",
            "Shell sizes E, A, B, C and D\nShielded and unshielded options\nModels with two or three cable entries",
            "Control cabinet wiring\nInstrument panels\nIndustrial signal cables",
        ),
        "it": page(
            "Calotte D-Sub Encitech",
            "Calotte per cinque misure di guscio D-Sub, con uscita cavo diritta, angolata o multipla.",
            "Encitech offre calotte in plastica per cavi non schermati e modelli in plastica metallizzata o zinco pressofuso per collegamenti schermati. La calotta protegge le terminazioni e ospita il fermacavo.\n\n"
            "Se dietro al pannello c’è poco spazio, l’uscita laterale permette di far correre il cavo lungo il pannello. Per collegare due cavi allo stesso connettore, scegli una calotta con uscite separate e verifica il diametro di ciascun cavo.",
            "Misure del guscio E, A, B, C e D\nVersioni schermate e non schermate\nModelli con due o tre uscite cavo",
            "Cablaggi per quadri di comando\nPannelli strumenti\nCavi di segnale industriali",
        ),
    },
    # https://rec-connectors.com/en/portfolio/microquad/
    # https://s4staticassets.blob.core.windows.net/catalogs/airbornmicroquad.pdf
    "airborn-microquad": {
        "name": "microQUAD",
        "manufacturer": "airborn",
        "style": "micro-d",
        "image": "",
        "en": page(
            "AirBorn microQUAD Micro-D connectors",
            "Micro-D connectors that combine shielded data pairs and individual signal contacts in a metal shell.",
            "Each microQUAD module groups two differential pairs inside a common shield. A single connector can carry a high-speed data link alongside control signals.\n\n"
            "The MMHS cable version comes pre-wired. The MLHS version mounts vertically on a printed circuit board using surface-mount terminals.",
            "One to ten quadrax modules\nUp to 50 individual signal contacts\nCable and surface-mount versions",
            "Ethernet links\nIEEE 1394 interfaces\nSerial RapidIO connections",
        ),
        "it": page(
            "Connettori Micro-D AirBorn microQUAD",
            "Connettori Micro-D con coppie dati schermate e contatti di segnale singoli in un guscio metallico.",
            "Ogni modulo microQUAD raggruppa due coppie differenziali sotto una schermatura comune. Un solo connettore può trasmettere dati ad alta velocità e segnali di comando.\n\n"
            "La versione MMHS per cavo è precablata. La versione MLHS si monta in verticale su circuito stampato tramite terminali a montaggio superficiale.",
            "Da uno a dieci moduli quadrax\nFino a 50 contatti di segnale singoli\nVersioni per cavo e a montaggio superficiale",
            "Collegamenti Ethernet\nInterfacce IEEE 1394\nCollegamenti Serial RapidIO",
        ),
    },
    # https://rec-connectors.com/en/portfolio/airborn-n-series/
    # https://learn.airborn.com/d-shaped-connectors
    "airborn-n": {
        "name": "N Series",
        "manufacturer": "airborn",
        "style": "nano-d",
        "image": "Airborn/n series featured.png",
        "en": page(
            "AirBorn N Series Nano-D connectors",
            "Miniature cable and board connectors for electronics with tight limits on weight and space.",
            "The N Series places contacts 0.635 mm apart. This lets designers fit a row of signal contacts into a narrow opening on an instrument or a flight computer.\n\n"
            "Straight and right-angle board versions let the cable approach from above or along the board edge. Surface-mount versions are also available.",
            "0.635 mm contact pitch\n9 to 91 contacts\nStraight and right-angle board mounting",
            "Small satellites\nUncrewed aircraft\nPortable medical devices",
        ),
        "it": page(
            "Connettori Nano-D AirBorn serie N",
            "Connettori miniaturizzati per cavo e scheda destinati ad apparecchiature con vincoli di peso e ingombro.",
            "Nella serie N i contatti hanno un passo di 0,635 mm. Una fila di contatti di segnale può così trovare posto in un’apertura stretta di uno strumento o di un computer di bordo.\n\n"
            "Le versioni da scheda diritte e a 90° permettono di collegare il cavo dall’alto o lungo il bordo della scheda. Sono disponibili anche versioni a montaggio superficiale.",
            "Passo di 0,635 mm\nDa 9 a 91 contatti\nMontaggio su scheda diritto o a 90°",
            "Piccoli satelliti\nVelivoli senza pilota\nDispositivi medicali portatili",
        ),
    },
    # https://rec-connectors.com/en/portfolio/airborn-rocket-series/
    # https://learn.airborn.com/rocketseries
    "airborn-rocket": {
        "name": "RocKet",
        "manufacturer": "airborn",
        "style": None,
        "image": "Airborn/Rocket featured.png",
        "en": page(
            "AirBorn RocKet Macro-D connectors",
            "Rectangular panel connectors with removable crimp contacts for power or signal wiring.",
            "The RocKet range spans two-row connectors for eight 8 AWG wires and six-row connectors for up to 150 signal wires in 24 AWG. The rectangular shell allows several connectors to sit close together on a panel.\n\n"
            "An insertion and removal tool lets a technician replace an individual crimp contact. Straight, 45° and 90° backshells guide the harness behind the panel.",
            "Two, three, four or six rows\nRemovable crimp contacts\nThree backshell exit angles",
            "Radar equipment\nRail vehicles\nRobotic systems",
        ),
        "it": page(
            "Connettori Macro-D AirBorn RocKet",
            "Connettori rettangolari da pannello con contatti a crimpare estraibili per cablaggi di potenza o di segnale.",
            "La gamma RocKet va dai modelli a due file per otto fili da 8 AWG a quelli a sei file per un massimo di 150 fili di segnale da 24 AWG. Il guscio rettangolare permette di affiancare più connettori sul pannello.\n\n"
            "Con l’apposito utensile di inserzione ed estrazione il tecnico può sostituire un singolo contatto. I backshell diritti, a 45° o a 90° guidano il cablaggio dietro il pannello.",
            "Due, tre, quattro o sei file\nContatti a crimpare estraibili\nTre angoli di uscita del cavo",
            "Apparati radar\nVeicoli ferroviari\nSistemi robotici",
        ),
    },
    # https://rec-connectors.com/en/portfolio/airborn-rc-series/
    # https://learn.airborn.com/rcseries
    "airborn-rc": {
        "name": "RC",
        "manufacturer": "airborn",
        "style": "board-to-board",
        "image": "",
        "en": page(
            "AirBorn RC stacking connectors",
            "Press-fit connectors that route signals through a stack of parallel circuit boards.",
            "An RC connector can pass a signal through an intermediate board or end the connection at that board. The designer chooses a contact type for each position in the stack.\n\n"
            "The RC4 comes in two housing heights. The spacing between boards determines the contact length and guide hardware needed to align the stack.",
            "1.905 mm contact pitch\nSolderless press-fit termination\nLow and full profile housings",
            "Avionics modules\nRobotics controllers\nMedical instruments",
        ),
        "it": page(
            "Connettori AirBorn RC per schede sovrapposte",
            "Connettori a pressione per distribuire segnali tra circuiti stampati paralleli.",
            "Un connettore RC può portare un segnale fino a una scheda intermedia oppure farlo proseguire alla scheda successiva. Il progettista sceglie il tipo di contatto per ciascuna posizione.\n\n"
            "Il corpo del modello RC4 è disponibile in due altezze. La distanza tra le schede determina la lunghezza dei contatti e le guide necessarie per l’allineamento.",
            "Passo di 1,905 mm\nTerminazione press-fit senza saldatura\nCorpo a profilo basso o standard",
            "Moduli avionici\nControllori per robot\nStrumenti medicali",
        ),
    },
    # https://rec-connectors.com/en/portfolio/airborn-versi-series/
    # https://learn.airborn.com/versiseries
    "airborn-versi": {
        "name": "verSI",
        "manufacturer": "airborn",
        "style": "board-to-board",
        "image": "Airborn/versi featured.png",
        "en": page(
            "AirBorn verSI high-speed connectors",
            "Rectangular connectors with an open pin field for high-speed serial links between boards.",
            "The verSI pin layout lets the designer place differential pairs and ground contacts to suit the signal path. The range includes options for 85 Ω and 100 Ω differential interfaces.\n\n"
            "Vertical and right-angle connectors link parallel or perpendicular boards. Cable and flex circuit versions can carry the same signals to another module.",
            "1.27 mm pitch\nUp to 500 contacts\nBoard, cable and flex circuit versions",
            "Satellite electronics\nLaunch vehicles\nMezzanine boards",
        ),
        "it": page(
            "Connettori ad alta velocità AirBorn verSI",
            "Connettori rettangolari con disposizione configurabile dei contatti per collegamenti seriali veloci tra schede.",
            "La matrice di contatti verSI permette di distribuire le coppie differenziali e le masse in base al percorso dei segnali. La gamma comprende soluzioni per interfacce differenziali da 85 Ω e 100 Ω.\n\n"
            "I connettori verticali e a 90° collegano schede parallele o perpendicolari. Le versioni per cavo e circuito flessibile portano i segnali a un altro modulo.",
            "Passo di 1,27 mm\nFino a 500 contatti\nVersioni per scheda, cavo e circuito flessibile",
            "Elettronica per satelliti\nLanciatori spaziali\nSchede mezzanino",
        ),
    },
    # https://rec-connectors.com/en/portfolio/hbh-hybrid-power-signal-hyperboloid-connectors/
    # https://www.iehcorp.com/hyperboloid-products/hbh
    "ieh-hbh": {
        "name": "HBH",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH HBH.png",
        "en": page(
            "IEH HBH hybrid power and signal connectors",
            "A modular housing brings power and signal contacts together in one connection.",
            "HBH connectors place larger power contacts alongside smaller signal contacts. This lets a single plug connect both the supply and the control lines of a removable module.\n\n"
            "IEH offers straight and right-angle board terminals as well as crimp and solder cup versions for cable assemblies. The current on each circuit determines which contact sizes to include.",
            "Configurable contact layout\nHyperboloid sockets\nCable and board terminations",
            "Rail electronics\nAvionics modules\nPower and control harnesses",
        ),
        "it": page(
            "Connettori ibridi IEH HBH di potenza e segnale",
            "Un corpo modulare riunisce contatti di potenza e di segnale in un unico collegamento.",
            "Nei connettori HBH i contatti di potenza più grandi sono affiancati da contatti di segnale più piccoli. Una sola spina collega così l’alimentazione e le linee di comando di un modulo estraibile.\n\n"
            "IEH propone terminali da scheda diritti o a 90° e versioni da cavo a crimpare o a saldare. La corrente di ciascun circuito determina la misura dei contatti da inserire.",
            "Disposizione dei contatti configurabile\nContatti femmina iperboloidi\nTerminazioni per cavo e scheda",
            "Elettronica ferroviaria\nModuli avionici\nCablaggi di alimentazione e comando",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh-hmm-connectors/
    # https://www.iehcorp.com/hyperboloid-products?series=2
    # https://iehcorp.imgix.net/images/catalogs/small/hmm.png
    "ieh-hmm": {
        "name": "HMM",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH/hmm.png",
        "en": page(
            "IEH HMM multi-row PCB connectors",
            "Four, six or eight rows of contacts on a 1.905 mm grid for circuit boards carrying many signals.",
            "HMM connectors add rows of contacts across the width of the housing. This keeps a large number of connections within a limited length of board edge.\n\n"
            "Some layouts have a gap between groups of contacts. When matching an existing HMM connector, check the position of that gap as well as the number of rows.",
            "1.905 mm contact pitch\nContinuous or split contact groups\nBoard stacking options",
            "High-density circuit boards\nStacked electronic modules",
        ),
        "it": page(
            "Connettori IEH HMM a più file per circuiti stampati",
            "Quattro, sei o otto file di contatti con passo di 1,905 mm per schede con numerose linee di segnale.",
            "I connettori HMM distribuiscono i contatti su più file in larghezza. In questo modo è possibile concentrare molti collegamenti su un breve tratto del bordo della scheda.\n\n"
            "Alcune configurazioni hanno uno spazio tra due gruppi di contatti. Per identificare un connettore HMM esistente, verifica la posizione di questo spazio e il numero di file.",
            "Passo di 1,905 mm\nFile continue o suddivise in gruppi\nVersioni per schede sovrapposte",
            "Circuiti stampati ad alta densità\nModuli elettronici sovrapposti",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh-hrm-connectors/
    # https://www.iehcorp.com/hyperboloid-products?series=3
    # https://iehcorp.imgix.net/images/home/HRM060FEE_2025logo.png
    "ieh-hrm": {
        "name": "HRM",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH/hrm.png",
        "en": page(
            "IEH HRM two and three-row PCB connectors",
            "Board connectors with hyperboloid sockets and a 1.905 mm contact pitch.",
            "The two-row HRM range covers 10 to 100 contacts. Three-row versions extend the range to 206 contacts for boards with more signal lines.\n\n"
            "Straight terminals allow the plug to mate perpendicular to the board. Right-angle terminals let a second board or cable approach from the edge.",
            "Two or three contact rows\nStraight and right-angle versions\nSolder and press-fit options",
            "Plug-in circuit boards\nBoard edge connections\nAvionics equipment",
        ),
        "it": page(
            "Connettori IEH HRM a due o tre file per circuito stampato",
            "Connettori da scheda con contatti femmina iperboloidi e passo di 1,905 mm.",
            "La gamma HRM a due file comprende modelli da 10 a 100 contatti. Le versioni a tre file arrivano a 206 contatti per le schede con più linee di segnale.\n\n"
            "I terminali diritti permettono l’innesto perpendicolare alla scheda. Con i terminali a 90° si può collegare una seconda scheda o un cavo dal bordo.",
            "Due o tre file di contatti\nVersioni diritte e a 90°\nTerminazioni a saldare o press-fit",
            "Schede estraibili\nCollegamenti sul bordo della scheda\nApparati avionici",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh-hvm-connectors/
    # https://www.iehcorp.com/hyperboloid-products/new
    # https://iehcorp.imgix.net/content_images/products/new-hvm_1586476943_2025logo.jpg
    "ieh-hvm": {
        "name": "HVM",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH/hvm.jpg",
        "en": page(
            "IEH HVM miniature PCB connectors",
            "Two staggered rows of hyperboloid contacts connect compact boards on a 1.27 mm pitch.",
            "The HVM family covers 10 to 100 contacts. The staggered layout leaves room for two rows where space on the circuit board is limited.\n\n"
            "On stacking versions, guide pins line up the connectors as the boards come together. Check the distance between the boards when choosing the mating pair.",
            "1.27 mm pitch\nTwo staggered rows\nGuide pins on stacking versions",
            "Miniature electronics\nParallel circuit boards",
        ),
        "it": page(
            "Connettori miniaturizzati IEH HVM per circuiti stampati",
            "Due file sfalsate di contatti iperboloidi con passo di 1,27 mm per schede compatte.",
            "La famiglia HVM comprende modelli da 10 a 100 contatti. La disposizione sfalsata consente di alloggiare due file anche quando lo spazio sul circuito stampato è limitato.\n\n"
            "Nelle versioni per schede sovrapposte, le spine di guida allineano i connettori durante l’innesto. Per scegliere la coppia occorre verificare la distanza tra le schede.",
            "Passo di 1,27 mm\nDue file sfalsate\nSpine di guida per schede sovrapposte",
            "Elettronica miniaturizzata\nCircuiti stampati paralleli",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh-hmk-connectors/
    # https://www.iehcorp.com/hyperboloid-products/new
    # https://iehcorp.imgix.net/content_images/products/new-hmk-1_1586528784_2025logo.jpg
    "ieh-hmk": {
        "name": "HMK",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH/hmk.jpg",
        "en": page(
            "IEH HMK offset PCB connectors",
            "Hyperboloid connectors for circuit boards with a 2.54 mm pitch and a 1.27 mm offset.",
            "HMK connectors have between two and five rows. Contacts in adjacent rows sit half a pitch apart along the row, so the board hole pattern must match the offset.\n\n"
            "When replacing an older connector, check the drawing for the contact count, mounting holes and terminal type. IEH offers solder tails and press-fit terminals.",
            "17 to 490 contacts\nTwo to five rows\nSolder and press-fit terminals",
            "Replacement of existing PCB connectors\nMulti-row board connections",
        ),
        "it": page(
            "Connettori IEH HMK a file sfalsate per circuito stampato",
            "Connettori iperboloidi per schede con passo di 2,54 mm e sfalsamento di 1,27 mm.",
            "I connettori HMK hanno da due a cinque file. I contatti delle file adiacenti sono sfalsati di mezzo passo lungo la fila, quindi la foratura della scheda deve rispettare questo schema.\n\n"
            "Per sostituire un connettore esistente, verifica sul disegno il numero di contatti, i fori di fissaggio e il tipo di terminale. IEH propone terminali a saldare e press-fit.",
            "Da 17 a 490 contatti\nDa due a cinque file\nTerminali a saldare e press-fit",
            "Sostituzione di connettori su schede esistenti\nCollegamenti a più file tra schede",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ieh-hyperkinetic-hkc-hkx/
    # https://www.iehcorp.com/hyperboloid-products/hyperkinetic
    # https://iehcorp.imgix.net/content_images/products/new-hyperkinetic_1586477161_2025logo.jpg
    "ieh-hyperkinetic": {
        "name": "Hyperkinetic HKC/HKX",
        "manufacturer": "ieh",
        "style": "hyperboloid",
        "image": "IEH/hyperkinetic.jpg",
        "en": page(
            "IEH Hyperkinetic HKC and HKX connectors",
            "Shielded modular connectors for high-speed links between plug-in cards and backplanes.",
            "HKC connectors fit the 2 mm CompactPCI board layout. IEH offers matching backplane and daughter card versions in types A, B and AB.\n\n"
            "HKX connectors suit VPX systems based on VITA 46. Modules for 3U and 6U cards can carry differential pairs and single-ended signals in the same assembly.",
            "Hyperboloid sockets\nPress-fit or solder tails\nData rates up to 10 Gbit/s depending on pin assignment",
            "CompactPCI backplanes\nVPX processing cards\nModular computing systems",
        ),
        "it": page(
            "Connettori IEH Hyperkinetic HKC e HKX",
            "Connettori modulari schermati per collegamenti ad alta velocità tra schede estraibili e backplane.",
            "I connettori HKC seguono lo schema di foratura CompactPCI da 2 mm. IEH offre versioni abbinate per backplane e scheda figlia nei tipi A, B e AB.\n\n"
            "I connettori HKX sono destinati ai sistemi VPX basati su VITA 46. I moduli per schede 3U e 6U possono riunire coppie differenziali e segnali a riferimento comune nello stesso connettore.",
            "Contatti femmina iperboloidi\nTerminali press-fit o a saldare\nVelocità fino a 10 Gbit/s in base all’assegnazione dei contatti",
            "Backplane CompactPCI\nSchede di elaborazione VPX\nSistemi di calcolo modulari",
        ),
    },
}
