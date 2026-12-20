import re
from datetime import date, datetime
from pathlib import Path

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename

from .auth import csrf_token, current_user, login_required, validate_csrf
from .admin_i18n import ADMIN_LANGUAGES, admin_language, admin_t
from .content import LANGUAGE_NAMES, SUPPORTED_LANGUAGES
from .catalogue import (
    manufacturer_alias_id_lookup,
    manufacturer_alias_object_lookup,
    normalize_manufacturer_name,
    resolve_manufacturer_id,
)
from .models import (
    ConnectorStyle,
    ConnectorStyleTranslation,
    HomePage,
    HomePageTranslation,
    Industry,
    Manufacturer,
    ManufacturerTranslation,
    ImportBatch,
    ImportRow,
    Part,
    PartAttribute,
    PartSource,
    ProductLine,
    ProductLineIndustry,
    ProductLineTranslation,
    QualityCertificate,
    QualityPage,
    QualityPageTranslation,
    RecBrandedProductsPage,
    RecBrandedProductsPageTranslation,
    StandardPage,
    StandardPageTranslation,
    TeamMember,
    TeamPage,
    TeamPageTranslation,
    TodoItem,
    User,
    db,
)
from .woocommerce_import import (
    CATALOGUE_ATTRIBUTES,
    DEFAULT_CATALOGUE_PATH,
    analyze_series_import,
    iter_woocommerce_part_rows,
)
from scripts.export_old_wordpress_content import export_urls, parse_url_lines

admin_bp = Blueprint("admin", __name__)


def field(
    name,
    label,
    field_type="text",
    required=False,
    options=None,
    help_text=None,
    rows=None,
    columns=None,
    item_label=None,
    target=None,
    upload_dir=None,
    accept=None,
):
    return {
        "name": name,
        "label": label,
        "type": field_type,
        "required": required,
        "options": options,
        "help_text": help_text,
        "rows": rows,
        "columns": columns,
        "item_label": item_label,
        "target": target,
        "upload_dir": upload_dir,
        "accept": accept,
    }


def shared_translation_fields():
    return [
        field("title", "Page title", required=True),
        field("short_description", "Short description", "textarea"),
        field("main_description", "Main description", "textarea"),
        field("seo_title", "SEO title"),
        field("seo_description", "SEO description", "textarea"),
    ]


def product_line_translation_sections():
    return [
        {
            "title": "Page introduction",
            "description": "The main public-facing copy shown at the top of the series page.",
            "fields": [
                field("title", "Page title", required=True),
                field("short_description", "Short description", "textarea", rows=3),
                field("main_description", "Main description", "textarea", rows=7),
            ],
        },
        {
            "title": "Highlights",
            "description": "Optional sections. Enter one item per line; leave a section blank to hide it on the website.",
            "fields": [
                field(
                    "key_features",
                    "Key features",
                    "textarea",
                    help_text="One feature per line.",
                    rows=6,
                ),
                field(
                    "applications",
                    "Applications",
                    "textarea",
                    help_text="One application per line.",
                    rows=6,
                ),
            ],
        },
        {
            "title": "Technical overview",
            "description": "Optional structured sections for detailed REC ranges. Leave unused sections blank.",
            "fields": [
                field(
                    "overview_specs",
                    "Overview specs",
                    "structured_rows",
                    columns=[
                        ("label", "Label"),
                        ("value", "Value"),
                    ],
                    item_label="specification",
                ),
                field(
                    "shell_styles",
                    "Shell styles",
                    "structured_rows",
                    columns=[
                        ("group", "Group"),
                        ("code", "Code"),
                        ("style", "Style"),
                        ("accessory_thread", "Accessory thread"),
                        ("mil_equivalent", "MIL equivalent"),
                        ("image_url", "Image URL"),
                    ],
                    item_label="shell style",
                ),
                field(
                    "connector_classes",
                    "Connector classes",
                    "structured_rows",
                    columns=[
                        ("reference", "Reference"),
                        ("description", "Description"),
                    ],
                    item_label="connector class",
                ),
                field(
                    "layouts",
                    "Insert layouts",
                    "structured_rows",
                    columns=[
                        ("arrangement", "Insert arrangement"),
                        ("service_rating", "Service rating"),
                        ("contact_number", "Contact number"),
                        ("contact_size", "Contact size"),
                        ("position_w", "Position W"),
                        ("position_x", "Position X"),
                        ("position_y", "Position Y"),
                        ("position_z", "Position Z"),
                    ],
                    item_label="insert layout",
                ),
                field(
                    "platings",
                    "Platings",
                    "structured_rows",
                    columns=[
                        ("reference", "Reference"),
                        ("description", "Description"),
                    ],
                    item_label="plating",
                ),
                field(
                    "downloads",
                    "Downloads",
                    "structured_rows",
                    columns=[
                        ("label", "Link label"),
                        ("url", "URL"),
                    ],
                    item_label="download",
                ),
                field(
                    "feature_sections",
                    "Feature sections",
                    "structured_rows",
                    columns=[
                        ("heading", "Heading"),
                        ("body", "Body"),
                        ("image_url", "Image URL"),
                    ],
                    item_label="feature section",
                    help_text="Optional illustrated sections shown beneath the main introduction.",
                ),
            ],
        },
        {
            "title": "Search engine preview",
            "description": "Optional metadata for search results. Use concise, descriptive copy.",
            "fields": [
                field("seo_title", "SEO title"),
                field("seo_description", "SEO description", "textarea", rows=3),
            ],
        },
    ]


def section_fields(sections):
    return [
        form_field
        for section in sections
        for form_field in section["fields"]
    ]


PRODUCT_LINE_TRANSLATION_SECTIONS = product_line_translation_sections()


