import pytest
from datetime import date
from core_api.matching.results_date_filter import results_date_filter
from core_api.models import Race, Result

# test that results_date_filter filters out races outside 3-day range
@pytest.mark.django_db
@pytest.mark.parametrize(
    "day, expected",
    [
        # one same day
        (12, True),
        # 2 on boundary within range
        (15, True),
        (9, True),
        # 2 on boundary outside range
        (16, False),
        (8, False)
    ]
)
def test_results_date_filter(day, expected):
    # create race event
    race = Race.objects.create(title="Dublin 10K", date_ran=date(2024, 5, 12), source="t", source_id="1")
    
    # create result from parameter and get returned candidates
    result = Result.objects.create(title="Dublin 10K", date_ran=date(2024, 5, day), source="t")
    candidates = list(results_date_filter(race))

    assert (result in candidates) == expected