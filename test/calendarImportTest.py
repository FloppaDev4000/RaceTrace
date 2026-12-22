from curl_cffi import requests
from bs4 import BeautifulSoup

URL = r"https://www.runningcalendar.ie/calendar/2026/"

res = requests.get(URL, impersonate="chrome", headers={"User-Agent": "RaceTrace student project"})
soup = BeautifulSoup(res.text, "html.parser")

for tag in soup(["script", "style", "svg", "noscript", "header", "footer", "nav"]):
    tag.decompose()

text = soup.get_text("\n", strip=True)
open("fixtures_text_3.txt", "w", encoding="utf-8").write(text)
print(len(text))