"""Manufacturer and series pages for two specialist ranges in REC's portfolio."""

from .connector_style_content import page
from .manufacturer_content import page as profile


MANUFACTURERS = {
    "turbo": {
        "name": "Turbo India",
        "website_url": "https://turboindia.co.in/",
        "logo_path": "images/manufacturers/squared/turbo.png",
        "en": profile(
            "Turbo India backshells and accessories",
            "Backshells, cable clamps and protective covers for aerospace, defence and industrial wiring.",
            "Turbo India Interconnect Solutions makes accessories for circular and rectangular connectors. Its circular backshells include versions for 5015, 26482 and D38999 connectors.\n\n"
            "The choice of backshell depends on how the cable leaves the connector and how the shield attaches to the shell. The connector reference, cable diameter and exit angle help identify the right version.",
        ),
        "it": profile(
            "Backshell e accessori Turbo India",
            "Backshell, serracavi e tappi di protezione per cablaggi aerospaziali, militari e industriali.",
            "Turbo India Interconnect Solutions produce accessori per connettori circolari e rettangolari. La gamma di backshell circolari comprende versioni per connettori 5015, 26482 e D38999.\n\n"
            "La scelta del backshell dipende dall’uscita del cavo e dal sistema di fissaggio della schermatura al guscio. Il codice del connettore, il diametro del cavo e l’angolo di uscita aiutano a individuare la versione adatta.",
        ),
    },
    "custom-interconnects": {
        "name": "Custom Interconnects",
        "website_url": "https://www.custominterconnects.com/",
        "logo_path": "images/manufacturers/squared/custom interconnects.png",
        "en": profile(
            "Custom Interconnects compression contacts",
            "Miniature contacts for stacked circuit boards, test sockets and radio-frequency connections.",
            "Custom Interconnects makes Fuzz Button® contacts and designs the carriers that hold them in place. Each contact acts as both a spring and an electrical conductor.\n\n"
            "The company can match the contact layout to an existing circuit board or device. Its range also includes coaxial connections and probes for testing electronic assemblies.",
        ),
        "it": profile(
            "Contatti a compressione Custom Interconnects",
            "Contatti miniaturizzati per schede sovrapposte, zoccoli di collaudo e collegamenti a radiofrequenza.",
            "Custom Interconnects produce i contatti Fuzz Button® e progetta i supporti che li mantengono in posizione. Ogni contatto funge sia da molla sia da conduttore elettrico.\n\n"
            "L’azienda può adattare la disposizione dei contatti a una scheda o a un componente esistente. La gamma comprende anche collegamenti coassiali e sonde per il collaudo di circuiti elettronici.",
        ),
    },
}


SERIES = {
    # https://rec-connectors.com/en/portfolio/turbo/
    # https://turboindia.co.in/PDF/Product-DataSheet-Circular-Backshells-Protective-Covers.pdf
    "turbo-backshells": {
        "name": "Turbo Backshells",
        "manufacturer": "turbo",
        "style": None,
        "image": "Backshells/turbo-banding.png",
        "en": page(
            "Turbo circular backshells",
            "Series 21, 41 and 61 adapters for cable shielding and sealing behind a circular connector.",
            "Series 21 uses a band or spring to secure the cable braid to the adapter. Series 41 takes a heat-shrink boot and uses an O-ring for sealing. Series 61 provides a lamp base thread for EMI/RFI shielding.\n\n"
            "Other options include the Series 31 memory ring adapter, the Series 51 boot adapter with a shielding sleeve and the 110-01 submersible cable clamp. Check the rear accessory thread and shell size against the connector drawing.",
            "Band or spring termination for cable braid\nO-ring sealing on Series 41\nDirect or rotating coupling options",
            "Shielded cable harnesses\nSealed cable exits\nCircular connector strain relief",
        ),
        "it": page(
            "Backshell circolari Turbo",
            "Adattatori delle serie 21, 41 e 61 per la schermatura e la tenuta all’uscita dei connettori circolari.",
            "La serie 21 fissa la treccia schermante all’adattatore con una fascetta o una molla. La serie 41 accoglie una cuffia termorestringente e utilizza un O-ring di tenuta. La serie 61 ha una filettatura di tipo «lamp base» per la schermatura EMI/RFI.\n\n"
            "Altre opzioni comprendono l’adattatore con anello a memoria della serie 31, quello con calza schermante della serie 51 e il serracavo sommergibile 110-01. Verifica sul disegno del connettore la filettatura posteriore per gli accessori e la misura del guscio.",
            "Fissaggio della treccia con fascetta o molla\nTenuta con O-ring per la serie 41\nAccoppiamento diretto o con ghiera girevole",
            "Cablaggi schermati\nUscite cavo a tenuta\nProtezione antistrappo per connettori circolari",
        ),
    },
    # https://rec-connectors.com/en/portfolio/custom-interconnects/
    # https://www.custominterconnects.com/
    # https://d2f6h2rm95zg9t.cloudfront.net/70273881/Interposer_Datasheet_41819621.pdf
    "fuzz-button": {
        "name": "Fuzz Button",
        "manufacturer": "custom-interconnects",
        "style": "board-to-board",
        "image": "Custom/Ø.010 FB Dime.JPG",
        "en": page(
            "Custom Interconnects Fuzz Button® contacts",
            "Low-profile compression contacts connect matching pads on two circuit boards without solder.",
            "A thin carrier called an interposer holds the Fuzz Button® contacts in line with the pads on each board. Clamping the boards together compresses the contacts and completes the electrical paths between them.\n\n"
            "For a board-to-board connection, the pad layout determines the spacing between contacts. The gap between the assembled boards determines how much room is available for the carrier and compressed contacts.",
            "Solderless contact between pads\nCustom contact patterns\nLow-profile insulating carrier",
            "Stacked circuit boards\nDevice-to-board connections\nProduction test sockets",
        ),
        "it": page(
            "Contatti Fuzz Button® di Custom Interconnects",
            "Contatti a compressione a basso profilo per collegare senza saldature le piazzole di due schede.",
            "Un supporto sottile, chiamato interposer, mantiene i contatti Fuzz Button® allineati con le piazzole di ciascuna scheda. Serrando le schede, i contatti si comprimono e stabiliscono il collegamento elettrico.\n\n"
            "La disposizione delle piazzole determina il passo dei contatti. La distanza tra le due schede montate definisce lo spazio disponibile per il supporto e i contatti compressi.",
            "Collegamento senza saldature tra le piazzole\nDisposizione dei contatti su misura\nSupporto isolante a basso profilo",
            "Schede elettroniche sovrapposte\nCollegamenti tra componente e scheda\nZoccoli per il collaudo in produzione",
        ),
    },
}
