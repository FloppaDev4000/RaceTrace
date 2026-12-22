from bs4 import BeautifulSoup
from core_api.collectors.collector import Collector
from core_api.collectors.parsing import text, extract_distance
import requests

class AthleticsIrelandCollector(Collector):
    url = "https://www.athleticsireland.ie/competitions-events/fixtures-results/"
    source_name = "athleticsireland"

    def fetch_parse_data(self):
        raw_data = requests.get(self.url, self.HEADERS).text
        soup = BeautifulSoup(raw_data, "html.parser")
        
        # init lists of good and bad results
        races, bad = [], []
    
        # loop over every fixture card
        for card in soup.select("div.fixture-card"):
    
            # get title element
            title_el = card.select_one(".font-semibold")
            title_text = title_el.get_text(strip=True) if title_el else ""
    
            # get data for race
            row = {
                "source_id": card.parent.get("data-fixture-id", ""),
                "date_ran": text(card, "div[class*='icon--calendar'] span"),
                "title": title_text, # only if title element exists
                "distance": extract_distance(title_text), # empty if no distance or no title
                "source_url": title_el.get("href", "") if title_el else "", # only if title element exists
                "location": text(card, "div[class*='icon--map-pin'] span"),
                "source": self.source_name
            }
    
            # if row has a title, the race is good. append row to "races"
            # if row couldnt get title, the race is bad. append entire card to "bad"
            (races if row["title"] else bad).append(row if row["title"] else card)
        return races