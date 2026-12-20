# Series badges and connector chooser review

The local preview has 54 public series and 28,470 public part numbers. The one-time updates in `flask --app run.py upgrade-db` use existing content and parts. They do not create part numbers, change publication status, edit stock, or change the source JSON. The chooser and part pages read the same structured attributes. Re-running the upgrade skips completed updates so staff changes survive.

## Series

The 167 badges use the existing Industries and Series editors. Their captions describe applications and design features from the REC series pages and [portfolio review](connector-portfolio-audit.md). Treat these as examples, not formal approvals. The RPT selections were retained. The RMS update only replaces known generic captions. The other series get defaults if they have no links. The photographed hermetic page keeps its gallery.

The related panel links directly to filtered parts for RMS, RB, RPT, JM, D/MS, SP, SY and WA22. A series must have public parts with one consistent series code for this link to appear. Other ranges remain browsable without implying that REC has listed specific parts.

## Chooser coverage

The initial update added 38,616 previously missing attributes. Each public part now has a series and connector style. These are counts of populated fields, not a validation of every imported value.

| Attribute | Before | After |
| --- | ---: | ---: |
| Series | 27,492 | 28,470 |
| Connector style | 25,456 | 28,470 |
| Shell style | 27,492 | 28,441 |
| Layout | 25,511 | 28,438 |
| Contact gender | 27,492 | 28,438 |
| Contact count | 27,492 | 28,426 |
| Contact termination | 27,332 | 28,363 |
| Coupling style | 27,492 | 28,457 |
| Shell material | 23,327 | 28,362 |
| Shell plating | 25,258 | 26,329 |
| Mated IP rating | 0 | 1,981 |
| Backshell | 0 | 17,393 |

## Evidence and limits

- **DDK D/MS** — [Fujikura series guide](https://www.connector.fujikura.com/English/products/circular/DMS/index.html), [product list](https://www.connector.fujikura.com/English/products/circular/DMS/DMS_product%20list.html) and [A/B ordering and assembly guide](https://www.servoconnectors.co.uk/wp-content/uploads/2022/04/DMS_Fujikura.pdf). The 73 published insert counts were checked against the product list. Twelve counts in the old series table were corrected in both languages. The A/B references here use solder contacts. The R1 finish comes from the original REC descriptions. The placeholder connector style 1 was corrected to MIL-C-5015.
- **REC** — [RMS](https://rec-connectors.com/en/portfolio/rec-rms-series-5015-threaded/), [RB](https://rec-connectors.com/en/portfolio/5015-reverse-bayonet-connectors-rb/), [RPT](https://rec-connectors.com/en/portfolio/rec-rpt-series/) and [RPT catalogue](https://www.rec-connectors.com/wp-content/uploads/2020/07/RPT.pdf). The 31 and 41 termination codes were cross-checked against the other populated REC records. Standard finish and codes 22, 23 and 24 apply to recognised references only. Backshell values describe class features. A backshell for a clamp does not imply a supplied clamp. PHM-dependent ratings remain on the series pages only.
- **WEIPU** — [Series and mating conditions](https://www.weipuconnector.com/faq/), [WA22](https://rec-connectors.com/en/portfolio/weipu-wa22-series-connectors/), [SP21 configurations](https://www.weipuconnector.com/news_event_archive/how-weipu-designs-waterproof-connectors-the-sp21-ip68-series-explained/), [SY13 cable sizes](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7157/WEIPU%20SY13.pdf). The display layout combines family, shell size and insert variant, e.g. SP21-5B. This is a filter label. Always order by full part number. Of 570 SP21 records all marked in-line, 155 stayed in-line and 415 were corrected by housing code.
- **Other ranges** — [Glenair IT, ITS and ITZ](https://www.glenair.com/catalogs/connector-contacts.pdf), [ITZ arrangements](https://www.glenair.com/catalogs/series-itz-5015-type.pdf), [IPT](https://www.glenair.com/ipt-series/pdf/ipt-series/ipt-07-a.pdf), [VG95234](https://www.glenair.com/catalogs/vg95234.pdf), [VG95328 cross-reference](https://cdn.glenair.com/ipt-series/pdf/b/vg95328-part-number-cross-reference.pdf) and [Amphenol PT](https://amphenol-industrial.com/wp-content/uploads/2024/04/pt-series-12-070.pdf). Manufacturer attribution uses both the REC item-code prefix and a matching proprietary series. VG numbers do not identify a unique manufacturer. MSZ is grouped by its original [REC chooser](https://rec-connectors.com/en/product-finder/) series label.

## For REC before publication

1. Confirm SP2912/S20-1C, SP2912/S24-1C and SP2912/S26-1C. The source lists each as 2 contacts and 50 A. The chooser now uses 20, 24 and 26 contacts respectively and 5 A per the [WEIPU SP2912 table](https://www.weipu.cn/product/406.html). Check against the exact drawing and use conditions before specifying electrical loads.
2. D/MS3102A10SL-3S(R1), D/MS3102A10SL-4S(R1), D/MS3106A10SL-3P(R1) and D/MS3106A10SL-4P(R1) conflict with the manufacturer's 10SL gender restrictions. Only their family, manufacturer and connector style were filled. Confirm the references before quoting.
3. Twelve D/MS 24-12 entries use five contacts from the saved REC descriptions and [legacy listing](https://rec-connectors.com/product-category/circular-connector-r1/page/44/). They are absent from the current Fujikura list. Verify supply separately.
4. Seven legacy current values are zero. The public site omits those placeholders on JMLP2532M-D, JMLP2532F-D, JMWR2532M-D, JMWR2532F-D, RMS3102A14S-07P-23, RMS3105A22-2P-24 and RMS3101A12-3S-24. Check the [JM drawings](https://www.connector.fujikura.com/English/products/circular/JM/JM_ENG.pdf) and REC references. The original description confirms seven contacts for 14S-07 and the RMS table gives three for 22-2. Confirm 12-3 before treating it as 12S-3.
5. Check unusual suffixes, mixed-contact ratings, missing item codes, compliance and dimensions against exact drawings. No generic current, RoHS, width, IP or stock values were assigned to fill blanks. The original WordPress source records remain available for comparison.
