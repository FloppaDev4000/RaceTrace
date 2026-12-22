from core_api.collectors.calendar.running_calendar import RunningCalendarCollector


collector = RunningCalendarCollector()

races = collector.fetch_parse_data()

print(f"Total races: {len(races)}")

for race in races[:5]:
    print(race)