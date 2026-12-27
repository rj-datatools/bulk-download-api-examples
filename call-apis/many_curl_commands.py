"""Run a list of curl commands in one go and see the status and the answer of each.

Don't paste commands that hold a key or a session cookie. Use the secretHeaders setting for those.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import run_tool

COMMANDS = [
    "curl https://jsonplaceholder.typicode.com/users/1",
    "curl https://jsonplaceholder.typicode.com/todos/5",
    """curl -X POST https://jsonplaceholder.typicode.com/posts -H 'Content-Type: application/json' -d '{"title": "hello", "userId": 7}'""",
]

rows = run_tool("rj-datatools/api-request-runner", {"curls": COMMANDS})
for row in sorted(rows, key=lambda r: r["index"]):
    print(row.get("status"), row["method"], row["url"], row.get("response") or row.get("error"))
