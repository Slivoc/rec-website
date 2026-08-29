# Series and manufacturer consolidation

Status: applied on 15 August 2026.

## Decision

REC uses **Series** as the single public and admin concept for a named connector
range. Do not reintroduce Product Line as a separate business object or show both
terms to users.

The relationship is:

```text
Manufacturer
    -> Series
        -> Parts
```

A part should reference one canonical Manufacturer and one canonical Series.
Raw values from WordPress, WooCommerce, SpaceNET, Cegeka, or another import must
still be preserved as source/provenance data.

## Important implementation detail

The richer former `ProductLine` model was selected as the canonical Series model
because it already owned images, industries, translations, technical content,
branded-page selection, and the part foreign key.

For a safe expand-and-contract migration, some internal names still reflect the
old structure:

- canonical Series records currently live in the `product_lines` table;
- the SQLAlchemy class is currently `ProductLine`;
- `parts.product_line_id` is the canonical Series foreign key;
- `RecBrandedProductsPage.product_lines` contains canonical Series records;
- the old `Series` model and `series` table remain as a compatibility source;
- each old Series record now points at its canonical rich record through its
  existing `product_line_id` column.

These internal names are transitional. They must not be interpreted as two
current business concepts. A later cleanup migration may rename the physical
tables, columns, Python classes, relationships, and variables after the deployed
data and redirects have been observed and verified.

Do not drop the legacy tables as part of an unrelated change.

## Applied migrations

The versioned migrations are defined in `app/migrations.py` and recorded in the
`schema_migrations` table:

- `20260815_01_manufacturer_backfill`
- `20260815_02_series_consolidation`
- `20260816_01_rpt_series_content`

They run through:

```powershell
python -m flask --app run.py upgrade-db
```

The command is idempotent. Both migrations were applied and then rerun to verify
that no duplicate records or repeat updates were produced.

## Canonical manufacturers

Manufacturers are real records in the `manufacturers` table. Parts must link to
them with `parts.manufacturer_id`; imported manufacturer text is not the
relationship.

The consolidation created Weipu and added aliases in `manufacturer_aliases`:

| Imported name | Canonical manufacturer |
| --- | --- |
| `REC` | REC Connectors |
| `REC Connectors` | REC Connectors |
| `DDK` | DDK/Fujikura |
| `DDK/Fujikura` | DDK/Fujikura |
| `Weipu` | Weipu |

The importer resolves aliases through `app/catalogue.py`. Unknown names should
remain unresolved for review; do not automatically create manufacturers from
arbitrary imported strings because spelling variants would create duplicates.

Manufacturer backfill result:

| Manufacturer | Linked parts |
| --- | ---: |
| REC Connectors | 25,355 |
| DDK/Fujikura | 156 |
| Weipu | 1,981 |
| Unresolved | 978 |

Of the REC total, 479 parts had no manufacturer value but were safely inferred
from the RMS Series. The 978 unresolved parts have neither a manufacturer nor a
Series in the imported data and were deliberately left untouched.

## Canonical Series mapping

There are eight canonical rich Series records:

| Canonical Series | Manufacturer | Connector style | Linked parts |
| --- | --- | --- | ---: |
| Custom D38999 | REC Connectors | MIL-DTL-38999 | 0 |
| JM | DDK/Fujikura | JIS-C-5432 | 156 |
| RB | REC Connectors | MIL-C-5015 | 8,335 |
| REC RMS | REC Connectors | MIL-C-5015 | 15,772 |
| RPT | REC Connectors | 26482 Series 1 | 1,248 |
| SP | Weipu | not specified | 1,157 |
| SY | Weipu | not specified | 808 |
| WA22 | Weipu | not specified | 16 |

The migration created six rich records and reused the existing REC RMS and
Custom D38999 records. It also created JIS-C-5432 as a connector-style object.

In total, 27,492 parts were linked to a canonical Series. The same 978 parts with
insufficient source data remain without a Series and require later review.

The raw `series` part attribute remains intact for provenance and import
comparison. It must not be treated as a second relationship.

## URLs and user-facing behaviour

Canonical URLs are:

- `/en/series`
- `/it/serie`
- `/en/series/<slug>`
- `/it/serie/<slug>`

Compatibility redirects are permanent (`301`):

- `/en/product-lines` -> `/en/series`
- `/it/linee-prodotto` -> `/it/serie`
- old Product Line detail URLs -> their corresponding Series URL
- `/en/series/rms` -> `/en/series/rec-rms`
- `/it/serie/rms` -> `/it/serie/rec-rms`

The public navigation, homepage, manufacturer pages, part pages, REC branded
products page, sitemaps, and admin content editor now use Series terminology.
The catalogue importer creates canonical rich Series records rather than adding
records to the legacy `series` table.

## RPT structured page

The canonical RPT page at `/en/series/rpt` and `/it/serie/rpt` was populated from
the old portfolio exports in `docs/migration/source_pages/en-portfolio-rec-rpt-series.md`
and `.json`. Normalized bilingual content is stored in `app/rpt_content.py` and is
applied by migration `20260816_01_rpt_series_content`.

The RPT page includes editable overview specifications, seven shell styles using
local images, connector classes, 28 insert layouts, plating options, applications,
SEO fields, and the old catalogue download link. Supporting this required the
additive `product_line_translations.layouts` field. The field is exposed as a
structured row editor in the canonical Series admin form.

## RB structured page

Migration `20260816_03_rb_series_content` populated the existing canonical RB
record from `en-portfolio-5015-reverse-bayonet-connectors-rb.md` and `.json`.
The bilingual page at `/en/series/rb` and `/it/serie/rb` includes overview
specifications, five shell styles using local images, six connector classes, 69
insert arrangements, four plating options, applications and SEO fields. Its REC
manufacturer and MIL-C-5015 connector-style relationships remain unchanged, as
do its 8,335 linked parts.

