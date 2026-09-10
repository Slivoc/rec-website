from sqlalchemy import func, select, update

from .catalogue import normalize_manufacturer_name
from .models import (
    ConnectorStyle,
    ConnectorStyleTranslation,
    HomePageTranslation,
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
    return messages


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
