"""Fill gaps in existing WordPress parts. See docs/notes/series-chooser.md for sources."""

import re
from collections import Counter, defaultdict

from sqlalchemy import func, update
from sqlalchemy.dialects.postgresql import insert

from .ddk_series_content import DMS_LAYOUTS
from .models import ConnectorStyle, Manufacturer, Part, PartAttribute, PartSource, ProductLine, db


DMS_COUNTS = {
    cells[0]: cells[2]
    for cells in (row.split(" | ") for row in DMS_LAYOUTS.splitlines())
}
DMS_SHELLS = {
    "3100A": "wall mount receptacle",
    "3101A": "in-line receptacle",
    "3102A": "box mount receptacle",
    "3106A": "straight plug",
    "3106B": "straight plug",
    "3108B": "90 deg plug",
}
SP21_SHELLS = {
    "SP2110": "straight plug",
    "SP2111": "in-line receptacle",
    "SP2112": "rear-nut mount receptacle",
    "SP2113": "2-hole flange",
    "SP2115": "front mount receptacle",
    "SP2116": "90 deg plug",
}
SP29_COUNTS = {
    "SP2912/S20-1C": "20", "SP2912/S24-1C": "24", "SP2912/S26-1C": "26",
}
REC_PLATING = {
    "": "green olive cadmium",
    "-22": "green zinc cobalt",
    "-23": "electrolytic nickel",
    "-24": "black zinc cobalt",
}
SERIES_SLUGS = {
    "D/MS": "d-ms", "RMS": "rec-rms", "RPT": "rpt", "RB": "rb",
    "SP": "sp", "SY": "sy", "WA22": "wa22", "JM": "jm",
}
GENDER = {"P": "Pin", "S": "Socket"}


def dms_values(match):
    shell, layout, gender, revision = match.groups()
    # 24-12 is listed by REC with five contacts, outside the current DDK table.
    count = "5" if layout == "24-12" and revision else DMS_COUNTS.get(layout)
    if not count:
        return {}
    values = {"series": "D/MS", "manufacturer": "DDK", "connector_style": "MIL-C-5015"}
    # Fujikura lists 10SL only as a socket plug or pin receptacle.
    if layout.startswith("10SL") and (shell, gender) not in {("3102A", "P"), ("3106A", "S")}:
        return values
    values.update(
        shell_style=DMS_SHELLS[shell], layout=layout, contact_gender=GENDER[gender],
        contact_count=count, contact_termination="Solder",
        coupling_style="threaded", material="metal",
    )
    if revision:
        # The imported (R1) descriptions explicitly specify trivalent chromium.
        values["plating"] = "black trivalent chromium"
    if shell != "3102A":
        values["backshell"] = "Split" if shell.endswith("B") else "Standard"
    return values


def weipu_values(number, attrs):
    series = attrs["series"]
    values = {
        "connector_style": "Waterproof circular", "material": "plastic",
        "ip_rating": "IP68" if series == "SP" else "IP67",
    }
    if series == "WA22":
        if number[5] == attrs.get("contact_count"):
            values["layout"] = {"4": "3+PE", "7": "6+PE"}[number[5]]
        return values

    # Preserve the B/C insert variant. I and II identify cable ranges.
    match = re.match(r"(S[PY]\d{2})1\d/[PS]I{0,2}(\d+)([BC]?)", number)
    if match and match[2] == attrs.get("contact_count"):
        variant = match[3]
        if match[1] == "SY13":  # C/N is a suffix here, not a contact arrangement.
            variant = ""
        values["layout"] = f"{match[1]}-{match[2]}{variant}"
    return values


def rec_values(number, series):
    if series == "RPT":
        values = {"material": "metal"}
        if re.fullmatch(r"RPT1[01678]F\d+-\d+[PS]-05(?:-22)?", number):
            values["backshell"] = "Strain relief clamp"
        return values
    match = re.fullmatch(
        r"(RMS|RB)(31|41)(00|01|02|06|07|08)([AFER])\d+[SL]*-\d+[PS](-2[234])?", number
    )
    if not match or match[1] != series:
        return {}
    values = {
        "manufacturer": "REC", "connector_style": "MIL-C-5015", "material": "metal",
        "contact_termination": "Solder" if match[2] == "31" else "Crimp",
        "plating": REC_PLATING[match[5] or ""],
    }
    # Exclude box mounts, jam nuts and special deviations.
    if match[3] in {"00", "01", "06", "08"}:
        if match[4] == "A":
            values["backshell"] = "For cable clamp"
        elif match[4] == "F":
            values["backshell"] = "Grommet and cable clamp"
    return values


