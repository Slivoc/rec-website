# Series banner artwork

The banner uses `assets/images/general/series-studio.webp` as an empty background.
The built-in ImageGen tool removed the placeholder hardware from the old
`assets/images/products/RMS/demo/rms-hero-updated-background.png` banner.
The result was encoded as WebP at its original 2172 × 724 resolution.

The product images come from the project’s existing assets. The series template
uses separate images for each connector, and CSS creates the reflection. The
image paths, widths and bottom margins live in `app/series_photos.py`.

The RB banner uses [enhancements of REC thumbnails](rb-photo-sources.md).

## ImageGen prompt

> Edit the supplied REC website banner to create a completely EMPTY, beautifully lit, panoramic studio background plate. Inpaint out all four connectors, their contact shadows and all product reflections. Keep the original deep midnight navy blue seamless sweep, graduated cobalt light across the right half, curved very fine architectural blueprint perspective grid, soft dramatic studio lighting, subtly glossy dark floor and vignette. Keep the left third almost black navy, uncluttered for typography to be added later. Extend the fine, restrained blue lines continuously through the newly empty space. Make the contrast and depth feel just like this source. Very wide landscape, 3:1 ratio, edge to edge. There must be ZERO objects, zero hardware, no faint silhouettes, no text, no logo, no labels, no border, no pedestal, no spotlight beams and no horizon line. This will be the empty background behind actual photographs laid out separately on the website.
