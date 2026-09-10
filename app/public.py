from pathlib import Path

from flask import Blueprint, abort, current_app, redirect, render_template, request, send_from_directory, url_for
from sqlalchemy.orm import joinedload

from .content import PUBLIC_SECTIONS, SUPPORTED_LANGUAGES, UI_TEXT
from .hermetic_content import HERMETIC_SLUG
from .models import (
    ConnectorStyle,
    HomePage,
    Manufacturer,
    Part,
    PartAttribute,
    ProductLine,
    QualityPage,
    RecBrandedProductsPage,
    StandardPage,
    TeamPage,
)

public_bp = Blueprint("public", __name__)


@public_bp.app_context_processor
def inject_public_context():
    return {
        "sections": PUBLIC_SECTIONS,
        "ui": UI_TEXT,
        "navigation_pages": navigation_pages,
        "pipe_rows": pipe_rows,
        "public_media_url": public_media_url,
        "quality_page": quality_page,
        "rec_branded_products_page": rec_branded_products_page,
        "team_page": team_page,
        "structured_lines": structured_lines,
        "url_for_section": url_for_section,
        "url_for_connector_chooser": url_for_connector_chooser,
        "url_for_part": url_for_part,
        "url_for_quality": url_for_quality,
        "url_for_rec_branded_products": url_for_rec_branded_products,
        "url_for_team": url_for_team,
    }


@public_bp.route("/")
def root():
    return redirect(url_for("public.home", language="en"))


@public_bp.route("/<language>")
def home(language):
    language = require_language(language)
    homepage = HomePage.query.first()
    homepage_translation = homepage.translation(language) if homepage else None
    return render_template(
        "home.html",
        language=language,
        title=homepage_translation.seo_title if homepage_translation else UI_TEXT[language]["home_title"],
        meta_description=homepage_translation.seo_description if homepage_translation else UI_TEXT[language]["home_intro"],
        alternate_url=url_for("public.home", language=other_language(language)),
        homepage=homepage,
        homepage_translation=homepage_translation,
    )


@public_bp.route("/<language>/manufacturers")
@public_bp.route("/<language>/produttori")
def manufacturer_list(language):
    return render_content_list(language, "manufacturers", Manufacturer)


@public_bp.route("/<language>/manufacturers/<slug>")
@public_bp.route("/<language>/produttori/<slug>")
def manufacturer_detail(language, slug):
    return render_content_detail(language, "manufacturers", Manufacturer, slug)


@public_bp.route("/<language>/product-lines")
@public_bp.route("/<language>/linee-prodotto")
def product_line_list(language):
    language = require_language(language)
    return redirect(url_for_section("series", language), code=301)


@public_bp.route("/<language>/product-lines/<slug>")
@public_bp.route("/<language>/linee-prodotto/<slug>")
def product_line_detail(language, slug):
    language = require_language(language)
    return redirect(url_for_section("series", language, slug), code=301)


@public_bp.route("/<language>/connector-styles")
@public_bp.route("/<language>/tipi-connettori")
def connector_style_list(language):
    return render_content_list(language, "connector_styles", ConnectorStyle)


@public_bp.route("/<language>/connector-styles/<slug>")
@public_bp.route("/<language>/tipi-connettori/<slug>")
def connector_style_detail(language, slug):
    return render_content_detail(language, "connector_styles", ConnectorStyle, slug)


@public_bp.route("/<language>/series")
@public_bp.route("/<language>/serie")
def series_list(language):
    return render_content_list(language, "series", ProductLine)


@public_bp.route("/<language>/series/<slug>")
@public_bp.route("/<language>/serie/<slug>")
def series_detail(language, slug):
    language = require_language(language)
    if slug == "rms":
        return redirect(url_for_section("series", language, "rec-rms"), code=301)
    return render_content_detail(language, "series", ProductLine, slug)


