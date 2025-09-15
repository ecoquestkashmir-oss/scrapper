Features included:
- Minimal Flask app with an HTML frontend to submit AWB & courier.
- Example scrapers using requests + BeautifulSoup for three couriers.
- JSON API endpoint /api/track for programmatic use.

Suggested improvements for production:
- Use official courier APIs where possible.
- Add caching (Redis) and rate limiting.
- Add proxy support and exponential backoff for retries.
- Add authentication and HTTPS.
