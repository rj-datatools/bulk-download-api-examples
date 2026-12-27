"""Run a curl command in the cloud and see the status and the answer.

Usage: python call-apis/run_curl.py "curl https://api.example.com/items"
Don't paste a command that holds a key or a session cookie. Use the secretHeaders setting for those.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run_tool import run_tool

SAMPLE = """curl -X POST https://jsonplaceholder.typicode.com/posts -H 'Content-Type: application/json' -d '{"title": "hello", "userId": 7}'"""

for row in run_tool("rj-datatools/api-request-runner", {"curl": sys.argv[1] if len(sys.argv) > 1 else SAMPLE}):
    print(row.get("status"), row.get("response") or row.get("error"))