CONTENT_TYPES = {
    "manufacturers": {
        "label": "Manufacturers",
        "model": Manufacturer,
        "translation_model": ManufacturerTranslation,
        "translation_parent_field": "manufacturer",
        "base_fields": [
            field("name", "Manufacturer name", required=True),
            field("slug", "Slug"),
            field(
                "logo_path",
                "Logo path or URL",
                help_text=(
                    "Use a full https:// image URL or a path relative to assets/, "
                    "for example images/manufacturers/example.svg."
                ),
            ),
            field(
                "logo_file",
                "Upload logo",
                "file",
                target="logo_path",
                upload_dir="images/manufacturers",
                accept="image/*,.svg",
                help_text="Optional. A new upload replaces the logo path or URL.",
            ),
            field("website_url", "Website URL"),
            field("public_enabled", "Public page enabled", "checkbox"),
            field("show_in_list", "Show in manufacturer list", "checkbox"),
            field("sort_order", "Sort order", "number"),
        ],
        "translation_fields": shared_translation_fields(),
    },
    "series": {
        "label": "Series",
        "model": ProductLine,
        "translation_model": ProductLineTranslation,
        "translation_parent_field": "product_line",
        "base_fields": [
            field("name", "Series name", required=True),
            field("slug", "Slug"),
            field("manufacturer_id", "Manufacturer", "select", options="manufacturers"),
            field("connector_style_id", "Connector style", "select", options="connector_styles"),
            field(
                "preview_image_path",
                "Preview image path or URL",
                help_text=(
                    "Shown on series cards. Use a full https:// image URL or "
                    "a path relative to assets/."
                ),
            ),
            field(
                "preview_image_file",
                "Upload preview image",
                "file",
                target="preview_image_path",
                upload_dir="images/products/previews",
                accept="image/*,.svg",
                help_text="Optional. A new upload replaces the preview image path or URL.",
            ),
            field("hero_image_path", "Hero image path", help_text="Optional path in assets/. Leave blank to use the default product photography."),
            field(
                "hero_image_file",
                "Upload hero image",
                "file",
                target="hero_image_path",
                upload_dir="images/products/heroes",
                help_text="Optional. Uploads replace the hero image path.",
            ),
            field("hero_image_position", "Hero image position", help_text="CSS position, for example center center or 60% center."),
            field("hero_overlay_strength", "Hero overlay strength", "number", help_text="0 to 100. Lower keeps image colours brighter."),
            field("public_enabled", "Public page enabled", "checkbox"),
            field("show_in_list", "Show in series list", "checkbox"),
            field("sort_order", "Sort order", "number"),
        ],
        "translation_sections": PRODUCT_LINE_TRANSLATION_SECTIONS,
        "translation_fields": section_fields(PRODUCT_LINE_TRANSLATION_SECTIONS),
    },
    "connector-styles": {
        "label": "Connector styles",
        "model": ConnectorStyle,
        "translation_model": ConnectorStyleTranslation,
        "translation_parent_field": "connector_style",
        "base_fields": [
            field("name", "Connector style name", required=True),
            field("standard_code", "Standard/specification code"),
            field("slug", "Slug"),
            field(
                "preview_image_file",
                "Upload preview image",
                "image",
                target="preview_image_path",
                upload_dir="images/products/connector-styles",
                accept=".jpg,.jpeg,.png,.webp,.gif",
                help_text="Optional. Choose a JPG, PNG, WebP or GIF for this connector style.",
            ),
            field("public_enabled", "Public page enabled", "checkbox"),
            field("show_in_list", "Show in connector style list", "checkbox"),
            field("sort_order", "Sort order", "number"),
        ],
        "translation_fields": shared_translation_fields()
        + [
            field("key_features", "Key features", "textarea"),
            field("applications", "Applications", "textarea"),
        ],
    },
    "standard-pages": {
        "label": "Standard pages",
        "model": StandardPage,
        "translation_model": StandardPageTranslation,
        "translation_parent_field": "standard_page",
        "base_fields": [
            field("slug", "Slug", required=True),
            field(
                "hero_image_path",
                "Hero image path or URL",
                help_text="Use a full https:// URL or a path relative to assets/.",
            ),
            field(
                "hero_image_file",
                "Upload hero image",
                "file",
                target="hero_image_path",
                upload_dir="images/general",
                accept="image/*,.svg",
                help_text="Optional. A new upload replaces the hero image path or URL.",
            ),
            field("public_enabled", "Public page enabled", "checkbox"),
            field("show_in_navigation", "Show in navigation", "checkbox"),
            field("sort_order", "Sort order", "number"),
        ],
        "translation_fields": [
            field("nav_label", "Navigation label"),
            field("title", "Page title", required=True),
            field("short_description", "Short description", "textarea"),
            field("main_description", "Main body text", "textarea"),
            field(
                "content_sections",
                "Content sections",
                "structured_rows",
                columns=[
                    ("heading", "Heading"),
                    ("body", "Body"),
                    ("image_url", "Image URL"),
                ],
                item_label="content section",
            ),
            field("seo_title", "SEO title"),
            field("seo_description", "SEO description", "textarea"),
        ],
    },
}


HOME_PAGE_FIELDS = [
    field("seo_title", "SEO title"),
    field("seo_description", "SEO description", "textarea"),
    field("hero_kicker", "Hero kicker"),
    field("hero_heading", "Hero heading", required=True),
    field("hero_intro", "Hero intro", "textarea"),
    field("primary_button_label", "Primary button label"),
    field("secondary_button_label", "Secondary button label"),
    field("panel_label", "Hero panel label"),
    field("panel_title", "Hero panel title"),
    field("panel_text", "Hero panel text", "textarea"),
    field("capabilities_heading", "Capabilities heading"),
    field("capabilities_intro", "Capabilities intro", "textarea"),
    field("capability_cards", "Capability cards", "textarea"),
    field("markets_heading", "Markets heading"),
    field("markets_intro", "Markets intro", "textarea"),
    field("market_cards", "Market cards", "textarea"),
]


REC_BRANDED_PRODUCTS_FIELDS = [
    field("nav_label", "Navigation label"),
    field("title", "Page title", required=True),
    field("short_description", "Short description", "textarea"),
    field("main_description", "Main body text", "textarea"),
    field("product_lines_heading", "Series heading"),
    field("product_lines_intro", "Series introduction", "textarea"),
    field("brochure_label", "Brochure button label"),
    field("brochure_url", "Brochure URL"),
    field("seo_title", "SEO title"),
    field("seo_description", "SEO description", "textarea"),
]


TEAM_PAGE_FIELDS = [
    field("nav_label", "Navigation label"),
    field("title", "Page title", required=True),
    field("short_description", "Short description", "textarea"),
    field("main_description", "Main body text", "textarea"),
    field("seo_title", "SEO title"),
    field("seo_description", "SEO description", "textarea"),
]


QUALITY_PAGE_FIELDS = [
    field("nav_label", "Navigation label"),
    field("title", "Page title", required=True),
    field("short_description", "Short description", "textarea"),
    field("main_description", "Main description", "textarea"),
    field("certificates_heading", "Certificates heading"),
    field("seo_title", "SEO title"),
    field("seo_description", "SEO description", "textarea"),
]


@admin_bp.app_context_processor
def inject_admin_context():
    return {
        "admin_language": admin_language,
        "admin_languages": ADMIN_LANGUAGES,
        "admin_t": admin_t,
        "admin_user": current_user,
        "content_types": CONTENT_TYPES,
        "csrf_token": csrf_token,
        "language_names": LANGUAGE_NAMES,
        "structured_rows": structured_rows,
        "supported_languages": SUPPORTED_LANGUAGES,
    }


@admin_bp.post("/language")
def set_language():
    validate_csrf()
    language = request.form.get("language", "")
    if language in ADMIN_LANGUAGES:
        session["admin_language"] = language
        session["admin_language_selected"] = True
    next_url = request.form.get("next", "")
    if not next_url.startswith("/admin") or next_url.startswith("//"):
        next_url = url_for("admin.dashboard")
    return redirect(next_url)


@admin_bp.route("/")
@login_required
def dashboard():
    counts = {
        key: spec["model"].query.count()
        for key, spec in CONTENT_TYPES.items()
    }
    part_count = Part.query.count()
    industry_count = Industry.query.count()
    open_todo_count = TodoItem.query.filter(
        TodoItem.status.in_(("todo", "in_progress"))
    ).count()
    rec_branded_products_page = RecBrandedProductsPage.query.first()
    team_page = TeamPage.query.first()
    quality_page = QualityPage.query.first()
    return render_template(
        "admin/dashboard.html",
        counts=counts,
        industry_count=industry_count,
        open_todo_count=open_todo_count,
        part_count=part_count,
        rec_branded_products_page=rec_branded_products_page,
        team_page=team_page,
        quality_page=quality_page,
    )


TODO_STATUSES = {"todo", "in_progress", "done"}
TODO_PRIORITIES = {"low", "normal", "high", "urgent"}


@admin_bp.route("/tasks", methods=["GET", "POST"])
@login_required
def todo_list():
    if request.method == "POST":
        validate_csrf()
        item = TodoItem(created_by_id=current_user().id)
        if apply_todo_form(item):
            db.session.add(item)
            db.session.commit()
            flash(admin_t("Task added to the shared list."), "success")
            return redirect(url_for("admin.todo_list"))

    view = request.args.get("view", "active")
    if view not in {"active", "done", "archived", "all"}:
        view = "active"
    query = TodoItem.query
    if view == "active":
        query = query.filter(TodoItem.status.in_(("todo", "in_progress")))
    elif view == "done":
        query = query.filter_by(status="done")
    elif view == "archived":
        query = query.filter_by(status="archived")
    else:
        query = query.filter(TodoItem.status != "archived")

    items = query.order_by(
        TodoItem.due_date.asc().nullslast(),
        TodoItem.created_at.desc(),
    ).all()
    users = User.query.filter_by(is_active=True).order_by(User.email.asc()).all()
    return render_template(
        "admin/todo_list.html",
        items=items,
        users=users,
        current_view=view,
        today=date.today(),
    )


