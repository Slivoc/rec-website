"""One-time copy updates for unchanged REC starter fields."""

from .models import (
    ConnectorStyle, HomePageTranslation, Manufacturer, ProductLine,
    RecBrandedProductsPageTranslation,
)


def replace_default(row, field, original, replacement):
    if getattr(row, field) == original:
        setattr(row, field, replacement)


def update_seo_copy():
    for row in HomePageTranslation.query.all():
        if row.language == "en":
            replace_default(row, "seo_title", "REC Connectors",
                            "Industrial and aerospace connectors | REC Connectors")
            replace_default(
                row, "seo_description",
                "Specialist connector supply, REC branded connector ranges, custom design, harnessing, and global manufacturer partnerships.",
                "Find connectors for industrial, aerospace, defence and rail applications. Search by part number or explore REC series, cable harnesses and custom designs.",
            )
        elif row.language == "it":
            replace_default(row, "seo_title", "REC Connectors",
                            "Connettori industriali e aerospaziali | REC Connectors")
            replace_default(
                row, "seo_description",
                "Fornitura specialistica di connettori, gamme a marchio REC, progettazione custom, cablaggi e partnership globali.",
                "Trova connettori per industria, aerospazio, difesa e ferrovie. Cerca per codice o scopri le serie REC, i cablaggi e le soluzioni su misura.",
            )
            replace_default(
                row, "capabilities_intro",
                "La vecchia homepage evidenziava connettori a marchio REC, lavori custom, partnership e cablaggi. Ora sono schede homepage modificabili.",
                "Progettiamo connettori e cablaggi su misura. Alle serie a marchio REC affianchiamo le gamme dei nostri partner internazionali per aiutarti a scegliere il connettore adatto alla tua applicazione.",
            )

    for row in RecBrandedProductsPageTranslation.query.all():
        if row.language == "en":
            replace_default(row, "seo_title", "REC branded products",
                            "REC circular connectors and specialist product ranges")
            replace_default(
                row, "seo_description",
                "REC branded connector ranges including circular connector series and specialist connector products.",
                "Compare REC RMS, RB and RPT circular connectors. Check mating styles, mounting options and contact arrangements across REC product ranges.",
            )
            replace_default(
                row, "main_description",
                "REC branded connector ranges give customers a controlled alternative for demanding applications where quality, technical support, and practical availability matter.\n\n"
                "This page is editable in the admin panel and is connected to real series records, so REC can choose which ranges appear here without duplicating catalogue data.",
                "For a replacement circular connector, start with the marking on the shell and check how the two halves mate. The RMS series uses a threaded coupling, RB uses a reverse bayonet and RPT uses a miniature bayonet.\n\n"
                "Check the contact layout and the mounting position before selecting a plug or receptacle. A photograph of the mating face and a part number can help the REC team identify a match.",
            )
            for original in (
                "Selected REC series are shown from the structured series records. As the catalogue grows, these cards can link through to richer product, series, and part-number data.",
                "Selected REC series are shown from structured series records. As the catalogue grows, these cards can link through to richer technical and part-number data.",
            ):
                replace_default(row, "product_lines_intro", original,
                                "Select a range to compare shell styles, contact layouts and termination options.")
        elif row.language == "it":
            replace_default(row, "seo_title", "Prodotti a marchio REC",
                            "Connettori circolari e gamme speciali a marchio REC")
            replace_default(
                row, "seo_description",
                "Gamme di connettori a marchio REC, incluse serie circolari e prodotti specialistici.",
                "Confronta i connettori circolari REC RMS, RB e RPT. Verifica i tipi di accoppiamento, le opzioni di montaggio e le disposizioni dei contatti.",
            )
            replace_default(
                row, "short_description",
                "Gamme di connettori prodotte con il marchio REC per qualita controllata, disponibilita e valore.",
                "Scopri i connettori a marchio REC e confronta le caratteristiche delle diverse serie.",
            )
            replace_default(
                row, "main_description",
                "Le gamme di connettori a marchio REC offrono ai clienti un'alternativa controllata per applicazioni esigenti dove contano qualita, supporto tecnico e disponibilita pratica.\n\n"
                "Questa pagina e modificabile nel pannello admin ed e collegata alle vere schede serie, cosi REC puo scegliere quali gamme mostrare senza duplicare i dati catalogo.",
                "Per sostituire un connettore circolare, parti dalla sigla sul guscio e controlla il tipo di accoppiamento. La serie RMS ha un innesto filettato, la RB a baionetta inversa e la RPT a baionetta miniaturizzata.\n\n"
                "Prima di scegliere la spina o la presa, verifica la disposizione dei contatti e la posizione di montaggio. Una foto del lato di accoppiamento e il codice parte possono aiutare il team REC a identificare il connettore.",
            )
            for original in (
                "Le serie REC selezionate sono mostrate dai record strutturati. Con la crescita del catalogo, queste schede potranno collegarsi a dati piu completi su prodotti, serie e codici parte.",
                "Le serie REC selezionate sono mostrate dai record strutturati. Con la crescita del catalogo, queste schede potranno collegarsi a dati tecnici e codici parte piu completi.",
            ):
                replace_default(row, "product_lines_intro", original,
                                "Scegli una serie per confrontare i tipi di guscio, le disposizioni dei contatti e le terminazioni.")

    titles = (
        (Manufacturer, "rec-connectors", "REC Connectors",
         "REC connector series and technical support", "Serie di connettori REC e supporto tecnico"),
        (Manufacturer, "carlisle", "Carlisle Interconnect Technologies | REC Connectors",
         "Carlisle RF connectors and cable assemblies", "Connettori RF e cavi assemblati Carlisle"),
        (ProductLine, "ae40", "Air Electro AE40 | REC Connectors",
         "Air Electro AE40 circular connectors", "Connettori circolari Air Electro AE40"),
        (ProductLine, "esc10-ye", "SEALTRON ESC 10 YE | REC Connectors",
         "SEALTRON ESC 10 YE hermetic receptacles", "Prese ermetiche SEALTRON ESC 10 YE"),
    )
    for model, slug, original, en, it in titles:
        item = model.query.filter_by(slug=slug).first()
        if item:
            for row in item.translations:
                replace_default(row, "seo_title", original, (en if row.language == "en" else it) + " | REC Connectors")

    for style in ConnectorStyle.query.all():
        for row in style.translations:
            for code in ("MIL-C-5015", "MIL-DTL-38999", "JIS-C-5432", "Micro-D", "Nano-D", "D-Sub"):
                title = f"{code} connectors" if row.language == "en" else f"Connettori {code}"
                replace_default(row, "seo_title", code + " | REC Connectors", title + " | REC Connectors")