@public_bp.route("/<language>/connector-chooser")
@public_bp.route("/<language>/selettore-connettori")
def connector_chooser(language):
    language = require_language(language)
    selected_filters = {
        key: request.args.get(key, "").strip()
        for key, _labels in CONNECTOR_CHOOSER_FILTERS
    }
    search = request.args.get("q", "").strip()
    active_filters = {
        key: value for key, value in selected_filters.items() if value
    }

    query = Part.query.filter_by(public_enabled=True)
    if search:
        normalized_search = normalize_part_number(search)
        query = query.filter(
            db_or(
                Part.display_part_number.ilike(f"%{search}%"),
                Part.normalized_part_number.ilike(f"%{normalized_search}%"),
                Part.item_code.ilike(f"%{search}%"),
            )
        )
    for key, value in active_filters.items():
        query = query.filter(
            Part.attributes.any(
                attribute_key=key,
                raw_value=value,
            )
        )

    parts = query.order_by(Part.display_part_number.asc()).limit(200).all()
    filter_options = connector_filter_options()
    result_attributes = part_attribute_maps(parts)
    result_count = query.count()
    labels = CONNECTOR_CHOOSER_TEXT[language]

    return render_template(
        "connector_chooser.html",
        language=language,
        title=labels["title"],
        meta_description=labels["intro"],
        alternate_url=url_for_connector_chooser(other_language(language)),
        labels=labels,
        filters=CONNECTOR_CHOOSER_FILTERS,
        selected_filters=selected_filters,
        filter_options=filter_options,
        search=search,
        parts=parts,
        result_attributes=result_attributes,
        result_count=result_count,
    )


@public_bp.route("/<language>/parts/<part_number>")
@public_bp.route("/<language>/codici-parte/<part_number>")
def part_detail(language, part_number):
    language = require_language(language)
    normalized_part_number = normalize_part_number(part_number)
    if not normalized_part_number:
        abort(404)

    part = Part.query.filter_by(
        normalized_part_number=normalized_part_number,
        public_enabled=True,
    ).first_or_404()
    canonical_path = url_for_part(language, part.normalized_part_number)
    if request.path != canonical_path:
        return redirect(canonical_path, code=301)

    attributes = {
        attribute.attribute_key: attribute.raw_value
        for attribute in part.attributes
        if attribute.raw_value
    }
    labels = PART_DETAIL_TEXT[language]
    manufacturer_name = (
        part.manufacturer.name if part.manufacturer else attributes.get("manufacturer", "")
    )
    connector_style_name = (
        part.connector_style.name
        if part.connector_style
        else attributes.get("connector_style", "")
    )
    attribute_rows = sorted_part_attributes(attributes, language)
    meta_description = part_meta_description(
        part,
        language,
        attributes,
        manufacturer_name,
        connector_style_name,
    )
    canonical_url = url_for_part(language, part.normalized_part_number, _external=True)
    structured_data = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": part.display_part_number,
        "mpn": part.display_part_number,
        "sku": part.item_code or part.normalized_part_number,
        "url": canonical_url,
        "description": meta_description,
        "additionalProperty": [
            {
                "@type": "PropertyValue",
                "name": row["label"],
                "value": row["value"],
            }
            for row in attribute_rows
        ],
    }
    if manufacturer_name:
        structured_data["brand"] = {
            "@type": "Brand",
            "name": manufacturer_name,
        }
    if connector_style_name:
        structured_data["category"] = connector_style_name

    return render_template(
        "part_detail.html",
        language=language,
        title=f"{part.display_part_number} {labels['title_suffix']} | REC Connectors",
        meta_description=meta_description,
        canonical_url=canonical_url,
        alternate_url=url_for_part(
            other_language(language),
            part.normalized_part_number,
            _external=True,
        ),
        part=part,
        attributes=attributes,
        attribute_rows=attribute_rows,
        manufacturer_name=manufacturer_name,
        connector_style_name=connector_style_name,
        labels=labels,
        structured_data=structured_data,
    )


