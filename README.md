# Package Tracker (Web-scraping)

**Description**
A simple Flask web app that demonstrates package tracking by scraping public courier tracking pages.
**Important:** Scraping courier websites may violate their terms of service or robots.txt. Prefer using official APIs when available.

**Included couriers (examples)**
- Delhivery (India) - example scraper (may break if site changes)
- Blue Dart (India) - example scraper
- FedEx (global) - example scraper

**How to run (local)**
1. Create a Python 3.9+ virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate    # on Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   export FLASK_APP=app.py
   export FLASK_ENV=development
   flask run --host=0.0.0.0 --port=5000
   ```
4. Open http://localhost:5000

**Notes**
- These scrapers are examples for educational/demo use and may stop working if courier sites change.
- For production use, obtain permission or use official APIs. Add rate limiting, caching, retries, and error handling.
