from .models import (
    ConnectorStyle,
    HomePage,
    HomePageTranslation,
    Manufacturer,
    ProductLine,
    QualityPage,
    QualityPageTranslation,
    RecBrandedProductsPage,
    RecBrandedProductsPageTranslation,
    StandardPage,
    TeamMember,
    TeamPage,
    TeamPageTranslation,
    db,
)


def seed_demo_content():
    ensure_homepage()
    ensure_team_page()
    ensure_quality_page()
    if Manufacturer.query.first():
        ensure_custom_d38999_product_line()
        ensure_rec_branded_products_page()
        return

    amphenol = Manufacturer(
        name="Amphenol",
        slug="amphenol",
        website_url="https://www.amphenol.com/",
        sort_order=10,
    )
    amphenol.translations = [
        manufacturer_translation(
            "en",
            "Amphenol connectors",
            "Circular, rectangular, and high-reliability connector ranges.",
            "REC supports Amphenol connector families for demanding industrial, aerospace, defence, and transport applications.",
        ),
        manufacturer_translation(
            "it",
            "Connettori Amphenol",
            "Gamme di connettori circolari, rettangolari e ad alta affidabilita.",
            "REC supporta famiglie di connettori Amphenol per applicazioni industriali, aerospaziali, difesa e trasporto.",
        ),
    ]

    rec = Manufacturer(
        name="REC Connectors",
        slug="rec-connectors",
        website_url="https://www.rec-connectors.com/",
        sort_order=5,
    )
    rec.translations = [
        manufacturer_translation(
            "en",
            "REC Connectors",
            "REC branded connector ranges and specialist connector support.",
            "REC supplies its own branded connector ranges alongside technical sourcing, custom design, and connector support for demanding applications.",
        ),
        manufacturer_translation(
            "it",
            "REC Connectors",
            "Gamme di connettori a marchio REC e supporto specialistico.",
            "REC fornisce gamme di connettori a proprio marchio, sourcing tecnico, progettazione custom e supporto per applicazioni esigenti.",
        ),
    ]

    mil5015 = ConnectorStyle(
        name="MIL-C-5015",
        standard_code="MIL-C-5015",
        slug="mil-c-5015",
        sort_order=10,
    )
    mil5015.translations = [
        connector_style_translation(
            "en",
            "MIL-C-5015 style connectors",
            "Rugged circular connectors for power and signal applications.",
            "MIL-C-5015 style connectors are widely used where robust coupling, reliable contacts, and established layouts are required.",
            "Established insert arrangements\nRugged threaded coupling\nPower and signal configurations",
            "Industrial equipment\nRail and transport\nDefence systems",
        ),
        connector_style_translation(
            "it",
            "Connettori stile MIL-C-5015",
            "Connettori circolari robusti per applicazioni di potenza e segnale.",
            "I connettori stile MIL-C-5015 sono utilizzati quando servono accoppiamento robusto, contatti affidabili e configurazioni consolidate.",
            "Configurazioni inserti consolidate\nAccoppiamento filettato robusto\nVersioni potenza e segnale",
            "Apparecchiature industriali\nFerroviario e trasporti\nSistemi difesa",
        ),
    ]

    rms = ProductLine(
        name="REC RMS",
        slug="rec-rms",
        manufacturer=rec,
        connector_style=mil5015,
        sort_order=10,
    )
    rms.translations = [
        product_line_translation(
            "en",
            "REC RMS series 5015 threaded connectors",
            "MIL-C-5015 compatible threaded circular connectors for rugged industrial and defence applications.",
            "REC RMS 5015 threaded connectors are designed to be compatible and intermateable with MIL-C-5015 connectors, including MIL part numbers beginning MS310 and commercial equivalents from ITT Cannon, Amphenol, and other manufacturers.\n\nThe RMS threaded series is used where reliable circular connector performance, environmental protection, and established insert arrangements are required. The range supports solder or crimp copper alloy contacts with silver or gold plating, thermocouple contact options, and several plating choices including RoHS-compliant finishes.",
            "Designed according to MIL-C-5015 requirements\nCompatible with MS310, CA310, 97310, and other commercial equivalents\nThreaded coupling for secure mating\nSolder or crimp contact termination\nSilver, gold, and thermocouple contact options\nRoHS-compliant plating options available",
            "Military equipment\nIndustrial machinery\nTransport systems\nElectronic equipment requiring environmental protection\nReplacement and equivalent connector sourcing",
            "Contact termination | Solder or crimp\nMating style | Threaded\nIP rating | IP67 with PHM adapter\nMIL equivalent | MS310",
            "Plugs | RMS3106 | Straight plug | Yes | MS3106 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS3106-b-150x150.png\nPlugs | RMS3108 | 90 degree plug | Yes | MS3108 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS18-a-150x150.png\nReceptacles | RMS3100 | Wall mount receptacle | Yes | MS3100 |\nReceptacles | RMS3101 | In-line receptacle | Yes | MS3101 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS3101-b-150x150.png\nReceptacles | RMS3102 | Box mount receptacle | No | MS3102 | https://rec-connectors.com/wp-content/uploads/2020/07/RS3102-b-150x150.png",
            "A | Includes backshell for cable clamp.\nAR | Insert and grommet with grommet nut.\nF | Includes insulating grommet, backshell, and class A cable clamp MS3057.\nGR | Includes wire sealing grommet and backshell with rotating clamp nut for heat shrink tubing.\nR | Includes insulating grommet and backshell for use with individual wires.\nA...CGM | Includes a CGM cable clamp for shielded or unshielded cables. No grommet supplied.\nA...PG | Backshell for use with PG cable glands, not included.\nA...M | Backshell for use with metric cable glands, not included.\nOmitted | Connector without backshell.",
            "Standard | Cadmium olive drab\n22 | Cadmium-free zinc-cobalt plating, olive drab finish\n23 | Electrolytic nickel plated hardware, RoHS compliant\n24 | Cadmium-free zinc-cobalt plating, black finish, RoHS compliant",
            "Download RMS catalogue | https://www.rec-connectors.com/wp-content/uploads/2020/07/RMS_compressed-002.pdf",
        ),
        product_line_translation(
            "it",
            "Serie REC RMS 5015 connettori filettati",
            "Connettori circolari filettati compatibili MIL-C-5015 per applicazioni industriali e difesa.",
            "I connettori filettati REC RMS 5015 sono progettati per essere compatibili e interaccoppiabili con connettori MIL-C-5015, inclusi codici MIL che iniziano con MS310 ed equivalenti commerciali ITT Cannon, Amphenol e altri produttori.\n\nLa serie RMS filettata e utilizzata dove servono prestazioni affidabili, protezione ambientale e configurazioni inserto consolidate. La gamma supporta contatti in lega di rame a saldare o crimpare con placcatura argento o oro, opzioni per contatti termocoppia e diverse finiture incluse versioni RoHS compliant.",
            "Progettati secondo i requisiti MIL-C-5015\nCompatibili con MS310, CA310, 97310 e altri equivalenti commerciali\nAccoppiamento filettato sicuro\nTerminazione contatti a saldare o crimpare\nOpzioni contatti argento, oro e termocoppia\nFiniture RoHS compliant disponibili",
            "Apparecchiature militari\nMacchinari industriali\nSistemi di trasporto\nApparecchiature elettroniche che richiedono protezione ambientale\nSourcing di connettori equivalenti e sostitutivi",
            "Terminazione contatti | Saldare o crimpare\nTipo accoppiamento | Filettato\nGrado IP | IP67 con adattatore PHM\nEquivalente MIL | MS310",
            "Spine | RMS3106 | Spina diritta | Si | MS3106 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS3106-b-150x150.png\nSpine | RMS3108 | Spina 90 gradi | Si | MS3108 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS18-a-150x150.png\nPrese | RMS3100 | Presa da parete | Si | MS3100 |\nPrese | RMS3101 | Presa volante | Si | MS3101 | https://rec-connectors.com/wp-content/uploads/2020/07/RMS3101-b-150x150.png\nPrese | RMS3102 | Presa da pannello/scatola | No | MS3102 | https://rec-connectors.com/wp-content/uploads/2020/07/RS3102-b-150x150.png",
            "A | Include backshell per serracavo.\nAR | Inserto e gommino con dado gommino.\nF | Include gommino isolante, backshell e serracavo classe A MS3057.\nGR | Include gommino di tenuta fili e backshell con dado rotante per guaina termorestringente.\nR | Include gommino isolante e backshell per uso con fili singoli.\nA...CGM | Include serracavo CGM per cavi schermati o non schermati. Gommino non fornito.\nA...PG | Backshell per pressacavi PG, non inclusi.\nA...M | Backshell per pressacavi metrici, non inclusi.\nOmitted | Connettore senza backshell.",
            "Standard | Cadmio olive drab\n22 | Placcatura zinco-cobalto senza cadmio, finitura olive drab\n23 | Hardware nichelato elettrolitico, RoHS compliant\n24 | Placcatura zinco-cobalto senza cadmio, finitura nera, RoHS compliant",
            "Scarica catalogo RMS | https://www.rec-connectors.com/wp-content/uploads/2020/07/RMS_compressed-002.pdf",
        ),
    ]

    about = StandardPage(slug="about", sort_order=10)
    about.translations = [
        page_translation(
            "en",
            "About REC",
            "About",
            "Specialist connector supply and support.",
            "REC Connectors works with manufacturers, connector styles, and series that require accurate technical handling. This replacement website is structured around those real business objects.",
        ),
        page_translation(
            "it",
            "Chi siamo",
            "Chi siamo",
            "Fornitura e supporto specialistico per connettori.",
            "REC Connectors lavora con produttori, tipi di connettori e serie che richiedono gestione tecnica accurata. Questo nuovo sito e strutturato attorno a questi oggetti reali.",
        ),
    ]

    db.session.add_all([rec, amphenol, mil5015, rms, about])
    db.session.commit()
    ensure_custom_d38999_product_line()
    ensure_rec_branded_products_page()


