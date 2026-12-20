from datetime import datetime

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class TimestampMixin:
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )


class TranslationMixin:
    language = db.Column(db.String(2), nullable=False)
    title = db.Column(db.String(180), nullable=False, default="")
    short_description = db.Column(db.Text, nullable=False, default="")
    main_description = db.Column(db.Text, nullable=False, default="")
    seo_title = db.Column(db.String(180), nullable=False, default="")
    seo_description = db.Column(db.String(260), nullable=False, default="")


class User(db.Model, TimestampMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)


class TodoItem(db.Model, TimestampMixin):
    __tablename__ = "todo_items"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False, default="")
    status = db.Column(db.String(20), nullable=False, default="todo", index=True)
    priority = db.Column(db.String(20), nullable=False, default="normal", index=True)
    due_date = db.Column(db.Date)
    assignee_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    created_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    completed_by_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"))
    completed_at = db.Column(db.DateTime)

    assignee = db.relationship("User", foreign_keys=[assignee_id])
    created_by = db.relationship("User", foreign_keys=[created_by_id])
    completed_by = db.relationship("User", foreign_keys=[completed_by_id])


class MediaFile(db.Model, TimestampMixin):
    __tablename__ = "media_files"

    id = db.Column(db.Integer, primary_key=True)
    original_filename = db.Column(db.String(255), nullable=False)
    storage_path = db.Column(db.String(500), nullable=False)
    alt_text_en = db.Column(db.String(255), nullable=False, default="")
    alt_text_it = db.Column(db.String(255), nullable=False, default="")


