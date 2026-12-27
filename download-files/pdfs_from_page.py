"""Save the PDFs and other documents that a web page links to.

Usage: python download-files/pdfs_from_page.py [web page]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import download, run_tool

page = sys.argv[1] if len(sys.argv) > 1 else "https://www.irs.gov/forms-pubs/about-form-w-9"

rows = run_tool("rj-datatools/bulk-file-downloader", {
    "urls": [page],
    "fileTypes": ["document"],
    "maxFilesPerPage": 5,
})
for row in rows:
    if row["status"] == "saved":
        name = Path(row["fileName"]).name  # never let a name choose the folder
        download(row["download"], name)
        print(f"Wrote {name}")
    elif row["status"] == "failed":
        print("failed", row["url"], row.get("reason") or "")