def ensure_team_page():
    page = TeamPage.query.first()
    if page is None:
        page = TeamPage(sort_order=40)
        db.session.add(page)

    translations = {translation.language: translation for translation in page.translations}
    if "en" not in translations:
        page.translations.append(
            TeamPageTranslation(
                language="en",
                nav_label="Our Team",
                title="Our Team",
                short_description="Meet the REC team supporting customers, products, quality, administration, and shipments.",
                main_description="REC combines technical product knowledge with practical customer support and careful operational handling.",
                seo_title="Our Team | REC Connectors",
                seo_description="Meet the REC Connectors team supporting technical sales, quality, administration, warehouse operations, and shipments.",
            )
        )
    if "it" not in translations:
        page.translations.append(
            TeamPageTranslation(
                language="it",
                nav_label="Il nostro team",
                title="Il nostro team",
                short_description="Conosci il team REC che supporta clienti, prodotti, qualita, amministrazione e spedizioni.",
                main_description="REC unisce conoscenza tecnica dei prodotti, supporto concreto ai clienti e cura operativa.",
                seo_title="Il nostro team | REC Connectors",
                seo_description="Conosci il team REC Connectors che segue vendite tecniche, qualita, amministrazione, magazzino e spedizioni.",
            )
        )
    if not page.members:
        page.members = [
            TeamMember(
                name="Dott. Piero Minotti",
                role_en="Managing Director",
                role_it="Amministratore delegato",
                phone="+39 02 9390 9018",
                email="p.minotti@recitalia.it",
                image_path="images/team/piero-minotti.jpg",
                profile_en=(
                    "Mr. Minotti entered the interconnect industry in 1974 as one of the founding members of Amphenol Italia. "
                    "After 17 years of working at Amphenol as VP Marketing and Sales he left the company in 1989 to buy a share "
                    "of Commital company - an Italian assembler of circular connectors.\n\n"
                    "In 1990 the brand Italconnectors was set up as part of the Commital group, which grew in 15 years to become "
                    "the only connector manufacturer in Italy that was completely Italian-owned.\n\n"
                    "The Italconnectors part of the Commital company was sold to Glenair, but in the meantime Mr. Minotti "
                    "continued his mission with connectors setting up R.e.c. as part of Commital group, and after 25 years of "
                    "trading R.e.c. remains the only Italian company focused solely on connectors."
                ),
                sort_order=10,
            ),
            TeamMember(name="Matteo Cavallini", role_en="Senior Technical Specialist and Quality", role_it="Specialista tecnico senior e qualita", sort_order=20),
            TeamMember(name="Mario Lombardi", role_en="Warehouse and Shipment Manager", role_it="Responsabile magazzino e spedizioni", sort_order=30),
            TeamMember(name="Paola Coviello", role_en="Administration", role_it="Amministrazione", sort_order=40),
            TeamMember(name="Lorenzo Scarazzati", role_en="Junior Technical Sales Specialist", role_it="Specialista junior vendite tecniche", sort_order=50),
            TeamMember(name="Laura Marino", role_en="Senior Inside Sales", role_it="Inside sales senior", sort_order=60),
            TeamMember(name="Mauro Paparoni", role_en="Quality Manager and Product Specialist", role_it="Responsabile qualita e specialista di prodotto", sort_order=70),
        ]
    db.session.commit()


