import requests
from bs4 import BeautifulSoup

HEADERS = {'User-Agent': 'package-tracker-bot/1.0'}

def track(awb):
    # Example Blue Dart tracking page
    url = f"https://www.bluedart.com/tracking/{awb}"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    if resp.status_code != 200:
        raise Exception(f"HTTP {resp.status_code}")
    soup = BeautifulSoup(resp.text, "html.parser")
    status = soup.select_one('.trackingStatus') or soup.find('h3')
    status_text = status.get_text(strip=True) if status else "status not found"
    table = []
    for tr in soup.select('table tr'):
        cells = [td.get_text(strip=True) for td in tr.find_all('td')]
        if cells:
            table.append(cells)
    return {"status": status_text, "events": table}
