"""DDK board and cable connectors from the REC portfolio."""

from .connector_style_content import page


# https://rec-connectors.com/en/project-cat/wire-to-board/
# https://rec-connectors.com/en/project-cat/rectangular/
SERIES = {
    # https://datasheet.octopart.com/FRC2-C26L13-0L-DDK-datasheet-180494098.pdf
    # https://www.connector.fujikura.com/English/products/print/Board_to_Board/HU5/index.html
    # https://www.connector.fujikura.com/English/order_stop_eng/list.html
    "frc2": {
        "name": "FRC2",
        "manufacturer": "ddk",
        "style": "wire-to-board",
        "image": "",
        "en": page(
            "DDK FRC2 ribbon cable connectors",
            "A ribbon cable socket mates with a two-row header on a 2.54 mm grid.",
            "The FRC2 socket terminates the conductors of a flat ribbon cable in one operation. A polarising key guides the socket onto the board header. Matching HU5 headers can also accept FRC2 sockets.\n\n"
            "Fujikura has discontinued some FRC2 parts. For a replacement, send REC the full reference, contact count and a photo showing the key position so we can check the available options.",
            "2.54 mm contact pitch\nInsulation displacement termination\nOptional cable strain relief",
            "Internal signal wiring\nRibbon cable links between circuit boards",
        ),
        "it": page(
            "Connettori DDK FRC2 per cavo piatto",
            "La presa per cavo piatto si accoppia con un connettore da scheda a due file con passo di 2,54 mm.",
            "La presa FRC2 permette di collegare tutti i conduttori del cavo piatto in una sola operazione. Una chiave di polarizzazione guida l’inserimento sul connettore maschio della scheda. La presa si accoppia anche con le versioni compatibili della serie HU5.\n\n"
            "Fujikura ha ritirato dalla produzione alcuni codici FRC2. Per verificare le alternative disponibili, invia a REC il codice completo, il numero di contatti e una foto che mostri la posizione della chiave.",
            "Passo di 2,54 mm\nTerminazione a perforazione d’isolante\nFermacavo opzionale",
            "Cablaggi interni di segnale\nCollegamenti tra schede con cavo piatto",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ddk-dk-5000-series/
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_5000/index.html
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_5000/DK5000-ENG.pdf
    "dk-5000": {
        "name": "DK-5000",
        "manufacturer": "ddk",
        "style": "wire-to-board",
        "image": "DDK/dk-5000.jpg",
        "en": page(
            "DDK DK-5000 power connectors",
            "A 10.16 mm pitch accommodates larger wires in industrial power connections.",
            "The DK-5000 series connects a power harness to a circuit board or joins two cable assemblies. The latch clicks into place when the two halves engage.\n\n"
            "The current rating depends on the wire size. For the DK-5200, Fujikura specifies 30 A with 10 AWG wire and 16 A with 16 AWG wire. Include the wire size when requesting a matching contact.",
            "10.16 mm contact pitch\nCrimp contacts for cable assemblies\nThrough-hole PCB terminals",
            "Servo motor power connections\nRobotic equipment\nIndustrial power supplies",
        ),
        "it": page(
            "Connettori di potenza DDK DK-5000",
            "Il passo di 10,16 mm permette di usare fili di sezione maggiore nei cablaggi industriali di potenza.",
            "La serie DK-5000 collega un cablaggio di alimentazione a una scheda oppure unisce due cablaggi. Lo scatto del fermo segnala l’avvenuto accoppiamento.\n\n"
            "La corrente nominale dipende dalla sezione del filo. Per il DK-5200, Fujikura indica 30 A con filo da 10 AWG e 16 A con filo da 16 AWG. Indica la sezione del filo quando richiedi il contatto adatto.",
            "Passo di 10,16 mm\nContatti a crimpare per cavo\nTerminali a foro passante per circuito stampato",
            "Alimentazione di servomotori\nRobot industriali\nAlimentatori industriali",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ddk-dk-3000-series/
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_3000/index.html
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_3000/DK3000_ENG.pdf
    "dk-3000": {
        "name": "DK-3000",
        "manufacturer": "ddk",
        "style": "wire-to-board",
        "image": "DDK/dk-3000.jpg",
        "en": page(
            "DDK DK-3000 signal and power connectors",
            "Locking industrial connectors with a choice of 3.81 mm and 5.08 mm contact pitches.",
            "The DK-3100 has a 3.81 mm pitch, while the DK-3200 and DK-3500 use 5.08 mm. To identify an existing connector, measure the distance between the centres of two adjacent contacts in the same row.\n\n"
            "The range includes cable-to-cable and cable-to-board versions. The permissible current per contact varies with both the wire size and the number of contacts.",
            "Two contact pitches\nAudible latch engagement\nCrimp and through-hole terminations",
            "Industrial control wiring\nServo motor connections\nRobotics",
        ),
        "it": page(
            "Connettori DDK DK-3000 per segnale e potenza",
            "Connettori industriali con blocco a scatto e passo di 3,81 o 5,08 mm.",
            "Il DK-3100 ha un passo di 3,81 mm, mentre il DK-3200 e il DK-3500 hanno un passo di 5,08 mm. Per identificare un connettore esistente, misura la distanza tra i centri di due contatti adiacenti della stessa fila.\n\n"
            "La gamma comprende versioni cavo-cavo e cavo-scheda. La corrente ammessa per contatto varia in funzione della sezione del filo e del numero di contatti.",
            "Due passi disponibili\nScatto udibile a fine innesto\nTerminazioni a crimpare e a foro passante",
            "Cablaggi per il controllo industriale\nCollegamenti per servomotori\nRobotica",
        ),
    },
    # https://rec-connectors.com/en/portfolio/ddk-dk-2000-series/
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_2000/index.html
    # https://www.connector.fujikura.com/English/products/print/Cable_to_Board/dk_2000/DK2000-ENG.pdf
    "dk-2000": {
        "name": "DK-2000",
        "manufacturer": "ddk",
        "style": "wire-to-board",
        "image": "DDK/dk-2000.jpg",
        "en": page(
            "DDK DK-2000 signal connectors",
            "Compact 2.5 mm pitch connectors for signal wiring between harnesses and circuit boards.",
            "DK-2000 housings come in 3, 6, 8, 12 and 20 contact layouts. A latch holds the two halves together and clicks when the connector is fully engaged.\n\n"
            "Each cable conductor takes a separate crimp contact. The mating half can sit on a second cable or mount directly on the circuit board using through-hole solder terminals.",
            "2.5 mm contact pitch\nFive contact layouts\nLocking housings",
            "Robot control wiring\nServo motor signal circuits\nCommunications equipment",
        ),
        "it": page(
            "Connettori di segnale DDK DK-2000",
            "Connettori compatti con passo di 2,5 mm per i segnali tra cablaggi e circuiti stampati.",
            "Le custodie DK-2000 hanno 3, 6, 8, 12 o 20 posizioni. Un fermo unisce le due metà del connettore e scatta quando l’innesto è completo.\n\n"
            "Su ogni filo del cavo si crimpa un singolo contatto. La controparte si può montare su un secondo cavo oppure saldare direttamente sulla scheda con terminali a foro passante.",
            "Passo di 2,5 mm\nCinque configurazioni di contatti\nCustodie con blocco a scatto",
            "Cablaggi di comando dei robot\nCircuiti di segnale per servomotori\nApparecchiature di comunicazione",
        ),
    },
    # https://www.connector.fujikura.com/English/products/rectangular/DHF/index.html
    # https://www.connector.fujikura.com/English/products/rectangular/DHF/DHF_ENG.pdf
    "dhf": {
        "name": "DHF",
        "manufacturer": "ddk",
        "style": None,
        "image": "DDK/dhf.jpg",
        "en": page(
            "DDK DHF shielded interface connectors",
            "Low-profile rectangular connectors with 10 or 20 contacts for compact electronic equipment.",
            "The DHF cable plug mates with a right-angle receptacle on the circuit board. The D-shaped shell guides the plug into the correct orientation and the latch locks it in place.\n\n"
            "The interface has shielding against electromagnetic interference. An inner shell beneath the plastic cable hood also helps protect against electrostatic discharge.",
            "10 or 20 contacts\nPolarised D-shaped shell\nRight-angle PCB receptacle",
            "External signal cables\nCompact input and output interfaces",
        ),
        "it": page(
            "Connettori schermati DDK DHF",
            "Connettori rettangolari a basso profilo con 10 o 20 contatti per apparecchiature elettroniche compatte.",
            "La spina da cavo DHF si accoppia con una presa a 90° montata sul circuito stampato. Il guscio a D guida la spina nell’orientamento corretto e il fermo la blocca in posizione.\n\n"
            "La schermatura dell’interfaccia limita le interferenze elettromagnetiche. Sotto la calotta in plastica della spina, un guscio interno contribuisce anche alla protezione dalle scariche elettrostatiche.",
            "10 o 20 contatti\nGuscio polarizzato a D\nPresa a 90° per circuito stampato",
            "Cavi di segnale esterni\nInterfacce di ingresso e uscita per dispositivi compatti",
        ),
    },
}
