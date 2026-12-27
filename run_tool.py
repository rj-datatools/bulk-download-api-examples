"""Start an Apify tool, wait for it to finish and return its rows. Needs only `requests` and your APIFY_TOKEN."""
import os
import sys
import time

import requests

API = "https://api.apify.com/v2"


def run_tool(tool, settings, max_usd=0.25):
    """max_usd is the most this one run may charge you."""
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first. Yours is at https://console.apify.com/settings/integrations")
    s = requests.Session()
    s.headers["Authorization"] = f"Bearer {token}"

    def call(method, path, **options):
        answer = s.request(method, f"{API}/{path}", timeout=90, **options)
        if not answer.ok:
            sys.exit(f"Apify answered {answer.status_code}: {answer.text[:300]}")
        return answer.json()

    run = call("POST", f"acts/{tool.replace('/', '~')}/runs", json=settings, params={"maxTotalChargeUsd": max_usd})["data"]
    while run["status"] in ("READY", "RUNNING"):
        time.sleep(1)
        run = call("GET", f"actor-runs/{run['id']}", params={"waitForFinish": 30})["data"]
    if run["status"] != "SUCCEEDED":
        sys.exit(f"The run ended as {run['status']}: {run.get('statusMessage')}")

    rows = []
    while True:
        page = call("GET", f"datasets/{run['defaultDatasetId']}/items", params={"offset": len(rows), "limit": 1000})
        rows += page
        if len(page) < 1000:
            return rows


def download(url, path):
    """Save one result file. The token is only needed when your storage is private, and only ever goes to Apify."""
    headers = {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"} if url.startswith(API + "/") else {}
    with requests.get(url, headers=headers, stream=True, timeout=300) as answer:
        answer.raise_for_status()
        with open(path, "wb") as f:
            for part in answer.iter_content(1 << 20):
                f.write(part)
