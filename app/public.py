from pathlib import Path
from urllib.parse import quote, unquote, urlencode

from flask import Blueprint, abort, current_app, redirect, render_template, request, send_from_directory, url_for
from sqlalchemy import and_, func, literal, or_, select, tuple_
from sqlalchemy.orm import joinedload, lazyload, selectinload

from .content import PUBLIC_SECTIONS, SUPPORTED_LANGUAGES, UI_TEXT
from .hermetic_content import HERMETIC_SLUG
from .part_photos import photo_candidates
from .seo import (
    DIRECTORY_COPY, LEGACY_LINKS, absolute_url, breadcrumbs, description_for, preview_request,
    published_languages, site_schema,
)
from .series_photos import SERIES_PHOTOS
from .models import (
    ConnectorStyle,
    HomePage,
    Manufacturer,
    Part,
    PartAttribute,
    ProductLine,
    ProductLineTranslation,
    QualityPage,
    RecBrandedProductsPage,
    StandardPage,
    TeamPage,
)

public_bp = Blueprint("public", __name__)
HERMETIC_STYLE_SLUG = "hermetic"


@public_bp.app_context_processor
def inject_public_context():
    return {
        "sections": PUBLIC_SECTIONS,
        "ui": UI_TEXT,
        "navigation_pages": navigation_pages,
        "pipe_rows": pipe_rows,
        "public_media_url": public_media_url,
        "attribute_text": attribute_text,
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


def render_page(template, *, language, path_for, title, meta_description, filters_applied=None, **context):
    """Keep search links stable while the chooser language switch preserves user filters."""
    path = path_for(language)
    route = path.partition("?")[0]
    if request.path != unquote(route):
        return permanent_redirect(route)

    canonical = absolute_url(path)
    record = context.get("item") or context.get("page") or context.get("homepage")
    translation = context.get("translation") or context.get("homepage_translation")
    languages = published_languages(record)
    alternates = {lang: absolute_url(path_for(lang)) for lang in languages}
    alternate_url = path_for(other_language(language))
    if filters_applied:
        alternate_url += "?" + urlencode(filters_applied)

    parent = None
    section = context.get("section_key")
    label = getattr(translation, "title", "") or getattr(record, "name", "") or title
    image = getattr(record, "hero_image_path", "") or getattr(record, "preview_image_path", "")
    if context.get("item"):
        parent = (PUBLIC_SECTIONS[section]["labels"][language], url_for_section(section, language))
        image = image or getattr(record, "logo_path", "")
    elif context.get("part"):
        parent = (CONNECTOR_CHOOSER_TEXT[language]["title"], url_for_connector_chooser(language))
        label = context["part"].display_part_number

    if request.endpoint == "public.home":
        schema = site_schema(language)
        image = "images/products/RMS/WhatsApp Image 2020-05-01 at 12.19.41.jpeg"
        image_alt = "REC RMS 3106"
    else:
        schema = breadcrumbs(language, parent, label, canonical)
        image_alt = label
    photo = context.get("part_photo")
    if photo and not photo["series_only"]:
        share_image = photo["url"]
        image_alt = photo["caption"]
    else:
        share_image = public_media_url(image)
    if not share_image or share_image.lower().endswith(".svg"):
        share_image = url_for("public.asset_file", filename="brand/logo.png")
        image_alt = "REC Connectors"

    return render_template(
        template, language=language, title=(title or label or UI_TEXT[language]["home_title"]).strip(),
        meta_description=description_for(meta_description, translation, language),
        canonical_url=canonical, alternate_url=alternate_url, alternates=alternates,
        noindex=bool(filters_applied) or language not in languages,
        share_image=absolute_url(share_image), image_alt=image_alt, page_schema=schema,
        **context,
    )


def permanent_redirect(path):
    if request.query_string:
        path += "?" + request.query_string.decode("latin-1")
    return redirect(path, code=301)


@public_bp.after_app_request
def indexing_headers(response):
    if request.blueprint == "admin" or preview_request():
        response.headers["X-Robots-Tag"] = "noindex"
    return response


@public_bp.route('/<language>/<any("portfolio","project-cat"):kind>/<slug>', strict_slashes=False)
def legacy_portfolio(language, kind, slug):
    language = require_language(language)
    target = LEGACY_LINKS.get(f"{kind}/{slug}")
    if not target:
        abort(404)
    section, new_slug = target
    return permanent_redirect(url_for_section(section, language, new_slug))


@public_bp.route("/<language>/product-finder", strict_slashes=False)
def legacy_finder(language):
    return permanent_redirect(url_for_connector_chooser(require_language(language)))


@public_bp.route("/")
def root():
    return permanent_redirect(url_for("public.home", language="en"))


@public_bp.route("/<language>", strict_slashes=False)
def home(language):
    language = require_language(language)
    homepage = HomePage.query.first()
    homepage_translation = homepage.translation(language) if homepage else None
    return render_page(
        "home.html",
        language=language,
        title=(homepage_translation and homepage_translation.seo_title) or UI_TEXT[language]["home_title"],
        meta_description=homepage_translation.seo_description if homepage_translation else UI_TEXT[language]["home_intro"],
        path_for=lambda lang: url_for("public.home", language=lang),
        homepage=homepage,
        homepage_translation=homepage_translation,
    )


@public_bp.route("/<language>/manufacturers", strict_slashes=False)
@public_bp.route("/<language>/produttori", strict_slashes=False)
def manufacturer_list(language):
    return render_content_list(language, "manufacturers", Manufacturer)


@public_bp.route("/<language>/manufacturers/<slug>", strict_slashes=False)
@public_bp.route("/<language>/produttori/<slug>", strict_slashes=False)
def manufacturer_detail(language, slug):
    return render_content_detail(language, "manufacturers", Manufacturer, slug)


@public_bp.route("/<language>/product-lines", strict_slashes=False)
@public_bp.route("/<language>/linee-prodotto", strict_slashes=False)
def product_line_list(language):
    language = require_language(language)
    return permanent_redirect(url_for_section("series", language))


@public_bp.route("/<language>/product-lines/<slug>", strict_slashes=False)
@public_bp.route("/<language>/linee-prodotto/<slug>", strict_slashes=False)
def product_line_detail(language, slug):
    language = require_language(language)
    return permanent_redirect(url_for_section("series", language, "rec-rms" if slug == "rms" else slug))


@public_bp.route("/<language>/connector-styles", strict_slashes=False)
@public_bp.route("/<language>/tipi-connettori", strict_slashes=False)
def connector_style_list(language):
    language = require_language(language)
    section = "connector_styles"
    items = list_visible(ConnectorStyle)
    intro = {
        "en": "Compare the marking on the shell, the coupling and the contact layout. Choose a style to see the details and related ranges.",
        "it": "Confronta la sigla sul guscio, il tipo di accoppiamento e la disposizione dei contatti. Scegli un tipo per vedere i dettagli e le gamme disponibili.",
    }[language]
    return render_page(
        "connector_styles.html",
        language=language,
        title=DIRECTORY_COPY[section][language][0],
        meta_description=DIRECTORY_COPY[section][language][1],
        path_for=lambda lang: url_for_section(section, lang),
        intro=intro,
        items=items,
        series_by_style=series_for_styles(items, language),
    )


@public_bp.route("/<language>/connector-styles/<slug>", strict_slashes=False)
@public_bp.route("/<language>/tipi-connettori/<slug>", strict_slashes=False)
def connector_style_detail(language, slug):
    return render_content_detail(language, "connector_styles", ConnectorStyle, slug)


def uses_hermetic_gallery(section_key, slug):
    """Keep the style overview available if the photographic range is unpublished."""
    if section_key != "connector_styles" or slug != HERMETIC_STYLE_SLUG:
        return False
    return ProductLine.query.with_entities(ProductLine.id).filter(
        ProductLine.slug == HERMETIC_SLUG,
        ProductLine.public_enabled.is_(True),
        ProductLine.translations.any(),
    ).first() is not None


def series_for_styles(styles, language):
    """Only fetch the fields needed for links, without loading series catalogues."""
    groups = {style.id: [] for style in styles}
    rows = ProductLine.query.with_entities(
        ProductLine.connector_style_id, ProductLine.name, ProductLine.slug, ProductLineTranslation.title
    ).outerjoin(
        ProductLineTranslation,
        (ProductLineTranslation.product_line_id == ProductLine.id)
        & (ProductLineTranslation.language == language),
    ).filter(
        ProductLine.connector_style_id.in_(groups.keys()),
        ProductLine.public_enabled.is_(True),
        ProductLine.show_in_list.is_(True),
    ).order_by(ProductLine.sort_order, ProductLine.name)
    hermetic_style_id = next((s.id for s in styles if s.slug == HERMETIC_STYLE_SLUG), None)
    for row in rows:
        # The Hermetic card itself already opens the gallery.
        if row.connector_style_id == hermetic_style_id and row.slug == HERMETIC_SLUG:
            continue
        groups[row.connector_style_id].append(row)
    return groups


@public_bp.route("/<language>/series", strict_slashes=False)
@public_bp.route("/<language>/serie", strict_slashes=False)
def series_list(language):
    return render_content_list(language, "series", ProductLine)


@public_bp.route("/<language>/series/<slug>", strict_slashes=False)
@public_bp.route("/<language>/serie/<slug>", strict_slashes=False)
def series_detail(language, slug):
    language = require_language(language)
    if slug == "rms":
        return permanent_redirect(url_for_section("series", language, "rec-rms"))
    return render_content_detail(language, "series", ProductLine, slug)


CHOOSER_PAGE_SIZE = 200


@public_bp.route("/<language>/connector-chooser", strict_slashes=False)
@public_bp.route("/<language>/selettore-connettori", strict_slashes=False)
def connector_chooser(language):
    language = require_language(language)
    page = request.args.get("page", 0, type=int) if "page" in request.args else 1
    if page < 1:
        abort(404)
    selected_filters = {
        key: request.args.get(key, "").strip()
        for key, _labels in CONNECTOR_CHOOSER_FILTERS
    }
    search = request.args.get("q", "").strip()
    active_filters = {
        key: value for key, value in selected_filters.items() if value
    }

    query, filter_options, any_counts, result_count = chooser_query(search, active_filters)
    page_count = max(1, (result_count + CHOOSER_PAGE_SIZE - 1) // CHOOSER_PAGE_SIZE)
    if page > page_count:
        abort(404)
    parts = (
        query.options(
            lazyload(Part.sources),
            joinedload(Part.manufacturer).lazyload("*"),
            selectinload(Part.product_line).options(
                lazyload(ProductLine.industry_links),
                selectinload(ProductLine.translations).load_only(
                    ProductLineTranslation.language, ProductLineTranslation.shell_styles
                ),
            ),
        )
        .order_by(Part.display_part_number, Part.id)
        .offset((page - 1) * CHOOSER_PAGE_SIZE).limit(CHOOSER_PAGE_SIZE).all()
    )
    result_attributes = part_attribute_maps(parts)
    # Many parts share a shell. Check each asset on disk just once per page.
    image_urls = {}
    result_photos = {}
    for part in parts:
        photo = part_page_photo(part, result_attributes[part.id], language, image_urls=image_urls)
        if photo:
            result_photos[part.id] = photo
    labels = CONNECTOR_CHOOSER_TEXT[language]
    params = {**active_filters, "q": search} if search else active_filters
    # Only unfiltered catalogue pages are independent search results.
    canonical_page = 1 if params else page
    title, description = DIRECTORY_COPY["chooser"][language]
    if page > 1:
        title = f"{labels['title']} – {labels['page']} {page} | REC Connectors"
        description = f"{labels['page']} {page}. {description}"
    pages = {1, page_count, *range(max(1, page - 2), min(page_count, page + 2) + 1)}
    page_links = {}
    for number in sorted(pages):
        query_args = {**params, "page": number} if number > 1 else params
        suffix = "?" + urlencode(query_args) if query_args else ""
        page_links[number] = url_for_connector_chooser(language) + suffix + "#chooser-results"
    if params and page > 1:
        params = {**params, "page": page}

    return render_page(
        "connector_chooser.html",
        language=language,
        title=title,
        meta_description=description,
        path_for=lambda lang: url_for_connector_chooser(lang, page=canonical_page),
        filters_applied=params,
        page_number=page,
        page_count=page_count,
        page_links=page_links,
        labels=labels,
        filters=PART_ATTRIBUTE_LABELS,
        any_counts=any_counts,
        selected_filters=selected_filters,
        filter_options=filter_options,
        search=search,
        parts=parts,
        result_attributes=result_attributes,
        result_photos=result_photos,
        result_count=result_count,
    )


@public_bp.route("/<language>/parts/<part_number>", strict_slashes=False)
@public_bp.route("/<language>/codici-parte/<part_number>", strict_slashes=False)
def part_detail(language, part_number):
    language = require_language(language)
    normalized_part_number = normalize_part_number(part_number)
    if not normalized_part_number:
        abort(404)

    part = Part.query.options(lazyload(Part.sources)).filter_by(
        normalized_part_number=normalized_part_number,
        public_enabled=True,
    ).first_or_404()
    canonical_path = url_for_part(language, part.normalized_part_number)
    if request.path != unquote(canonical_path):
        return permanent_redirect(canonical_path)

    attributes = {
        attribute.attribute_key: attribute.raw_value
        for attribute in part.attributes
        if attribute.raw_value and not is_chooser_placeholder(attribute.attribute_key, attribute.raw_value)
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

    part_photo = part_page_photo(part, attributes, language)
    product_name = part.display_part_number
    if manufacturer_name and manufacturer_name != "REC Connectors":
        product_name += " " + manufacturer_name
    product_title = (
        f"Connettore {product_name}" if language == "it" else f"{product_name} connector"
    )
    return render_page(
        "part_detail.html",
        language=language,
        title=f"{product_title} | REC Connectors",
        meta_description=meta_description,
        path_for=lambda lang: url_for_part(lang, part.normalized_part_number),
        part=part,
        part_photo=part_photo,
        attributes=attributes,
        attribute_rows=attribute_rows,
        manufacturer_name=manufacturer_name,
        connector_style_name=connector_style_name,
        labels=labels,
        structured_data=structured_data,
    )


@public_bp.route("/<language>/rec-branded-products", strict_slashes=False)
@public_bp.route("/<language>/prodotti-marchio-rec", strict_slashes=False)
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
    return render_page(
        "rec_branded_products.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        path_for=url_for_rec_branded_products,
        page=page,
        translation=translation,
        product_lines=product_lines,
    )


@public_bp.route("/<language>/our-team", strict_slashes=False)
@public_bp.route("/<language>/il-nostro-team", strict_slashes=False)
def team(language):
    language = require_language(language)
    page = TeamPage.query.filter_by(public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    members = [member for member in page.members if member.public_enabled]
    return render_page(
        "team.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        path_for=url_for_team,
        page=page,
        translation=translation,
        members=members,
    )


@public_bp.route("/<language>/quality", strict_slashes=False)
@public_bp.route("/<language>/qualita", strict_slashes=False)
def quality(language):
    language = require_language(language)
    page = QualityPage.query.filter_by(public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    certificates = [
        certificate
        for certificate in page.certificates
        if certificate.public_enabled
    ]
    return render_page(
        "quality.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=(
            translation.seo_description or translation.short_description
        ),
        path_for=url_for_quality,
        page=page,
        translation=translation,
        certificates=certificates,
    )


@public_bp.route("/<language>/<slug>", strict_slashes=False)
def standard_page(language, slug):
    language = require_language(language)
    page = StandardPage.query.filter_by(slug=slug, public_enabled=True).first_or_404()
    translation = page.translation(language)
    if translation is None:
        abort(404)
    return render_page(
        "standard_page.html",
        language=language,
        title=translation.seo_title or translation.title,
        meta_description=translation.seo_description or translation.short_description,
        path_for=lambda lang: url_for("public.standard_page", language=lang, slug=page.slug),
        page=page,
        translation=translation,
    )


@public_bp.route("/robots.txt")
def robots():
    # Keep pages crawlable so crawlers can read their noindex directives.
    return current_app.response_class(
        "User-agent: *\nAllow: /\nSitemap: " + absolute_url(url_for("public.sitemap")) + "\n",
        mimetype="text/plain",
    )


PRODUCT_SITEMAP_SIZE = 50_000


@public_bp.route("/sitemap.xml")
def sitemap():
    sitemap_urls = [absolute_url(url_for("public.page_sitemap"))]
    count = Part.query.filter_by(public_enabled=True).count()
    for language in SUPPORTED_LANGUAGES:
        for offset in range(0, count, PRODUCT_SITEMAP_SIZE):
            page = offset // PRODUCT_SITEMAP_SIZE + 1
            sitemap_urls.append(absolute_url(url_for("public.product_sitemap", language=language, page=page)))
    return render_template("sitemap_index.xml", sitemap_urls=sitemap_urls), {
        "Content-Type": "application/xml"
    }


@public_bp.route("/sitemap-pages.xml")
def page_sitemap():
    urls = []
    for language in published_languages(HomePage.query.first()):
        urls.append(url_for("public.home", language=language))
    for model, path_for in (
        (RecBrandedProductsPage, url_for_rec_branded_products),
        (TeamPage, url_for_team),
        (QualityPage, url_for_quality),
    ):
        page = model.query.filter_by(public_enabled=True).first()
        if page:
            urls.extend(path_for(language) for language in published_languages(page))
    for language in SUPPORTED_LANGUAGES:
        urls.append(url_for_connector_chooser(language))
        urls.extend(url_for_section(key, language) for key in PUBLIC_SECTIONS)
    for model, key in (
        (Manufacturer, "manufacturers"),
        (ConnectorStyle, "connector_styles"),
        (ProductLine, "series"),
    ):
        for item in model.query.filter_by(public_enabled=True).order_by(model.slug):
            for language in published_languages(item):
                urls.append(url_for_section(key, language, item.slug))
    for page in StandardPage.query.filter_by(public_enabled=True).order_by(StandardPage.slug):
        for language in published_languages(page):
            urls.append(url_for("public.standard_page", language=language, slug=page.slug))
    # A gallery can be linked from both the style and series directories.
    unique = dict.fromkeys(absolute_url(path) for path in urls)
    return render_template("sitemap.xml", urls=unique), {"Content-Type": "application/xml"}


@public_bp.route("/sitemap-products-<any(en,it):language>.xml", defaults={"page": 1})
@public_bp.route("/sitemap-products-<language>-<int:page>.xml")
def product_sitemap(language, page):
    language = require_language(language)
    if page < 1:
        abort(404)
    parts = (
        Part.query.with_entities(Part.normalized_part_number, Part.updated_at)
        .filter(Part.public_enabled.is_(True))
        .order_by(Part.id.asc())
        .offset((page - 1) * PRODUCT_SITEMAP_SIZE).limit(PRODUCT_SITEMAP_SIZE)
        .all()
    )
    if not parts and page > 1:
        abort(404)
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
    title, description = DIRECTORY_COPY[section_key][language]
    return render_page(
        "content_list.html",
        language=language,
        section_key=section_key,
        title=title,
        meta_description=description,
        path_for=lambda lang: url_for_section(section_key, lang),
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
        group["label"] = group["manufacturer"].name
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
    if uses_hermetic_gallery(section_key, slug):
        return permanent_redirect(url_for_section("series", language, HERMETIC_SLUG))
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
        return render_page(
            "manufacturer_detail.html",
            language=language,
            section_key=section_key,
            title=translation.seo_title or translation.title or item.name,
            meta_description=(
                translation.seo_description or translation.short_description
            ),
            path_for=lambda lang: url_for_section(section_key, lang, item.slug),
            item=item,
            translation=translation,
            logo_url=public_media_url(item.logo_path),
            product_lines=product_lines,
        )
    if section_key == "series":
        chooser_series = chooser_series_code(item.id)
        return render_page(
            "hermetic_connectors.html" if item.slug == HERMETIC_SLUG else "rms_product_line.html",
            chooser_series=chooser_series,
            language=language,
            section_key=section_key,
            title=translation.seo_title or translation.title or item.name,
            meta_description=translation.seo_description or translation.short_description,
            path_for=lambda lang: url_for_section(section_key, lang, item.slug),
            item=item,
            translation=translation,
            banner_photos=SERIES_PHOTOS.get(item.slug),
            industry_links=[
                link for link in item.industry_links
                if link.industry and link.industry.public_enabled
            ],
        )
    # The chooser filters imported style text, which can differ from the page title.
    matching_part = PartAttribute.query.join(Part).filter(
        Part.public_enabled.is_(True),
        PartAttribute.attribute_key == "connector_style",
        PartAttribute.raw_value == item.name,
    ).first()
    return render_page(
        "content_detail.html",
        language=language,
        section_key=section_key,
        title=translation.seo_title or translation.title or item.name,
        meta_description=translation.seo_description or translation.short_description,
        path_for=lambda lang: url_for_section(section_key, lang, item.slug),
        series_by_style=series_for_styles([item], language),
        has_parts=matching_part is not None,
        item=item,
        translation=translation,
    )


def list_visible(model, limit=None):
    query = model.query.filter_by(public_enabled=True, show_in_list=True).order_by(
        model.sort_order.asc(), model.name.asc()
    )
    if model is ProductLine:
        query = query.options(joinedload(ProductLine.manufacturer))
    elif model is ConnectorStyle:
        query = query.options(selectinload(ConnectorStyle.related_manufacturers))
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


def chooser_series_code(product_line_id):
    """Use the chooser's actual series code, which may differ from the page name."""
    codes = (
        PartAttribute.query.with_entities(PartAttribute.raw_value)
        .join(Part)
        .filter(
            Part.public_enabled.is_(True), Part.product_line_id == product_line_id,
            PartAttribute.attribute_key == "series", PartAttribute.raw_value != "",
        )
        .distinct().limit(2).all()
    )
    return codes[0].raw_value if len(codes) == 1 else None


def is_chooser_placeholder(key, value):
    # Some legacy specifications use zero for an unrecorded count or current.
    return key in {"contact_count", "max_amperage"} and value == "0"


def chooser_attributes():
    """One filter value per part and key, using the same manufacturer as the table."""
    attributes = select(
        PartAttribute.part_id, PartAttribute.attribute_key, PartAttribute.raw_value,
    ).filter(PartAttribute.attribute_key != "manufacturer")
    manufacturers = (
        select(
            Part.id, literal("manufacturer"),
            func.coalesce(Manufacturer.name, func.nullif(PartAttribute.raw_value, ""), "Not specified"),
        )
        .select_from(Part)
        .outerjoin(Manufacturer, Manufacturer.id == Part.manufacturer_id)
        .outerjoin(PartAttribute, and_(
            PartAttribute.part_id == Part.id, PartAttribute.attribute_key == "manufacturer",
        ))
    )
    return attributes.union_all(manufacturers).subquery()


def chooser_query(search, active_filters):
    """Count each option against the search and all other active filters."""
    parts = Part.query.select_from(Part).filter_by(public_enabled=True)
    if search:
        normalized = normalize_part_number(search)
        parts = parts.filter(or_(
            Part.display_part_number.icontains(search, autoescape=True),
            Part.item_code.icontains(search, autoescape=True),
            Part.normalized_part_number.contains(normalized) if normalized else False,
        ))

    attrs = chooser_attributes()
    key, value = attrs.c.attribute_key, attrs.c.raw_value
    options = {name: {} for name, _labels in CONNECTOR_CHOOSER_FILTERS}
    choices = parts.join(attrs, attrs.c.part_id == Part.id).with_entities(key, value, func.count())
    extra = {name: 0 for name in active_filters}
    if active_filters:
        required = len(active_filters)
        selected = tuple_(key, value).in_([
            (k, v) for k, v in active_filters.items() if not is_chooser_placeholder(k, v)
        ])
        matches = (
            select(attrs.c.part_id, func.count().label("hits"), func.array_agg(key).label("matched_keys"))
            .where(selected).group_by(attrs.c.part_id)
            .having(func.count() >= required - 1).cte()
        )
        # One miss can contribute only to that specific dropdown. With one
        # filter even a part with zero matches can supply an alternative.
        eligible = parts.join(matches, matches.c.part_id == Part.id, isouter=required == 1)
        hits = func.coalesce(matches.c.hits, 0)
        parts = eligible.filter(hits >= required)
        choices = choices.join(matches, matches.c.part_id == Part.id, isouter=required == 1).filter(
            or_(hits >= required, and_(hits >= required - 1, key.in_(active_filters.keys()), ~selected))
        )

        # Clearing a filter also recovers parts with no value for that key,
        # so the Any count cannot be inferred by adding the option counts.
        result_count = 0
        groups = eligible.with_entities(matches.c.matched_keys, func.count()).group_by(matches.c.matched_keys)
        for matched, count in groups:
            missing = active_filters.keys() - set(matched or ())
            if missing:
                extra[missing.pop()] += count
            else:
                result_count += count
    else:
        result_count = parts.count()

    for name, raw, count in choices.group_by(key, value):
        if name in options and raw and not is_chooser_placeholder(name, raw):
            options[name][raw] = count
    for name, values in options.items():
        order = chooser_number_order if name in {"contact_count", "max_amperage", "width_mm"} else str.casefold
        options[name] = {v: values[v] for v in sorted(values, key=order)}
    any_counts = {name: result_count + extra.get(name, 0) for name in options}
    return parts, options, any_counts, result_count


def chooser_number_order(value):
    try:
        return float(value), value
    except ValueError:
        return float("inf"), value


def part_attribute_maps(parts):
    return {
        part.id: {
            attribute.attribute_key: attribute.raw_value
            for attribute in part.attributes
        }
        for part in parts
    }


def normalize_part_number(value):
    return "".join(character for character in value.upper() if character.isalnum())


def url_for_connector_chooser(language, page=1, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "connector-chooser" if language == "en" else "selettore-connettori"
    path = f"/{language}/{segment}"
    if page > 1:
        path += f"?page={page}"
    if external:
        return absolute_url(path)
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
        return absolute_url(path)
    return path


def url_for_team(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "our-team" if language == "en" else "il-nostro-team"
    path = f"/{language}/{segment}"
    if external:
        return absolute_url(path)
    return path


def url_for_quality(language, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "quality" if language == "en" else "qualita"
    path = f"/{language}/{segment}"
    if external:
        return absolute_url(path)
    return path


CONNECTOR_CHOOSER_FILTERS = [
    ("manufacturer", {"en": "Manufacturer", "it": "Produttore"}),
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
    ("ip_rating", {"en": "IP rating when mated", "it": "Grado IP a connettore accoppiato"}),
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
        "photo_note": "Photos are examples. Finish and contact layout may vary.",
        "apply": "Apply filters",
        "any": "Any",
        "unavailable": "Unavailable",
        "view": "View results",
        "loading": "Updating results…",
        "error": "Couldn’t update results. Apply filters to try again.",
        "clear": "Clear",
        "no_results": "No public part numbers match these filters yet.",
        "empty": "Try removing a filter. Some part numbers have incomplete technical details.",
        "page": "Page",
        "pagination": "Results pages",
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
        "photo_note": "Foto indicative. La finitura e la disposizione dei contatti possono variare.",
        "apply": "Applica filtri",
        "any": "Qualsiasi",
        "unavailable": "Non disponibile",
        "view": "Vedi risultati",
        "loading": "Aggiornamento in corso…",
        "error": "Aggiornamento non riuscito. Applica i filtri per riprovare.",
        "clear": "Cancella",
        "no_results": "Nessun codice parte pubblico corrisponde a questi filtri.",
        "empty": "Prova a rimuovere un filtro. Alcuni codici parte hanno dati tecnici incompleti.",
        "page": "Pagina",
        "pagination": "Pagine dei risultati",
        "part_number": "Codice parte",
        "item_code": "Item code",
        "manufacturer": "Produttore",
    },
}


PART_DETAIL_TEXT = {
    "en": {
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


ATTRIBUTE_VALUES_IT = {
    "manufacturer": {"Not specified": "Non specificato"},
    "backshell": {
        "For cable clamp": "Per serracavo",
        "Grommet and cable clamp": "Gommino e serracavo",
        "Strain relief clamp": "Serracavo antistrappo",
        "Split": "Divisibile",
    },
    "connector_style": {"Waterproof circular": "Circolare impermeabile"},
    "material": {"plastic": "Plastica", "metal": "Metallo"},
    "shell_style": {
        "straight plug": "Spina diritta", "90 deg plug": "Spina a 90°",
        "wall mount receptacle": "Presa da parete", "box mount receptacle": "Presa da pannello",
        "in-line receptacle": "Presa volante", "receptacle": "Presa",
        "rear-nut mount receptacle": "Presa con dado posteriore",
        "front mount receptacle": "Presa a montaggio frontale",
        "jam nut receptacle": "Presa con fissaggio a dado",
        "2-hole flange": "Flangia a due fori", "2 hole flange receptacle": "Presa a flangia a due fori",
    },
    "contact_gender": {"male": "Maschio", "Pin": "Pin (maschio)", "Socket": "Femmina"},
    "contact_termination": {"Solder": "A saldare", "Crimp": "A crimpare", "screw": "A vite"},
    "coupling_style": {"threaded": "Filettato", "bayonet": "Baionetta", "reverse bayonet": "Baionetta inversa"},
    "plating": {
        "black trivalent chromium": "Cromo trivalente nero", "black zinc cobalt": "Zinco-cobalto nero",
        "green zinc cobalt": "Zinco-cobalto verde", "green olive cadmium": "Cadmio verde oliva",
        "electrolytic nickel": "Nichel elettrolitico",
    },
    "rohs": {"yes": "Sì", "no": "No"},
}


def attribute_text(key, value, language):
    if language == "it":
        return ATTRIBUTE_VALUES_IT.get(key, {}).get(value, value)
    return value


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
            "value": attribute_text(key, attributes[key], language),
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
    number = part.display_part_number
    series = attributes.get("series")
    count = attributes.get("contact_count")
    layout = attributes.get("layout")
    italian = language == "it"
    if italian:
        contact_label = "contatto" if count == "1" else "contatti"
    else:
        contact_label = "contact" if count == "1" else "contacts"
    details = [
        ("serie " if italian else "series ") + series if series else "",
        attribute_text("connector_style", connector_style_name, language),
        attribute_text("shell_style", attributes.get("shell_style", ""), language),
        f"{count} {contact_label}" if count else "",
        f"layout {layout}" if layout else "",
    ]
    name = " ".join(filter(None, (manufacturer_name, number)))
    lead = f"Scheda tecnica del connettore {name}" if italian else f"Specifications for the {name} connector"
    for detail in details:
        if detail and len(lead) + len(detail) < 158:
            lead += ", " + detail
    return lead + "."


def url_for_section(section_key, language, slug=None, **kwargs):
    if uses_hermetic_gallery(section_key, slug):
        section_key, slug = "series", HERMETIC_SLUG
    segment = PUBLIC_SECTIONS[section_key][language]
    external = kwargs.pop("_external", False)
    path = f"/{language}/{segment}"
    if slug:
        path = f"{path}/{quote(slug, safe='')}"
    if external:
        return absolute_url(path)
    return path


def url_for_part(language, part_number, **kwargs):
    require_language(language)
    external = kwargs.pop("_external", False)
    segment = "parts" if language == "en" else "codici-parte"
    path = f"/{language}/{segment}/{normalize_part_number(part_number)}"
    if external:
        return absolute_url(path)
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


def part_page_photo(part, attributes, language, *, image_urls=None):
    if image_urls is None:
        image_urls = {}
    for photo in photo_candidates(part, attributes):
        if photo.path not in image_urls:
            image_urls[photo.path] = public_media_url(photo.path, local_image=True)
        url = image_urls[photo.path]
        if not url:
            continue
        series = attributes.get("series") or part.product_line.name
        if photo.series_only:
            caption = f"Esempio della serie {series}" if language == "it" else f"{series} series example"
            if photo.code:
                caption += " · " + photo.code
            note = "Il tipo di guscio è diverso." if language == "it" else "Different shell style shown."
            if not photo.code:
                note = "La configurazione può variare." if language == "it" else "Configurations may vary."
        else:
            caption = f"Esempio di guscio {photo.code}" if language == "it" else f"{photo.code} shell example"
            note = (
                "La finitura e la disposizione dei contatti possono variare."
                if language == "it" else "Finish and contact layout may vary."
            )
        return {"url": url, "caption": caption, "note": note, "series_only": photo.series_only}
    return None


def public_media_url(value, *, local_image=False):
    value = (value or "").strip()
    if not value:
        return ""
    if value.lower().startswith(("https://", "http://")):
        return "" if local_image else value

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
    if local_image and (
        relative_path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}
        or not candidate.is_file()
    ):
        return ""
    return url_for(
        "public.asset_file",
        filename=relative_path.as_posix(),
    )
