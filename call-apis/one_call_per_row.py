"""Send one API call for each row of your data, with a speed limit."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import run_tool

rows = run_tool("rj-datatools/api-request-runner", {
    "url": "https://jsonplaceholder.typicode.com/users/{{id}}",
    "rows": [{"id": 1}, {"id": 2}, {"id": 3}],
    "pick": {"name": "name", "email": "email"},
    "requestsPerSecond": 5,
})
for row in sorted(rows, key=lambda r: r["index"]):
    print(row.get("status"), row.get("response") or row.get("error"))
