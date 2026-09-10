"""Brand-neutral content based on REC's supplied Hermetic product photographs.

Filenames identify M12, 26482 and D38999 styles, not qualification or ratings.
Unlabelled photographs are described by their visible format only.
"""

from .models import ProductLine, ProductLineTranslation, db


HERMETIC_SLUG = "hermetic-connectors"
IMAGE_ROOT = "images/products/Hermetic/"

# Keep the source image mapping shared by both languages.
FORMAT_IMAGES = (
    "d38999 3.jpg",
    "26482 2.jpg",
    "M12.jpg",
    "IMG_3414_副本.jpg",
    "604.032.jpg",
    "d38999 2.jpg",
)

HERMETIC_CONTENT = {
    "en": {
        "title": "Hermetic connectors",
        "short_description": "Hermetic connectors and electrical feedthroughs available through REC. Explore circular, rectangular and mixed-contact options for your next project.",
        "main_description": "REC supplies hermetic connectors in M12, 26482-style and D38999-style formats, alongside circular and rectangular feedthrough headers. The examples below show a selection of the configurations available.\n\nShare your connector reference or drawing with our team. We can help establish the required interface, contact arrangement and mounting details, and confirm the specification and availability for your application.",
        "key_features": "M12, 26482-style and D38999-style formats\nCircular and rectangular feedthrough headers\nDifferent shell styles and contact arrangements\nMixed-contact configurations",
        "seo_title": "Hermetic connectors and feedthroughs | REC Connectors",
        "seo_description": "Hermetic connectors available through REC: M12, 26482-style, D38999-style and electrical feedthroughs. Explore the range and discuss your requirements.",
        "formats": (
            ("D38999-style connectors", "Circular receptacles with a square mounting flange. The examples show the mating face and rear contact terminations."),
            ("26482-style connectors", "Flange-mounted circular receptacles, shown here with a four-contact arrangement and rear solder terminations."),
            ("M12 connectors", "Compact circular connectors in threaded housings. The example shows a two-contact configuration from the M12 range."),
            ("Circular feedthrough headers", "Round headers with individual contact pins for integration into an equipment housing or assembly."),
            ("Rectangular feedthrough headers", "A low-profile rectangular format with multiple rows of contacts, offering an alternative to circular layouts."),
            ("Mixed-contact configurations", "Different contact sizes combined within one circular interface. Share your required contact arrangement with REC."),
        ),
    },
    "it": {
        "title": "Connettori ermetici",
        "short_description": "Connettori ermetici e passanti elettrici disponibili tramite REC. Scopri le soluzioni circolari, rettangolari e a contatti misti per il tuo prossimo progetto.",
        "main_description": "REC fornisce connettori ermetici nei formati M12, tipo 26482 e tipo D38999, oltre a passanti elettrici circolari e rettangolari. Gli esempi qui sotto mostrano una selezione delle configurazioni disponibili.\n\nInvia al nostro team il riferimento del connettore o un disegno. Possiamo aiutarti a definire l'interfaccia, la disposizione dei contatti e i dettagli di montaggio, e a confermare le specifiche e la disponibilità per la tua applicazione.",
        "key_features": "Formati M12, tipo 26482 e tipo D38999\nPassanti elettrici circolari e rettangolari\nDiversi shell style e disposizioni dei contatti\nConfigurazioni a contatti misti",
        "seo_title": "Connettori ermetici e passanti elettrici | REC Connectors",
        "seo_description": "Connettori ermetici disponibili tramite REC: M12, tipo 26482, tipo D38999 e passanti elettrici. Scopri la gamma e parlaci delle tue esigenze.",
        "formats": (
            ("Connettori tipo D38999", "Prese circolari con flangia di montaggio quadrata. Gli esempi mostrano il lato di accoppiamento e le terminazioni posteriori dei contatti."),
            ("Connettori tipo 26482", "Prese circolari con montaggio a flangia, qui illustrate con una disposizione a quattro contatti e terminazioni posteriori a saldare."),
            ("Connettori M12", "Connettori circolari compatti con corpo filettato. L'esempio mostra una configurazione a due contatti della gamma M12."),
            ("Passanti elettrici circolari", "Passanti circolari con pin di contatto individuali, da integrare nell'involucro di un'apparecchiatura o in un assieme."),
            ("Passanti elettrici rettangolari", "Formato rettangolare a basso profilo con più file di contatti, come alternativa alle disposizioni circolari."),
            ("Configurazioni a contatti misti", "Contatti di dimensioni diverse combinati in un'unica interfaccia circolare. Condividi con REC la disposizione dei contatti richiesta."),
        ),
    },
}


def ensure_hermetic_content():
    """Create the range once, preserving any subsequent staff edits."""
    series = ProductLine.query.filter_by(slug=HERMETIC_SLUG).first()
    if series is not None:
        return series

    series = ProductLine(
        name="Hermetic connectors",
        slug=HERMETIC_SLUG,
        manufacturer_id=None,
        preview_image_path=IMAGE_ROOT + "d38999 3.jpg",
        hero_image_path=IMAGE_ROOT + "26482 1.jpg",
        public_enabled=True,
        show_in_list=True,
        sort_order=100,
    )
    db.session.add(series)
    for language, content in HERMETIC_CONTENT.items():
        values = {key: value for key, value in content.items() if key != "formats"}
        values["feature_sections"] = "\n".join(
            f"{heading} | {body} | {IMAGE_ROOT}{filename}"
            for (heading, body), filename in zip(content["formats"], FORMAT_IMAGES, strict=True)
        )
        series.translations.append(ProductLineTranslation(language=language, **values))
    return series
