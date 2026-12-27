"""Read every page of an API and write one CSV row for each item."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import run_tool

rows = run_tool("rj-datatools/api-request-runner", {
    "url": "https://jsonplaceholder.typicode.com/posts?_page=1&_limit=50",
    "paging": "header",  # the Link header has the next page, as on GitHub, WordPress and Shopify
    "oneRowPerItem": True,
    "pick": {"id": "id", "title": "title", "userId": "userId"},
})
with open("posts.csv", "w", newline="", encoding="utf-8-sig") as f:
    table = csv.DictWriter(f, ["id", "title", "userId"], extrasaction="ignore")
    table.writeheader()
    table.writerows(rows)
print(f"Wrote {len(rows)} rows to posts.csv")