@admin_bp.route("/tasks/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def todo_edit(item_id):
    item = TodoItem.query.get_or_404(item_id)
    if item.status == "archived":
        flash(admin_t("Restore this task before editing it."), "warning")
        return redirect(url_for("admin.todo_list", view="archived"))
    if request.method == "POST":
        validate_csrf()
        if apply_todo_form(item):
            db.session.commit()
            flash(admin_t("Task updated."), "success")
            return redirect(url_for("admin.todo_list"))
    users = User.query.filter_by(is_active=True).order_by(User.email.asc()).all()
    return render_template("admin/todo_form.html", item=item, users=users)


@admin_bp.post("/tasks/<int:item_id>/toggle")
@login_required
def todo_toggle(item_id):
    validate_csrf()
    item = TodoItem.query.get_or_404(item_id)
    user = current_user()
    if item.status == "done":
        item.status = "todo"
        item.completed_at = None
        item.completed_by_id = None
        message = "Task reopened."
    elif item.status != "archived":
        item.status = "done"
        item.completed_at = datetime.utcnow()
        item.completed_by_id = user.id
        message = "Task completed."
    else:
        item.status = "todo"
        message = "Task restored."
    db.session.commit()
    flash(admin_t(message), "success")
    return redirect(url_for("admin.todo_list", view=request.form.get("view", "active")))


@admin_bp.post("/tasks/<int:item_id>/archive")
@login_required
def todo_archive(item_id):
    validate_csrf()
    item = TodoItem.query.get_or_404(item_id)
    item.status = "archived"
    db.session.commit()
    flash(admin_t("Task archived. It can be restored later."), "success")
    return redirect(url_for("admin.todo_list", view=request.form.get("view", "active")))


def apply_todo_form(item):
    title = request.form.get("title", "").strip()
    if not title:
        flash(admin_t("Enter a task title."), "danger")
        return False

    status = request.form.get("status", "todo")
    priority = request.form.get("priority", "normal")
    raw_due_date = request.form.get("due_date", "").strip()
    raw_assignee_id = request.form.get("assignee_id", "").strip()
    if status not in TODO_STATUSES:
        status = "todo"
    if priority not in TODO_PRIORITIES:
        priority = "normal"
    try:
        due_date = date.fromisoformat(raw_due_date) if raw_due_date else None
    except ValueError:
        flash(admin_t("Enter a valid due date."), "danger")
        return False

    assignee = None
    if raw_assignee_id:
        if not raw_assignee_id.isdigit():
            flash(admin_t("Choose a valid assignee."), "danger")
            return False
        assignee = User.query.filter_by(
            id=int(raw_assignee_id), is_active=True
        ).first()
        if assignee is None:
            flash(admin_t("Choose a valid assignee."), "danger")
            return False

    previous_status = item.status
    item.title = title[:200]
    item.description = request.form.get("description", "").strip()
    item.status = status
    item.priority = priority
    item.due_date = due_date
    item.assignee = assignee
    if status == "done" and previous_status != "done":
        item.completed_at = datetime.utcnow()
        item.completed_by_id = current_user().id
    elif status != "done":
        item.completed_at = None
        item.completed_by_id = None
    return True


@admin_bp.route("/industries")
@login_required
def industries_index():
    industries = Industry.query.order_by(Industry.sort_order.asc(), Industry.name.asc()).all()
    return render_template("admin/industries_index.html", industries=industries)


@admin_bp.route("/industries/new", methods=["GET", "POST"])
@login_required
def industry_new():
    return edit_industry(Industry(public_enabled=True, sort_order=100), is_new=True)


@admin_bp.route("/industries/<int:industry_id>/edit", methods=["GET", "POST"])
@login_required
def industry_edit(industry_id):
    industry = Industry.query.get_or_404(industry_id)
    return edit_industry(industry, is_new=False)


def edit_industry(industry, is_new):
    if request.method == "POST":
        validate_csrf()
        industry.name = request.form.get("name", "").strip()
        industry.slug = slugify(request.form.get("slug", "").strip() or industry.name)
        industry.icon_path = request.form.get("icon_path", "").strip()
        uploaded_icon = save_uploaded_asset(
            "icon_file",
            "images/industries",
            slugify(industry.name) or "industry",
        )
        if uploaded_icon:
            industry.icon_path = uploaded_icon
        industry.public_enabled = "public_enabled" in request.form
        industry.sort_order = int(request.form.get("sort_order") or 0)
        if is_new:
            db.session.add(industry)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash(admin_t("That industry slug is already in use. Choose a different slug."), "danger")
        else:
            flash(admin_t("Industry saved."), "success")
            return redirect(url_for("admin.industries_index"))

    return render_template("admin/industry_form.html", industry=industry)


@admin_bp.route("/homepage", methods=["GET", "POST"])
@login_required
def homepage_edit():
    homepage = HomePage.query.first()
    if homepage is None:
        homepage = HomePage()
        db.session.add(homepage)
        db.session.commit()

    ensure_homepage_translations(homepage)
    if request.method == "POST":
        validate_csrf()
        for language in SUPPORTED_LANGUAGES:
            translation = homepage.translation(language)
            for form_field in HOME_PAGE_FIELDS:
                value = request.form.get(f"{language}_{form_field['name']}", "").strip()
                setattr(translation, form_field["name"], value)
        db.session.commit()
        flash(admin_t("Homepage saved."), "success")
        return redirect(url_for("admin.homepage_edit"))

    return render_template(
        "admin/homepage_form.html",
        homepage=homepage,
        fields=HOME_PAGE_FIELDS,
    )


@admin_bp.route("/rec-branded-products", methods=["GET", "POST"])
@login_required
def rec_branded_products_edit():
    page = RecBrandedProductsPage.query.first()
    if page is None:
        page = RecBrandedProductsPage()
        db.session.add(page)
        db.session.commit()

    ensure_rec_branded_products_translations(page)
    product_lines = ProductLine.query.order_by(
        ProductLine.sort_order.asc(), ProductLine.name.asc()
    ).all()

    if request.method == "POST":
        validate_csrf()
        page.public_enabled = "public_enabled" in request.form
        page.show_in_navigation = "show_in_navigation" in request.form
        page.sort_order = int(request.form.get("sort_order") or 0)
        selected_ids = {
            int(value)
            for value in request.form.getlist("product_line_ids")
            if value.isdigit()
        }
        page.product_lines = [
            product_line for product_line in product_lines if product_line.id in selected_ids
        ]
        for language in SUPPORTED_LANGUAGES:
            translation = page.translation(language)
            for form_field in REC_BRANDED_PRODUCTS_FIELDS:
                value = request.form.get(f"{language}_{form_field['name']}", "").strip()
                setattr(translation, form_field["name"], value)
        db.session.commit()
        flash(admin_t("REC branded products page saved."), "success")
        return redirect(url_for("admin.rec_branded_products_edit"))

    return render_template(
        "admin/rec_branded_products_form.html",
        page=page,
        fields=REC_BRANDED_PRODUCTS_FIELDS,
        product_lines=product_lines,
        selected_product_line_ids={product_line.id for product_line in page.product_lines},
    )


@admin_bp.route("/team", methods=["GET", "POST"])
@login_required
def team_edit():
    page = TeamPage.query.first()
    if page is None:
        page = TeamPage()
        db.session.add(page)
        db.session.commit()

    ensure_team_page_translations(page)
    if request.method == "POST":
        validate_csrf()
        page.public_enabled = "public_enabled" in request.form
        page.show_in_navigation = "show_in_navigation" in request.form
        page.sort_order = int(request.form.get("sort_order") or 0)
        for language in SUPPORTED_LANGUAGES:
            translation = page.translation(language)
            for form_field in TEAM_PAGE_FIELDS:
                value = request.form.get(f"{language}_{form_field['name']}", "").strip()
                setattr(translation, form_field["name"], value)
        replace_team_members(page)
        db.session.commit()
        flash(admin_t("Our Team page saved."), "success")
        return redirect(url_for("admin.team_edit"))

    return render_template(
        "admin/team_form.html",
        page=page,
        fields=TEAM_PAGE_FIELDS,
    )


@admin_bp.route("/quality", methods=["GET", "POST"])
@login_required
def quality_edit():
    page = QualityPage.query.first()
    if page is None:
        page = QualityPage()
        db.session.add(page)
        db.session.commit()

    ensure_quality_page_translations(page)
    if request.method == "POST":
        validate_csrf()
        page.public_enabled = "public_enabled" in request.form
        page.show_in_navigation = "show_in_navigation" in request.form
        page.sort_order = int(request.form.get("sort_order") or 0)
        for language in SUPPORTED_LANGUAGES:
            translation = page.translation(language)
            for form_field in QUALITY_PAGE_FIELDS:
                value = request.form.get(
                    f"{language}_{form_field['name']}", ""
                ).strip()
                setattr(translation, form_field["name"], value)
        replace_quality_certificates(page)
        db.session.commit()
        flash(admin_t("Quality page saved."), "success")
        return redirect(url_for("admin.quality_edit"))

    return render_template(
        "admin/quality_form.html",
        page=page,
        fields=QUALITY_PAGE_FIELDS,
    )


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        validate_csrf()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email, is_active=True).first()
        if user and check_password_hash(user.password_hash, password):
            selected_language = (
                admin_language() if session.get("admin_language_selected") else None
            )
            session.clear()
            session["admin_user_id"] = user.id
            if selected_language:
                session["admin_language"] = selected_language
            elif user.email.endswith("@recitalia.it"):
                session["admin_language"] = "it"
            csrf_token()
            return redirect(request.args.get("next") or url_for("admin.dashboard"))
        flash(admin_t("Email or password was not recognised."), "danger")
    return render_template("admin/login.html")


