"""Turn a product sheet with a column of links into a ZIP with one folder for each SKU.

Usage: python download-files/csv_images_by_sku.py [link to a CSV, .xlsx or Google Sheet] [SKU column]
The sheet must be readable by link. The sample is data/products.csv.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import download, run_tool

SAMPLE = "https://api.apify.com/v2/key-value-stores/fPXhMNef9mPZ6V8NC/records/products.csv"
sheet = sys.argv[1] if len(sys.argv) > 1 else SAMPLE
sku = sys.argv[2] if len(sys.argv) > 2 else "SKU"

rows = run_tool("rj-datatools/bulk-file-downloader", {
    "spreadsheet": sheet,  # the column with the links is found for you
    "fileNameField": sku,
    "folderField": sku,
    "zip": True,
})
for row in rows:
    print(row["status"], row.get("pathInZip") or row["url"], row.get("reason") or "")
for number, url in enumerate(dict.fromkeys(r["download"] for r in rows if r.get("download")), 1):
    download(url, f"products_{number}.zip")
    print(f"Wrote products_{number}.zip")
