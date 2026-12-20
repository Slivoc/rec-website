"""Bilingual application captions for the series editor. See docs/notes/series-chooser.md."""

from .models import Industry, ProductLine, ProductLineIndustry, db


INDUSTRIES = {
    "aerospace": "Aerospace",
    "automation": "Automation",
    "cable-assemblies": "Cable assemblies",
    "data-links": "Data links",
    "test-equipment": "Test equipment",
    "lighting": "Lighting",
    "circuit-boards": "Circuit boards",
    "medical": "Medical",
    "vehicles": "Vehicles",
    "signal": "Signal connections",
    "panel-mount": "Panel mounting",
    "shielding": "Shielding",
}

# RPT already has its own application captions in rpt_content.py.
SERIES_BADGES = {
    "rec-rms": [
        ("defence", "MS310 interface", "Interfaccia MS310"),
        ("industrial-equipment", "Threaded coupling", "Accoppiamento filettato"),
        ("power-systems", "Solder or crimp contacts", "Contatti a saldare o a crimpare"),
        ("harsh-environments", "IP67 with PHM adapter", "IP67 con adattatore PHM"),
        ("rail", "Rolling stock wiring", "Cablaggi di bordo"),
        ("welding", "Welding equipment", "Saldatrici"),
    ],
    "rb": [
        ("defence", "VG95234 interface", "Interfaccia VG95234"),
        ("industrial-equipment", "Reverse bayonet", "Baionetta inversa"),
        ("vehicles", "Mobile machinery", "Macchine mobili"),
        ("harsh-environments", "IP68 with PHM adapter", "IP68 con adattatore PHM"),
    ],
    "custom-d38999": [
        ("panel-mount", "Double flange options", "Opzioni a doppia flangia"),
        ("data-links", "RJ45 inserts", "Inserti RJ45"),
        ("power-systems", "Single-pole versions", "Versioni unipolari"),
    ],
    "d38999-series-iii": [
        ("aerospace", "Aircraft harnesses", "Cablaggi aeronautici"),
        ("panel-mount", "Flange or jam nut", "Flangia o dado"),
        ("cable-assemblies", "Removable crimp contacts", "Contatti a crimpare estraibili"),
    ],
    "hermetic-connectors": [
        ("harsh-environments", "Hermetic feedthroughs", "Passanti ermetici"),
        ("panel-mount", "Flanged receptacles", "Prese flangiate"),
        ("compact-electronics", "M12 housings", "Corpi M12"),
    ],
    "rh80": [
        ("defence", "High-vibration equipment", "Apparati soggetti a vibrazioni"),
        ("compact-electronics", "2 mm pitch", "Passo 2 mm"),
        ("signal", "Signal and coaxial contacts", "Contatti di segnale e coassiali"),
    ],
    "rk-18-10": [
        ("industrial-equipment", "Machine tools", "Macchine utensili"),
        ("harsh-environments", "IP67 when mated", "IP67 a connettore accoppiato"),
        ("power-systems", "First-mate earth contact", "Terra a innesto anticipato"),
    ],
    "modular-adapter-test-system": [
        ("test-equipment", "Harness testing", "Prove sui cablaggi"),
        ("cable-assemblies", "Reusable crimp contacts", "Contatti a crimpare riutilizzabili"),
        ("industrial-equipment", "Production line checks", "Controlli in linea"),
    ],
    "rec-d-sub-hoods": [
        ("industrial-equipment", "Control cabinets", "Quadri elettrici"),
        ("test-equipment", "Instrument cables", "Cavi per strumenti"),
        ("cable-assemblies", "Cable strain relief", "Serracavo antistrappo"),
    ],
    "sp": [
        ("lighting", "Outdoor displays", "Display da esterno"),
        ("automation", "Control wiring", "Cablaggi di comando"),
        ("harsh-environments", "IP68 when mated", "IP68 a connettore accoppiato"),
    ],
    "sy": [
        ("lighting", "Outdoor fixtures", "Apparecchi da esterno"),
        ("panel-mount", "Equipment enclosures", "Contenitori per apparecchiature"),
        ("harsh-environments", "IP67 when mated", "IP67 a connettore accoppiato"),
    ],
    "wa22": [
        ("industrial-equipment", "Threaded coupling", "Accoppiamento filettato"),
        ("power-systems", "3+PE or 6+PE", "3+PE o 6+PE"),
        ("harsh-environments", "IP67 when mated", "IP67 a connettore accoppiato"),
    ],
    "sf": [
        ("test-equipment", "Portable instruments", "Strumenti portatili"),
        ("compact-electronics", "Up to 8 contacts", "Fino a 8 contatti"),
        ("panel-mount", "Push-pull coupling", "Innesto push-pull"),
    ],
    "wl52": [
        ("power-systems", "19 contacts", "19 contatti"),
        ("industrial-equipment", "52 mm aluminium shell", "Corpo in alluminio da 52 mm"),
        ("cable-assemblies", "Threaded coupling", "Accoppiamento filettato"),
    ],
    "jm": [
        ("compact-electronics", "Miniature circular shells", "Corpi circolari miniaturizzati"),
        ("panel-mount", "Box mount receptacles", "Prese da pannello"),
        ("signal", "Control instruments", "Strumenti di controllo"),
    ],
    "d-ms": [
        ("defence", "MS310 interface", "Interfaccia MS310"),
        ("automation", "Machine wiring", "Cablaggi di macchina"),
        ("power-systems", "Threaded coupling", "Accoppiamento filettato"),
    ],
    "frc2": [
        ("circuit-boards", "Board interconnects", "Collegamenti tra schede"),
        ("cable-assemblies", "Ribbon cable", "Cavo piatto"),
        ("signal", "2.54 mm pitch", "Passo 2,54 mm"),
    ],
    "dk-5000": [
        ("power-systems", "Industrial supplies", "Alimentatori industriali"),
        ("automation", "Servo motors", "Servomotori"),
        ("circuit-boards", "Through-hole terminals", "Terminali a foro passante"),
    ],
    "dk-3000": [
        ("automation", "Robot controllers", "Controllori per robot"),
        ("industrial-equipment", "Servo drives", "Azionamenti servo"),
        ("cable-assemblies", "Latching housings", "Corpi con aggancio a scatto"),
    ],
    "dk-2000": [
        ("automation", "Robot control wiring", "Cablaggi di comando robot"),
        ("signal", "Servo motor signals", "Segnali dei servomotori"),
        ("compact-electronics", "2.5 mm pitch", "Passo 2,5 mm"),
    ],
    "dhf": [
        ("signal", "10 or 20 contacts", "10 o 20 contatti"),
        ("circuit-boards", "Right-angle receptacles", "Prese a 90°"),
        ("cable-assemblies", "External I/O cables", "Cavi I/O esterni"),
    ],
    "cmv1": [
        ("automation", "Machine controls", "Comandi macchina"),
        ("compact-electronics", "Low-profile angled plugs", "Spine angolate a profilo basso"),
        ("cable-assemblies", "Push-on locking", "Bloccaggio a innesto"),
    ],
    "cm10": [
        ("automation", "Servo motors", "Servomotori"),
        ("industrial-equipment", "Machine axes", "Assi macchina"),
        ("cable-assemblies", "Angled plug option", "Opzione con spina angolata"),
    ],
    "ce01": [
        ("industrial-equipment", "Machine tools", "Macchine utensili"),
        ("power-systems", "Early-mating earth", "Terra a innesto anticipato"),
        ("cable-assemblies", "Removable crimp contacts", "Contatti a crimpare estraibili"),
    ],
    "ce05": [
        ("industrial-equipment", "Motor connections", "Collegamenti motore"),
        ("power-systems", "Distribution panels", "Quadri di distribuzione"),
        ("harsh-environments", "Sealed interface", "Interfaccia a tenuta"),
    ],
    "m12": [
        ("automation", "Sensors and actuators", "Sensori e attuatori"),
        ("data-links", "Industrial Ethernet", "Ethernet industriale"),
        ("panel-mount", "Threaded ports", "Porte filettate"),
    ],
    "eumax-servo": [
        ("automation", "Motion control", "Controllo del movimento"),
        ("industrial-equipment", "CNC machinery", "Macchine CNC"),
        ("cable-assemblies", "Encoder and power leads", "Cavi encoder e di potenza"),
    ],
    "carlisle-tri-star": [
        ("aerospace", "Aircraft wiring", "Cablaggi aeronautici"),
        ("signal", "Coaxial and twinax contacts", "Contatti coassiali e twinax"),
        ("test-equipment", "Temperature sensing", "Misura della temperatura"),
    ],
    "ae40": [
        ("aerospace", "Avionics modules", "Moduli avionici"),
        ("circuit-boards", "PCB tails", "Terminali per scheda"),
        ("panel-mount", "Panel-to-board links", "Collegamenti pannello-scheda"),
    ],
    "esc10-ye": [
        ("aerospace", "Engine instrumentation", "Strumentazione motore"),
        ("harsh-environments", "Glass-to-metal seals", "Tenute vetro-metallo"),
        ("panel-mount", "Circular feedthroughs", "Passanti circolari"),
    ],
    "amphenol-helios": [
        ("power-systems", "Photovoltaic strings", "Stringhe fotovoltaiche"),
        ("panel-mount", "Solar inverters", "Inverter fotovoltaici"),
        ("cable-assemblies", "Y-branch connectors", "Derivazioni a Y"),
    ],
    "amphenol-alden-pulse-lok": [
        ("medical", "Patient monitors", "Monitor paziente"),
        ("compact-electronics", "High-density layouts", "Inserti ad alta densità"),
        ("cable-assemblies", "Colour coding", "Codifica a colori"),
    ],
    "amphenol-a": [
        ("vehicles", "Wiring harnesses", "Cablaggi di bordo"),
        ("industrial-equipment", "Construction machinery", "Macchine da cantiere"),
        ("cable-assemblies", "Secondary contact locks", "Blocco secondario dei contatti"),
    ],
    "chogori-standard": [
        ("lighting", "LED displays", "Display a LED"),
        ("power-systems", "Architectural lighting", "Illuminazione architetturale"),
        ("cable-assemblies", "Straight or angled exits", "Uscite diritte o angolate"),
    ],
    "chogori-large": [
        ("automation", "Industrial robots", "Robot industriali"),
        ("lighting", "LED systems", "Sistemi a LED"),
        ("power-systems", "Mixed power and signal", "Potenza e segnale"),
    ],
    "chogori-500": [
        ("lighting", "Outdoor fixtures", "Lampade da esterno"),
        ("panel-mount", "Compact panels", "Pannelli compatti"),
        ("cable-assemblies", "Moulded plugs", "Spine sovrastampate"),
    ],
    "chogori-usb": [
        ("data-links", "USB and RJ45", "USB e RJ45"),
        ("industrial-equipment", "Service ports", "Porte di servizio"),
        ("circuit-boards", "USB board sockets", "Prese USB per scheda"),
    ],
    "jonhon-e-bike": [
        ("vehicles", "E-bike harnesses", "Cablaggi per bici elettriche"),
        ("power-systems", "Battery and motor leads", "Cavi batteria e motore"),
        ("signal", "Handlebar displays", "Display da manubrio"),
    ],
    "inotec-d-sub-hoods": [
        ("test-equipment", "Diagnostic instruments", "Strumenti diagnostici"),
        ("shielding", "Metal hoods", "Gusci metallici"),
        ("cable-assemblies", "Slide locks", "Blocchi a slitta"),
    ],
    "encitech-d-sub-hoods": [
        ("industrial-equipment", "Control cabinets", "Quadri di comando"),
        ("shielding", "Screened hood options", "Gusci schermati opzionali"),
        ("cable-assemblies", "Multiple cable entries", "Ingressi cavo multipli"),
    ],
    "airborn-microquad": [
        ("data-links", "Ethernet and IEEE 1394", "Ethernet e IEEE 1394"),
        ("signal", "Quadrax modules", "Moduli quadrax"),
        ("circuit-boards", "Surface mounting", "Montaggio superficiale"),
    ],
    "airborn-n": [
        ("aerospace", "Small satellites", "Piccoli satelliti"),
        ("compact-electronics", "0.635 mm pitch", "Passo 0,635 mm"),
        ("medical", "Portable devices", "Dispositivi portatili"),
    ],
    "airborn-rocket": [
        ("defence", "Radar equipment", "Sistemi radar"),
        ("rail", "Rail vehicles", "Veicoli ferroviari"),
        ("automation", "Robotic systems", "Sistemi robotici"),
    ],
    "airborn-rc": [
        ("aerospace", "Avionics modules", "Moduli avionici"),
        ("automation", "Robot controllers", "Controllori per robot"),
        ("circuit-boards", "Press-fit terminals", "Terminali press-fit"),
    ],
    "airborn-versi": [
        ("aerospace", "Satellite electronics", "Elettronica satellitare"),
        ("circuit-boards", "Mezzanine boards", "Schede mezzanine"),
        ("compact-electronics", "1.27 mm pitch", "Passo 1,27 mm"),
    ],
    "ieh-hbh": [
        ("rail", "Onboard electronics", "Elettronica di bordo"),
        ("aerospace", "Avionics modules", "Moduli avionici"),
        ("cable-assemblies", "Power and control wiring", "Cablaggi di potenza e comando"),
    ],
    "ieh-hmm": [
        ("circuit-boards", "Stacked modules", "Moduli sovrapposti"),
        ("compact-electronics", "1.905 mm pitch", "Passo 1,905 mm"),
        ("signal", "Split contact groups", "Gruppi di contatti separati"),
    ],
    "ieh-hrm": [
        ("aerospace", "Avionics equipment", "Sistemi avionici"),
        ("circuit-boards", "Board edge connections", "Connessioni a bordo scheda"),
        ("signal", "Two or three rows", "Due o tre file"),
    ],
    "ieh-hvm": [
        ("compact-electronics", "1.27 mm pitch", "Passo 1,27 mm"),
        ("circuit-boards", "Parallel boards", "Schede parallele"),
        ("signal", "Staggered contacts", "Contatti sfalsati"),
    ],
    "ieh-hmk": [
        ("circuit-boards", "PCB replacements", "Ricambi per schede"),
        ("compact-electronics", "Two to five rows", "Da due a cinque file"),
        ("signal", "Solder or press-fit", "A saldare o press-fit"),
    ],
    "ieh-hyperkinetic": [
        ("data-links", "CompactPCI backplanes", "Backplane CompactPCI"),
        ("circuit-boards", "VPX processor cards", "Schede processore VPX"),
        ("signal", "Hyperboloid sockets", "Contatti femmina iperboloidi"),
    ],
    "turbo-backshells": [
        ("shielding", "Braid termination", "Terminazione della treccia"),
        ("cable-assemblies", "Strain relief", "Protezione antistrappo"),
        ("harsh-environments", "Series 41 O-ring", "O-ring serie 41"),
    ],
    "fuzz-button": [
        ("test-equipment", "Production test sockets", "Zoccoli di collaudo"),
        ("circuit-boards", "Stacked boards", "Schede sovrapposte"),
        ("compact-electronics", "Solderless contacts", "Contatti senza saldatura"),
    ],
}