@admin_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    validate_csrf()
    session.clear()
    return redirect(url_for("admin.login"))


@admin_bp.route("/migration/source-pages", methods=["GET", "POST"])
@login_required
def migration_source_pages():
    results = []
    urls = ""
    if request.method == "POST":
        validate_csrf()
        urls = request.form.get("urls", "")
        parsed_urls = parse_url_lines(urls)
        if not parsed_urls:
            flash(admin_t("Paste at least one URL to export."), "warning")
        else:
            results = export_urls(parsed_urls, base_dir=current_app.config["BASE_DIR"])
            ok_count = sum(1 for result in results if result["status"] == "ok")
            flash(
                admin_t(
                    "Exported {ok_count} of {total} source pages.",
                    ok_count=ok_count,
                    total=len(results),
                ),
                "success" if ok_count == len(results) else "warning",
            )
    return render_template(
        "admin/migration_source_pages.html",
        urls=urls,
        results=results,
    )


@admin_bp.route("/catalogue/woocommerce-import", methods=["GET", "POST"])
@login_required
def woocommerce_import():
    default_path = current_app.config["BASE_DIR"] / DEFAULT_CATALOGUE_PATH
    csv_path = request.form.get("csv_path", str(default_path)).strip()
    analysis = None

    if request.method == "POST":
        validate_csrf()
        try:
            analysis = analyze_series_import(csv_path, existing_series_slugs())
        except OSError as error:
            flash(admin_t("Could not read CSV file: {error}", error=error), "danger")
            analysis = None
        else:
            if request.form.get("action") == "import":
                selected_slugs = set(request.form.getlist("series_slugs"))
                created_count = create_imported_series(analysis, selected_slugs)
                db.session.commit()
                flash(admin_t("Created {count} draft series records.", count=created_count), "success")
                return redirect(url_for("admin.content_index", content_type="series"))
            if request.form.get("action") == "import_parts":
                result = import_woocommerce_parts(csv_path)
                db.session.commit()
                flash(
                    admin_t(
                        "Imported {created} new parts, updated {updated} existing parts, skipped {skipped} rows.",
                        created=result["created_parts"],
                        updated=result["updated_parts"],
                        skipped=result["skipped_rows"],
                    ),
                    "success",
                )
                return redirect(url_for("admin.parts_manager"))

    return render_template(
        "admin/woocommerce_import.html",
        csv_path=csv_path,
        analysis=analysis,
    )


@admin_bp.route("/parts", methods=["GET", "POST"])
@login_required
def parts_manager():
    if request.method == "POST":
        validate_csrf()
        filters = parts_filters_from_request(request.form)
        action = request.form.get("action", "")
        if action == "set_field":
            updated_count = apply_part_mass_update_from_request(filters)
            db.session.commit()
            flash(admin_t("Mass updated {count} part numbers.", count=updated_count), "success")
            return redirect(parts_manager_redirect_url())

        bulk_action = request.form.get("bulk_action", "")
        if request.form.get("bulk_scope") == "filtered":
            updated_count = apply_part_bulk_action_to_query(
                filtered_parts_query(filters),
                bulk_action,
            )
            db.session.commit()
            flash(admin_t("Updated {count} matching part numbers.", count=updated_count), "success")
            return redirect(parts_manager_redirect_url())

        selected_ids = [
            int(value)
            for value in request.form.getlist("part_ids")
            if value.isdigit()
        ]
        if not selected_ids:
            flash(admin_t("Select at least one part number."), "warning")
            return redirect(parts_manager_redirect_url())
        updated_count = apply_part_bulk_action(selected_ids, bulk_action)
        db.session.commit()
        flash(admin_t("Updated {count} part numbers.", count=updated_count), "success")
        return redirect(parts_manager_redirect_url())

    page = positive_int_arg("page", 1)
    per_page = bounded_int_arg("per_page", 50, {25, 50, 100, 200})
    filters = parts_filters_from_request(request.args)
    query = filtered_parts_query(filters)
    pagination = query.order_by(Part.display_part_number.asc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False,
    )
    attribute_maps = admin_part_attribute_maps(pagination.items)
    return render_template(
        "admin/parts_index.html",
        parts=pagination.items,
        pagination=pagination,
        filters=filters,
        per_page=per_page,
        attribute_maps=attribute_maps,
        filter_options=parts_filter_options(),
        mass_update_options=parts_mass_update_options(),
    )


@admin_bp.route("/<content_type>")
@login_required
def content_index(content_type):
    spec = get_spec(content_type)
    items = spec["model"].query.order_by(spec["model"].sort_order.asc()).all()
    return render_template(
        "admin/content_index.html",
        content_type=content_type,
        spec=spec,
        items=items,
    )


@admin_bp.route("/product-lines")
@login_required
def legacy_product_lines_index():
    return redirect(url_for("admin.content_index", content_type="series"), code=301)


@admin_bp.route("/product-lines/new")
@login_required
def legacy_product_line_new():
    return redirect(url_for("admin.content_new", content_type="series"), code=301)


@admin_bp.route("/product-lines/<int:item_id>/edit")
@login_required
def legacy_product_line_edit(item_id):
    return redirect(
        url_for("admin.content_edit", content_type="series", item_id=item_id),
        code=301,
    )


