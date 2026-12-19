"""Publish only the existing WS01 test outcome to Jira HRM-61."""

from contextlib import closing
from datetime import datetime, timezone
from http.client import HTTPException, HTTPSConnection
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree


def read_ws01_result(report_path):
    try:
        report = ElementTree.parse(report_path)
    except (OSError, ElementTree.ParseError):
        return None

    cases = [node for node in report.iter("testcase")
             if node.get("name") == "test_create_work_shift[WS01]"]
    if len(cases) != 1:
        return None

    case = cases[0]
    if case.find("error") is not None or case.find("skipped") is not None:
        return None
    return "FAIL" if case.find("failure") is not None else "PASS"


def main(report_path):
    result = read_ws01_result(report_path)
    if result is None:
        print("No completed WS01 result to send. Check the test step and JUnit report.")
        return 0

    url = urlsplit(os.getenv("JIRA_WEBHOOK_URL", ""))
    secret = os.getenv("JIRA_WEBHOOK_SECRET", "")
    if url.scheme != "https" or not url.hostname or url.username or url.password or not secret:
        print("Set JIRA_WEBHOOK_URL to the HTTPS endpoint and set JIRA_WEBHOOK_SECRET.", file=sys.stderr)
        return 1

    payload = {
        "issues": ["HRM-61"],
        "testCaseId": "WS01",
        "testResult": result,
        "finishedAt": datetime.now(timezone.utc).isoformat(),
    }
    github_run = os.getenv("GITHUB_RUN_ID")
    if github_run:
        payload["runUrl"] = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{github_run}"

    target = url.path or "/"
    if url.query:
        target += f"?{url.query}"
    try:
        with closing(HTTPSConnection(url.hostname, url.port, timeout=15)) as connection:
            connection.request("POST", target, body=json.dumps(payload), headers={
                "Content-Type": "application/json",
                "X-Automation-Webhook-Token": secret,
            })
            status = connection.getresponse().status
    except (OSError, HTTPException, ValueError):
        print("Unable to reach the Jira webhook. Check its URL and connectivity.", file=sys.stderr)
        return 1

    if not 200 <= status < 300:
        print(f"Jira webhook returned HTTP {status}.", file=sys.stderr)
        return 1
    print(f"Sent {result} for HRM-61 (HTTP {status}). Verify the Jira Audit log and ticket.")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
