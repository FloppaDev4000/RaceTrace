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

# extracts first written distance from string if exists
def extract_distance(title: str):
  pattern = r"\b(\d+(?:\.\d+)?)\s*(km|kilometers?|kilometres?|m|meters?|metres?|mi|miles?|ft|feet|yd|yards?)\b"

  match = re.search(pattern, title, re.IGNORECASE)
  if match:
    number, unit = match.groups()
    return f"{number}{unit}"

  return None