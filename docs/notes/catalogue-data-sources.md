# Catalogue Data Sources

## Required Sources

The future part-number catalogue must be built from both:

- the existing WordPress catalogue
- SpaceNET/Cegeka ERP exports

WordPress is not only a source of marketing copy. It is also a required source of sellable part numbers.

## Why ERP Data Is Not Sufficient

Some REC part numbers are genuine, sellable combinations but are hypothetical or extrapolated. A part number may be valid even if it has not previously been sold or entered into SpaceNET/Cegeka.

These part numbers may exist in the WordPress catalogue without a matching ERP record. They must not be discarded during migration.

## Future Import Rules

The future catalogue migration/import process should:

- extract or accept structured part-number data from WordPress
- import ERP records where available
- merge and reconcile matching records
- retain WordPress-only sellable part numbers
- preserve raw imported values
- record source provenance for each part
- flag conflicts or invalid data for review before publishing
- avoid assuming that ERP absence means a part number is invalid or unavailable

Where useful, the catalogue model should distinguish between:

- part numbers listed as sellable in the source catalogue
- part numbers with a matching ERP record
- part numbers requiring review because sources disagree

## Current Phase

Do not build this importer during the initial website/content demo. Review real WordPress catalogue data and real SpaceNET/Cegeka exports before finalizing the later catalogue schema.

The existing WordPress page exporter is for migration source content only. A structured part-number extraction process will be needed separately.
