from urllib.parse import unquote

from sqlalchemy import func, select, update

from .catalogue import normalize_manufacturer_name
from .models import (
    ConnectorStyle,
    ConnectorStyleTranslation,
    HomePageTranslation,
    Industry,
    Manufacturer,
    ManufacturerAlias,
    ManufacturerTranslation,
    Part,
    PartAttribute,
    ProductLine,
    ProductLineTranslation,
    RecBrandedProductsPageTranslation,
    SchemaMigration,
    Series,
    db,
)


MANUFACTURER_BACKFILL_VERSION = "20260815_01_manufacturer_backfill"
SERIES_CONSOLIDATION_VERSION = "20260815_02_series_consolidation"
RPT_CONTENT_VERSION = "20260816_01_rpt_series_content"
REMAINING_SOURCE_CONTENT_VERSION = "20260816_02_remaining_source_pages"
RB_CONTENT_VERSION = "20260816_03_rb_series_content"
WEIPU_CONTENT_VERSION = "20260816_04_weipu_manufacturer_content"
WEIPU_SERIES_CONTENT_VERSION = "20260816_05_weipu_series_content"
WEIPU_RANGE_REFRESH_VERSION = "20260816_06_weipu_range_refresh"
DDK_SERIES_CONTENT_VERSION = "20260816_07_ddk_series_content"
HERMETIC_CONTENT_VERSION = "20260910_01_hermetic_connectors"
MANUFACTURER_PAGES_VERSION = "20261219_01_manufacturer_pages"
CONNECTOR_STYLE_PAGES_VERSION = "20261219_02_connector_style_pages"
LEGACY_PORTFOLIO_VERSION = "20261219_03_legacy_portfolio"
RMS_PHOTOS_VERSION = "20261219_04_rms_photos"
RPT_BADGES_VERSION = "20261219_05_rpt_badges"
RMS_SHELL_PHOTOS_VERSION = "20261219_06_rms_shell_photos"
SERIES_BADGES_VERSION = "20261219_07_series_badges"
CHOOSER_CONTENT_VERSION = "20261219_08_chooser_content"
SERIES_PHOTO_REPLACEMENTS_VERSION = "20261219_09_series_photo_replacements"
SEO_COPY_VERSION = "20261219_10_seo_copy"


