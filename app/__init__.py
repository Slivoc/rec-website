import os

from flask import Flask

from .admin import admin_bp
from .config import Config
from .models import db
from .public import public_bp


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)

    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    register_commands(app)

    return app


def register_commands(app):
    from .seed import ensure_quality_page, seed_demo_content
    from .models import User
    from sqlalchemy import text
    from werkzeug.security import generate_password_hash
    import click

    @app.cli.command("init-db")
    @click.option("--seed", is_flag=True, help="Create starter REC content.")
    def init_db(seed):
        """Create database tables."""
        db.create_all()
        if seed:
            seed_demo_content()
        click.echo("Database tables created.")

    @app.cli.command("upgrade-db")
    def upgrade_db():
        """Apply small idempotent schema upgrades."""
        db.create_all()
        ensure_quality_page()
        statements = [
            "ALTER TABLE connector_styles ADD COLUMN IF NOT EXISTS preview_image_path VARCHAR(500) NOT NULL DEFAULT ''",
            "ALTER TABLE product_lines ADD COLUMN IF NOT EXISTS preview_image_path VARCHAR(500) NOT NULL DEFAULT ''",
            "ALTER TABLE team_members ADD COLUMN IF NOT EXISTS phone VARCHAR(80) NOT NULL DEFAULT ''",
            "ALTER TABLE team_members ADD COLUMN IF NOT EXISTS email VARCHAR(255) NOT NULL DEFAULT ''",
            "ALTER TABLE team_members ADD COLUMN IF NOT EXISTS profile_en TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE team_members ADD COLUMN IF NOT EXISTS profile_it TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE product_lines ADD COLUMN IF NOT EXISTS hero_image_path VARCHAR(500) NOT NULL DEFAULT ''",
            "ALTER TABLE product_lines ADD COLUMN IF NOT EXISTS hero_image_position VARCHAR(80) NOT NULL DEFAULT 'center center'",
            "ALTER TABLE product_lines ADD COLUMN IF NOT EXISTS hero_overlay_strength INTEGER NOT NULL DEFAULT 55",
            "ALTER TABLE product_line_translations ADD COLUMN IF NOT EXISTS layouts TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE product_line_translations ADD COLUMN IF NOT EXISTS feature_sections TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE standard_pages ADD COLUMN IF NOT EXISTS hero_image_path VARCHAR(500) NOT NULL DEFAULT ''",
            "ALTER TABLE standard_page_translations ADD COLUMN IF NOT EXISTS content_sections TEXT NOT NULL DEFAULT ''",
            "ALTER TABLE part_sources DROP CONSTRAINT IF EXISTS part_sources_source_type_source_record_id_source_item_code_key",
        ]
        for statement in statements:
            db.session.execute(text(statement))
        seed_product_line_demo_assets()
        from .migrations import apply_pending_migrations

        migration_messages = apply_pending_migrations()
        db.session.commit()
        for message in migration_messages:
            click.echo(message)
        click.echo("Database schema upgraded.")

    @app.cli.command("create-admin")
    @click.option("--email", prompt=True)
    @click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
    def create_admin(email, password):
        """Create or update an admin user."""
        user = User.query.filter_by(email=email.strip().lower()).first()
        if user is None:
            user = User(email=email.strip().lower())
            db.session.add(user)
        user.password_hash = generate_password_hash(password)
        db.session.commit()
        click.echo(f"Admin user ready: {user.email}")


def seed_product_line_demo_assets():
    from .models import Industry, ProductLine, ProductLineIndustry, db

    industry_rows = [
        (
            "Defence",
            "defence",
            10,
            "Proven reliability",
            "Affidabilità comprovata",
        ),
        (
            "Industrial equipment",
            "industrial-equipment",
            20,
            "Built for performance",
            "Costruiti per prestazioni",
        ),
        (
            "Power systems",
            "power-systems",
            30,
            "Secure connections",
            "Connessioni sicure",
        ),
        (
            "Harsh environments",
            "harsh-environments",
            40,
            "Engineered to endure",
            "Progettati per resistere",
        ),
    ]
    industries = {}
    for name, slug, sort_order, _tagline_en, _tagline_it in industry_rows:
        industry = Industry.query.filter_by(slug=slug).first()
        if industry is None:
            industry = Industry(
                name=name,
                slug=slug,
                icon_path=f"images/industries/outline/{slug}.svg",
                sort_order=sort_order,
            )
            db.session.add(industry)
        industries[slug] = industry

    rms = ProductLine.query.filter_by(slug="rec-rms").first()
    if rms is None:
        return
    existing_links = {
        link.industry.slug: link
        for link in rms.industry_links
        if link.industry is not None
    }
    for _name, slug, sort_order, tagline_en, tagline_it in industry_rows:
        if slug not in existing_links:
            rms.industry_links.append(ProductLineIndustry(
                industry=industries[slug],
                sort_order=sort_order,
                tagline_en=tagline_en,
                tagline_it=tagline_it,
            ))
