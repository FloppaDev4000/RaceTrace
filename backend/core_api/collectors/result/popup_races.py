
from bs4 import BeautifulSoup
import requests

from core_api.collectors.collector import Collector
from core_api.collectors.parsing import extract_distance

class PopupRacesCollector(Collector):
    url = "https://www.popupraces.ie/race-status/finished/"
    source_name = "popupraces"

    def get_all_pages(self, pages_amount=5):
        pages = []
        base_url = self.url + "page/"

        for page in range(1, pages_amount + 1):
            full_url = base_url + str(page)

            response = requests.get(full_url)
            if response.status_code != 200:
                break

            pages.append(response.text)
        return pages

    def get_results_from_page(self, soup: BeautifulSoup, races, bad):
        for card in soup.select("section#results > article.card"):
            
            title_el = card.select_one("h1.entry-title > a")
            title_text = title_el.get_text(strip=True) if title_el else ""

            row = {
                "date_ran": card.select_one("div.mobile-date-old").getText(strip=True, separator=" ").split()[0], # to remove time value
                "title": title_text,
                "distance": extract_distance(title_text),
                "source": self.source_name,
                "source_url": title_el.get("href", "") if title_el else ""
            }

            (races if row["title"] else bad).append(row if row["title"] else card)

    def fetch_parse_data(self):
        print("fetching data...")
        all_pages = self.get_all_pages(pages_amount=50)
        print("fetched", len(all_pages), "pages. Processing...")
        races, bad = [], []
        for p in all_pages:
            soup = BeautifulSoup(p, "html.parser")
            self.get_results_from_page(soup, races, bad)
            
        return races