def apply_pending_migrations():
    applied = {
        version
        for (version,) in db.session.query(SchemaMigration.version).all()
    }
    messages = []
    if MANUFACTURER_BACKFILL_VERSION not in applied:
        messages.extend(migrate_manufacturer_relationships())
        db.session.add(SchemaMigration(version=MANUFACTURER_BACKFILL_VERSION))
    if SERIES_CONSOLIDATION_VERSION not in applied:
        messages.extend(migrate_series_relationships())
        db.session.add(SchemaMigration(version=SERIES_CONSOLIDATION_VERSION))
    if RPT_CONTENT_VERSION not in applied:
        from .rpt_content import apply_rpt_series_content

        apply_rpt_series_content()
        messages.append("RPT Series content: structured bilingual page populated.")
        db.session.add(SchemaMigration(version=RPT_CONTENT_VERSION))
    if REMAINING_SOURCE_CONTENT_VERSION not in applied:
        from .remaining_source_content import apply_remaining_source_page_content

        series_count, _backshells = apply_remaining_source_page_content()
        messages.append(
            f"Source pages: {series_count} REC Series pages and the Backshells page populated."
        )
        db.session.add(SchemaMigration(version=REMAINING_SOURCE_CONTENT_VERSION))
    if RB_CONTENT_VERSION not in applied:
        from .rb_content import apply_rb_series_content

        apply_rb_series_content()
        messages.append("RB Series content: structured bilingual page populated.")
        db.session.add(SchemaMigration(version=RB_CONTENT_VERSION))
    if WEIPU_CONTENT_VERSION not in applied:
        from .weipu_content import apply_weipu_manufacturer_content

        apply_weipu_manufacturer_content()
        messages.append("Weipu manufacturer content: bilingual page populated.")
        db.session.add(SchemaMigration(version=WEIPU_CONTENT_VERSION))
    if WEIPU_SERIES_CONTENT_VERSION not in applied:
        from .weipu_series_content import apply_weipu_series_content

        series = apply_weipu_series_content()
        messages.append(f"Weipu Series content: {len(series)} bilingual pages populated.")
        db.session.add(SchemaMigration(version=WEIPU_SERIES_CONTENT_VERSION))
    if WEIPU_RANGE_REFRESH_VERSION not in applied:
        from .weipu_content import apply_weipu_manufacturer_content
        from .weipu_series_content import apply_weipu_series_content

        apply_weipu_manufacturer_content()
        apply_weipu_series_content()
        messages.append("Weipu range: manufacturer summary refreshed for five Series.")
        db.session.add(SchemaMigration(version=WEIPU_RANGE_REFRESH_VERSION))
    if DDK_SERIES_CONTENT_VERSION not in applied:
        from .ddk_series_content import apply_ddk_series_content

        series = apply_ddk_series_content()
        messages.append(f"DDK Series content: {len(series)} bilingual pages populated.")
        db.session.add(SchemaMigration(version=DDK_SERIES_CONTENT_VERSION))
    if HERMETIC_CONTENT_VERSION not in applied:
        from .hermetic_content import ensure_hermetic_content

        ensure_hermetic_content()
        messages.append("Hermetic connectors: brand-neutral bilingual page created.")
        db.session.add(SchemaMigration(version=HERMETIC_CONTENT_VERSION))
    if MANUFACTURER_PAGES_VERSION not in applied:
        from .manufacturer_content import ensure_manufacturer_pages

        pages = ensure_manufacturer_pages()
        messages.append(f"Manufacturers: {len(pages)} bilingual profiles checked.")
        db.session.add(SchemaMigration(version=MANUFACTURER_PAGES_VERSION))
    if CONNECTOR_STYLE_PAGES_VERSION not in applied:
        from .connector_style_content import ensure_connector_style_pages

        styles = ensure_connector_style_pages()
        messages.append(f"Connector styles: {len(styles)} bilingual profiles checked.")
        db.session.add(SchemaMigration(version=CONNECTOR_STYLE_PAGES_VERSION))
    if LEGACY_PORTFOLIO_VERSION not in applied:
        from .legacy_portfolio import add_portfolio_pages

        add_portfolio_pages()
        messages.append("REC portfolio: added missing connector styles and series.")
        db.session.add(SchemaMigration(version=LEGACY_PORTFOLIO_VERSION))
    if RMS_PHOTOS_VERSION not in applied:
        migrate_rms_photos()
        migrate_industry_icons()
        messages.append("RMS: switched demo images to local product photographs.")
        db.session.add(SchemaMigration(version=RMS_PHOTOS_VERSION))
    if RPT_BADGES_VERSION not in applied:
        from .rpt_content import add_rpt_industry_badges

        add_rpt_industry_badges()
        messages.append("RPT 26482: added bilingual industry badges.")
        db.session.add(SchemaMigration(version=RPT_BADGES_VERSION))
    if RMS_SHELL_PHOTOS_VERSION not in applied:
        restore_rms_shell_photos()
        messages.append("RMS: restored original shell style thumbnails.")
        db.session.add(SchemaMigration(version=RMS_SHELL_PHOTOS_VERSION))
    if SERIES_BADGES_VERSION not in applied:
        from .series_badges import add_series_badges

        add_series_badges()
        messages.append("Series: added bilingual application badges.")
        db.session.add(SchemaMigration(version=SERIES_BADGES_VERSION))
    if CHOOSER_CONTENT_VERSION not in applied:
        from .chooser_content import complete_chooser

        totals = complete_chooser()
        messages.append(f"Connector chooser: added {sum(totals.values())} missing attributes.")
        db.session.add(SchemaMigration(version=CHOOSER_CONTENT_VERSION))
    if SERIES_PHOTO_REPLACEMENTS_VERSION not in applied:
        replace_retired_series_photos()
        messages.append("Series: replaced or removed retired RB, RMS and RPT photographs.")
        db.session.add(SchemaMigration(version=SERIES_PHOTO_REPLACEMENTS_VERSION))
    if SEO_COPY_VERSION not in applied:
        from .seo_content import update_seo_copy

        update_seo_copy()
        messages.append("SEO: updated bilingual starter titles and descriptions.")
        db.session.add(SchemaMigration(version=SEO_COPY_VERSION))
    return messages