def other_values(number, code):
    # These series have no dedicated series page. Keep VG designations brand-neutral.
    values = {}
    if number.startswith(("VG95234", "VG95328")):
        is_5015 = number.startswith("VG95234")
        values.update(series=number[:7], coupling_style="reverse bayonet" if is_5015 else "bayonet")
        styles = {
            "A": "wall mount receptacle", "B1": "box mount receptacle", "G": "straight plug",
            "K": "90 deg plug", "M": "straight plug", "N1": "wall mount receptacle",
        } if is_5015 else {
            "C": "box mount receptacle", "H": "box mount receptacle", "J": "straight plug",
            "M": "straight plug", "R": "wall mount receptacle",
        }
        vg = re.fullmatch(r"-?(B1|N1|[ACGHJKMR])-?(\d{1,2}(?:SL|S)?-A?\d+)-?([PS])1?[NWXYZ]", number[7:])
        if vg and vg[1] in styles:
            values.update(shell_style=styles[vg[1]], layout=vg[2], contact_gender=GENDER[vg[3]])
    elif number == "PT06SESR10-6S" and code.startswith("APH"):
        values.update(series="PT", manufacturer="Amphenol", coupling_style="bayonet",
                      shell_style="straight plug", contact_termination="Crimp",
                      layout="10-6", contact_gender="Socket", contact_count="6")
    elif number.startswith("MSZ"):
        values["series"] = "MSZ"
    elif code.startswith("GLE"):
        family = re.match(r"(IPT|ITS|ITZ|IT)G?(?:41)?(00|02|06|07|08)", number)
        if number in {"ITSG406SP24-20SCRM", "ITSG41-06SP-14S-7S"}:
            return {"series": "ITS", "manufacturer": "Glenair", "coupling_style": "reverse bayonet"}
        if not family:
            return {}
        values.update(series=family[1], manufacturer="Glenair")
        values["coupling_style"] = {
            "IPT": "bayonet", "ITS": "reverse bayonet", "ITZ": "threaded", "IT": "threaded",
        }[family[1]]
        if "02PP" not in number:
            values["shell_style"] = {
                "00": "wall mount receptacle", "02": "box mount receptacle", "06": "straight plug",
                "07": "jam nut receptacle", "08": "90 deg plug",
            }[family[2]]
        layout = re.search(r"(?<!\d)(\d{2}S?-\d+)-?([PS])(?![PS])", number)
        if layout and "02PP" not in number:
            values.update(layout=layout[1], contact_gender=GENDER[layout[2]])
    if values.get("layout"):
        if values["series"] in {"VG95328", "IPT"}:
            # Only the documented arrangements in this batch.
            if values["layout"] in {"10-6", "12-10", "14-12", "14-19", "16-26", "18-32", "20-41", "22-21"}:
                values["contact_count"] = values["layout"].split("-")[1]
        elif values["series"] in {"VG95234", "IT", "ITS", "ITZ"}:
            count = DMS_COUNTS.get(values["layout"]) or {
                "18-9": "7", "24-9": "2", "28-124": "16",
            }.get(values["layout"])
            if count:
                values["contact_count"] = count
    return values


def missing_values(number, code, attrs):
    series = attrs.get("series")
    dms = re.fullmatch(r"D/MS(310[0126]A|310[68]B)(\d+[ASL]*-\d+)([PS])(\(R1\))?", number)
    if dms and series in (None, "D/MS"):
        return dms_values(dms)
    if series in {"SP", "SY", "WA22"} and number.startswith(series):
        if re.match(r"SP(11|13|17|21|29)1\d/|SY(13|17|21)1\d/|WA22[JK][47]", number):
            return weipu_values(number, attrs)
    if series in {"RB", "RMS", "RPT"} and number.startswith(series):
        return rec_values(number, series)
    if not series:
        return other_values(number.replace(" ", ""), code)
    return {}


def correct_dms_layouts():
    """Correct only the twelve shifted counts in the original portfolio table."""
    old_counts = {
        "10SL-4": "1", "10SL-3": "2", "14S-1": "2", "14S-7": "2",
        "14S-2": "3", "18-4": "3", "14S-5": "4", "14S-6": "5",
        "16S-1": "6", "18-8": "7", "20-16": "8", "20-27": "11",
    }
    dms = ProductLine.query.filter_by(slug="d-ms").first()
    if dms:
        for translation in dms.translations:
            for layout, old in old_counts.items():
                translation.layouts = translation.layouts.replace(
                    f"{layout} |  | {old} |", f"{layout} |  | {DMS_COUNTS[layout]} |"
                )


