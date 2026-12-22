from curl_cffi import requests
r = requests.get("https://runningcalendar.ie", impersonate="chrome")
print(r.status_code, len(r.text))
