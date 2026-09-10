# REC Website Replacement

Custom Flask/PostgreSQL website and catalogue system for REC Connectors.

## First Goal

Build a maintainable website with simple admin editing for:

- manufacturers
- series
- connector styles
- standard pages
- English and Italian content

Product migration/import and full catalogue search will come later.

## Stack

- Flask
- Jinja
- Bootstrap 5
- PostgreSQL

## Local Setup

Create an environment file from the example and set a real `SECRET_KEY`.
Set `DATABASE_URL` to a PostgreSQL database before running any application or database commands.

```powershell
Copy-Item .env.example .env
python -m pip install -r requirements.txt
python -m flask --app run.py init-db --seed
python -m flask --app run.py upgrade-db
python -m flask --app run.py create-admin
python -m flask --app run.py run
```

The admin interface supports English and Italian using the EN/IT switch in the
header. Accounts with an `@recitalia.it` email address open in Italian by
default. Admin users belong to the configured PostgreSQL database; after a new
VPS deployment, restore that database or run `create-admin` for each required
account.

Run `upgrade-db` after pulling schema changes. It is idempotent and creates new
tables, including the internal shared task list, without removing existing data.

The application reads `DATABASE_URL` from `.env`. PostgreSQL is required for local development, demos, testing, and deployment. Do not use the SQLite fallback as a project database.

## Demo Server Updates

The Vultr demo server uses the private GitHub repository as a read-only deployment source. After a reviewed change has been pushed to `main`, update the demo over SSH:

```bash
sudo /srv/rec-website/deploy/update-demo.sh
```

The update command refuses to overwrite tracked server changes, creates a PostgreSQL backup, fast-forwards to the current `main`, installs dependencies, applies database upgrades, refreshes the service configuration, restarts the application, and checks the English and Italian homepages.

## Architecture Notes

- [Series and manufacturer consolidation](docs/notes/series-and-manufacturer-consolidation.md) explains why Series is the single canonical product-range concept, how manufacturers and parts were backfilled, the transitional database names, and the remaining cleanup work.
- [Catalogue data sources](docs/notes/catalogue-data-sources.md) records the WordPress and ERP reconciliation rules.

Public demo pages start at:

- `/en`
- `/it`
- `/en/manufacturers`
- `/en/series`
- `/en/series/hermetic-connectors`
- `/it/serie/hermetic-connectors`
- `/en/connector-styles`
- `/en/parts/<normalized-part-number>`
- `/en/our-team`
- `/en/quality`
- `/admin`
- `/admin/team`
- `/admin/quality`

## Current Phase 1 Scope

The Hermetic connectors range is created by `upgrade-db` and is editable under
**Admin → Series → Hermetic connectors**. Edit the English and Italian page
introductions, key features, SEO fields and illustrated **Feature sections** there.
The range uses a fixed photographic template and has no assigned manufacturer.
Its photographs come from `assets/images/products/Hermetic/`; the M12, 26482 and
D38999 labels describe formats identified in the supplied filenames, without
asserting qualification, interchangeability or performance ratings. Re-running
the migration preserves staff edits.

The first scaffold includes fixed public templates and fixed admin editors for:

- manufacturers
- series
- connector styles
- standard pages
- Our Team page and ordered team-member editor
- English and Italian translations
- `sitemap.xml` and `robots.txt`

Product migration/import, the part-number catalogue, ecommerce, and generic page-builder features are intentionally not included yet.

## Future Catalogue Sources

The future catalogue importer must use both the existing WordPress catalogue and SpaceNET/Cegeka ERP exports.

WordPress is a required catalogue source because it contains genuine, sellable part numbers that may be hypothetical or extrapolated combinations and therefore may not exist in the ERP system yet. ERP data should enrich and reconcile catalogue records where available, but it must not be treated as the complete list of products REC can sell.

See `docs/notes/catalogue-data-sources.md` for the migration rules.

## Old WordPress Source Export

Old REC pages can be exported as migration source material from the admin screen:

- `/admin/migration/source-pages`

The same exporter can be run from the command line:

```powershell
python scripts/export_old_wordpress_content.py https://old-rec-url.example/page/
```

For a file with one URL per line:

```powershell
python scripts/export_old_wordpress_content.py --url-file docs/migration/old_urls.txt
```

The exporter writes:

- `docs/migration/source_pages/<slug>.md`
- `docs/migration/source_pages/<slug>.json`
- `docs/migration/url_map.csv`

These files are source material for review and rewriting only. They are not published automatically.

The current exporter captures page content for manual migration. It is not yet the structured WordPress part-number importer described above.
