import csv
import re
from collections import Counter
from pathlib import Path


DEFAULT_CATALOGUE_PATH = Path(
    "instance/imports/wordpress/2026-06-01-full-export/product-catalogue.csv"
)


def normalize_attribute_name(value):
    return re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")


def clean_value(value):
    return re.sub(r"\s+", " ", (value or "").strip())


CATALOGUE_ATTRIBUTES = [
    {
        "key": "manufacturer",
        "label": "Manufacturer",
        "aliases": ("manufacturer",),
        "data_type": "text",
    },
    {
        "key": "series",
        "label": "Series",
        "aliases": ("series",),
        "data_type": "text",
    },
    {
        "key": "shell_style",
        "label": "Shell style",
        "aliases": ("shell_style",),
        "data_type": "text",
    },
    {
        "key": "contact_gender",
        "label": "Contact gender",
        "aliases": ("contact_gender",),
        "data_type": "text",
    },
    {
        "key": "contact_count",
        "label": "Contact count",
        "aliases": ("number_of_contacts", "contacts", "contact_count"),
        "data_type": "integer",
    },
    {
        "key": "layout",
        "label": "Layout",
        "aliases": ("layout",),
        "data_type": "text",
    },
    {
        "key": "contact_termination",
        "label": "Contact termination",
        "aliases": ("contact_termination",),
        "data_type": "text",
    },
    {
        "key": "coupling_style",
        "label": "Coupling style",
        "aliases": ("coupling_style", "mating_style"),
        "data_type": "text",
    },
    {
        "key": "plating",
        "label": "Plating",
        "aliases": ("plating",),
        "data_type": "text",
    },
    {
        "key": "rohs",
        "label": "RoHS",
        "aliases": ("rohs", "rohs?"),
        "data_type": "boolean",
    },
    {
        "key": "connector_style",
        "label": "Connector style",
        "aliases": ("style", "connector_style"),
        "data_type": "text",
    },
    {
        "key": "max_amperage",
        "label": "Max amperage",
        "aliases": ("max_amperage",),
        "data_type": "decimal",
    },
    {
        "key": "width_mm",
        "label": "Width (mm)",
        "aliases": ("width_mm", "width_(mm)"),
        "data_type": "decimal",
    },
    {
        "key": "material",
        "label": "Material",
        "aliases": ("material",),
        "data_type": "text",
    },
    {
        "key": "shape",
        "label": "Shape",
        "aliases": ("shape",),
        "data_type": "text",
    },
    {
        "key": "ip_rating",
        "label": "IP rating",
        "aliases": ("ip_rating",),
        "data_type": "text",
    },
    {
        "key": "backshell",
        "label": "Backshell",
        "aliases": ("backshell",),
        "data_type": "text",
    },
]

ATTRIBUTE_BY_ALIAS = {
    normalize_attribute_name(alias): definition["key"]
    for definition in CATALOGUE_ATTRIBUTES
    for alias in definition["aliases"]
}


def analyze_series_import(csv_path, existing_slugs):
    csv_path = Path(csv_path)
    groups = {}
    blank_series_rows = 0
    total_rows = 0
    attribute_summary = new_attribute_summary()
    part_summary = new_part_summary()

    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            total_rows += 1
            attributes, unknown_attributes = woocommerce_attributes(row)
            summarize_attributes(attribute_summary, attributes, unknown_attributes)
            summarize_part(part_summary, row, attributes)
            series_name = clean_value(attributes.get("series"))
            if not series_name:
                blank_series_rows += 1
                continue

            slug = slugify(series_name)
            if slug not in groups:
                groups[slug] = {
                    "slug": slug,
                    "name": series_name,
                    "row_count": 0,
                    "raw_names": Counter(),
                    "manufacturers": Counter(),
                    "connector_styles": Counter(),
                    "sample_parts": [],
                    "exists": slug in existing_slugs,
                }

            group = groups[slug]
            group["row_count"] += 1
            group["raw_names"][series_name] += 1
            add_counter_value(group["manufacturers"], attributes.get("manufacturer"))
            add_counter_value(group["connector_styles"], attributes.get("connector_style"))
            sample_part = clean_value(row.get("Nome")) or clean_value(row.get("COD"))
            if sample_part and len(group["sample_parts"]) < 5:
                group["sample_parts"].append(sample_part)

    series = sorted(groups.values(), key=lambda item: (-item["row_count"], item["name"].lower()))
    for item in series:
        item["raw_names"] = item["raw_names"].most_common()
        item["manufacturers"] = item["manufacturers"].most_common()
        item["connector_styles"] = item["connector_styles"].most_common()
        item["warnings"] = import_warnings(item)

    return {
        "path": str(csv_path),
        "total_rows": total_rows,
        "blank_series_rows": blank_series_rows,
        "series": series,
        "new_series": [item for item in series if not item["exists"]],
        "existing_series": [item for item in series if item["exists"]],
        "attribute_summary": format_attribute_summary(attribute_summary),
        "part_summary": format_part_summary(part_summary),
    }


