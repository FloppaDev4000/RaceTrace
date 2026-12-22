from bs4 import BeautifulSoup
from core_api.collectors.collector import Collector
from core_api.collectors.parsing import text, extract_distance
from curl_cffi import requests

class RunningCalendarCollector(Collector):
    url = "https://www.runningcalendar.ie/calendar/2026/"
    source_name = "runningcalendar"

    def fetch_parse_data(self):
        raw_data = requests.get(self.url, impersonate="chrome").text
        soup = BeautifulSoup(raw_data, "html.parser")

        # init lists of good and bad results
        races, bad = [], []

        # loop over every fixture card
        for card in soup.select("li"):
            print(card)
    
            # get title element
            title_el = card.select_one(".calendar__event__link")
            title_text = title_el.get_text(strip=True) if title_el else ""
    
            # get data for race
            row = {
                "source_id": card.get("data-id", ""),
                "date_ran": text(card, ".dtstart"),
                "title": title_text, # only if title element exists
                "distance": extract_distance(title_text), # empty if no distance or no title
                "source_url": title_el.get("href", "") if title_el else "", # only if title element exists
                "location": text(card, ".location"),
                "source": self.source_name
            }
    
            # if row has a title, the race is good. append row to "races"
            # if row couldnt get title, the race is bad. append entire card to "bad"
            (races if row["title"] else bad).append(row if row["title"] else card)
        return races