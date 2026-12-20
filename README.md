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

## Search and launch

Run `python -m flask --app run.py upgrade-db` and restart the application after
deploying. The SEO migration only updates unchanged starter copy. Staff can edit
each language’s SEO title and description in the existing page editors.

Set `PUBLIC_BASE_URL` in the production environment to the final HTTPS origin
without a path, for example `https://rec-connectors.com` if REC keeps that host.
Use the same origin for the web server’s primary hostname. Leave it blank on
localhost to generate links for the current preview. Flask returns
`X-Robots-Tag: noindex` on localhost, 127.0.0.1, ::1, rec-demo.sproutt.io and admin
routes. Check this before making another preview hostname public.

Before submitting the production `/sitemap.xml` in Google Search Console:

1. Check `/robots.txt` and the sitemap index on the production host. The index
   lists translated content and public part numbers in batches of up to 50,000
   per language. Private records and untranslated fallback pages are excluded.
2. Check both homepages, a series, and a part page. Verify the HTTPS canonical,
   reciprocal English and Italian links, and absence of a production `noindex`.
   The English equivalent handles unmatched languages.
3. Check a historic URL from `docs/migration/url_map.csv`. Keep the original
   domain pointed at the new site or forward its paths and query strings.
   The portfolio and category mapping lives in `app/seo.py`.

The chooser links to every results page. Unfiltered pages have independent
canonical URLs. Search and filter combinations use `noindex, follow` and keep
their filters when switching language. The sitemap and indexing rules do not
submit anything externally.

## Demo Server Updates

The Vultr demo server uses the private GitHub repository as a read-only deployment source. After a reviewed change has been pushed to `main`, update the demo over SSH:

```bash
sudo /srv/rec-website/deploy/update-demo.sh
```

The update command refuses to overwrite tracked server changes, creates a PostgreSQL backup, fast-forwards to the current `main`, installs dependencies, applies database upgrades, refreshes the service configuration, restarts the application, and checks the English and Italian homepages.

## Architecture Notes

- [Series and manufacturer consolidation](docs/notes/series-and-manufacturer-consolidation.md) explains why Series is the single canonical product-range concept, how manufacturers and parts were backfilled, the transitional database names, and the remaining cleanup work.
- [Catalogue data sources](docs/notes/catalogue-data-sources.md) records the WordPress and ERP reconciliation rules.
- [Connector portfolio review](docs/notes/connector-portfolio-audit.md) maps the old REC product menus to the new styles and series and lists the photos still needed.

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

## Manufacturer pages

Run `upgrade-db` on an existing REC installation to add the bilingual manufacturer
profiles. Open `/admin/manufacturers` to edit the logo, website, English and
Italian copy, and search metadata. Review the results at `/en/manufacturers`
and `/it/produttori`. Repeating the upgrade preserves staff edits.

Fujikura uses the existing DDK/Fujikura record (`ddk`). Its two series and
Weipu’s five series appear automatically through their manufacturer links.
The directory follows REC’s existing spellings for COMOSS and Electronic Links.

## Connector styles

Run `upgrade-db` to add the starter content and series links. Review the
directory at `/en/connector-styles` and `/it/tipi-connettori`. Staff can change
the photo, linked manufacturers, copy and SEO fields at `/admin/connector-styles`.
To associate a series with a style, edit the series in `/admin/series`.

Use the translated titles for public headings. Keep the underlying style name
consistent with the catalogue value so the filtered part-number link works.
The Micro-D preview comes from [AirBorn’s D-shaped connector range](https://learn.airborn.com/d-shaped-connectors).

## Series photography

Run `upgrade-db` to retire the RMS demo banner, replace known legacy shell
thumbnails with local REC photos, and refresh the original industry icons.
Existing custom image paths are preserved.

In **Admin → Series**, leave **Hero image path** blank for the default layout.
Series listed in `app/series_photos.py` use groups of REC photographs on a
[shared backdrop](docs/notes/series-banner.md). Other series show the preview
image, or the manufacturer logo if a product photo is unavailable. A distinct
wide hero image uses the position and overlay settings.

The Hermetic card in both the connector style and series directories opens
the same photographic gallery. Edit it under **Admin → Series → Hermetic
connectors**. The connector style record still supplies its directory card
and catalogue relationships. Its previous detail URL redirects to the gallery.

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