def iter_woocommerce_part_rows(csv_path):
    csv_path = Path(csv_path)
    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        for row_number, row in enumerate(reader, start=2):
            attributes, unknown_attributes = woocommerce_attributes(row)
            display_part_number = clean_value(row.get("Nome")) or clean_value(row.get("COD"))
            item_code = clean_value(row.get("COD"))
            normalized_part_number = normalize_part_number(display_part_number)
            parsed_data = {
                "display_part_number": display_part_number,
                "normalized_part_number": normalized_part_number,
                "item_code": item_code,
                "source_record_id": clean_value(row.get("ID")),
                "attributes": attributes,
                "unknown_attributes": dict(unknown_attributes),
            }
            yield {
                "row_number": row_number,
                "raw_data": dict(row),
                "parsed_data": parsed_data,
            }


def woocommerce_attributes(row):
    attributes = {}
    unknown_attributes = Counter()
    indexes = sorted(
        {
            int(match.group(1))
            for key in row
            for match in [re.match(r"Attributo (\d+) nome$", key)]
            if match
        }
    )
    for index in indexes:
        name = clean_value(row.get(f"Attributo {index} nome"))
        value = clean_value(row.get(f"Attributo {index} valuta(e)"))
        if not name or not value:
            continue
        normalized_name = normalize_attribute_name(name)
        attribute_key = ATTRIBUTE_BY_ALIAS.get(normalized_name)
        if attribute_key:
            add_attribute_value(attributes, attribute_key, value)
        else:
            unknown_attributes[name] += 1
    return attributes, unknown_attributes


def add_attribute_value(attributes, attribute_key, value):
    value = clean_value(value)
    existing = attributes.get(attribute_key)
    if not existing:
        attributes[attribute_key] = value
    elif value not in existing.split(" | "):
        attributes[attribute_key] = f"{existing} | {value}"


def normalize_part_number(value):
    return "".join(character for character in clean_value(value).upper() if character.isalnum())


def add_counter_value(counter, value):
    value = clean_value(value)
    if value:
        counter[value] += 1


def new_attribute_summary():
    return {
        "known": {
            definition["key"]: {
                "key": definition["key"],
                "label": definition["label"],
                "data_type": definition["data_type"],
                "row_count": 0,
                "values": Counter(),
            }
            for definition in CATALOGUE_ATTRIBUTES
        },
        "unknown": Counter(),
    }


def summarize_attributes(summary, attributes, unknown_attributes):
    for key, value in attributes.items():
        if key not in summary["known"]:
            continue
        summary["known"][key]["row_count"] += 1
        add_counter_value(summary["known"][key]["values"], value)
    summary["unknown"].update(unknown_attributes)


def format_attribute_summary(summary):
    known = []
    for definition in CATALOGUE_ATTRIBUTES:
        item = summary["known"][definition["key"]]
        known.append(
            {
                "key": item["key"],
                "label": item["label"],
                "data_type": item["data_type"],
                "row_count": item["row_count"],
                "top_values": item["values"].most_common(8),
            }
        )
    return {
        "known": known,
        "unknown": summary["unknown"].most_common(),
    }


def new_part_summary():
    return {
        "importable_rows": 0,
        "missing_part_number_rows": 0,
        "duplicate_normalized": Counter(),
        "missing_series_rows": 0,
        "missing_attribute_counts": Counter(),
    }


def summarize_part(summary, row, attributes):
    display_part_number = clean_value(row.get("Nome")) or clean_value(row.get("COD"))
    normalized_part_number = normalize_part_number(display_part_number)
    if not normalized_part_number:
        summary["missing_part_number_rows"] += 1
        return

    summary["importable_rows"] += 1
    summary["duplicate_normalized"][normalized_part_number] += 1
    if not clean_value(attributes.get("series")):
        summary["missing_series_rows"] += 1

    for definition in CATALOGUE_ATTRIBUTES:
        key = definition["key"]
        if not clean_value(attributes.get(key)):
            summary["missing_attribute_counts"][key] += 1


def format_part_summary(summary):
    duplicate_values = [
        (value, count)
        for value, count in summary["duplicate_normalized"].most_common()
        if count > 1
    ]
    return {
        "importable_rows": summary["importable_rows"],
        "missing_part_number_rows": summary["missing_part_number_rows"],
        "duplicate_normalized_count": len(duplicate_values),
        "duplicate_normalized_examples": duplicate_values[:10],
        "missing_series_rows": summary["missing_series_rows"],
        "missing_attribute_counts": summary["missing_attribute_counts"].most_common(),
    }


def import_warnings(item):
    warnings = []
    if len(item["raw_names"]) > 1:
        warnings.append("Multiple spellings collapse to this slug.")
    if len(item["manufacturers"]) > 1:
        warnings.append("Multiple manufacturers found.")
    if len(item["connector_styles"]) > 1:
        warnings.append("Multiple connector styles found.")
    if item["exists"]:
        warnings.append("Already exists and will not be recreated.")
    return warnings


def slugify(value):
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "series"