# Only replace recognised demo copy. A staff edit in either language wins.
RMS_DEFAULTS = {
    "defence": ("Proven reliability", ("Affidabilita comprovata", "Affidabilità comprovata")),
    "industrial-equipment": ("Built for performance", ("Costruiti per prestazioni",)),
    "power-systems": ("Secure connections", ("Connessioni sicure",)),
    "harsh-environments": ("Engineered to endure", ("Progettati per resistere",)),
    "rail": ("Rail industry", ("",)),
    "welding": ("Welding industry", ("",)),
}


def add_series_badges():
    industries = {i.slug: i for i in Industry.query.all()}
    for order, (slug, name) in enumerate(INDUSTRIES.items(), start=11):
        if slug not in industries:
            industries[slug] = Industry(
                name=name, slug=slug, sort_order=order * 10,
                icon_path=f"images/industries/outline/{slug}.svg",
            )
            db.session.add(industries[slug])

    for series in ProductLine.query.filter(ProductLine.slug.in_(SERIES_BADGES)).all():
        links = {link.industry.slug: link for link in series.industry_links}
        if links and series.slug != "rec-rms":
            continue
        for order, (slug, en, it) in enumerate(SERIES_BADGES[series.slug], start=1):
            if slug in links:
                link = links[slug]
                old_en, old_it = RMS_DEFAULTS[slug]
                if link.tagline_en == old_en and link.tagline_it in old_it:
                    link.tagline_en, link.tagline_it = en, it
            elif slug in industries and (series.slug != "rec-rms" or slug not in {"rail", "welding"}):
                series.industry_links.append(ProductLineIndustry(
                    industry=industries[slug], sort_order=order * 10,
                    tagline_en=en, tagline_it=it,
                ))