def replace_retired_series_photos():
    """Update only known image paths, retaining staff copy and custom photographs."""
    root = "images/products/"
    replacements = {}
    for code in ("rb3100", "rb3101", "rb3102", "rb3106", "rb3107", "rb3108"):
        photo = "" if code in ("rb3100", "rb3107") else f"{root}RB/enhanced/{code}.webp"
        replacements[f"rb/removed bg/{code}-removebg-preview.png"] = photo
        replacements[f"rb/150x150/{code}.png"] = photo
        replacements[f"rb/new squared/{code}.jpg"] = photo
    for code in ("rpt11", "rpt17", "rpt18"):
        photo = "" if code == "rpt18" else f"{root}RPT/New RPT/Mauro first attempt/{code.upper()}.png"
        replacements[f"rpt/{code}.png"] = photo
        replacements[f"rpt/jpg/{code}.jpg"] = photo
    for code in ("rms3100", "rms3101"):
        photo = "" if code == "rms3100" else root + "RMS/New squared/RMS3101 b.png"
        replacements[f"rms/{code}.png"] = photo
        replacements[f"rms/{code}-removebg-preview.png"] = photo

    def replacement(path):
        normalized = unquote(path).replace("\\", "/").lower().lstrip("/")
        key = normalized.removeprefix("assets/").removeprefix(root)
        return replacements.get(key, path)

    for series in ProductLine.query.all():
        series.preview_image_path = replacement(series.preview_image_path)
        series.hero_image_path = replacement(series.hero_image_path)
        for translation in series.translations:
            lines = translation.shell_styles.split("\n")
            for index, line in enumerate(lines):
                if line.count("|") != 5:
                    continue
                fields, _, path = line.rpartition("|")
                photo = replacement(path.strip())
                if photo != path.strip():
                    lines[index] = fields + "|" + (" " + photo if photo else "")
            translation.shell_styles = "\n".join(lines)


def migrate_rms_photos():
    """Retire the demo banner and known legacy thumbnails, leaving staff edits intact."""
    rms = ProductLine.query.filter_by(slug="rec-rms").first()
    if rms is None:
        return
    if rms.hero_image_path in {
        "images/products/RMS/demo/rms-hero-background.png",
        "images/products/RMS/demo/rms-hero-composite.png",
        "images/products/RMS/demo/rms-hero-updated-background.png",
    }:
        rms.hero_image_path = ""

    uploads = "https://rec-connectors.com/wp-content/uploads/2020/07/"
    photos = {
        uploads + "RMS3106-b-150x150.png": "RMS featured.png",
        uploads + "RMS18-a-150x150.png": "RMS_3108-removebg-preview (1).png",
        "/assets/images/products/RMS/New%20squared/RMS3100%20AI%20generated.png": "RMS3100-removebg-preview.png",
        uploads + "RMS3101-b-150x150.png": "RMS3101-removebg-preview.png",
        uploads + "RS3102-b-150x150.png": "RMS3102.png",
    }
    for translation in rms.translations:
        for old_path, filename in photos.items():
            translation.shell_styles = translation.shell_styles.replace(
                old_path, "images/products/RMS/" + filename
            )


def restore_rms_shell_photos():
    """Only replace the default RMS card images, preserving custom photos and copy."""
    rms = ProductLine.query.filter_by(slug="rec-rms").first()
    if rms is None:
        return
    root = "images/products/RMS/"
    originals = {
        root + "RMS featured.png": "RMS3106 b.png",
        root + "RMS_3108-removebg-preview (1).png": "RMS18 a.png",
        root + "RMS3101-removebg-preview.png": "RMS3101 b.png",
        root + "RMS3102.png": "RS3102 b.png",
    }
    for translation in rms.translations:
        lines = translation.shell_styles.split("\n")
        for index, line in enumerate(lines):
            photo = line.rsplit("|", 1)[-1].strip()
            if line.count("|") == 5 and photo in originals:
                lines[index] = line.replace(photo, root + "New squared/" + originals[photo])
        translation.shell_styles = "\n".join(lines)


def migrate_industry_icons():
    demo = "images/products/RMS/demo/"
    old_icons = {
        "defence": demo + "industry-defence-transparent.png",
        "industrial-equipment": demo + "industry-industrial-transparent.png",
        "power-systems": demo + "industry-power-transparent.png",
        "harsh-environments": demo + "industry-harsh-transparent.png",
        "rail": "images/industries/rail.png",
        "welding": "images/industries/welding.png",
    }
    for industry in Industry.query.filter(Industry.slug.in_(old_icons)).all():
        if industry.icon_path == old_icons[industry.slug]:
            industry.icon_path = f"images/industries/outline/{industry.slug}.svg"