def ensure_quality_page():
    page = QualityPage.query.first()
    if page is None:
        page = QualityPage(sort_order=50)
        db.session.add(page)

    translations = {translation.language: translation for translation in page.translations}
    if "en" not in translations:
        page.translations.append(
            QualityPageTranslation(
                language="en",
                nav_label="Quality",
                title="Quality",
                short_description=(
                    "Consistent quality and dependable documentation for the "
                    "connector products we supply."
                ),
                main_description=(
                    "REC Connectors is committed to clear processes, careful "
                    "product handling, and continuous improvement. Our current "
                    "quality certificates are available below."
                ),
                certificates_heading="Certificates",
                seo_title="Quality and certificates | REC Connectors",
                seo_description=(
                    "Learn about REC Connectors' approach to quality and download "
                    "current quality certificates."
                ),
            )
        )
    if "it" not in translations:
        page.translations.append(
            QualityPageTranslation(
                language="it",
                nav_label="Qualità",
                title="Qualità",
                short_description=(
                    "Qualità costante e documentazione affidabile per i prodotti "
                    "di connessione che forniamo."
                ),
                main_description=(
                    "REC Connectors si impegna a mantenere processi chiari, una "
                    "gestione accurata dei prodotti e un miglioramento continuo. "
                    "I nostri certificati di qualità aggiornati sono disponibili "
                    "qui sotto."
                ),
                certificates_heading="Certificati",
                seo_title="Qualità e certificati | REC Connectors",
                seo_description=(
                    "Scopri l'approccio alla qualità di REC Connectors e scarica "
                    "i certificati di qualità aggiornati."
                ),
            )
        )
    db.session.commit()


