"""Shared public metadata for REC's English and Italian pages."""

from textwrap import shorten
from urllib.parse import urlsplit

from flask import current_app, request, url_for

from .content import SUPPORTED_LANGUAGES, UI_TEXT


DIRECTORY_COPY = {
    "manufacturers": {
        "en": (
            "Connector manufacturers and brands | REC Connectors",
            "Browse connector manufacturers including Amphenol, DDK/Fujikura, AirBorn and Weipu. Find their connector ranges and technical information.",
        ),
        "it": (
            "Produttori e marchi di connettori | REC Connectors",
            "Consulta le gamme di Amphenol, DDK/Fujikura, AirBorn, Weipu e altri produttori di connettori e scopri le caratteristiche tecniche di ogni serie.",
        ),
    },
    "series": {
        "en": (
            "Connector series by manufacturer | REC Connectors",
            "Compare connector series by manufacturer. Check shell styles, coupling types, contact layouts and available catalogues for each range.",
        ),
        "it": (
            "Serie di connettori per produttore | REC Connectors",
            "Cerca una serie di connettori per produttore. Confronta i tipi di guscio, gli accoppiamenti e le disposizioni dei contatti e consulta i cataloghi.",
        ),
    },
    "connector_styles": {
        "en": (
            "Connector styles and standards | REC Connectors",
            "Identify circular, rectangular and miniature connectors by shell markings, coupling or contact layout. Compare MIL-C-5015, 26482, 38999 and other styles.",
        ),
        "it": (
            "Tipi di connettori e normative | REC Connectors",
            "Identifica i connettori circolari, rettangolari e miniaturizzati dalla sigla sul guscio, dall’accoppiamento e dai contatti. Confronta le diverse serie.",
        ),
    },
    "chooser": {
        "en": (
            "Connector chooser and part number search | REC Connectors",
            "Find a connector by part number or filter the REC catalogue by manufacturer, series, shell style, contact count, layout and IP rating.",
        ),
        "it": (
            "Selettore connettori e ricerca per codice | REC Connectors",
            "Trova un connettore per codice o filtra il catalogo REC per produttore, serie, tipo di guscio, numero di contatti, disposizione e grado IP.",
        ),
    },
}


# Each target follows the old REC URL map or portfolio audit in docs/.
LEGACY_LINKS = {
    "portfolio/5015-reverse-bayonet-connectors-rb": ("series", "rb"),
    "portfolio/d38999-series-iii-with-rj45-insert": ("series", "custom-d38999"),
    "portfolio/d38999-series-iii-connectors": ("series", "d38999-series-iii"),
    "portfolio/ddk-d-ms-series-connectors": ("series", "d-ms"),
    "portfolio/ddk-jm-series-connectors": ("series", "jm"),
    "portfolio/r-e-c-rh80-connectors": ("series", "rh80"),
    "portfolio/rec-rk-18-10-series": ("series", "rk-18-10"),
    "portfolio/rec-rms-series-5015-threaded": ("series", "rec-rms"),
    "portfolio/rec-rpt-series": ("series", "rpt"),
    "portfolio/weipu-sf-series": ("series", "sf"),
    "portfolio/weipu-sp-series": ("series", "sp"),
    "portfolio/weipu-wa22-series-connectors": ("series", "wa22"),
    "portfolio/weipu-wl52-series": ("series", "wl52"),
    "portfolio/r-e-c-modular-adapter-connector-test-system": ("series", "modular-adapter-test-system"),
    "portfolio/amphenol-alden-pulse-lok-connectors": ("series", "amphenol-alden-pulse-lok"),
    "portfolio/rec-weipu-connectors-waterproof": ("manufacturers", "weipu"),
    "portfolio/carlisle-contacts": ("series", "carlisle-tri-star"),
    "portfolio/connectors-for-telecommunications": ("connector_styles", "rf-coaxial"),
    "portfolio/custom-interconnects": ("series", "fuzz-button"),
    "portfolio/ieh": ("manufacturers", "ieh"),
    "portfolio/m-series-connectors": ("connector_styles", "metric"),
    "portfolio/motor": ("series", "eumax-servo"),
    "portfolio/turbo": ("series", "turbo-backshells"),
    "project-cat/air-electro": ("manufacturers", "air-electro"),
    "project-cat/airborn": ("manufacturers", "airborn"),
    "project-cat/automotive": ("series", "amphenol-a"),
    "project-cat/chogori-connectors": ("manufacturers", "chogori"),
    "project-cat/d-sub-mil-dtl-24308": ("connector_styles", "d-sub"),
    "project-cat/data-waterproof": ("connector_styles", "waterproof-data"),
    "project-cat/ddk": ("manufacturers", "ddk"),
    "project-cat/industrial-circular": ("connector_styles", "industrial-circular"),
    "project-cat/jonhon": ("manufacturers", "jonhon"),
    "project-cat/waterproof-connectors": ("connector_styles", "waterproof-circular"),
    "project-cat/wire-to-board": ("connector_styles", "wire-to-board"),
}


def absolute_url(path):
    """Use the configured public origin even behind a TLS-terminating proxy."""
    if path.startswith(("https://", "http://")):
        return path
    origin = current_app.config.get("PUBLIC_BASE_URL") or request.url_root
    return origin.rstrip("/") + "/" + path.lstrip("/")


def preview_request():
    host = urlsplit(request.host_url).hostname
    return host in {"localhost", "127.0.0.1", "::1", "rec-demo.sproutt.io"}


def published_languages(record):
    if record is None:
        return SUPPORTED_LANGUAGES
    # The public UI can fall back to English. Do not advertise it as Italian.
    return tuple(t.language for t in record.translations
                 if t.language in SUPPORTED_LANGUAGES
                 and (getattr(t, "title", "") or getattr(t, "hero_heading", "")).strip())


def description_for(value, translation, language):
    if value and value.strip():
        return " ".join(value.split())
    for field in ("short_description", "hero_intro", "main_description"):
        text = getattr(translation, field, "")
        if text and text.strip():
            return shorten(text, width=170, placeholder="…")
    return UI_TEXT[language]["home_intro"]


def site_schema(language):
    home = absolute_url(url_for("public.home", language=language))
    root = absolute_url("/")
    organization = {
        "@type": "Organization", "@id": root + "#organization",
        "name": "REC Connectors", "url": root,
        "logo": absolute_url(url_for("public.asset_file", filename="brand/logo.png")),
    }
    return {
        "@context": "https://schema.org",
        "@graph": [
            organization,
            {
                "@type": "WebSite", "@id": root + "#website",
                "name": "REC Connectors", "url": root,
                "inLanguage": list(SUPPORTED_LANGUAGES),
                "publisher": {"@id": organization["@id"]},
            },
            {
                "@type": "WebPage", "url": home, "inLanguage": language,
                "isPartOf": {"@id": root + "#website"},
            },
        ],
    }


def breadcrumbs(language, parent, label, canonical):
    trail = [(UI_TEXT[language]["homepage"], url_for("public.home", language=language))]
    if parent:
        trail.append(parent)
    trail.append((label, canonical))
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": absolute_url(path)}
            for i, (name, path) in enumerate(trail, 1)
        ],
    }
