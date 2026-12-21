from bs4 import BeautifulSoup
from core_api.collectors.collector import Collector
from core_api.collectors.parsing import text
import requests

class RunningCalendarCollector(Collector):
    url = "https://www.runningcalendar.ie/calendar/2026/"
    source_name = "runningcalendar"

    def fetch_parse_data(self):
        pass