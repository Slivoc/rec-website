# RB photo sources and enhancements

The RB illustrations are AI enhancements of four 150 × 150 cutouts used on [REC’s original RB page](https://rec-connectors.com/en/portfolio/5015-reverse-bayonet-connectors-rb/). The [saved page](../migration/source_pages/en-portfolio-5015-reverse-bayonet-connectors-rb.md) establishes the mapping, including the different file names for RB3106 and RB3102. The images illustrate shell styles. REC should check them against the hardware before publication. Fine details such as machining, markings and insert geometry cannot be recovered reliably at this resolution.

| Shell style | Local thumbnail in `assets/images/products/RB/New squared/` | Enhanced cutout |
| --- | --- | --- |
| RB3106 | `Rb103 a.png` | [rb3106.webp](../../assets/images/products/RB/enhanced/rb3106.webp) |
| RB3108 | `Rb3108 a.png` | [rb3108.webp](../../assets/images/products/RB/enhanced/rb3108.webp) |
| RB3101 | `Rb101 a.png` | [rb3101.webp](../../assets/images/products/RB/enhanced/rb3101.webp) |
| RB3102 | `Rb100 a.png` | [rb3102.webp](../../assets/images/products/RB/enhanced/rb3102.webp) |

## Deployment

Run `python -m flask --app run.py upgrade-db` after updating the files and restart Flask. The migration changes known image paths in existing series and preserves custom photographs. Ensure the deployment also removes retired files from the web server’s assets directory. The old RB cutouts, JPEGs and thumbnails matched Connitek’s CKB catalogue. RPT17 and RPT18 matched the CKP catalogue. The similar older RPT11, RMS3100 and RMS3101 images were withdrawn as a precaution. Keep the separate REC RPT and RMS thumbnails.

RB3100, RPT18 and RMS3100 currently have no verified replacement. The shell rows keep their technical details and use an empty image field until REC supplies a photo. The existing RB thumbnails remain available if a photographic original is preferred.

## Image prompts

The built-in ImageGen tool edited each source individually with transparency enabled. Each request combined this common text with the corresponding paragraph below. The selected outputs were encoded as 1254 × 1254 transparent WebP files with FFmpeg at quality 90.

> Precise product-photo restoration. The supplied 150 pixel photo is the ONLY edit target and the geometry reference. Enlarge and gently sharpen this exact photo into a high-resolution industrial catalogue cutout. Resolve blurry edges and fine machined textures with realistic, restrained studio highlights. Match original camera angle, exact silhouette, foreshortening, proportions, colors, contact layout, openings, keyways, threads and natural surface finish. Never invent hardware or extra detail. Preserve only legible existing markings, leave indistinct text softly unresolved. Single object centered on genuinely transparent alpha, whole product inside frame with about 5 percent clear padding on each side of its longest dimension. No shadow, reflection, backdrop, labels, logos or added letters. Square canvas.

### RB3106

> This is the short black circular straight plug with the face on the left. Reproduce exactly SEVEN small silver contact pins in the black insert, one central and six around it. Keep the dark blue slivers inside the housing, silver locking studs, and the two fine ridged bands on the right. No cable or added backshell.

### RB3108

> Keep this wide horizontal SILVER 90-degree plug, nickel metal, dark red inner sealing ring, all seven small silver pins with one central and six surrounding, and the hollow externally threaded outlet on the right, extending sideways towards the viewer. No extra knurling, no cable. Match the precise right-angled silhouette, body band spacing and the small width of its face as in the input.

### RB3101

> Keep the matte olive brass cylindrical in-line receptacle. Copy its curved bayonet slots, thin silver edge, fine knurling, dark cylindrical tail and the exact single pale round center inside the dark cavity at front left. Do not add pins or sockets. The tiny arc of original print on the olive band should remain indistinct and understated.

### RB3102

> Copy the satin black flanged box receptacle with its square black rear flange, rounded corners, screw holes, curved open bayonet slots, dark grey insert, and exactly SEVEN recessed gold-lined socket holes, arranged in rows of two, three, two as in the input. Do not add projecting pins. Keep the subtle worn edge detail.

### RB3101 correction

The first result invented a legible number. The final version uses a second edit of that cutout.

> Edit this exact olive cylindrical connector cutout. Make only ONE correction. Remove the entire pale dotted line of serial number printing on the outside of the narrow curved olive metal band. In its place continue the blank, unmarked olive metallic surface of the band uninterrupted, following the curvature and the existing lighting. No writing, letters, digits, text or logos anywhere. Preserve the exact same connector, outline, grooves, keys, single large pale central round contact, dark inside, knurled ring and black tail, viewpoint and orientation. Entire product fully inside the square with a small clear margin, isolated on true alpha transparency. No cast shadow or reflections.
