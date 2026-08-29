\# AGENTS.md



\## Project goal



Build a custom replacement for the REC Connectors WordPress website.



The aim is not to build a generic CMS or a WordPress clone. The aim is to build a maintainable REC-specific website system that staff can update easily without technical training.



The system should eventually support:



\- a public marketing website

\- editable content pages

\- English and Italian website versions

\- structured manufacturer, product line, and connector style pages

\- a future searchable part-number catalogue

\- future product migration/import from the existing WordPress catalogue and SpaceNET/Cegeka data



The first working version should demonstrate the website itself and the ability to edit structured content easily.



Do not build the product import process first.



\---



\## Why WordPress is being replaced



WordPress is being replaced because:



1\. REC staff need to update content easily without needing to learn or remember WordPress.

2\. WordPress requires ongoing maintenance, updates, and plugin management.

3\. Plugin dependency creates long-term security risks.

4\. REC has technical product/catalogue requirements that are better handled with structured data than with generic pages and plugins.

5\. REC needs a system tailored to its real business objects: manufacturers, product lines, connector styles, series, and part numbers.



The new system must make content editing obvious, controlled, and difficult to break.



\---



\## Core principle



Hard-code the page layouts.



Do not give users a flexible page builder unless explicitly requested later.



Each important content type should have:



\- its own admin form

\- its own fixed public template

\- its own clear fields

\- its own English and Italian content

\- its own SEO fields where useful



The page structure belongs to the system. The content belongs to REC.



This is the main difference from WordPress.



\---



\## Technical stack



Use this stack unless explicitly changed by Tom:



\- Backend: Flask

\- Templates: Jinja

\- Frontend: HTML, CSS, Bootstrap 5

\- Database: PostgreSQL

\- PostgreSQL is required for development, demos, testing, and deployment. Do not use SQLite as a project database or rely on the SQLite fallback.

\- Authentication: simple secure admin login

\- Deployment: simple VPS-friendly deployment

\- Search initially: PostgreSQL search/trigram indexes if needed

\- Search later: dedicated search engine only if needed



Avoid:



\- WordPress

\- Shopify

\- Next.js

\- React

\- heavy frontend frameworks

\- generic SaaS architecture

\- unnecessary packages



Keep the code boring, readable, and easy to maintain.



\---



\## Language support



The website must support English and Italian.



Do not duplicate technical catalogue data unnecessarily.



Language-neutral data includes:



\- part numbers

\- manufacturer names

\- series codes

\- item codes

\- SKUs

\- technical values

\- dimensions

\- ratings

\- documents/files where applicable



Translatable content includes:



\- page titles

\- page headings

\- short descriptions

\- main body text

\- key features

\- applications

\- button labels

\- SEO titles

\- SEO descriptions



Admin forms should make language editing obvious, for example with English and Italian tabs or clearly separated English/Italian sections.



\---



\## Build process



Build the system in phases.



\### Phase 1: Website and structured content editing



First build the main website and the maintenance/admin panel.



The first demo should prove that REC can update the website easily without WordPress.



Focus on editable structured content objects:



\- manufacturers

\- product lines

\- connector styles

\- standard pages

\- media/images



Do not build product import yet.



The first demo should ideally include:



\- homepage

\- manufacturer list page

\- manufacturer detail page

\- product line list page

\- product line detail page

\- connector style list/detail page

\- admin login

\- admin editor for manufacturers

\- admin editor for product lines

\- admin editor for connector styles

\- English/Italian content editing

\- public language switching



\### Phase 2: Catalogue object structure



After the editable website structure works, define the catalogue objects more fully.



Likely objects include:



\- manufacturers

\- product lines

\- connector styles

\- series

\- parts

\- part attributes

\- product documents/files

\- import batches

\- import rows



Do not finalize the catalogue schema until real WordPress catalogue data and REC/SpaceNET/Cegeka data have been reviewed.



\### Phase 3: Product migration/import



Only after the content model and public pages are working, build the product migration/import process.



The existing WordPress catalogue is a required product-data source, not only a source of marketing copy.



Some genuine, sellable REC part numbers are hypothetical or extrapolated combinations. They may be listed in WordPress but may not exist in SpaceNET/Cegeka because they have not previously been sold or entered into the ERP system.



