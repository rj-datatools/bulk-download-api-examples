"""Download a list of links into one ZIP file, with a report on every link."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import download, run_tool

LINKS = [
    "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
    "https://raw.githubusercontent.com/github/explore/main/topics/python/python.png",
    "https://raw.githubusercontent.com/github/explore/main/no-such-file.png",  # broken on purpose
]

rows = run_tool("rj-datatools/bulk-file-downloader", {"urls": LINKS, "zip": True})
for row in rows:
    print(row["status"], row.get("fileName") or row["url"], row.get("reason") or "")
for number, url in enumerate(dict.fromkeys(r["download"] for r in rows if r.get("download")), 1):
    download(url, f"files_{number}.zip")
    print(f"Wrote files_{number}.zip")