@public_bp.route("/<language>/rec-branded-products")
@public_bp.route("/<language>/prodotti-marchio-rec")
def rec_branded_products(language):
    language = require_language(language)
    page = RecBrandedProductsPage.query.filter_by(public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    product_lines = sorted(
        [product_line for product_line in page.product_lines if product_line.public_enabled],
        key=lambda product_line: (product_line.sort_order, product_line.name),
    )
    return render_template(
        "rec_branded_products.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        alternate_url=url_for_rec_branded_products(other_language(language)),
        page=page,
        translation=translation,
        product_lines=product_lines,
    )


@public_bp.route("/<language>/our-team")
@public_bp.route("/<language>/il-nostro-team")
def team(language):
    language = require_language(language)
    page = TeamPage.query.filter_by(public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    members = [member for member in page.members if member.public_enabled]
    return render_template(
        "team.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        alternate_url=url_for_team(other_language(language)),
        page=page,
        translation=translation,
        members=members,
    )


@public_bp.route("/<language>/quality")
@public_bp.route("/<language>/qualita")
def quality(language):
    language = require_language(language)
    canonical_path = url_for_quality(language)
    if request.path != canonical_path:
        return redirect(canonical_path, code=301)
    page = QualityPage.query.filter_by(public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    certificates = [
        certificate
        for certificate in page.certificates
        if certificate.public_enabled
    ]
    return render_template(
        "quality.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=(
            translation.seo_description or translation.short_description
        ),
        canonical_url=url_for_quality(language, _external=True),
        alternate_url=url_for_quality(other_language(language), _external=True),
        page=page,
        translation=translation,
        certificates=certificates,
    )


@public_bp.route("/<language>/<slug>")
def standard_page(language, slug):
    language = require_language(language)
    page = StandardPage.query.filter_by(slug=slug, public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    return render_template(
        "standard_page.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        alternate_url=url_for("public.standard_page", language=other_language(language), slug=page.slug),
        page=page,
        translation=translation,
    )


@public_bp.route("/robots.txt")
def robots():
    return current_app.response_class(
        "User-agent: *\nAllow: /\nSitemap: "
        + url_for("public.sitemap", _external=True)
        + "\n",
        mimetype="text/plain",
    )


@public_bp.route("/sitemap.xml")
def sitemap():
    sitemap_urls = [
        url_for("public.page_sitemap", _external=True),
        *[
            url_for("public.product_sitemap", language=language, _external=True)
            for language in SUPPORTED_LANGUAGES
        ],
    ]
    return render_template("sitemap_index.xml", sitemap_urls=sitemap_urls), {
        "Content-Type": "application/xml"
    }


@public_bp.route("/sitemap-pages.xml")
def page_sitemap():
    urls = []
    for language in SUPPORTED_LANGUAGES:
        urls.append(url_for("public.home", language=language, _external=True))
        page = RecBrandedProductsPage.query.filter_by(public_enabled=True).first()
        if page:
            urls.append(url_for_rec_branded_products(language, _external=True))
        team = TeamPage.query.filter_by(public_enabled=True).first()
        if team:
            urls.append(url_for_team(language, _external=True))
        quality = QualityPage.query.filter_by(public_enabled=True).first()
        if quality:
            urls.append(url_for_quality(language, _external=True))
        urls.append(url_for_connector_chooser(language, _external=True))
        for key in PUBLIC_SECTIONS:
            urls.append(url_for_section(key, language, _external=True))
        for model, key in (
            (Manufacturer, "manufacturers"),
            (ConnectorStyle, "connector_styles"),
            (ProductLine, "series"),
        ):
            for item in model.query.filter_by(public_enabled=True).all():
                urls.append(url_for_section(key, language, item.slug, _external=True))
        for page in StandardPage.query.filter_by(public_enabled=True).all():
            urls.append(url_for("public.standard_page", language=language, slug=page.slug, _external=True))
    return render_template("sitemap.xml", urls=urls), {"Content-Type": "application/xml"}


@public_bp.route("/sitemap-products-<language>.xml")
def product_sitemap(language):
    language = require_language(language)
    parts = (
        Part.query.with_entities(Part.normalized_part_number, Part.updated_at)
        .filter(Part.public_enabled.is_(True))
        .order_by(Part.id.asc())
        .all()
    )
    urls = [
        {
            "loc": url_for_part(language, part.normalized_part_number, _external=True),
            "lastmod": part.updated_at.date().isoformat() if part.updated_at else "",
        }
        for part in parts
    ]
    return render_template("product_sitemap.xml", urls=urls), {
        "Content-Type": "application/xml"
    }


@public_bp.route("/assets/<path:filename>")
def asset_file(filename):
    return send_from_directory(current_app.config["BASE_DIR"] / "assets", filename)


def render_content_list(language, section_key, model):
    language = require_language(language)
    items = list_visible(model)
    label = PUBLIC_SECTIONS[section_key]["labels"][language]
    return render_template(
        "content_list.html",
        language=language,
        section_key=section_key,
        title=label,
        meta_description=label,
        alternate_url=url_for_section(section_key, other_language(language)),
        items=items,
        series_groups=(
            group_series_by_manufacturer(items, language)
            if section_key == "series"
            else []
        ),
    )


def group_series_by_manufacturer(items, language):
    groups_by_id = {}
    unassigned = []
    for item in items:
        if item.manufacturer is None:
            unassigned.append(item)
            continue
        group = groups_by_id.setdefault(
            item.manufacturer.id,
            {
                "manufacturer": item.manufacturer,
                "items": [],
            },
        )
        group["items"].append(item)

    groups = sorted(
        groups_by_id.values(),
        key=lambda group: (
            group["manufacturer"].sort_order,
            group["manufacturer"].name.casefold(),
        ),
    )
    for group in groups:
        translation = group["manufacturer"].translation(language)
        group["label"] = (
            translation.title if translation and translation.title
            else group["manufacturer"].name
        )
    if unassigned:
        groups.append(
            {
                "manufacturer": None,
                "label": "Other series" if language == "en" else "Altre serie",
                "items": unassigned,
            }
        )
    return groups


def render_content_detail(language, section_key, model, slug):
    language = require_language(language)
    item = model.query.filter_by(slug=slug, public_enabled=True).first_or_404()
    translation = item.translation(language)
    if translation is None:
        abort(404)
    if section_key == "manufacturers":
        product_lines = (
            ProductLine.query.filter_by(
                manufacturer_id=item.id,
                public_enabled=True,
            )
            .order_by(ProductLine.sort_order.asc(), ProductLine.name.asc())
            .all()
        )
        return render_template(
            "manufacturer_detail.html",
            language=language,
            section_key=section_key,
            title=translation.seo_title or translation.title or item.name,
            meta_description=(
                translation.seo_description or translation.short_description
            ),
            canonical_url=url_for_section(
                section_key, language, item.slug, _external=True
            ),
            alternate_url=url_for_section(
                section_key, other_language(language), item.slug, _external=True
            ),
            item=item,
            translation=translation,
            logo_url=public_media_url(item.logo_path),
            product_lines=product_lines,
        )
    if section_key == "series":
        return render_template(
            "hermetic_connectors.html" if item.slug == HERMETIC_SLUG else "rms_product_line.html",
            language=language,
            section_key=section_key,
            title=translation.seo_title or translation.title or item.name,
            meta_description=translation.seo_description or translation.short_description,
            canonical_url=url_for_section(section_key, language, item.slug, _external=True),
            alternate_url=url_for_section(section_key, other_language(language), item.slug),
            item=item,
            translation=translation,
            industry_links=[
                link for link in item.industry_links
                if link.industry and link.industry.public_enabled
            ],
        )
    return render_template(
        "content_detail.html",
        language=language,
        section_key=section_key,
        title=translation.seo_title or translation.title or item.name,
        meta_description=translation.seo_description or translation.short_description,
        alternate_url=url_for_section(section_key, other_language(language), item.slug),
        item=item,
        translation=translation,
    )


def list_visible(model, limit=None):
    query = model.query.filter_by(public_enabled=True, show_in_list=True).order_by(
        model.sort_order.asc(), model.name.asc()
    )
    if model is ProductLine:
        query = query.options(joinedload(ProductLine.manufacturer))
    if limit:
        query = query.limit(limit)
    return query.all()


def navigation_pages(language):
    return StandardPage.query.filter_by(
        public_enabled=True, show_in_navigation=True
    ).order_by(StandardPage.sort_order.asc()).all()


def rec_branded_products_page():
    return RecBrandedProductsPage.query.filter_by(
        public_enabled=True, show_in_navigation=True
    ).first()


def quality_page():
    return QualityPage.query.filter_by(
        public_enabled=True, show_in_navigation=True
    ).first()


def connector_filter_options():
    options = {}
    for key, _labels in CONNECTOR_CHOOSER_FILTERS:
        rows = (
            PartAttribute.query.with_entities(PartAttribute.raw_value)
            .join(Part)
            .filter(
                Part.public_enabled.is_(True),
                PartAttribute.attribute_key == key,
                PartAttribute.raw_value != "",
            )
            .distinct()
            .order_by(PartAttribute.raw_value.asc())
            .all()
        )
        options[key] = [row.raw_value for row in rows]
    return options


def part_attribute_maps(parts):
    return {
        part.id: {
            attribute.attribute_key: attribute.raw_value
            for attribute in part.attributes
        }
        for part in parts
    }


def db_or(*conditions):
    from sqlalchemy import or_

    return or_(*conditions)


def normalize_part_number(value):
    return "".join(character for character in value.upper() if character.isalnum())


def url_for_connector_chooser(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "connector-chooser" if language == "en" else "selettore-connettori"
    path = f"/{language}/{segment}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


def team_page():
    return TeamPage.query.filter_by(
        public_enabled=True, show_in_navigation=True
    ).first()


def url_for_rec_branded_products(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "rec-branded-products" if language == "en" else "prodotti-marchio-rec"
    path = f"/{language}/{segment}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


def url_for_team(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "our-team" if language == "en" else "il-nostro-team"
    path = f"/{language}/{segment}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


def url_for_quality(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "quality" if language == "en" else "qualita"
    path = f"/{language}/{segment}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


CONNECTOR_CHOOSER_FILTERS = [
    ("series", {"en": "Series", "it": "Serie"}),
    ("connector_style", {"en": "Connector style", "it": "Tipo connettore"}),
    ("shell_style", {"en": "Shell style", "it": "Shell style"}),
    ("contact_gender", {"en": "Contact gender", "it": "Genere contatti"}),
    ("contact_count", {"en": "Contact count", "it": "Numero contatti"}),
    ("layout", {"en": "Layout", "it": "Layout"}),
    ("contact_termination", {"en": "Contact termination", "it": "Terminazione contatti"}),
    ("coupling_style", {"en": "Coupling style", "it": "Accoppiamento"}),
    ("plating", {"en": "Plating", "it": "Finitura"}),
    ("rohs", {"en": "RoHS", "it": "RoHS"}),
    ("max_amperage", {"en": "Max amperage", "it": "Amperaggio massimo"}),
    ("width_mm", {"en": "Width (mm)", "it": "Larghezza (mm)"}),
    ("material", {"en": "Material", "it": "Materiale"}),
    ("ip_rating", {"en": "IP rating", "it": "Grado IP"}),
    ("backshell", {"en": "Backshell", "it": "Backshell"}),
]


CONNECTOR_CHOOSER_TEXT = {
    "en": {
        "title": "Connector chooser",
        "kicker": "Part number catalogue",
        "intro": "Filter REC catalogue part numbers by series, connector style, shell style, layout, contacts, plating, and other technical attributes.",
        "search": "Part number or item code",
        "filters": "Filters",
        "results": "Results",
        "apply": "Apply filters",
        "clear": "Clear",
        "no_results": "No public part numbers match these filters yet.",
        "empty": "Part numbers will appear here after catalogue records are imported and published.",
        "limited": "Showing the first 200 matching part numbers.",
        "part_number": "Part number",
        "item_code": "Item code",
        "manufacturer": "Manufacturer",
    },
    "it": {
        "title": "Selettore connettori",
        "kicker": "Catalogo codici parte",
        "intro": "Filtra i codici parte REC per serie, tipo connettore, shell style, layout, contatti, finitura e altri attributi tecnici.",
        "search": "Codice parte o item code",
        "filters": "Filtri",
        "results": "Risultati",
        "apply": "Applica filtri",
        "clear": "Cancella",
        "no_results": "Nessun codice parte pubblico corrisponde a questi filtri.",
        "empty": "I codici parte appariranno qui dopo l'importazione e la pubblicazione del catalogo.",
        "limited": "Sono mostrati i primi 200 codici parte corrispondenti.",
        "part_number": "Codice parte",
        "item_code": "Item code",
        "manufacturer": "Produttore",
    },
}


PART_DETAIL_TEXT = {
    "en": {
        "title_suffix": "connector",
        "kicker": "Connector part number",
        "intro": "Technical product information for part number",
        "part_number": "Part number",
        "item_code": "Item code",
        "manufacturer": "Manufacturer",
        "series": "Series",
        "technical_details": "Technical details",
        "related": "Related product information",
        "product_line": "Series",
        "connector_style": "Connector style",
        "back_to_chooser": "Back to connector chooser",
        "availability": "Contact REC Connectors for technical support and availability.",
    },
    "it": {
        "title_suffix": "connettore",
        "kicker": "Codice parte connettore",
        "intro": "Informazioni tecniche per il codice parte",
        "part_number": "Codice parte",
        "item_code": "Item code",
        "manufacturer": "Produttore",
        "series": "Serie",
        "technical_details": "Dettagli tecnici",
        "related": "Informazioni prodotto correlate",
        "product_line": "Serie",
        "connector_style": "Tipo connettore",
        "back_to_chooser": "Torna al selettore connettori",
        "availability": "Contatta REC Connectors per supporto tecnico e disponibilità.",
    },
}


PART_ATTRIBUTE_LABELS = {
    key: labels for key, labels in CONNECTOR_CHOOSER_FILTERS
}


def sorted_part_attributes(attributes, language):
    preferred_order = [key for key, _labels in CONNECTOR_CHOOSER_FILTERS]
    ordered_keys = [key for key in preferred_order if key in attributes]
    ordered_keys.extend(sorted(set(attributes) - set(ordered_keys)))
    return [
        {
            "key": key,
            "label": PART_ATTRIBUTE_LABELS.get(key, {}).get(
                language, key.replace("_", " ").capitalize()
            ),
            "value": attributes[key],
        }
        for key in ordered_keys
    ]


def part_meta_description(
    part,
    language,
    attributes,
    manufacturer_name,
    connector_style_name,
):
    details = [
        attributes.get("series", ""),
        connector_style_name,
        attributes.get("shell_style", ""),
        attributes.get("layout", ""),
    ]
    details = [detail for detail in details if detail]
    if language == "it":
        description = f"Scheda tecnica del connettore {part.display_part_number}"
        if manufacturer_name:
            description += f" di {manufacturer_name}"
        if details:
            description += f": {', '.join(details)}"
        return f"{description}. Specifiche e informazioni da REC Connectors."[:260]

    description = f"Technical connector data for {part.display_part_number}"
    if manufacturer_name:
        description += f" by {manufacturer_name}"
    if details:
        description += f": {', '.join(details)}"
    return f"{description}. Specifications and product information from REC Connectors."[:260]


def url_for_section(section_key, language, slug=None, **kwargs):
    segment = PUBLIC_SECTIONS[section_key][language]
    external = kwargs.pop("_external", False)
    path = f"/{language}/{segment}"
    if slug:
        path = f"{path}/{slug}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


def url_for_part(language, part_number, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "parts" if language == "en" else "codici-parte"
    path = f"/{language}/{segment}/{normalize_part_number(part_number)}"
    if external:
        return url_for("public.root", _external=True).rstrip("/") + path
    return path


def singular_route(section_key):
    return {
        "manufacturers": "manufacturer",
        "connector_styles": "connector_style",
        "series": "series",
    }[section_key]


def require_language(language):
    if language not in SUPPORTED_LANGUAGES:
        abort(404)
    return language


def other_language(language):
    return "it" if language == "en" else "en"


def structured_lines(value):
    rows = []
    for line in (value or "").splitlines():
        if not line.strip():
            continue
        parts = [part.strip() for part in line.split("|", 1)]
        rows.append(
            {
                "title": parts[0],
                "text": parts[1] if len(parts) > 1 else "",
            }
        )
    return rows




def pipe_rows(value, keys):
    rows = []
    for line in (value or "").splitlines():
        if not line.strip():
            continue
        parts = [part.strip() for part in line.split("|")]
        rows.append(
            {
                key: parts[index] if index < len(parts) else ""
                for index, key in enumerate(keys)
            }
        )
    return rows


def public_media_url(value):
    value = (value or "").strip()
    if not value:
        return ""
    if value.lower().startswith(("https://", "http://")):
        return value

    assets_root = (current_app.config["BASE_DIR"] / "assets").resolve()
    normalized = value.replace("\\", "/")
    assets_marker = normalized.lower().find("/assets/")
    is_asset_relative = False
    if assets_marker >= 0:
        normalized = normalized[assets_marker + len("/assets/") :]
        is_asset_relative = True
    elif normalized.lower().startswith("assets/"):
        normalized = normalized[len("assets/") :]
        is_asset_relative = True

    candidate = Path(normalized if is_asset_relative else value)
    if not candidate.is_absolute():
        candidate = assets_root / normalized
    try:
        relative_path = candidate.resolve().relative_to(assets_root)
    except (OSError, ValueError):
        return ""
    return url_for(
        "public.asset_file",
        filename=relative_path.as_posix(),
    )