@admin_bp.route("/<content_type>/new", methods=["GET", "POST"])
@login_required
def content_new(content_type):
    spec = get_spec(content_type)
    item = spec["model"]()
    set_defaults(item, spec)
    return edit_item(content_type, spec, item, is_new=True)


@admin_bp.route("/<content_type>/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def content_edit(content_type, item_id):
    spec = get_spec(content_type)
    item = spec["model"].query.get_or_404(item_id)
    return edit_item(content_type, spec, item, is_new=False)


def edit_item(content_type, spec, item, is_new):
    if request.method == "POST":
        validate_csrf()
        if content_type == "connector-styles":
            manufacturer_ids = request.form.getlist("related_manufacturer_ids", type=int)
            item.related_manufacturers = Manufacturer.query.filter(
                Manufacturer.id.in_(manufacturer_ids)
            ).all()
        apply_form(item, spec)
        if content_type == "series":
            replace_product_line_industries(item)
        if is_new:
            db.session.add(item)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash(admin_t("That slug is already in use. Choose a different slug."), "danger")
        else:
            flash(admin_t("Content saved."), "success")
            return redirect(url_for("admin.content_index", content_type=content_type))

    ensure_translations(item, spec)
    return render_template(
        "admin/content_form.html",
        content_type=content_type,
        spec=spec,
        item=item,
        options=select_options(),
        industries=Industry.query.filter_by(public_enabled=True).order_by(
            Industry.sort_order.asc(), Industry.name.asc()
        ).all() if content_type == "series" else [],
        industry_links=product_line_industry_link_map(item) if content_type == "series" else {},
    )


def apply_form(item, spec):
    for form_field in spec["base_fields"]:
        name = form_field["name"]
        if form_field["type"] in {"file", "image"}:
            uploaded_path = save_uploaded_asset(
                name,
                form_field["upload_dir"],
                slugify(getattr(item, "slug", "") or getattr(item, "name", "") or "asset"),
                image_only=form_field["type"] == "image",
            )
            if uploaded_path:
                setattr(item, form_field["target"] or name, uploaded_path)
            elif form_field["type"] == "image" and f"remove_{name}" in request.form:
                setattr(item, form_field["target"], "")
            continue
        if form_field["type"] == "checkbox":
            value = name in request.form
        elif form_field["type"] == "number":
            value = int(request.form.get(name) or 0)
            if name == "hero_overlay_strength":
                value = max(0, min(100, value))
        elif form_field["type"] == "select":
            raw_value = request.form.get(name) or None
            value = int(raw_value) if raw_value else None
        else:
            value = request.form.get(name, "").strip()
        setattr(item, name, value)

    if hasattr(item, "name") and not item.slug:
        item.slug = slugify(item.name)
    elif hasattr(item, "slug"):
        item.slug = slugify(item.slug)

    ensure_translations(item, spec)
    for language in SUPPORTED_LANGUAGES:
        translation = item.translation(language)
        for form_field in spec["translation_fields"]:
            if form_field["type"] == "structured_rows":
                value = serialize_structured_rows(language, form_field)
            else:
                value = request.form.get(
                    f"{language}_{form_field['name']}", ""
                ).strip()
            setattr(translation, form_field["name"], value)


def structured_rows(value, columns):
    rows = []
    for line in (value or "").splitlines():
        if not line.strip():
            continue
        values = [part.strip() for part in line.split("|")]
        rows.append(
            {
                column_name: values[index] if index < len(values) else ""
                for index, (column_name, _) in enumerate(columns)
            }
        )
    return rows


def serialize_structured_rows(language, form_field):
    prefix = f"{language}_{form_field['name']}__"
    columns = form_field["columns"]
    values_by_column = [
        request.form.getlist(prefix + column_name)
        for column_name, _ in columns
    ]
    row_count = max((len(values) for values in values_by_column), default=0)
    rows = []
    for index in range(row_count):
        values = [
            values[index].strip() if index < len(values) else ""
            for values in values_by_column
        ]
        if any(values):
            rows.append(" | ".join(values))
    return "\n".join(rows)


def product_line_industry_link_map(product_line):
    return {
        link.industry_id: link
        for link in product_line.industry_links
    }


def replace_product_line_industries(product_line):
    selected_ids = {
        int(value)
        for value in request.form.getlist("industry_ids")
        if value.isdigit()
    }
    industries = Industry.query.filter(Industry.id.in_(selected_ids)).all() if selected_ids else []
    existing = product_line_industry_link_map(product_line)
    product_line.industry_links = []
    for industry in industries:
        link = existing.get(industry.id) or ProductLineIndustry(industry=industry)
        prefix = f"industry_{industry.id}"
        link.sort_order = int(request.form.get(f"{prefix}_sort_order") or industry.sort_order or 0)
        link.tagline_en = request.form.get(f"{prefix}_tagline_en", "").strip()
        link.tagline_it = request.form.get(f"{prefix}_tagline_it", "").strip()
        product_line.industry_links.append(link)


def matches_image_format(uploaded_file, extension):
    header = uploaded_file.stream.read(16)
    uploaded_file.stream.seek(0)
    if extension in {".jpg", ".jpeg"}:
        return header.startswith(b"\xff\xd8\xff")
    if extension == ".png":
        return header.startswith(b"\x89PNG\r\n\x1a\n")
    if extension == ".gif":
        return header.startswith((b"GIF87a", b"GIF89a"))
    if extension == ".webp":
        return header.startswith(b"RIFF") and header[8:16] in {b"WEBPVP8 ", b"WEBPVP8L", b"WEBPVP8X"}
    return False


def save_uploaded_asset(field_name, upload_dir, name_hint, *, image_only=False):
    uploaded_file = request.files.get(field_name)
    if uploaded_file is None or not uploaded_file.filename:
        return ""
    original_name = secure_filename(uploaded_file.filename)
    if not original_name:
        return ""
    extension = Path(original_name).suffix.lower()
    if image_only and not matches_image_format(uploaded_file, extension):
        flash(admin_t("Preview image skipped. Choose a valid JPG, PNG, WebP or GIF."), "warning")
        return ""
    if extension not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".pdf"}:
        flash(admin_t("Skipped unsupported upload type for {field}.", field=field_name), "warning")
        return ""
    target_dir = current_app.config["BASE_DIR"] / "assets" / upload_dir
    target_dir.mkdir(parents=True, exist_ok=True)
    stem = secure_filename(name_hint) or Path(original_name).stem
    filename = f"{stem}{extension}"
    target_path = target_dir / filename
    counter = 2
    while target_path.exists():
        filename = f"{stem}-{counter}{extension}"
        target_path = target_dir / filename
        counter += 1
    uploaded_file.save(target_path)
    return f"{upload_dir}/{filename}".replace("\\", "/")


def ensure_translations(item, spec):
    existing = {translation.language: translation for translation in item.translations}
    for language in SUPPORTED_LANGUAGES:
        if language not in existing:
            translation = spec["translation_model"](language=language)
            setattr(translation, spec["translation_parent_field"], item)
            item.translations.append(translation)


def ensure_homepage_translations(homepage):
    existing = {translation.language: translation for translation in homepage.translations}
    for language in SUPPORTED_LANGUAGES:
        if language not in existing:
            homepage.translations.append(HomePageTranslation(language=language))


def ensure_rec_branded_products_translations(page):
    existing = {translation.language: translation for translation in page.translations}
    for language in SUPPORTED_LANGUAGES:
        if language not in existing:
            page.translations.append(
                RecBrandedProductsPageTranslation(language=language)
            )


def ensure_team_page_translations(page):
    existing = {translation.language: translation for translation in page.translations}
    for language in SUPPORTED_LANGUAGES:
        if language not in existing:
            page.translations.append(TeamPageTranslation(language=language))