Do not treat the ERP export as the complete authority for which part numbers REC can sell.



The future migration/import system should:



\- extract or accept structured part-number data from the existing WordPress catalogue

\- accept real SpaceNET/Cegeka exports where available

\- merge and reconcile WordPress and ERP records without dropping WordPress-only sellable part numbers

\- preserve the source and provenance of each imported part record

\- distinguish source-listed sellable part numbers from ERP-backed part numbers where useful

\- preserve raw imported values

\- normalize values where useful

\- detect duplicates

\- detect missing/invalid data

\- allow review before publishing

\- avoid manual entry of thousands of parts



\### Phase 4: Public catalogue



Once product data import exists, build the public catalogue layer:



\- searchable part-number pages

\- manufacturer pages showing related parts

\- product line pages showing related parts

\- connector style pages showing related parts

\- series pages if useful

\- sitemap generation

\- Google-indexable part pages



\---



\## Important content/data relationship



Website content and catalogue data must not drift apart.



Where possible, public content pages should be attached to real catalogue/business objects.



For example:



\- a manufacturer page should be attached to a manufacturer object

\- a product line page should be attached to a product line object

\- a connector style page should be attached to a connector style object

\- later, imported parts should link back to these same objects



This means a page such as “MIL-C-5015 style connectors” should not be just a loose marketing page. It should be a connector style object with editable public content and, later, automatically related parts.



The visitor should experience one continuous website.



Internally, the system may treat the marketing content and catalogue data as separate areas, but they should connect through shared objects.



\---

Brand colour palette is stored in `app/static/css/rec-theme.css`.
Reference palette files may also be stored in `assets/brand/colours/`.

Use the CSS variables defined in `:root` for REC styling. Avoid hard-coding REC colours repeatedly across templates.

\## Page types



Use fixed page types and fixed admin editors.



\### Manufacturer pages



Manufacturer pages should have fields such as:



\- manufacturer name

\- slug

\- logo

\- website URL if needed

\- public page enabled

\- show in manufacturer list

\- sort order

\- English title

\- Italian title

\- English short description

\- Italian short description

\- English main description

\- Italian main description

\- SEO title EN/IT

\- SEO description EN/IT



Later, manufacturer pages may automatically show related product lines and related parts.



\### Product line pages



Product line pages should have fields such as:



\- product line name

\- slug

\- linked manufacturer

\- linked connector style if applicable

\- linked series if applicable

\- public page enabled

\- show in product line list

\- sort order

\- English title

\- Italian title

\- English short description

\- Italian short description

\- English main description

\- Italian main description

\- key features EN/IT

\- applications EN/IT

\- downloads/documents

\- SEO title EN/IT

\- SEO description EN/IT



Later, product line pages may automatically show related parts.



\### Connector style pages



Connector style pages should have fields such as:



\- connector style name

\- standard/specification code where applicable

\- slug

\- public page enabled

\- show in connector style list

\- sort order

\- English title

\- Italian title

\- English short description

\- Italian short description

\- English main description

\- Italian main description

\- key features EN/IT

\- applications EN/IT

\- SEO title EN/IT

\- SEO description EN/IT



Examples:



\- MIL-C-5015

\- MIL-DTL-26482 Series 1

\- MIL-DTL-38999

\- Micro-D

\- Nano-D



Later, connector style pages may automatically show related product lines, series, and parts.



\### Standard pages



Standard pages are for normal website content that does not need to be tied to catalogue data.



Examples:



\- About

\- Quality

\- Contact

\- Company history

\- Services



Keep these simple.



Do not build a complex page builder.



\---



\## Example part data



An example file may exist at:



`docs/examples/rec\_parts\_import\_example.csv`



This file is not the final WordPress catalogue extraction format or SpaceNET/Cegeka import format.



It is included only to show the kind of structured product data the future catalogue model must support.



Do not build the first demo around importing this file.



Use it only as context for understanding the relationship between:



\- manufacturers

\- series

\- connector styles

\- shell style

\- layouts

\- plating

\- material

\- part numbers

\- technical attributes



