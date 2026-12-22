from datetime import datetime

from bs4 import BeautifulSoup
import requests
from core_api.collectors.collector import Collector
from core_api.collectors.parsing import extract_distance

class JustRunEventsCollector(Collector):
    url = "https://justrunsevents.ie/event-results"
    source_name = "justrunevents"

    def get_all_pages(self, pages_amount=5):
        current_year = datetime.now().year
        pages = []
        base_url = self.url + "?year="

        for _ in range(0, pages_amount):
            full_url = base_url + str(current_year)
            current_year -= 1

            response = requests.get(full_url)
            if response.status_code != 200:
                break

            pages.append(response.text)
        return pages

    def get_results_from_page(self, soup: BeautifulSoup, races, bad):
        for card in soup.select("div.styles_eventContainer__YEQVz"):

            title_el = card.select_one("div.styles_eventName__6PXOq")
            title_text = title_el.getText(strip=True) if title_el else ""
            url_el = card.select_one("div.styles_resultsLink__lvq3k > a")

            row = {
                "date_ran": card.select_one("div.styles_eventDateContainer__cfVp0").getText(strip=True),
                "title": title_text,
                "distance": extract_distance(title_text),
                "source": self.source_name,
                "source_url": url_el.get("href", "")
            }

            (races if row["title"] else bad).append(row if row["title"] else card)

    def fetch_parse_data(self):
        
        all_pages = self.get_all_pages()
        races, bad = [], []
        for p in all_pages:
            soup = BeautifulSoup(p, "html.parser")
            self.get_results_from_page(soup, races, bad)
            
        return races