def ensure_homepage():
    homepage = HomePage.query.first()
    if homepage is None:
        homepage = HomePage()
        db.session.add(homepage)

    translations = {translation.language: translation for translation in homepage.translations}
    if "en" not in translations:
        homepage.translations.append(
            HomePageTranslation(
                language="en",
                seo_title="REC Connectors",
                seo_description="Specialist connector supply, REC branded connector ranges, custom design, harnessing, and global manufacturer partnerships.",
                hero_kicker="REC Connectors",
                hero_heading="The connector partner for demanding applications",
                hero_intro="REC supports customers with branded connector ranges, custom designs, harnessing, and a global sourcing network for specialist connector requirements.",
                primary_button_label="Series",
                secondary_button_label="Connector styles",
                panel_label="Migration draft",
                panel_title="Structured from the old REC homepage",
                panel_text="This homepage copy is held in fixed editable fields, ready for REC review before final publication.",
                capabilities_heading="Connector support built around real REC workflows",
                capabilities_intro="The old homepage highlighted REC branded connectors, custom work, partnerships, and harnessing. These are now separate editable homepage cards.",
                capability_cards="\n".join(
                    [
                        "REC branded connectors | REC manufactures its own connector ranges, including circular connector families such as RPT and RMS.",
                        "Custom design | Special connector requirements can be designed and produced around customer applications.",
                        "Global partnerships | REC works with connector manufacturers and distribution partners to source a wide range of connector types.",
                        "Cable harnessing | Harnesses can be built with options such as custom overmoulding through REC and partner facilities.",
                    ]
                ),
                markets_heading="Core markets",
                markets_intro="REC connector work spans industrial, transport, defence, energy, communications, and specialist equipment sectors.",
                market_cards="\n".join(
                    [
                        "Military | Connectors for harsh environments and regulated defence applications.",
                        "Oil and gas | Connector solutions for pressure, temperature, moisture, and field reliability requirements.",
                        "Telecommunications | RF coaxial connectors and related cable harnesses.",
                        "Rail | Connector series aligned with rail-sector standards and safety expectations.",
                        "Lighting | Waterproof connector and harness options for outdoor applications.",
                        "Automation | Industrial connector ranges for factory automation and equipment.",
                        "Automotive | Connector options for agricultural, vehicle, and specialist mobility applications.",
                        "Photovoltaic | Connector, cable, and accessory options for solar installations.",
                    ]
                ),
            )
        )

    if "it" not in translations:
        homepage.translations.append(
            HomePageTranslation(
                language="it",
                seo_title="REC Connectors",
                seo_description="Fornitura specialistica di connettori, gamme a marchio REC, progettazione custom, cablaggi e partnership globali.",
                hero_kicker="REC Connectors",
                hero_heading="Il partner per connettori in applicazioni esigenti",
                hero_intro="REC supporta i clienti con gamme di connettori a marchio, progettazioni custom, cablaggi e una rete globale di approvvigionamento.",
                primary_button_label="Serie",
                secondary_button_label="Tipi connettori",
                panel_label="Bozza migrazione",
                panel_title="Strutturata dalla vecchia homepage REC",
                panel_text="Questo contenuto e salvato in campi fissi modificabili ed e pronto per la revisione REC prima della pubblicazione finale.",
                capabilities_heading="Supporto connettori costruito sui flussi reali REC",
                capabilities_intro="La vecchia homepage evidenziava connettori a marchio REC, lavori custom, partnership e cablaggi. Ora sono schede homepage modificabili.",
                capability_cards="\n".join(
                    [
                        "Connettori a marchio REC | REC produce proprie gamme di connettori, incluse famiglie circolari come RPT e RMS.",
                        "Progettazione custom | Requisiti speciali possono essere progettati e prodotti attorno all'applicazione del cliente.",
                        "Partnership globali | REC collabora con produttori e partner di distribuzione per reperire molte tipologie di connettori.",
                        "Cablaggi | I cablaggi possono essere realizzati con opzioni come sovrastampaggio custom tramite REC e strutture partner.",
                    ]
                ),
                markets_heading="Mercati principali",
                markets_intro="Il lavoro REC sui connettori copre settori industriali, trasporto, difesa, energia, comunicazioni e apparecchiature specialistiche.",
                market_cards="\n".join(
                    [
                        "Militare | Connettori per ambienti difficili e applicazioni difesa regolamentate.",
                        "Oil and gas | Soluzioni per pressione, temperatura, umidita e affidabilita sul campo.",
                        "Telecomunicazioni | Connettori coassiali RF e cablaggi collegati.",
                        "Ferroviario | Serie di connettori allineate agli standard e requisiti sicurezza del settore rail.",
                        "Illuminazione | Connettori impermeabili e cablaggi per applicazioni esterne.",
                        "Automazione | Gamme industriali per automazione di fabbrica e macchinari.",
                        "Automotive | Opzioni per applicazioni agricole, veicoli e mobilita specialistica.",
                        "Fotovoltaico | Connettori, cavi e accessori per installazioni solari.",
                    ]
                ),
            )
        )
    db.session.commit()


