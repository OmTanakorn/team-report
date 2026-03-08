"""
jira.py — Jira Cloud Agile API wrapper
"""

import base64
from datetime import date, datetime
from typing import Any

import httpx


def _headers(email: str, api_token: str) -> dict[str, str]:
    creds = base64.b64encode(f"{email}:{api_token}".encode()).decode()
    return {
        "Authorization": f"Basic {creds}",
        "Accept": "application/json",
    }


def get_board_sprint_summary(
    jira_url: str, email: str, api_token: str, board_id: int
) -> dict[str, Any] | None:
    """Return active sprint summary for a board, or None if no active sprint."""
    h = _headers(email, api_token)
    base = jira_url.rstrip("/")

    r = httpx.get(f"{base}/rest/agile/1.0/board/{board_id}", headers=h)
    r.raise_for_status()
    board_name = r.json().get("name", f"Board {board_id}")

    r = httpx.get(
        f"{base}/rest/agile/1.0/board/{board_id}/sprint",
        params={"state": "active"},
        headers=h,
    )
    r.raise_for_status()
    sprints = r.json().get("values", [])
    if not sprints:
        return None

    sprint = sprints[0]
    sprint_id = sprint["id"]
    sprint_name = sprint.get("name", "")
    end_date_str = sprint.get("endDate")

    days_left = None
    if end_date_str:
        end_dt = datetime.fromisoformat(end_date_str.replace("Z", "+00:00"))
        days_left = max(0, (end_dt.date() - date.today()).days)

    r = httpx.get(
        f"{base}/rest/agile/1.0/sprint/{sprint_id}/issue",
        params={"fields": "status", "maxResults": 500},
        headers=h,
    )
    r.raise_for_status()
    issues = r.json().get("issues", [])

    todo = inprogress = done = 0
    for issue in issues:
        cat = issue["fields"]["status"]["statusCategory"]["key"]
        if cat == "done":
            done += 1
        elif cat == "indeterminate":
            inprogress += 1
        else:
            todo += 1

    total = len(issues)
    pct_done = round(done / total * 100) if total else 0

    return {
        "board_id": board_id,
        "board_name": board_name,
        "sprint_name": sprint_name,
        "days_left": days_left,
        "total": total,
        "done": done,
        "inprogress": inprogress,
        "todo": todo,
        "pct_done": pct_done,
    }


def get_projects_summary(
    jira_url: str, email: str, api_token: str, board_ids: list[int]
) -> list[dict[str, Any]]:
    """Return sprint summaries for multiple boards (skips boards with no active sprint)."""
    results = []
    for board_id in board_ids:
        try:
            summary = get_board_sprint_summary(jira_url, email, api_token, board_id)
            if summary:
                results.append(summary)
        except httpx.HTTPStatusError as e:
            print(f"Warning: could not fetch board {board_id}: {e}")
    return results
