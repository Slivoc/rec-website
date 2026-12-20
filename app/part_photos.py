"""Choose representative photos from the part's own published series."""

import re
from dataclasses import dataclass

from .series_photos import SERIES_PHOTOS


@dataclass(frozen=True)
class PartPhoto:
    path: str
    code: str
    series_only: bool = False


# Larger copies of the default RMS thumbnails. A staff replacement takes priority.
RMS_THUMBNAILS = {
    "RMS3106": "images/products/RMS/New squared/RMS3106 b.png",
    "RMS3108": "images/products/RMS/New squared/RMS18 a.png",
    "RMS3102": "images/products/RMS/New squared/RS3102 b.png",
}


def shell_key(style):
    """Match the catalogue's English shell names to the series editor's labels."""
    return " ".join(style.lower().replace("-", " ").replace("degree", "deg").split())


def photo_candidates(part, attributes):
    series = part.product_line
    if not series or not series.public_enabled:
        return

    # Technical codes are shared between languages. The chooser stores English
    # shell names even when the visitor is browsing the Italian catalogue.
    translation = series.translation("en")
    rows = []
    for line in (translation.shell_styles if translation else "").splitlines():
        fields = [field.strip() for field in line.split("|")]
        if len(fields) == 6 and fields[1] and fields[5]:
            rows.append((fields[1], shell_key(fields[2]), fields[5]))

    number = part.normalized_part_number
    style = shell_key(attributes.get("shell_style", ""))
    # The WA22 editor omits the contact count in the four-contact in-line code.
    if series.slug == "wa22" and number == "WA22K4ZE2":
        number = "WA22KZE2"

    # Prefer specific part prefixes (including D/MS split shells). Matching by
    # shell name also covers the RMS and RB crimp variants with 41xx codes.
    def preference(row):
        code, row_style, _ = row
        prefix = re.sub(r"[^A-Z0-9]", "", code.upper())
        if prefix and number.startswith(prefix):
            return 1 + len(prefix)
        return 1 if style and style == row_style else 0

    for code, row_style, path in sorted(rows, key=preference, reverse=True):
        if not preference((code, row_style, path)):
            break
        if series.slug == "rec-rms" and RMS_THUMBNAILS.get(code) == path:
            # The olive plug shows pins, while the silver one shows sockets.
            if code != "RMS3106" or attributes.get("contact_gender") != "Pin":
                for shell, larger, *_ in SERIES_PHOTOS["rec-rms"]:
                    if shell == code:
                        yield PartPhoto(larger, code)
        yield PartPhoto(path, code)

    # A different mounting or angle is a series illustration only. Never
    # substitute a plug for a receptacle or borrow hardware from another range.
    alternative = {
        "wall mount receptacle": "box mount receptacle",
        "jam nut receptacle": "box mount receptacle",
        "90 deg plug": "straight plug",
    }.get(style)
    for code, row_style, path in rows:
        if row_style == alternative:
            yield PartPhoto(path, code, series_only=True)

    # These previews show a group of parts from the range. Some other series
    # use a single, potentially unrelated shell as their directory thumbnail.
    if series.slug in {"jm", "sp"} and series.preview_image_path:
        yield PartPhoto(series.preview_image_path, "", series_only=True)
