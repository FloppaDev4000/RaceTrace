from datetime import timedelta
from core_api.models import Result, Race

# only get results within time frame for efficiency
def results_date_filter(race: Race, days_window=3):
    low = race.date_ran - timedelta(days_window)
    high = race.date_ran + timedelta(days_window)
    return Result.objects.filter(date_ran__range=(low, high))