import re

from .models import ManufacturerAlias


def normalize_manufacturer_name(value):
    return re.sub(r"[^a-z0-9]+", "", (value or "").strip().lower())


def manufacturer_alias_id_lookup():
    return {
        alias.normalized_name: alias.manufacturer_id
        for alias in ManufacturerAlias.query.all()
    }


def manufacturer_alias_object_lookup():
    return {
        alias.normalized_name: alias.manufacturer
        for alias in ManufacturerAlias.query.all()
    }


def resolve_manufacturer_id(value, lookup=None):
    normalized_name = normalize_manufacturer_name(value)
    if not normalized_name:
        return None
    lookup = lookup if lookup is not None else manufacturer_alias_id_lookup()
    return lookup.get(normalized_name)