class HomePage(db.Model, TimestampMixin):
    __tablename__ = "home_pages"

    id = db.Column(db.Integer, primary_key=True)
    translations = db.relationship(
        "HomePageTranslation",
        cascade="all, delete-orphan",
        back_populates="home_page",
        lazy="selectin",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class HomePageTranslation(db.Model):
    __tablename__ = "home_page_translations"
    __table_args__ = (db.UniqueConstraint("home_page_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    home_page_id = db.Column(db.Integer, db.ForeignKey("home_pages.id"), nullable=False)
    home_page = db.relationship("HomePage", back_populates="translations")
    language = db.Column(db.String(2), nullable=False)
    seo_title = db.Column(db.String(180), nullable=False, default="")
    seo_description = db.Column(db.String(260), nullable=False, default="")
    hero_kicker = db.Column(db.String(120), nullable=False, default="")
    hero_heading = db.Column(db.String(180), nullable=False, default="")
    hero_intro = db.Column(db.Text, nullable=False, default="")
    primary_button_label = db.Column(db.String(80), nullable=False, default="")
    secondary_button_label = db.Column(db.String(80), nullable=False, default="")
    panel_label = db.Column(db.String(80), nullable=False, default="")
    panel_title = db.Column(db.String(160), nullable=False, default="")
    panel_text = db.Column(db.Text, nullable=False, default="")
    capabilities_heading = db.Column(db.String(160), nullable=False, default="")
    capabilities_intro = db.Column(db.Text, nullable=False, default="")
    capability_cards = db.Column(db.Text, nullable=False, default="")
    markets_heading = db.Column(db.String(160), nullable=False, default="")
    markets_intro = db.Column(db.Text, nullable=False, default="")
    market_cards = db.Column(db.Text, nullable=False, default="")


class Manufacturer(db.Model, TimestampMixin):
    __tablename__ = "manufacturers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    logo_path = db.Column(db.String(500), nullable=False, default="")
    website_url = db.Column(db.String(500), nullable=False, default="")
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_list = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    aliases = db.relationship(
        "ManufacturerAlias",
        cascade="all, delete-orphan",
        back_populates="manufacturer",
        lazy="selectin",
    )
    translations = db.relationship(
        "ManufacturerTranslation",
        cascade="all, delete-orphan",
        back_populates="manufacturer",
        lazy="selectin",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class ManufacturerAlias(db.Model, TimestampMixin):
    __tablename__ = "manufacturer_aliases"

    id = db.Column(db.Integer, primary_key=True)
    manufacturer_id = db.Column(
        db.Integer,
        db.ForeignKey("manufacturers.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    source_name = db.Column(db.String(180), nullable=False)
    normalized_name = db.Column(db.String(180), nullable=False, unique=True, index=True)
    manufacturer = db.relationship("Manufacturer", back_populates="aliases")


class SchemaMigration(db.Model):
    __tablename__ = "schema_migrations"

    version = db.Column(db.String(100), primary_key=True)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class ManufacturerTranslation(db.Model, TranslationMixin):
    __tablename__ = "manufacturer_translations"
    __table_args__ = (db.UniqueConstraint("manufacturer_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    manufacturer_id = db.Column(
        db.Integer, db.ForeignKey("manufacturers.id"), nullable=False
    )
    manufacturer = db.relationship("Manufacturer", back_populates="translations")


connector_style_manufacturers = db.Table(
    "connector_style_manufacturers",
    db.Column("connector_style_id", db.ForeignKey("connector_styles.id", ondelete="CASCADE"), primary_key=True),
    db.Column("manufacturer_id", db.ForeignKey("manufacturers.id", ondelete="CASCADE"), primary_key=True),
)


class ConnectorStyle(db.Model, TimestampMixin):
    __tablename__ = "connector_styles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    standard_code = db.Column(db.String(120), nullable=False, default="")
    preview_image_path = db.Column(db.String(500), nullable=False, default="")
    related_manufacturers = db.relationship(
        "Manufacturer",
        secondary=connector_style_manufacturers,
        order_by="Manufacturer.name",
    )
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_list = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    translations = db.relationship(
        "ConnectorStyleTranslation",
        cascade="all, delete-orphan",
        back_populates="connector_style",
        lazy="selectin",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class ConnectorStyleTranslation(db.Model, TranslationMixin):
    __tablename__ = "connector_style_translations"
    __table_args__ = (db.UniqueConstraint("connector_style_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    connector_style_id = db.Column(
        db.Integer, db.ForeignKey("connector_styles.id"), nullable=False
    )
    connector_style = db.relationship("ConnectorStyle", back_populates="translations")
    key_features = db.Column(db.Text, nullable=False, default="")
    applications = db.Column(db.Text, nullable=False, default="")


class ProductLine(db.Model, TimestampMixin):
    __tablename__ = "product_lines"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturers.id"))
    connector_style_id = db.Column(db.Integer, db.ForeignKey("connector_styles.id"))
    preview_image_path = db.Column(db.String(500), nullable=False, default="")
    hero_image_path = db.Column(db.String(500), nullable=False, default="")
    hero_image_position = db.Column(db.String(80), nullable=False, default="center center")
    hero_overlay_strength = db.Column(db.Integer, nullable=False, default=55)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_list = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    manufacturer = db.relationship("Manufacturer")
    connector_style = db.relationship("ConnectorStyle")
    translations = db.relationship(
        "ProductLineTranslation",
        cascade="all, delete-orphan",
        back_populates="product_line",
        lazy="selectin",
    )
    industry_links = db.relationship(
        "ProductLineIndustry",
        cascade="all, delete-orphan",
        back_populates="product_line",
        lazy="selectin",
        order_by="ProductLineIndustry.sort_order",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class ProductLineTranslation(db.Model, TranslationMixin):
    __tablename__ = "product_line_translations"
    __table_args__ = (db.UniqueConstraint("product_line_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    product_line_id = db.Column(db.Integer, db.ForeignKey("product_lines.id"), nullable=False)
    product_line = db.relationship("ProductLine", back_populates="translations")
    key_features = db.Column(db.Text, nullable=False, default="")
    applications = db.Column(db.Text, nullable=False, default="")
    overview_specs = db.Column(db.Text, nullable=False, default="")
    shell_styles = db.Column(db.Text, nullable=False, default="")
    connector_classes = db.Column(db.Text, nullable=False, default="")
    layouts = db.Column(db.Text, nullable=False, default="")
    platings = db.Column(db.Text, nullable=False, default="")
    downloads = db.Column(db.Text, nullable=False, default="")
    feature_sections = db.Column(db.Text, nullable=False, default="")


class Industry(db.Model, TimestampMixin):
    __tablename__ = "industries"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    icon_path = db.Column(db.String(500), nullable=False, default="")
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    product_line_links = db.relationship(
        "ProductLineIndustry",
        cascade="all, delete-orphan",
        back_populates="industry",
        lazy="selectin",
    )


class ProductLineIndustry(db.Model, TimestampMixin):
    __tablename__ = "product_line_industries"
    __table_args__ = (
        db.UniqueConstraint("product_line_id", "industry_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    product_line_id = db.Column(db.Integer, db.ForeignKey("product_lines.id"), nullable=False)
    industry_id = db.Column(db.Integer, db.ForeignKey("industries.id"), nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    tagline_en = db.Column(db.String(180), nullable=False, default="")
    tagline_it = db.Column(db.String(180), nullable=False, default="")
    product_line = db.relationship("ProductLine", back_populates="industry_links")
    industry = db.relationship("Industry", back_populates="product_line_links")

    def tagline(self, language):
        return self.tagline_it if language == "it" else self.tagline_en


class Series(db.Model, TimestampMixin):
    __tablename__ = "series"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturers.id"))
    product_line_id = db.Column(db.Integer, db.ForeignKey("product_lines.id"))
    connector_style_id = db.Column(db.Integer, db.ForeignKey("connector_styles.id"))
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_list = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    manufacturer = db.relationship("Manufacturer")
    product_line = db.relationship("ProductLine")
    connector_style = db.relationship("ConnectorStyle")
    translations = db.relationship(
        "SeriesTranslation",
        cascade="all, delete-orphan",
        back_populates="series",
        lazy="selectin",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class SeriesTranslation(db.Model, TranslationMixin):
    __tablename__ = "series_translations"
    __table_args__ = (db.UniqueConstraint("series_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    series_id = db.Column(db.Integer, db.ForeignKey("series.id"), nullable=False)
    series = db.relationship("Series", back_populates="translations")
    key_features = db.Column(db.Text, nullable=False, default="")
    applications = db.Column(db.Text, nullable=False, default="")


class Part(db.Model, TimestampMixin):
    __tablename__ = "parts"

    id = db.Column(db.Integer, primary_key=True)
    display_part_number = db.Column(db.String(180), nullable=False, index=True)
    normalized_part_number = db.Column(db.String(180), nullable=False, unique=True, index=True)
    item_code = db.Column(db.String(180), nullable=False, default="", index=True)
    manufacturer_id = db.Column(db.Integer, db.ForeignKey("manufacturers.id"))
    product_line_id = db.Column(db.Integer, db.ForeignKey("product_lines.id"))
    connector_style_id = db.Column(db.Integer, db.ForeignKey("connector_styles.id"))
    public_enabled = db.Column(db.Boolean, default=False, nullable=False)
    source_status = db.Column(db.String(40), nullable=False, default="imported", index=True)
    review_status = db.Column(db.String(40), nullable=False, default="pending", index=True)
    manufacturer = db.relationship("Manufacturer")
    product_line = db.relationship("ProductLine")
    connector_style = db.relationship("ConnectorStyle")
    sources = db.relationship(
        "PartSource",
        cascade="all, delete-orphan",
        back_populates="part",
        lazy="selectin",
    )
    attributes = db.relationship(
        "PartAttribute",
        cascade="all, delete-orphan",
        back_populates="part",
        lazy="selectin",
    )


class ImportBatch(db.Model, TimestampMixin):
    __tablename__ = "import_batches"

    id = db.Column(db.Integer, primary_key=True)
    source_type = db.Column(db.String(80), nullable=False, index=True)
    source_name = db.Column(db.String(180), nullable=False, default="")
    source_path = db.Column(db.String(500), nullable=False, default="")
    status = db.Column(db.String(40), nullable=False, default="preview", index=True)
    total_rows = db.Column(db.Integer, nullable=False, default=0)
    imported_rows = db.Column(db.Integer, nullable=False, default=0)
    skipped_rows = db.Column(db.Integer, nullable=False, default=0)
    error_rows = db.Column(db.Integer, nullable=False, default=0)
    notes = db.Column(db.Text, nullable=False, default="")
    rows = db.relationship(
        "ImportRow",
        cascade="all, delete-orphan",
        back_populates="batch",
        lazy="selectin",
    )
    part_sources = db.relationship(
        "PartSource",
        back_populates="import_batch",
        lazy="selectin",
    )


class ImportRow(db.Model, TimestampMixin):
    __tablename__ = "import_rows"
    __table_args__ = (
        db.UniqueConstraint("import_batch_id", "row_number"),
    )

    id = db.Column(db.Integer, primary_key=True)
    import_batch_id = db.Column(db.Integer, db.ForeignKey("import_batches.id"), nullable=False)
    row_number = db.Column(db.Integer, nullable=False)
    source_record_id = db.Column(db.String(180), nullable=False, default="", index=True)
    status = db.Column(db.String(40), nullable=False, default="pending", index=True)
    message = db.Column(db.Text, nullable=False, default="")
    raw_data = db.Column(db.JSON, nullable=False, default=dict)
    parsed_data = db.Column(db.JSON, nullable=False, default=dict)
    batch = db.relationship("ImportBatch", back_populates="rows")


class PartSource(db.Model, TimestampMixin):
    __tablename__ = "part_sources"

    id = db.Column(db.Integer, primary_key=True)
    part_id = db.Column(db.Integer, db.ForeignKey("parts.id"), nullable=False)
    import_batch_id = db.Column(db.Integer, db.ForeignKey("import_batches.id"))
    source_type = db.Column(db.String(80), nullable=False, index=True)
    source_record_id = db.Column(db.String(180), nullable=False, default="", index=True)
    source_item_code = db.Column(db.String(180), nullable=False, default="", index=True)
    source_display_name = db.Column(db.String(180), nullable=False, default="")
    raw_data = db.Column(db.JSON, nullable=False, default=dict)
    part = db.relationship("Part", back_populates="sources")
    import_batch = db.relationship("ImportBatch", back_populates="part_sources")


class PartAttribute(db.Model, TimestampMixin):
    __tablename__ = "part_attributes"
    __table_args__ = (
        db.UniqueConstraint("part_id", "attribute_key"),
    )

    id = db.Column(db.Integer, primary_key=True)
    part_id = db.Column(db.Integer, db.ForeignKey("parts.id"), nullable=False)
    attribute_key = db.Column(db.String(80), nullable=False, index=True)
    raw_value = db.Column(db.Text, nullable=False, default="")
    normalized_value = db.Column(db.Text, nullable=False, default="")
    part = db.relationship("Part", back_populates="attributes")


rec_branded_products_page_product_lines = db.Table(
    "rec_branded_products_page_product_lines",
    db.Column(
        "page_id",
        db.Integer,
        db.ForeignKey("rec_branded_products_pages.id"),
        primary_key=True,
    ),
    db.Column(
        "product_line_id",
        db.Integer,
        db.ForeignKey("product_lines.id"),
        primary_key=True,
    ),
)


class RecBrandedProductsPage(db.Model, TimestampMixin):
    __tablename__ = "rec_branded_products_pages"

    id = db.Column(db.Integer, primary_key=True)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_navigation = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=30, nullable=False)
    product_lines = db.relationship(
        "ProductLine",
        secondary=rec_branded_products_page_product_lines,
        lazy="selectin",
    )
    translations = db.relationship(
        "RecBrandedProductsPageTranslation",
        cascade="all, delete-orphan",
        back_populates="page",
        lazy="selectin",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class RecBrandedProductsPageTranslation(db.Model):
    __tablename__ = "rec_branded_products_page_translations"
    __table_args__ = (db.UniqueConstraint("page_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(
        db.Integer, db.ForeignKey("rec_branded_products_pages.id"), nullable=False
    )
    page = db.relationship("RecBrandedProductsPage", back_populates="translations")
    language = db.Column(db.String(2), nullable=False)
    nav_label = db.Column(db.String(80), nullable=False, default="")
    title = db.Column(db.String(180), nullable=False, default="")
    short_description = db.Column(db.Text, nullable=False, default="")
    main_description = db.Column(db.Text, nullable=False, default="")
    product_lines_heading = db.Column(db.String(180), nullable=False, default="")
    product_lines_intro = db.Column(db.Text, nullable=False, default="")
    brochure_label = db.Column(db.String(80), nullable=False, default="")
    brochure_url = db.Column(db.String(500), nullable=False, default="")
    seo_title = db.Column(db.String(180), nullable=False, default="")
    seo_description = db.Column(db.String(260), nullable=False, default="")


class TeamPage(db.Model, TimestampMixin):
    __tablename__ = "team_pages"

    id = db.Column(db.Integer, primary_key=True)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_navigation = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=40, nullable=False)
    translations = db.relationship(
        "TeamPageTranslation",
        cascade="all, delete-orphan",
        back_populates="page",
        lazy="selectin",
    )
    members = db.relationship(
        "TeamMember",
        cascade="all, delete-orphan",
        back_populates="page",
        lazy="selectin",
        order_by="TeamMember.sort_order",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class TeamPageTranslation(db.Model):
    __tablename__ = "team_page_translations"
    __table_args__ = (db.UniqueConstraint("page_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(db.Integer, db.ForeignKey("team_pages.id"), nullable=False)
    page = db.relationship("TeamPage", back_populates="translations")
    language = db.Column(db.String(2), nullable=False)
    nav_label = db.Column(db.String(80), nullable=False, default="")
    title = db.Column(db.String(180), nullable=False, default="")
    short_description = db.Column(db.Text, nullable=False, default="")
    main_description = db.Column(db.Text, nullable=False, default="")
    seo_title = db.Column(db.String(180), nullable=False, default="")
    seo_description = db.Column(db.String(260), nullable=False, default="")


class TeamMember(db.Model, TimestampMixin):
    __tablename__ = "team_members"

    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(db.Integer, db.ForeignKey("team_pages.id"), nullable=False)
    page = db.relationship("TeamPage", back_populates="members")
    name = db.Column(db.String(180), nullable=False)
    role_en = db.Column(db.String(255), nullable=False, default="")
    role_it = db.Column(db.String(255), nullable=False, default="")
    phone = db.Column(db.String(80), nullable=False, default="")
    email = db.Column(db.String(255), nullable=False, default="")
    profile_en = db.Column(db.Text, nullable=False, default="")
    profile_it = db.Column(db.Text, nullable=False, default="")
    image_path = db.Column(db.String(500), nullable=False, default="")
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)

    def role(self, language):
        return self.role_it if language == "it" else self.role_en

    def profile(self, language):
        return self.profile_it if language == "it" else self.profile_en


class QualityPage(db.Model, TimestampMixin):
    __tablename__ = "quality_pages"

    id = db.Column(db.Integer, primary_key=True)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_navigation = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=50, nullable=False)
    translations = db.relationship(
        "QualityPageTranslation",
        cascade="all, delete-orphan",
        back_populates="page",
        lazy="selectin",
    )
    certificates = db.relationship(
        "QualityCertificate",
        cascade="all, delete-orphan",
        back_populates="page",
        lazy="selectin",
        order_by="QualityCertificate.sort_order",
    )

    def translation(self, language):
        return get_translation(self.translations, language)


class QualityPageTranslation(db.Model):
    __tablename__ = "quality_page_translations"
    __table_args__ = (db.UniqueConstraint("page_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(db.Integer, db.ForeignKey("quality_pages.id"), nullable=False)
    page = db.relationship("QualityPage", back_populates="translations")
    language = db.Column(db.String(2), nullable=False)
    nav_label = db.Column(db.String(80), nullable=False, default="")
    title = db.Column(db.String(180), nullable=False, default="")
    short_description = db.Column(db.Text, nullable=False, default="")
    main_description = db.Column(db.Text, nullable=False, default="")
    certificates_heading = db.Column(db.String(180), nullable=False, default="")
    seo_title = db.Column(db.String(180), nullable=False, default="")
    seo_description = db.Column(db.String(260), nullable=False, default="")


class QualityCertificate(db.Model, TimestampMixin):
    __tablename__ = "quality_certificates"

    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(db.Integer, db.ForeignKey("quality_pages.id"), nullable=False)
    page = db.relationship("QualityPage", back_populates="certificates")
    title_en = db.Column(db.String(180), nullable=False)
    title_it = db.Column(db.String(180), nullable=False, default="")
    document_path = db.Column(db.String(500), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False, default="")
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)

    def title(self, language):
        if language == "it" and self.title_it:
            return self.title_it
        return self.title_en or self.original_filename


class StandardPage(db.Model, TimestampMixin):
    __tablename__ = "standard_pages"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    hero_image_path = db.Column(db.String(500), nullable=False, default="")
    public_enabled = db.Column(db.Boolean, default=True, nullable=False)
    show_in_navigation = db.Column(db.Boolean, default=True, nullable=False)
    sort_order = db.Column(db.Integer, default=100, nullable=False)
    translations = db.relationship(
        "StandardPageTranslation",
        cascade="all, delete-orphan",
        back_populates="standard_page",
        lazy="selectin",
    )

    @property
    def name(self):
        translation = self.translation("en")
        return translation.title or self.slug

    def translation(self, language):
        return get_translation(self.translations, language)


class StandardPageTranslation(db.Model, TranslationMixin):
    __tablename__ = "standard_page_translations"
    __table_args__ = (db.UniqueConstraint("standard_page_id", "language"),)

    id = db.Column(db.Integer, primary_key=True)
    standard_page_id = db.Column(
        db.Integer, db.ForeignKey("standard_pages.id"), nullable=False
    )
    standard_page = db.relationship("StandardPage", back_populates="translations")
    nav_label = db.Column(db.String(80), nullable=False, default="")
    content_sections = db.Column(db.Text, nullable=False, default="")


def get_translation(translations, language):
    fallback = None
    for translation in translations:
        if translation.language == "en":
            fallback = translation
        if translation.language == language:
            return translation
    return fallback or (translations[0] if translations else None)
