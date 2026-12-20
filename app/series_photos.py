"""Photographed products for the default series banners, in display order.

Each entry gives the product, the asset, its relative width, and the percentage
of transparent space below it. The last value aligns the reflection with the
base of the product. A custom hero in the series editor takes precedence.
"""

RPT = "images/products/RPT/New RPT/Mauro first attempt/"
RB = "images/products/RB/enhanced/"
DMS = "images/products/DDK DMS/"
WA22 = "images/products/Weipu/WA22/"
D38999 = "images/products/D38999/"

SERIES_PHOTOS = {
    "rec-rms": (
        ("RMS3106", "images/products/RMS/RMS featured.png", 36, 6.5),
        ("RMS3108", "images/general/RMS closeup.png", 39, 0),
        ("RMS3102", "images/products/RMS/WhatsApp_Image_2020-01-08_at_14-removebg-preview.png", 43, 8),
    ),
    "rpt": (
        ("RPT16", RPT + "RPT16.png", 37, 21.5),
        ("RPT12", RPT + "RPT12.png", 30, 0),
        ("RPT17", RPT + "RPT17.png", 32, 5),
    ),
    "rb": (
        ("RB3106", RB + "rb3106.webp", 30, 5.3),
        ("RB3108", RB + "rb3108.webp", 43, 24.3),
        ("RB3102", RB + "rb3102.webp", 31, 4.4),
    ),
    "d-ms": (
        ("D/MS3106A", DMS + "dms3106.png", 33, 16.7),
        ("D/MS3108B", DMS + "dms3108.png", 38, 18),
        ("D/MS3100", DMS + "dms3100.png", 34, 16.7),
        ("D/MS3102", DMS + "dms3102.png", 31, 11.3),
    ),
    "wa22": (
        ("WA22J4TK", WA22 + "WA22J4TK-2.png", 36, 10),
        ("WA22J7TL1", WA22 + "WA22J7TL1.png", 38, 5),
        ("WA22K4TK2", WA22 + "WA22K4TK2.png", 31, 6),
        ("WA22K7Z1", WA22 + "WA22K7Z1-1.png", 26, 2),
    ),
    "d38999-series-iii": (
        ("/26", D38999 + "d3899926.png", 32, 3.3),
        ("/20", D38999 + "d3899920.png", 34, 4.7),
        ("/24", D38999 + "d3899924.png", 32, 0),
    ),
    "custom-d38999": (
        ("RRRJ45", D38999 + "RRRJ45.png", 57, 0),
        ("D38999", D38999 + "bronze d38999.png", 40, 0),
    ),
}
