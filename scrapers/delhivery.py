import requests
from bs4 import BeautifulSoup
import re

HEADERS = {'User-Agent': 'package-tracker-bot/1.0 (+https://example.com)'}

def track(awb):
    # Example: Delhivery public tracking page
    # This is a best-effort scraper and may break.
    url = f"https://track.delhivery.com/waybill/{awb}"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    if resp.status_code != 200:
        raise Exception(f"HTTP {resp.status_code}")
    soup = BeautifulSoup(resp.text, "html.parser")
    # try to extract status and checkpoints
    status_elem = soup.select_one('.action__status') or soup.find(text=re.compile('Status', re.I))
    status = status_elem.get_text(strip=True) if status_elem else "status not found"
    checkpoints = []
    # look for checkpoint rows
    for row in soup.select('.track-history__list li'):
        text = row.get_text(" | ", strip=True)
        checkpoints.append(text)
    # fallback: grab any obvious paragraphs
    if not checkpoints:
        for p in soup.select('p'):
            t = p.get_text(strip=True)
            if awb in t or len(t) > 20:
                checkpoints.append(t)
    return {"status": status, "checkpoints": checkpoints}