def ensure_quality_page_translations(page):
    existing = {translation.language: translation for translation in page.translations}
    for language in SUPPORTED_LANGUAGES:
        if language not in existing:
            page.translations.append(QualityPageTranslation(language=language))


def replace_quality_certificates(page):
    certificate_ids = request.form.getlist("certificate_id")
    titles_en = request.form.getlist("certificate_title_en")
    titles_it = request.form.getlist("certificate_title_it")
    enabled_rows = set(request.form.getlist("certificate_public_enabled"))
    existing_by_id = {str(certificate.id): certificate for certificate in page.certificates}
    retained_certificates = []

    for index, title_en in enumerate(titles_en):
        title_en = title_en.strip()
        certificate_id = list_value(certificate_ids, index)
        certificate = existing_by_id.get(certificate_id)
        upload = request.files.get(f"certificate_file_{index}")

        if certificate is None:
            if not title_en:
                continue
            certificate = QualityCertificate(title_en=title_en, document_path="")

        uploaded_path, original_filename = save_certificate_upload(
            upload,
            title_en or certificate.title_en or "certificate",
        )
        if uploaded_path:
            certificate.document_path = uploaded_path
            certificate.original_filename = original_filename

        if not certificate.document_path:
            flash(
                admin_t(
                    "Certificate '{title}' was not saved because a valid PDF is required.",
                    title=title_en or admin_t("Untitled"),
                ),
                "warning",
            )
            continue

        certificate.title_en = title_en or certificate.title_en
        certificate.title_it = list_value(titles_it, index)
        certificate.sort_order = index * 10
        certificate.public_enabled = str(index) in enabled_rows
        retained_certificates.append(certificate)

    page.certificates = retained_certificates


def save_certificate_upload(uploaded_file, name_hint):
    if uploaded_file is None or not uploaded_file.filename:
        return "", ""
    original_name = secure_filename(uploaded_file.filename)
    if not original_name or Path(original_name).suffix.lower() != ".pdf":
        flash(admin_t("Certificate uploads must be PDF files."), "warning")
        return "", ""

    signature = uploaded_file.stream.read(5)
    uploaded_file.stream.seek(0)
    if signature != b"%PDF-":
        flash(admin_t("The certificate upload was not recognised as a valid PDF."), "warning")
        return "", ""

    upload_dir = "documents/certificates"
    target_dir = current_app.config["BASE_DIR"] / "assets" / upload_dir
    target_dir.mkdir(parents=True, exist_ok=True)
    stem = secure_filename(slugify(name_hint)) or "certificate"
    filename = f"{stem}.pdf"
    target_path = target_dir / filename
    counter = 2
    while target_path.exists():
        filename = f"{stem}-{counter}.pdf"
        target_path = target_dir / filename
        counter += 1
    uploaded_file.save(target_path)
    return f"{upload_dir}/{filename}", original_name


def replace_team_members(page):
    names = request.form.getlist("member_name")
    roles_en = request.form.getlist("member_role_en")
    roles_it = request.form.getlist("member_role_it")
    phones = request.form.getlist("member_phone")
    emails = request.form.getlist("member_email")
    profiles_en = request.form.getlist("member_profile_en")
    profiles_it = request.form.getlist("member_profile_it")
    image_paths = request.form.getlist("member_image_path")
    enabled_ids = set(request.form.getlist("member_public_enabled"))
    page.members.clear()
    for index, name in enumerate(names):
        name = name.strip()
        if not name:
            continue
        page.members.append(
            TeamMember(
                name=name,
                role_en=list_value(roles_en, index),
                role_it=list_value(roles_it, index),
                phone=list_value(phones, index),
                email=list_value(emails, index),
                profile_en=list_value(profiles_en, index),
                profile_it=list_value(profiles_it, index),
                image_path=list_value(image_paths, index),
                sort_order=index * 10,
                public_enabled=str(index) in enabled_ids,
            )
        )


def list_value(values, index):
    return values[index].strip() if index < len(values) else ""


def set_defaults(item, spec):
    for form_field in spec["base_fields"]:
        if form_field["type"] == "checkbox":
            setattr(item, form_field["name"], True)
        elif form_field["type"] == "number":
            setattr(item, form_field["name"], 100)


def select_options():
    return {
        "manufacturers": [(item.id, item.name) for item in Manufacturer.query.order_by(Manufacturer.name.asc()).all()],
        "connector_styles": [(item.id, item.name) for item in ConnectorStyle.query.order_by(ConnectorStyle.name.asc()).all()],
        "product_lines": [(item.id, item.name) for item in ProductLine.query.order_by(ProductLine.name.asc()).all()],
    }


def filtered_parts_query(filters):
    query = Part.query
    if filters["q"]:
        from sqlalchemy import or_

        q = filters["q"]
        normalized_q = normalize_part_number(q)
        query = query.filter(
            or_(
                Part.display_part_number.ilike(f"%{q}%"),
                Part.normalized_part_number.ilike(f"%{normalized_q}%"),
                Part.item_code.ilike(f"%{q}%"),
            )
        )
    if filters["public"] == "public":
        query = query.filter(Part.public_enabled.is_(True))
    elif filters["public"] == "hidden":
        query = query.filter(Part.public_enabled.is_(False))
    if filters["review_status"]:
        query = query.filter(Part.review_status == filters["review_status"])
    if filters["source_status"]:
        query = query.filter(Part.source_status == filters["source_status"])
    if filters["series"]:
        query = query.filter(
            Part.attributes.any(
                attribute_key="series",
                raw_value=filters["series"],
            )
        )
    return query


def parts_filters_from_request(values):
    return {
        "q": values.get("q", "").strip(),
        "public": values.get("public", "all") or "all",
        "review_status": values.get("review_status", ""),
        "source_status": values.get("source_status", ""),
        "series": values.get("series", ""),
    }


def parts_filter_options():
    return {
        "review_statuses": distinct_part_column_values(Part.review_status),
        "source_statuses": distinct_part_column_values(Part.source_status),
        "series": distinct_part_attribute_values("series"),
    }


def parts_mass_update_options():
    return {
        "fields": [
            ("manufacturer_id", "Linked manufacturer"),
            ("product_line_id", "Linked series"),
            ("connector_style_id", "Linked connector style"),
            ("review_status", "Review status"),
            ("source_status", "Source status"),
            ("attr:series", "Attribute: series"),
            ("attr:connector_style", "Attribute: connector style"),
            ("attr:shell_style", "Attribute: shell style"),
            ("attr:contact_gender", "Attribute: contact gender"),
            ("attr:contact_count", "Attribute: contact count"),
            ("attr:layout", "Attribute: layout"),
            ("attr:contact_termination", "Attribute: contact termination"),
            ("attr:coupling_style", "Attribute: coupling style"),
            ("attr:plating", "Attribute: plating"),
            ("attr:rohs", "Attribute: RoHS"),
            ("attr:max_amperage", "Attribute: max amperage"),
            ("attr:width_mm", "Attribute: width (mm)"),
            ("attr:material", "Attribute: material"),
            ("attr:ip_rating", "Attribute: IP rating"),
            ("attr:backshell", "Attribute: backshell"),
        ],
        "manufacturers": [(item.id, item.name) for item in Manufacturer.query.order_by(Manufacturer.name.asc()).all()],
        "series": [(item.id, item.name) for item in ProductLine.query.order_by(ProductLine.name.asc()).all()],
        "connector_styles": [(item.id, item.name) for item in ConnectorStyle.query.order_by(ConnectorStyle.name.asc()).all()],
    }


def distinct_part_column_values(column):
    return [
        value
        for (value,) in db.session.query(column).distinct().order_by(column.asc()).all()
        if value
    ]


