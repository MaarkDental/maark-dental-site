"""Fetch the clinic's Google rating and latest reviews into reviews.json.

Uses the Google Places API (New). Needs two repository secrets:
  GOOGLE_PLACES_API_KEY  - an API key with "Places API (New)" enabled
  GOOGLE_PLACE_ID        - the clinic's Place ID
Google returns at most 5 reviews per call, so new reviews are merged with
the ones already saved, building up a longer list over time.
"""
import json, os, sys, urllib.request
from datetime import datetime, timezone

KEY = os.environ.get("GOOGLE_PLACES_API_KEY")
PLACE = os.environ.get("GOOGLE_PLACE_ID")
OUT = os.path.join(os.path.dirname(__file__), "..", "reviews.json")
KEEP = 30  # most recent reviews to keep

if not KEY or not PLACE:
    print("Secrets GOOGLE_PLACES_API_KEY / GOOGLE_PLACE_ID not set; skipping.")
    sys.exit(0)

req = urllib.request.Request(
    f"https://places.googleapis.com/v1/places/{PLACE}?languageCode=en",
    headers={"X-Goog-Api-Key": KEY, "X-Goog-FieldMask": "rating,userRatingCount,reviews"},
)
with urllib.request.urlopen(req, timeout=30) as r:
    data = json.load(r)

try:
    with open(OUT, encoding="utf-8") as f:
        old = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    old = {"reviews": []}

def norm(rv):
    a = rv.get("authorAttribution", {})
    text = (rv.get("originalText") or rv.get("text") or {}).get("text", "")
    t = rv.get("publishTime", "")
    when = ""
    if t:
        when = datetime.fromisoformat(t.replace("Z", "+00:00")).strftime("%b %Y")
    return {"author": a.get("displayName", "Google user"), "photo": a.get("photoUri", ""),
            "rating": rv.get("rating", 0), "text": text.strip(), "time": t, "when": when}

merged = {(r["author"], r.get("time", "")): r for r in old.get("reviews", [])}
for rv in data.get("reviews", []):
    n = norm(rv)
    merged[(n["author"], n["time"])] = n
reviews = sorted(merged.values(), key=lambda r: r.get("time", ""), reverse=True)[:KEEP]

out = {"rating": data.get("rating"), "total": data.get("userRatingCount"),
       "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "reviews": reviews}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"Saved rating {out['rating']} ({out['total']} reviews), {len(reviews)} review texts.")