def correct_rms_counts():
    # The first count is in REC's original part description, the second in its
    # 22-2 arrangement table. Do not interpret the ambiguous 12-3 as 12S-3.
    counts = {"RMS3102A14S-07P-23": "7", "RMS3105A22-2P-24": "3"}
    for number, count in counts.items():
        ids = db.session.query(Part.id).filter(
            Part.display_part_number == number, Part.public_enabled.is_(True),
            Part.source_status == "imported", Part.sources.any(PartSource.source_type == "wordpress"),
        )
        db.session.execute(update(PartAttribute.__table__).where(
            PartAttribute.part_id.in_(ids), PartAttribute.attribute_key == "contact_count",
            PartAttribute.raw_value == "0", PartAttribute.normalized_value == "0",
        ).values(raw_value=count, normalized_value=count))


def complete_chooser():
    """One-time backfill for published WordPress parts. Never alter the source rows."""
    correct_dms_layouts()
    correct_rms_counts()
    lines = {line.slug: line for line in ProductLine.query.all()}
    styles = {style.name: style.id for style in ConnectorStyle.query.all()}
    manufacturers = {m.name: m.id for m in Manufacturer.query.all()}
    missing_links = defaultdict(list)
    corrections = defaultdict(list)
    additions = []
    totals = Counter()

    attributes = db.session.query(
        PartAttribute.part_id,
        func.json_object_agg(PartAttribute.attribute_key, PartAttribute.raw_value).label("attrs"),
    ).group_by(PartAttribute.part_id).subquery()
    parts = db.session.query(
        Part.id, Part.display_part_number, Part.item_code, Part.product_line_id,
        Part.manufacturer_id, Part.connector_style_id, attributes.c.attrs,
    ).outerjoin(attributes, Part.id == attributes.c.part_id).filter(
        Part.public_enabled.is_(True), Part.source_status == "imported",
        Part.sources.any(PartSource.source_type == "wordpress"),
    )
    for part in parts.yield_per(1000):
        number = part.display_part_number
        attrs = part.attrs or {}
        if (number in SP29_COUNTS and attrs.get("series") == "SP"
                and attrs.get("contact_count") == "2" and attrs.get("max_amperage") == "50"):
            corrections["contact_count", "2", SP29_COUNTS[number]].append(part.id)
            corrections["max_amperage", "50", "5"].append(part.id)
            attrs["contact_count"] = SP29_COUNTS[number]
        values = missing_values(number, part.item_code, attrs)
        series = attrs.get("series") or values.get("series")
        line = lines.get(SERIES_SLUGS.get(series))
        if line and part.product_line_id not in (None, line.id):
            continue

        # The original SP21 export repeated the inline style on every variant.
        if series == "SP" and attrs.get("shell_style") == "in-line receptacle":
            shell = SP21_SHELLS.get(number[:6])
            if shell and shell != attrs["shell_style"]:
                corrections["shell_style", "in-line receptacle", shell].append(part.id)
        style = attrs.get("connector_style") or values.get("connector_style")
        if series == "D/MS" and style == "1":
            style = "MIL-C-5015"
            corrections["connector_style", "1", style].append(part.id)

        if line and not part.product_line_id:
            missing_links["product_line_id", line.id].append(part.id)
        manufacturer = line.manufacturer_id if line else manufacturers.get(values.get("manufacturer"))
        if manufacturer and not part.manufacturer_id:
            missing_links["manufacturer_id", manufacturer].append(part.id)
        if style in styles and not part.connector_style_id:
            missing_links["connector_style_id", styles[style]].append(part.id)

        for key, value in values.items():
            if key not in attrs:
                additions.append(dict(part_id=part.id, attribute_key=key, raw_value=value, normalized_value=value))
                totals[key] += 1

    table = PartAttribute.__table__
    for start in range(0, len(additions), 1000):
        db.session.execute(insert(table).on_conflict_do_nothing(), additions[start:start + 1000])
    for (key, old, new), ids in corrections.items():
        db.session.execute(update(table).where(
            table.c.part_id.in_(ids), table.c.attribute_key == key,
            table.c.raw_value == old, table.c.normalized_value == old,
        ).values(raw_value=new, normalized_value=new))
    for (key, value), ids in missing_links.items():
        db.session.execute(update(Part.__table__).where(
            Part.id.in_(ids), getattr(Part, key).is_(None),
        ).values({key: value}))
    return totals