def distinct_part_attribute_values(attribute_key):
    return [
        value
        for (value,) in (
            PartAttribute.query.with_entities(PartAttribute.raw_value)
            .filter(
                PartAttribute.attribute_key == attribute_key,
                PartAttribute.raw_value != "",
            )
            .distinct()
            .order_by(PartAttribute.raw_value.asc())
            .all()
        )
    ]


def admin_part_attribute_maps(parts):
    return {
        part.id: {
            attribute.attribute_key: attribute.raw_value
            for attribute in part.attributes
        }
        for part in parts
    }


def apply_part_bulk_action(selected_ids, action):
    parts = Part.query.filter(Part.id.in_(selected_ids)).all()
    for part in parts:
        if action == "publish":
            part.public_enabled = True
        elif action == "hide":
            part.public_enabled = False
        elif action == "approve":
            part.review_status = "approved"
        elif action == "pending":
            part.review_status = "pending"
        elif action == "publish_approve":
            part.public_enabled = True
            part.review_status = "approved"
    return len(parts)


def apply_part_bulk_action_to_query(query, action):
    values = part_bulk_action_values(action)
    if not values:
        return 0
    return query.update(values, synchronize_session=False)


def apply_part_mass_update_from_request(filters):
    target_field = request.form.get("target_field", "")
    target_value = request.form.get("target_value", "").strip()
    target_select_value = request.form.get("target_select_value", "").strip()
    linked_value_type, linked_value_id = parse_linked_mass_update_value(target_select_value)
    value = target_value
    query = filtered_parts_query(filters)
    if request.form.get("bulk_scope") != "filtered":
        selected_ids = [
            int(raw_id)
            for raw_id in request.form.getlist("part_ids")
            if raw_id.isdigit()
        ]
        if not selected_ids:
            return 0
        query = Part.query.filter(Part.id.in_(selected_ids))

    if target_field in {"manufacturer_id", "product_line_id", "connector_style_id"}:
        expected_type = target_field.removesuffix("_id")
        if linked_value_id is not None and linked_value_type == expected_type:
            value = str(linked_value_id)
        return query.update(
            {target_field: int(value) if value.isdigit() else None},
            synchronize_session=False,
        )
    if target_field in {"review_status", "source_status"}:
        if not value:
            return 0
        return query.update({target_field: value}, synchronize_session=False)
    if target_field.startswith("attr:"):
        attribute_key = target_field.split(":", 1)[1]
        if linked_value_id is not None:
            linked_label = linked_mass_update_label(linked_value_type, linked_value_id)
            if linked_label:
                value = linked_label
        part_ids = [part_id for (part_id,) in query.with_entities(Part.id).all()]
        set_part_attribute_values(part_ids, attribute_key, value)
        return len(part_ids)
    return 0


def parse_linked_mass_update_value(value):
    if ":" not in value:
        return None, None
    value_type, raw_id = value.split(":", 1)
    if value_type not in {"manufacturer", "product_line", "connector_style"}:
        return None, None
    if not raw_id.isdigit():
        return None, None
    return value_type, int(raw_id)


def linked_mass_update_label(value_type, value_id):
    model_by_type = {
        "manufacturer": Manufacturer,
        "product_line": ProductLine,
        "connector_style": ConnectorStyle,
    }
    model = model_by_type.get(value_type)
    if model is None:
        return ""
    item = model.query.get(value_id)
    return item.name if item else ""


def set_part_attribute_values(part_ids, attribute_key, value):
    if not part_ids:
        return
    existing_attributes = {
        attribute.part_id: attribute
        for attribute in PartAttribute.query.filter(
            PartAttribute.part_id.in_(part_ids),
            PartAttribute.attribute_key == attribute_key,
        ).all()
    }
    normalized_value = normalize_attribute_value(attribute_key, value)
    insert_rows = []
    for part_id in part_ids:
        attribute = existing_attributes.get(part_id)
        if attribute:
            attribute.raw_value = value
            attribute.normalized_value = normalized_value
        else:
            insert_rows.append(
                {
                    "part_id": part_id,
                    "attribute_key": attribute_key,
                    "raw_value": value,
                    "normalized_value": normalized_value,
                }
            )
    chunked_insert(PartAttribute.__table__, insert_rows)


def part_bulk_action_values(action):
    if action == "publish":
        return {"public_enabled": True}
    if action == "hide":
        return {"public_enabled": False}
    if action == "approve":
        return {"review_status": "approved"}
    if action == "pending":
        return {"review_status": "pending"}
    if action == "publish_approve":
        return {
            "public_enabled": True,
            "review_status": "approved",
        }
    return {}


def parts_manager_redirect_url():
    preserved = {
        key: request.form.get(key) or request.args.get(key)
        for key in ["q", "public", "review_status", "source_status", "series", "page", "per_page"]
        if request.form.get(key) or request.args.get(key)
    }
    return url_for("admin.parts_manager", **preserved)


def positive_int_arg(name, default):
    try:
        value = int(request.args.get(name, default))
    except (TypeError, ValueError):
        return default
    return max(value, 1)


def bounded_int_arg(name, default, allowed_values):
    try:
        value = int(request.args.get(name, default))
    except (TypeError, ValueError):
        return default
    return value if value in allowed_values else default


def normalize_part_number(value):
    return "".join(character for character in value.upper() if character.isalnum())


def existing_series_slugs():
    slugs = {series.slug for series in ProductLine.query.all()}
    if "rec-rms" in slugs:
        slugs.add("rms")
    return slugs


def create_imported_series(analysis, selected_slugs):
    created_count = 0
    manufacturers = manufacturer_alias_object_lookup()
    connector_styles = case_insensitive_lookup(ConnectorStyle.query.all())
    existing_slugs = existing_series_slugs()

    for candidate in analysis["series"]:
        if candidate["slug"] not in selected_slugs or candidate["slug"] in existing_slugs:
            continue

        canonical_slug = "rec-rms" if candidate["slug"] == "rms" else candidate["slug"]
        series = ProductLine(
            name=candidate["name"],
            slug=canonical_slug,
            manufacturer=best_manufacturer_match(candidate["manufacturers"], manufacturers),
            connector_style=best_lookup_match(candidate["connector_styles"], connector_styles),
            public_enabled=False,
            show_in_list=False,
            sort_order=100,
        )
        db.session.add(series)
        ensure_translations(series, CONTENT_TYPES["series"])
        for language in SUPPORTED_LANGUAGES:
            translation = series.translation(language)
            translation.title = candidate["name"]
        created_count += 1

    return created_count