def ensure_rec_branded_products_page():
    page = RecBrandedProductsPage.query.first()
    if page is None:
        page = RecBrandedProductsPage(sort_order=30)
        db.session.add(page)

    translations = {translation.language: translation for translation in page.translations}
    if "en" not in translations:
        page.translations.append(
            RecBrandedProductsPageTranslation(
                language="en",
                nav_label="REC branded",
                title="REC branded products",
                short_description="Connector ranges produced with the REC brand for controlled quality, availability, and value.",
                main_description="REC branded connector ranges give customers a controlled alternative for demanding applications where quality, technical support, and practical availability matter.\n\nThis page is editable in the admin panel and is connected to real series records, so REC can choose which ranges appear here without duplicating catalogue data.",
                product_lines_heading="REC series",
                product_lines_intro="Selected REC series are shown from structured series records. As the catalogue grows, these cards can link through to richer technical and part-number data.",
                brochure_label="Download brochure",
                brochure_url="https://www.rec-connectors.com/wp-content/uploads/2020/06/Branded-products-Feb-2020.pdf",
                seo_title="REC branded products",
                seo_description="REC branded connector ranges including circular connector series and specialist connector products.",
            )
        )

    if "it" not in translations:
        page.translations.append(
            RecBrandedProductsPageTranslation(
                language="it",
                nav_label="Marchio REC",
                title="Prodotti a marchio REC",
                short_description="Gamme di connettori prodotte con il marchio REC per qualita controllata, disponibilita e valore.",
                main_description="Le gamme di connettori a marchio REC offrono ai clienti un'alternativa controllata per applicazioni esigenti dove contano qualita, supporto tecnico e disponibilita pratica.\n\nQuesta pagina e modificabile nel pannello admin ed e collegata alle vere schede serie, cosi REC puo scegliere quali gamme mostrare senza duplicare i dati catalogo.",
                product_lines_heading="Serie REC",
                product_lines_intro="Le serie REC selezionate sono mostrate dai record strutturati. Con la crescita del catalogo, queste schede potranno collegarsi a dati tecnici e codici parte piu completi.",
                brochure_label="Scarica brochure",
                brochure_url="https://www.rec-connectors.com/wp-content/uploads/2020/06/Branded-products-Feb-2020.pdf",
                seo_title="Prodotti a marchio REC",
                seo_description="Gamme di connettori a marchio REC, incluse serie circolari e prodotti specialistici.",
            )
        )

    if not page.product_lines:
        rec_lines = (
            ProductLine.query.join(ProductLine.manufacturer)
            .filter(Manufacturer.slug == "rec-connectors")
            .order_by(ProductLine.sort_order.asc(), ProductLine.name.asc())
            .all()
        )
        page.product_lines = rec_lines
    else:
        custom_d38999 = ProductLine.query.filter_by(slug="custom-d38999").first()
        if custom_d38999 and custom_d38999 not in page.product_lines:
            page.product_lines.append(custom_d38999)

    db.session.commit()