Important terminology:



\- Keep the term `shell style`.

\- REC uses this terminology on the ground.

\- Do not rename it to body style unless explicitly requested.



\---



\## Initial database objects



For the first demo, focus on content-related objects.



Likely first objects:



\- users

\- media\_files

\- manufacturers

\- manufacturer\_translations

\- product\_lines

\- product\_line\_translations

\- connector\_styles

\- connector\_style\_translations

\- standard\_pages

\- standard\_page\_translations



Catalogue-related objects can come later.



Possible later objects:



\- series

\- parts

\- part\_attributes

\- attribute\_definitions

\- product\_documents

\- import\_batches

\- import\_rows



Do not overbuild the later catalogue model during the first website/content demo.



\---



\## Admin usability



The admin panel is central to the project.



It must be easy enough for REC staff to update content without training.



Admin screens should be:



\- simple

\- clear

\- form-based

\- specific to each page type

\- difficult to break

\- focused on REC’s actual workflow



Prefer:



\- controlled fields

\- dropdowns

\- toggles

\- image upload fields

\- simple text areas

\- English/Italian tabs



Avoid:



\- arbitrary HTML editing

\- drag-and-drop page builders

\- complex nested blocks

\- plugin-style configuration

\- too many settings on one screen



The admin should feel obvious.



A user should not need to “learn WordPress”.



\---



\## SEO and Google indexing



Public pages should be Google-indexable.



Important rules:



\- use server-rendered HTML for public pages

\- create clean, stable URLs

\- generate page titles

\- generate meta descriptions

\- create sitemap.xml

\- create robots.txt

\- use internal links between manufacturers, product lines, connector styles, and later part pages

\- do not hide important public content behind JavaScript-only rendering



Example future URLs:



\- `/en/manufacturers/amphenol`

\- `/it/produttori/amphenol`

\- `/en/product-lines/rec-rms`

\- `/it/linee-prodotto/rec-rms`

\- `/en/connector-styles/mil-c-5015`

\- `/it/tipi-connettori/mil-c-5015`

\- `/en/parts/MS3112E10-6P`



URL structure may be adjusted, but it should remain clean, stable, and readable.



\---



\## Assets and reference material



Use these folders for project material:



\- `assets/brand/logo/` for REC logos

\- `assets/brand/favicon/` for favicon files

\- `assets/brand/colours/` for colour references or brand notes

\- `assets/images/products/` for product images

\- `assets/images/manufacturers/` for manufacturer logos/images

\- `assets/images/customers/` for customer logos

\- `assets/images/general/` for general website imagery

\- `assets/documents/catalogues/` for catalogues

\- `assets/documents/datasheets/` for datasheets

\- `docs/screenshots/current\_site/` for screenshots and photos of the previous/current website

\- `docs/screenshots/admin\_reference/` for screenshots of admin/editor ideas

\- `docs/screenshots/design\_reference/` for design examples

\- `docs/examples/` for sample/example data files

\- `docs/notes/` for planning notes



Do not commit private customer data, real confidential exports, passwords, or API keys.



\---



\## Security and maintenance



Security and maintainability are major reasons for replacing WordPress.



Rules:



\- keep dependencies minimal

\- avoid unnecessary packages

\- validate admin inputs

\- protect admin routes

\- store secrets in environment variables

\- never commit passwords, API keys, private exports, or customer data

\- keep file uploads controlled

\- document deployment steps

\- document backup steps



\---



\## Development workflow



Before changing code:



1\. Inspect the existing structure.

2\. Identify the smallest safe change.

3\. Preserve existing behaviour unless asked otherwise.

4\. Explain assumptions.



After changing code:



1\. Run relevant tests if available.

2\. Check for obvious runtime/import errors.

3\. Summarise what changed.

4\. Note any follow-up work.



Keep code readable and boring.



\---



\## What not to build yet



Do not build these unless explicitly requested later:



\- product import

\- full part-number catalogue

\- AI features

\- connector recommendation tools

\- ecommerce checkout

\- payment processing

\- customer portal

\- complex roles and permissions

\- generic CMS/page builder

\- WordPress-style plugin system



The first priority is the editable website and structured content model.