def import_woocommerce_parts(csv_path):
    manufacturer_lookup = manufacturer_alias_id_lookup()
    connector_style_lookup = case_insensitive_id_lookup(ConnectorStyle.query.all())
    existing_parts = {
        normalized_part_number: part_id
        for normalized_part_number, part_id in Part.query.with_entities(
            Part.normalized_part_number, Part.id
        ).all()
    }
    batch = ImportBatch(
        source_type="wordpress",
        source_name="WooCommerce product catalogue",
        source_path=str(csv_path),
        status="importing",
    )
    db.session.add(batch)
    db.session.flush()

    result = {
        "created_parts": 0,
        "updated_parts": 0,
        "skipped_rows": 0,
        "error_rows": 0,
        "total_rows": 0,
    }
    parsed_rows = []
    new_parts = {}
    attributes_by_part = {}
    manufacturer_updates = {}

    for parsed_row in iter_woocommerce_part_rows(csv_path):
        result["total_rows"] += 1
        parsed_data = parsed_row["parsed_data"]
        normalized_part_number = parsed_data["normalized_part_number"]

        if not normalized_part_number:
            parsed_rows.append(
                {
                    "row": parsed_row,
                    "part_id": None,
                    "status": "skipped",
                    "message": "Missing part number.",
                }
            )
            result["skipped_rows"] += 1
            continue

        part_id = existing_parts.get(normalized_part_number)
        if part_id is None and normalized_part_number not in new_parts:
            new_parts[normalized_part_number] = {
                "display_part_number": parsed_data["display_part_number"],
                "normalized_part_number": normalized_part_number,
                "item_code": parsed_data["item_code"],
                "manufacturer_id": resolve_manufacturer_id(
                    parsed_data["attributes"].get("manufacturer", ""),
                    manufacturer_lookup,
                ),
                "connector_style_id": lookup_attribute_id(
                    parsed_data["attributes"], "connector_style", connector_style_lookup
                ),
                "public_enabled": False,
                "source_status": "imported",
                "review_status": "pending",
            }
        parsed_rows.append(
            {
                "row": parsed_row,
                "part_id": part_id,
                "status": "matched" if part_id else "imported",
                "message": "",
            }
        )

    created_part_ids = bulk_insert_parts(new_parts)
    existing_parts.update(created_part_ids)
    result["created_parts"] = len(created_part_ids)

    import_row_mappings = []
    source_mappings = []
    for parsed in parsed_rows:
        parsed_row = parsed["row"]
        parsed_data = parsed_row["parsed_data"]
        normalized_part_number = parsed_data["normalized_part_number"]
        part_id = parsed["part_id"] or existing_parts.get(normalized_part_number)

        import_row_mappings.append(
            {
                "import_batch_id": batch.id,
                "row_number": parsed_row["row_number"],
                "source_record_id": parsed_data["source_record_id"],
                "status": parsed["status"],
                "message": parsed["message"],
                "raw_data": parsed_row["raw_data"],
                "parsed_data": parsed_data,
            }
        )

        if not part_id:
            continue

        manufacturer_id = resolve_manufacturer_id(
            parsed_data["attributes"].get("manufacturer", ""),
            manufacturer_lookup,
        )
        if manufacturer_id:
            manufacturer_updates.setdefault(manufacturer_id, set()).add(part_id)

        if parsed["part_id"]:
            result["updated_parts"] += 1

        source_mappings.append(
            {
                "part_id": part_id,
                "import_batch_id": batch.id,
                "source_type": "wordpress",
                "source_record_id": parsed_data["source_record_id"],
                "source_item_code": parsed_data["item_code"],
                "source_display_name": parsed_data["display_part_number"],
                "raw_data": parsed_row["raw_data"],
            }
        )
        collect_part_attributes(
            attributes_by_part,
            part_id,
            parsed_data["attributes"],
        )

    chunked_insert(ImportRow.__table__, import_row_mappings)
    chunked_insert(PartSource.__table__, source_mappings)
    bulk_upsert_part_attributes(attributes_by_part)
    for manufacturer_id, part_ids in manufacturer_updates.items():
        db.session.execute(
            Part.__table__.update()
            .where(Part.id.in_(part_ids))
            .values(manufacturer_id=manufacturer_id)
        )

    batch.total_rows = result["total_rows"]
    batch.imported_rows = len(source_mappings)
    batch.skipped_rows = result["skipped_rows"]
    batch.error_rows = result["error_rows"]
    batch.status = "completed"
    return result


def bulk_insert_parts(new_parts):
    if not new_parts:
        return {}
    created = {}
    part_rows = list(new_parts.values())
    for chunk in chunks(part_rows, 1000):
        rows = db.session.execute(
            Part.__table__.insert().returning(
                Part.id,
                Part.normalized_part_number,
            ),
            chunk,
        ).all()
        created.update(
            {
                normalized_part_number: part_id
                for part_id, normalized_part_number in rows
            }
        )
    return created


def chunked_insert(table, rows, chunk_size=1000):
    if not rows:
        return
    for chunk in chunks(rows, chunk_size):
        db.session.execute(table.insert(), chunk)


def chunks(values, chunk_size):
    for index in range(0, len(values), chunk_size):
        yield values[index : index + chunk_size]


def lookup_attribute_id(attributes, key, lookup):
    value = attributes.get(key, "").strip().lower()
    return lookup.get(value) if value else None


def collect_part_attributes(attributes_by_part, part_id, attributes):
    allowed_keys = {definition["key"] for definition in CATALOGUE_ATTRIBUTES}
    for key, value in attributes.items():
        if key not in allowed_keys:
            continue
        value = value.strip()
        if not value:
            continue
        attribute_values = attributes_by_part.setdefault(part_id, {}).setdefault(
            key,
            {
                "raw_values": [],
                "normalized_values": [],
            },
        )
        append_unique(attribute_values["raw_values"], value)
        append_unique(attribute_values["normalized_values"], normalize_attribute_value(key, value))


def bulk_upsert_part_attributes(attributes_by_part):
    if not attributes_by_part:
        return

    part_ids = list(attributes_by_part)
    existing_attributes = {
        (part_id, key): (attribute_id, raw_value, normalized_value)
        for part_id, key, attribute_id, raw_value, normalized_value in (
            PartAttribute.query.with_entities(
                PartAttribute.part_id,
                PartAttribute.attribute_key,
                PartAttribute.id,
                PartAttribute.raw_value,
                PartAttribute.normalized_value,
            )
            .filter(PartAttribute.part_id.in_(part_ids))
            .all()
        )
    }
    insert_rows = []
    for part_id, attributes in attributes_by_part.items():
        for key, values in attributes.items():
            raw_value = " | ".join(values["raw_values"])
            normalized_value = " | ".join(values["normalized_values"])
            existing = existing_attributes.get((part_id, key))
            if existing:
                attribute_id, existing_raw, existing_normalized = existing
                merged_raw = merge_pipe_values(existing_raw, raw_value)
                merged_normalized = merge_pipe_values(existing_normalized, normalized_value)
                if merged_raw != existing_raw or merged_normalized != existing_normalized:
                    db.session.execute(
                        PartAttribute.__table__.update()
                        .where(PartAttribute.id == attribute_id)
                        .values(
                            raw_value=merged_raw,
                            normalized_value=merged_normalized,
                        )
                    )
            else:
                insert_rows.append(
                    {
                        "part_id": part_id,
                        "attribute_key": key,
                        "raw_value": raw_value,
                        "normalized_value": normalized_value,
                    }
                )
    chunked_insert(PartAttribute.__table__, insert_rows)


def append_unique(values, value):
    if value and value not in values:
        values.append(value)


def merge_pipe_values(existing, incoming):
    values = []
    for value in (existing or "").split(" | ") + (incoming or "").split(" | "):
        append_unique(values, value.strip())
    return " | ".join(values)


def normalize_attribute_value(key, value):
    value = value.strip()
    if key == "rohs":
        lowered = value.lower()
        if lowered in {"yes", "y", "true", "1"}:
            return "yes"
        if lowered in {"no", "n", "false", "0"}:
            return "no"
    return value


def case_insensitive_id_lookup(items):
    return {item.name.strip().lower(): item.id for item in items if item.name}


def case_insensitive_lookup(items):
    return {item.name.strip().lower(): item for item in items if item.name}


def best_lookup_match(values, lookup):
    for value, _count in values:
        match = lookup.get(value.strip().lower())
        if match:
            return match
    return None


def best_manufacturer_match(values, lookup):
    for value, _count in values:
        match = lookup.get(normalize_manufacturer_name(value))
        if match:
            return match
    return None


def get_spec(content_type):
    if content_type not in CONTENT_TYPES:
        from flask import abort

        abort(404)
    return CONTENT_TYPES[content_type]


def slugify(value):
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "page"
