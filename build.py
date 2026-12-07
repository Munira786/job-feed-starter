"""Write docs/feed.json (the data behind the web page) from data/jobs.json."""
import json

from jobfeed.feed import fresher_feed, load

feed = fresher_feed(load())
with open("docs/feed.json", "w", encoding="utf-8") as f:
    json.dump(feed, f, separators=(",", ":"))
print(f"{len(feed)} fresher posts -> docs/feed.json")