def ensure_custom_d38999_product_line():
    rec = Manufacturer.query.filter_by(slug="rec-connectors").first()
    if rec is None:
        rec = Manufacturer(
            name="REC Connectors",
            slug="rec-connectors",
            website_url="https://www.rec-connectors.com/",
            sort_order=5,
        )
        rec.translations = [
            manufacturer_translation(
                "en",
                "REC Connectors",
                "REC branded connector ranges and specialist connector support.",
                "REC supplies its own branded connector ranges alongside technical sourcing, custom design, and connector support for demanding applications.",
            ),
            manufacturer_translation(
                "it",
                "REC Connectors",
                "Gamme di connettori a marchio REC e supporto specialistico.",
                "REC fornisce gamme di connettori a proprio marchio, sourcing tecnico, progettazione custom e supporto per applicazioni esigenti.",
            ),
        ]
        db.session.add(rec)

    d38999 = ConnectorStyle.query.filter_by(slug="mil-dtl-38999").first()
    if d38999 is None:
        d38999 = ConnectorStyle(
            name="MIL-DTL-38999",
            standard_code="MIL-DTL-38999",
            slug="mil-dtl-38999",
            sort_order=20,
        )
        d38999.translations = [
            connector_style_translation(
                "en",
                "MIL-DTL-38999 style connectors",
                "High-reliability circular connectors for military and harsh environment applications.",
                "MIL-DTL-38999 style connectors are used where compact, rugged, high-density circular connector performance is required.",
                "High-reliability circular connector platform\nSeries I, II, and III customization options\nSuitable for harsh environment requirements",
                "Military systems\nAerospace equipment\nMarine and rugged industrial applications",
            ),
            connector_style_translation(
                "it",
                "Connettori stile MIL-DTL-38999",
                "Connettori circolari ad alta affidabilita per applicazioni militari e ambienti severi.",
                "I connettori stile MIL-DTL-38999 sono utilizzati dove servono prestazioni compatte, robuste e ad alta densita.",
                "Piattaforma circolare ad alta affidabilita\nOpzioni custom per Serie I, II e III\nAdatti ad ambienti severi",
                "Sistemi militari\nApparecchiature aerospaziali\nApplicazioni marine e industriali robuste",
            ),
        ]
        db.session.add(d38999)

    product_line = ProductLine.query.filter_by(slug="custom-d38999").first()
    if product_line is None:
        product_line = ProductLine(
            name="Custom D38999",
            slug="custom-d38999",
            manufacturer=rec,
            connector_style=d38999,
            sort_order=40,
        )
        db.session.add(product_line)
    else:
        product_line.manufacturer = rec
        product_line.connector_style = d38999
        product_line.name = "Custom D38999"
        product_line.sort_order = 40

    source_main_en = (
        "REC customised D38999 connectors have been produced to high military standards "
        "for customers globally.\n\n"
        "Examples include double flange receptacles for PCB contacts, single pole high "
        "current connectors using Netsok contacts, RJ45 inserts, jam nut plug variants, "
        "and connectors in marine bronze or stainless steel.\n\n"
        "If the military standard does not cover a requirement, REC can work with the "
        "customer to define and produce a practical custom connector solution."
    )
    source_main_it = (
        "I connettori D38999 custom REC sono prodotti secondo standard militari elevati "
        "per clienti in tutto il mondo.\n\n"
        "Gli esempi includono prese doppia flangia per contatti PCB, connettori unipolari "
        "ad alta corrente con contatti Netsok, inserti RJ45, versioni jam nut plug e "
        "connettori in bronzo marino o acciaio inox.\n\n"
        "Se lo standard militare non copre un requisito specifico, REC puo collaborare "
        "con il cliente per definire e produrre una soluzione custom."
    )

    translations = {translation.language: translation for translation in product_line.translations}
    if "en" not in translations:
        product_line.translations.append(
            product_line_translation(
                "en",
                "D38999 special connectors",
                "REC branded D38999 style connectors with custom inserts, materials, and special configurations.",
                source_main_en,
                "Double flange receptacles for PCB contacts, Series I and III\nSingle pole high current connectors using Netsok contacts, Series III\nRJ45 insert options, Series III\nJam nut plug variants, Series III\nMarine bronze and stainless steel connector options, Series I, II, and III",
                "Custom military connector requirements\nRJ45 and data insert integration\nHigh-current single pole connector applications\nMarine bronze or stainless steel harsh environment applications",
                "Connector style | D38999 special connectors\nCustomization examples | RJ45 insert, Netsok high-current contact, jam nut plug, double flange receptacle\nMaterials | Marine bronze and stainless steel options\nSource | Migration draft from old REC portfolio page",
                "Custom D38999 | RRRJ45 | RJ45 insert example | Yes | MIL-DTL-38999 Series III | https://rec-connectors.com/wp-content/uploads/2020/07/RRRJ45.png\nCustom D38999 | Bronze D38999 | Marine bronze example | Yes | MIL-DTL-38999 | https://rec-connectors.com/wp-content/uploads/2020/08/bronze-d38999.png",
            )
        )
    else:
        translation = translations["en"]
        translation.title = "D38999 special connectors"
        translation.short_description = "REC branded D38999 style connectors with custom inserts, materials, and special configurations."
        translation.main_description = source_main_en
        translation.key_features = "Double flange receptacles for PCB contacts, Series I and III\nSingle pole high current connectors using Netsok contacts, Series III\nRJ45 insert options, Series III\nJam nut plug variants, Series III\nMarine bronze and stainless steel connector options, Series I, II, and III"
        translation.applications = "Custom military connector requirements\nRJ45 and data insert integration\nHigh-current single pole connector applications\nMarine bronze or stainless steel harsh environment applications"
        translation.overview_specs = "Connector style | D38999 special connectors\nCustomization examples | RJ45 insert, Netsok high-current contact, jam nut plug, double flange receptacle\nMaterials | Marine bronze and stainless steel options\nSource | Migration draft from old REC portfolio page"
        translation.shell_styles = "Custom D38999 | RRRJ45 | RJ45 insert example | Yes | MIL-DTL-38999 Series III | https://rec-connectors.com/wp-content/uploads/2020/07/RRRJ45.png\nCustom D38999 | Bronze D38999 | Marine bronze example | Yes | MIL-DTL-38999 | https://rec-connectors.com/wp-content/uploads/2020/08/bronze-d38999.png"
        translation.seo_title = "D38999 special connectors"
        translation.seo_description = translation.short_description

    if "it" not in translations:
        product_line.translations.append(
            product_line_translation(
                "it",
                "Connettori speciali D38999",
                "Connettori stile D38999 a marchio REC con inserti, materiali e configurazioni speciali.",
                source_main_it,
                "Prese doppia flangia per contatti PCB, Serie I e III\nConnettori unipolari alta corrente con contatti Netsok, Serie III\nOpzioni inserto RJ45, Serie III\nVarianti jam nut plug, Serie III\nOpzioni in bronzo marino e acciaio inox, Serie I, II e III",
                "Requisiti custom per connettori militari\nIntegrazione inserti RJ45 e dati\nApplicazioni unipolari ad alta corrente\nApplicazioni severe in bronzo marino o acciaio inox",
                "Tipo connettore | D38999 speciali\nEsempi custom | Inserto RJ45, contatto alta corrente Netsok, jam nut plug, presa doppia flangia\nMateriali | Opzioni bronzo marino e acciaio inox\nFonte | Bozza migrazione dalla vecchia pagina portfolio REC",
                "Custom D38999 | RRRJ45 | Esempio inserto RJ45 | Si | MIL-DTL-38999 Serie III | https://rec-connectors.com/wp-content/uploads/2020/07/RRRJ45.png\nCustom D38999 | Bronze D38999 | Esempio bronzo marino | Si | MIL-DTL-38999 | https://rec-connectors.com/wp-content/uploads/2020/08/bronze-d38999.png",
            )
        )

    db.session.commit()