def migrate_series_relationships():
    manufacturers = {
        manufacturer.name: manufacturer
        for manufacturer in Manufacturer.query.all()
    }
    connector_styles = {
        style.name.casefold(): style
        for style in ConnectorStyle.query.all()
    }
    connector_styles["jis-c-5432"] = ensure_connector_style(
        "JIS-C-5432",
        "jis-c-5432",
    )

    mapping = {
        "JM": ("jm", "DDK/Fujikura", "jis-c-5432"),
        "RB": ("rb", "REC Connectors", "mil-c-5015"),
        "RMS": ("rec-rms", "REC Connectors", "mil-c-5015"),
        "RPT": ("rpt", "REC Connectors", "26482 series 1"),
        "SP": ("sp", "Weipu", None),
        "SY": ("sy", "Weipu", None),
        "WA22": ("wa22", "Weipu", None),
    }
    canonical_by_source_name = {}
    created_count = 0
    for legacy in Series.query.order_by(Series.id.asc()).all():
        canonical_slug, manufacturer_name, connector_style_name = mapping.get(
            legacy.name.upper(),
            (legacy.slug, None, None),
        )
        canonical = ProductLine.query.filter_by(slug=canonical_slug).first()
        if canonical is None:
            canonical = ProductLine(
                name=legacy.name,
                slug=canonical_slug,
                public_enabled=legacy.public_enabled,
                show_in_list=legacy.show_in_list,
                sort_order=legacy.sort_order,
            )
            db.session.add(canonical)
            db.session.flush()
            created_count += 1
        if manufacturer_name:
            canonical.manufacturer = manufacturers[manufacturer_name]
        if connector_style_name:
            canonical.connector_style = connector_styles.get(
                connector_style_name.casefold()
            )
        copy_legacy_series_translations(legacy, canonical)
        legacy.product_line = canonical
        canonical_by_source_name[legacy.name.upper()] = canonical

    custom_d38999 = ProductLine.query.filter_by(slug="custom-d38999").first()
    if custom_d38999:
        custom_d38999.manufacturer = manufacturers["REC Connectors"]

    db.session.flush()
    part_updates = 0
    for source_name, canonical in canonical_by_source_name.items():
        matching_part_ids = select(PartAttribute.part_id).where(
            PartAttribute.attribute_key == "series",
            func.upper(func.trim(PartAttribute.raw_value)) == source_name,
        )
        result = db.session.execute(
            update(Part)
            .where(
                Part.product_line_id.is_(None),
                Part.id.in_(matching_part_ids),
            )
            .values(product_line_id=canonical.id)
        )
        part_updates += result.rowcount or 0

    update_series_wording()
    unresolved = Part.query.filter(Part.product_line_id.is_(None)).count()
    return [
        f"Series consolidation: {created_count} canonical series created.",
        f"Series consolidation: {part_updates} parts linked to canonical series.",
        f"Series consolidation: {unresolved} parts remain without a series.",
    ]


def ensure_connector_style(name, slug):
    style = ConnectorStyle.query.filter(
        func.lower(ConnectorStyle.name) == name.lower()
    ).first()
    if style is None:
        style = ConnectorStyle(
            name=name,
            standard_code=name,
            slug=slug,
            public_enabled=True,
            show_in_list=True,
            sort_order=100,
        )
        style.translations.extend(
            [
                ConnectorStyleTranslation(language="en", title=name),
                ConnectorStyleTranslation(language="it", title=name),
            ]
        )
        db.session.add(style)
        db.session.flush()
    return style


def copy_legacy_series_translations(legacy, canonical):
    existing = {
        translation.language: translation
        for translation in canonical.translations
    }
    for source in legacy.translations:
        target = existing.get(source.language)
        if target is None:
            target = ProductLineTranslation(
                language=source.language,
                product_line=canonical,
            )
            db.session.add(target)
            existing[source.language] = target
        if not target.title:
            target.title = source.title
        if not target.short_description:
            target.short_description = source.short_description
        if not target.main_description:
            target.main_description = source.main_description
        if not target.key_features:
            target.key_features = source.key_features
        if not target.applications:
            target.applications = source.applications
        if not target.seo_title:
            target.seo_title = source.seo_title
        if not target.seo_description:
            target.seo_description = source.seo_description


