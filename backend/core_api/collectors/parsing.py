from datetime import date
import re

# const dict of indexed months
MONTHS = {
    "jan":1,
    "feb":2,
    "mar":3,
    "apr":4,
    "may":5,
    "jun":6,
    "jul":7,
    "aug":8,
    "sep":9,
    "oct":10,
    "nov":11,
    "dec":12
}

# const dict of mapped distance units
UNITS = {
    # kilometer
    "km": "km",
    "kilometer": "km",
    "kilometers": "km",
    "kilometre": "km",
    "kilometres": "km",

    # meter
    "m": "m",
    "meter": "m",
    "meters": "m",
    "metre": "m",
    "metres": "m",

    # mile
    "mi": "mi",
    "mile": "mi",
    "miles": "mi",

    # feet
    "ft": "ft",
    "feet": "ft",

    # yard
    "yd": "yd",
    "yard": "yd",
    "yards": "yd",
}

# regex pattern search for distance unit
DISTANCE_PATTERN = re.compile(
    # regex pattern: number with optional decimal, followed by optional whitespaces, followed by distance unit
    r"\b(\d+(?:\.\d+)?)\s*"
    r"(km|kilometers?|kilometres?|m|meters?|metres?|mi|miles?|ft|feet|yd|yards?)\b",
    re.IGNORECASE,
)

# parse date from date string
def parse_date(text):
    day = int(re.search(r"\d{1,2}", text).group())
    month = MONTHS[re.search(r"[A-Za-z]{3}", text).group().lower()]
    year = 2000 + int(re.search(r"(\d{2})\s*$", text).group(1))
    return date(year, month, day)

# get text from card using specified selector
def text(card, selector: str):
    el = card.select_one(selector)
    return el.get_text(strip=True) if el else ""

# extracts first written distance from string if exists, maps to unit
def extract_distance(title: str) -> str | None:
    # search the distance pattern to see if distance unit exists
    match = DISTANCE_PATTERN.search(title)

    # if we found a distance unit
    if match:
        # map to value in dict
        number, unit = match.groups()
        canonical_unit = UNITS[unit.lower()]
        return f"{number}{canonical_unit}"

    # no discernible distance in title
    return None