The source export's `24-2` layout claimed seven total contacts but listed twelve
size-12 contacts. This was normalized to seven size-12 contacts so the structured
row is internally consistent. The layout template now hides the W/X/Y/Z clocking
columns when a Series does not provide clocking data; RPT continues to show them.

## Weipu manufacturer page

Migration `20260816_04_weipu_manufacturer_content` populated the existing Weipu
manufacturer object at `/en/manufacturers/weipu` and `/it/produttori/weipu`.
The supplied `en-portfolio-rec-weipu-connectors-waterproof.md` and `.json`
exports contain only the title and no usable body content, tables or images.
The bilingual summary in `app/weipu_content.py` therefore combines that source
identity with the imported catalogue relationships and current official Weipu
specifications for SP, SY and WA22.

The page uses the existing local Weipu logo, links to the official Weipu website
and automatically lists the three related canonical Series. Their titles and
short descriptions were populated so the manufacturer cards explain the SP
threaded IP68, SY bayonet IP67 and WA22 threaded IP67 ranges. All 1,981 existing
Weipu part relationships were preserved.

## Weipu Series pages

Migration `20260816_05_weipu_series_content` populated four bilingual Weipu
Series from their source-page Markdown and JSON exports:

| Series | Migration result | Structured detail |
| --- | --- | --- |
| SP | Existing canonical record enriched | SP11-focused specifications, applications and catalogue |
| SF | New canonical Weipu Series | Push-pull, brass-shell and IP67 specifications plus catalogue |
| WA22 | Existing canonical record enriched | Specifications and 16 illustrated plug/receptacle configurations |
| WL52 | New canonical Weipu Series | 19-contact, 25 A and voltage specifications plus catalogue |

The source images and three PDF catalogues were copied into
`assets/images/products/Weipu/` and `assets/documents/catalogues/`; public pages
do not rely on the old WordPress assets. Normalized bilingual content is stored
in `app/weipu_series_content.py`. The Weipu manufacturer page now automatically
lists five Series in this order: SP, SY, SF, WA22 and WL52.

The existing SP and WA22 records were updated in place, preserving their 1,157
and 16 linked parts respectively. SF and WL52 currently have no imported part
records; their Series pages are ready for later catalogue linking. The shared
Series template now omits empty accessory-thread and MIL-equivalent labels, which
allows non-military product configurations such as WA22 to use the same fixed
structured layout cleanly.

Follow-up migration `20260816_06_weipu_range_refresh` refreshes the bilingual
manufacturer introduction after the Series migration so it names and describes
all five published Weipu Series. It deliberately reapplies the versioned Series
content after the earlier manufacturer summaries, keeping deployment from a new
database and upgrades of the current database consistent.

## DDK JM and D/MS Series pages

Migration `20260816_07_ddk_series_content` populated two bilingual DDK/Fujikura
Series from the new source-page exports:

| Series | Migration result | Connector style | Structured detail |
| --- | --- | --- | --- |
| JM | Existing canonical record enriched | JIS-C-5432 | Electrical specifications, features and catalogue |
| D/MS | New canonical Series | MIL-C-5015 | Six shell styles, 73 insert layouts, materials, finishes and datasheet |

The content is normalized in `app/ddk_series_content.py`. Source images and
documents were copied to `assets/images/products/DDK JM/`,
`assets/images/products/DDK DMS/`, `assets/documents/catalogues/` and
`assets/documents/datasheets/`, so the public pages do not rely on WordPress.
Both product groups use the product-cutout hero treatment because their source
artwork has a transparent background.

JM was enriched in place and retains its 156 linked part records. D/MS currently
has no imported parts but is attached to the real DDK/Fujikura manufacturer and
MIL-C-5015 connector-style records for later catalogue linking. The Series layout
table now hides empty service-rating and contact-size columns, allowing D/MS to
show its insert number, contact count and W/X/Y/Z keying data without blank
columns; RPT and RB continue to show the columns they use.

## Remaining migration source pages

Migration `20260816_02_remaining_source_pages` completed the four source pages
that did not already have corresponding public content:

| Source page | New content object | Public slug |
| --- | --- | --- |
| R.E.C. RH80 connectors | REC Series | `rh80` |
| REC RK 18-10 Series | REC Series, linked to MIL-C-5015 | `rk-18-10` |
| Modular Adapter Connector Test System | REC Series | `modular-adapter-test-system` |
| Backshells | Standard page | `backshells` |

The migrated copy is normalized and bilingual in
`app/remaining_source_content.py`. The original Modular Adapter export was only
available in Italian, so an English version was added. The other three English
sources received Italian versions. All source images used on these pages were
copied into `assets/images/products/`; the pages do not depend on WordPress image
URLs.

The three Series were added to the REC Branded Products page and linked to the
real REC Connectors manufacturer record. This increases the canonical rich
Series total from eight to eleven. The new optional
`product_line_translations.feature_sections` field supports editable illustrated
sections on concise product pages. Standard pages received equivalent
`hero_image_path` and `content_sections` fields so the Backshells content remains
editable without introducing a page builder.

## Remaining work

1. Review the 978 parts without a manufacturer or Series.
2. Observe the compatibility redirects and canonical links after deployment.
3. Take another verified PostgreSQL backup before cleanup.
4. Rename the transitional `ProductLine` code and database identifiers to
   explicit Series names in a versioned migration.
5. Only after reconciliation, remove the legacy `series` and
   `series_translations` tables and obsolete compatibility code.

The development database was backed up before these migrations to:
`backups/rec_website_20260815_145647.dump`. The `backups/` directory is ignored
by Git, so this file exists only on the machine where the backup was created.
