import json
import urllib.request

"""Fetch App Store details for one app and save them as JSON."""

import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

APP_ID = "310633997"  # WhatsApp
COUNTRY = "ca"


def fetch(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.loads(response.read())


def main():
    url = f"https://itunes.apple.com/lookup?id={APP_ID}&country={COUNTRY}"
    data = fetch(url)

    if data["resultCount"] == 0:
        raise SystemExit(f"No app found for ID {APP_ID}")

    app = data["results"][0]
    now = datetime.now(timezone.utc)

    record = {
        "app_id": APP_ID,
        "country": COUNTRY,
        "name": app["trackName"],
        "rating": app.get("averageUserRating"),
        "rating_count": app.get("userRatingCount"),
        "version": app["version"],
        "fetched_at": now.isoformat(),
    }

    folder = Path("data/raw")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"appstore_{APP_ID}_{now.date().isoformat()}.json"
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Saved {path}")


if __name__ == "__main__":
    main()