def manufacturer_translation(language, title, short, main):
    from .models import ManufacturerTranslation

    return ManufacturerTranslation(
        language=language,
        title=title,
        short_description=short,
        main_description=main,
        seo_title=title,
        seo_description=short,
    )


def connector_style_translation(language, title, short, main, features, applications):
    from .models import ConnectorStyleTranslation

    return ConnectorStyleTranslation(
        language=language,
        title=title,
        short_description=short,
        main_description=main,
        key_features=features,
        applications=applications,
        seo_title=title,
        seo_description=short,
    )


def product_line_translation(
    language,
    title,
    short,
    main,
    features,
    applications,
    overview_specs="",
    shell_styles="",
    connector_classes="",
    platings="",
    downloads="",
):
    from .models import ProductLineTranslation

    return ProductLineTranslation(
        language=language,
        title=title,
        short_description=short,
        main_description=main,
        key_features=features,
        applications=applications,
        overview_specs=overview_specs,
        shell_styles=shell_styles,
        connector_classes=connector_classes,
        platings=platings,
        downloads=downloads,
        seo_title=title,
        seo_description=short,
    )


def page_translation(language, title, nav_label, short, main):
    from .models import StandardPageTranslation

    return StandardPageTranslation(
        language=language,
        title=title,
        nav_label=nav_label,
        short_description=short,
        main_description=main,
        seo_title=title,
        seo_description=short,
    )