def update_series_wording():
    for translation in HomePageTranslation.query.all():
        if translation.primary_button_label == "Product lines":
            translation.primary_button_label = "Series"
        elif translation.primary_button_label == "Linee prodotto":
            translation.primary_button_label = "Serie"

    replacements = {
        "en": (
            ("REC product lines", "REC series"),
            ("product line records", "series records"),
            ("product lines", "series"),
        ),
        "it": (
            ("Linee prodotto REC", "Serie REC"),
            ("linee prodotto REC", "serie REC"),
            ("schede linea prodotto", "schede serie"),
            ("linee prodotto", "serie"),
        ),
    }
    for translation in RecBrandedProductsPageTranslation.query.all():
        fields = (
            "product_lines_heading",
            "product_lines_intro",
            "main_description",
        )
        for field_name in fields:
            value = getattr(translation, field_name)
            for old, new in replacements.get(translation.language, ()):
                value = value.replace(old, new)
            setattr(translation, field_name, value)


def migrate_manufacturer_relationships():
    rec = required_manufacturer("REC Connectors")
    ddk = required_manufacturer("DDK/Fujikura")
    weipu = ensure_weipu_manufacturer()

    aliases = (
        ("REC", rec),
        ("REC Connectors", rec),
        ("DDK", ddk),
        ("DDK/Fujikura", ddk),
        ("Weipu", weipu),
    )
    for source_name, manufacturer in aliases:
        ensure_manufacturer_alias(source_name, manufacturer)
    db.session.flush()

    direct_updates = 0
    for source_name, manufacturer in aliases:
        if source_name in {"REC Connectors", "DDK/Fujikura"}:
            continue
        matching_part_ids = select(PartAttribute.part_id).where(
            PartAttribute.attribute_key == "manufacturer",
            func.lower(func.trim(PartAttribute.raw_value)) == source_name.lower(),
        )
        result = db.session.execute(
            update(Part)
            .where(
                Part.manufacturer_id.is_(None),
                Part.id.in_(matching_part_ids),
            )
            .values(manufacturer_id=manufacturer.id)
        )
        direct_updates += result.rowcount or 0

    rms_part_ids = select(PartAttribute.part_id).where(
        PartAttribute.attribute_key == "series",
        func.upper(func.trim(PartAttribute.raw_value)) == "RMS",
    )
    result = db.session.execute(
        update(Part)
        .where(
            Part.manufacturer_id.is_(None),
            Part.id.in_(rms_part_ids),
        )
        .values(manufacturer_id=rec.id)
    )
    inferred_updates = result.rowcount or 0
    unresolved = Part.query.filter(Part.manufacturer_id.is_(None)).count()
    return [
        f"Manufacturer relationships: {direct_updates} linked from source names.",
        f"Manufacturer relationships: {inferred_updates} REC links inferred from RMS.",
        f"Manufacturer relationships: {unresolved} parts remain unresolved for review.",
    ]


def required_manufacturer(name):
    manufacturer = Manufacturer.query.filter_by(name=name).first()
    if manufacturer is None:
        raise RuntimeError(f"Required manufacturer is missing: {name}")
    return manufacturer


def ensure_weipu_manufacturer():
    manufacturer = Manufacturer.query.filter(
        func.lower(Manufacturer.name) == "weipu"
    ).first()
    if manufacturer is None:
        manufacturer = Manufacturer(
            name="Weipu",
            slug="weipu",
            logo_path="images/manufacturers/squared/weipu.png",
            public_enabled=True,
            show_in_list=True,
            sort_order=100,
        )
        manufacturer.translations.extend(
            [
                ManufacturerTranslation(language="en", title="Weipu"),
                ManufacturerTranslation(language="it", title="Weipu"),
            ]
        )
        db.session.add(manufacturer)
        db.session.flush()
    return manufacturer


def ensure_manufacturer_alias(source_name, manufacturer):
    normalized_name = normalize_manufacturer_name(source_name)
    alias = ManufacturerAlias.query.filter_by(
        normalized_name=normalized_name
    ).first()
    if alias is None:
        alias = ManufacturerAlias(
            source_name=source_name,
            normalized_name=normalized_name,
            manufacturer=manufacturer,
        )
        db.session.add(alias)
    elif alias.manufacturer_id != manufacturer.id:
        raise RuntimeError(
            f"Manufacturer alias {source_name!r} is already assigned to another record."
        )
    return alias
