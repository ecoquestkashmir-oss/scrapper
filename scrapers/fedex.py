import requests
from bs4 import BeautifulSoup

HEADERS = {'User-Agent': 'package-tracker-bot/1.0'}

def track(awb):
    # FedEx tracking public page example (structure may change)
    url = f"https://www.fedex.com/fedextrack/?trknbr={awb}"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    if resp.status_code != 200:
        raise Exception(f"HTTP {resp.status_code}")
    soup = BeautifulSoup(resp.text, "html.parser")
    status = soup.find('h2') or soup.find('p')
    status_text = status.get_text(strip=True) if status else "status not found"
    events = []
    for div in soup.select('.statusSection'):
        events.append(div.get_text(" | ", strip=True))
    return {"status": status_text, "events": events}
