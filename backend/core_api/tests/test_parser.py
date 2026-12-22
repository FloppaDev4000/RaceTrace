import pytest
from pathlib import Path
from datetime import date
from core_api.collectors.calendar.athletics_ireland import AthleticsIrelandCollector
from core_api.collectors.parsing import parse_date, extract_distance
FIXTURE = Path(__file__).parent / "fixtures" / "athleticsIrelandPage.html"

# date parser works on single day
def test_parse_date_single_day():
    assert parse_date("10 Jan ‘26") == date(2026, 1, 10)

# date parser gets first date from date range
def test_parse_date_range_uses_first_day():
    assert parse_date("17-18 Jan ‘26") == date(2026, 1, 17)

# html parser finds relevant races
def test_parser_finds_races():
    html = FIXTURE.read_text(encoding="utf-8")
    collector = AthleticsIrelandCollector()
    races = collector.fetch_parse_data(html)
    assert len(races) > 0
    assert races[0]["title"]
    assert races[0]["id"]

@pytest.mark.parametrize(
    "title, expected",
    [
        # metric & imperial, single and plural
        ("Morning 5 km loop", "5km"),
        ("1 kilometer warm-up", "1kilometer"),
        ("10 kilometers tempo", "10kilometers"),
        ("1 kilometre jog", "1kilometre"),
        ("12 kilometres trail", "12kilometres"),
        ("400 m track repeat", "400m"),
        ("1 meter drop", "1meter"),
        ("800 meters swim", "800meters"),
        ("1 metre gap", "1metre"),
        ("1500 metres race", "1500metres"),
        ("3 mi easy run", "3mi"),
        ("1 mile time trial", "1mile"),
        ("26.2 miles marathon", "26.2miles"),
        ("500 ft climb", "500ft"),
        ("1200 feet elevation", "1200feet"),
        ("100 yd sprint", "100yd"),
        ("1 yard line", "1yard"),
        ("50 yards out", "50yards"),

        # remove whitespace
        ("10km race", "10km"),
        ("7.5   \t KM hike", "7.5KM"),
        ("250 Metres pool", "250Metres"),

        # first match only
        ("5 km run followed by 400 m strides", "5km"),
    ],
)
def test_extract_distance_matches(title, expected):
    assert extract_distance(title) == expected

# no distance returned
@pytest.mark.parametrize(
    "title",
    [
        "",
        "Easy recovery jog",
        "Meet at 5 pm",
        "Model M3 review",
        "12B route update",
        "10kg kettlebell workout",
    ],
)
def test_extract_distance_returns_none(title):
    assert extract_distance(title) is None