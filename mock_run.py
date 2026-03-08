"""
mock_run.py — Run renderer with mock standup data (no auth needed)
"""

from datetime import datetime, date
from renderer import render_pdf

mock_data = [
    {
        "channel": "Report",
        "sender": "Tanakorn S.",
        "user_id": None,
        "photo_b64": None,
        "content": "",
        "created_at": datetime(2026, 3, 5, 9, 0),
        "standup": {
            "today": [
                "Meeting — Sprint Planning strategies",
                "AWC — export payment-claim",
                "PTTLNG-IoT",
                "Review WebSocket feature for Tulip Dashboard",
            ],
            "next": [
                "AWC — export payment-claim",
                "PTTLNG-IoT",
                "Review WebSocket feature for Tulip Dashboard",
            ],
            "mood": ["😊"],
        },
        "replies": [],
    },
    {
        "channel": "Report",
        "sender": "Prayuth T.",
        "user_id": None,
        "photo_b64": None,
        "content": "",
        "created_at": datetime(2026, 3, 5, 9, 15),
        "standup": {
            "today": [
                "Infra — Start-up PTT Miracle Staging Server",
                "Set up the Warpgate server",
                "Meeting Lead Software",
            ],
            "next": [
                "Deploy PTT Miracle Staging",
                "Write Document for teams",
            ],
            "mood": ["😐"],
        },
        "replies": [],
    },
    {
        "channel": "Report",
        "sender": "Wipa R.",
        "user_id": None,
        "photo_b64": None,
        "content": "",
        "created_at": datetime(2026, 3, 5, 9, 30),
        "standup": {
            "today": [
                "AWC — MOA Setting table [35%]",
                "RVO table with API [Done]",
            ],
            "next": [
                "AWC — MOA Setting table",
            ],
            "mood": ["🤔"],
        },
        "replies": [],
    },
    {
        "channel": "Report",
        "sender": "Napha S.",
        "user_id": None,
        "photo_b64": None,
        "content": "",
        "created_at": datetime(2026, 3, 5, 9, 45),
        "standup": {
            "today": [
                "RVO template model fix",
                "RVO model fix",
                "Re Check API",
            ],
            "next": [
                "CRUD RVO Service",
            ],
            "mood": ["😴"],
        },
        "replies": [],
    },
]

mock_projects = [
    {
        "board_id": 1,
        "board_name": "AWC",
        "sprint_name": "Sprint 12",
        "days_left": 3,
        "total": 22,
        "done": 15,
        "inprogress": 5,
        "todo": 2,
        "pct_done": 68,
    },
    {
        "board_id": 2,
        "board_name": "PTTLNG IoT",
        "sprint_name": "Sprint 7",
        "days_left": 8,
        "total": 18,
        "done": 18,
        "inprogress": 0,
        "todo": 0,
        "pct_done": 100,
    },
    {
        "board_id": 3,
        "board_name": "Tulip Dashboard",
        "sprint_name": "Sprint 3",
        "days_left": 1,
        "total": 15,
        "done": 5,
        "inprogress": 6,
        "todo": 4,
        "pct_done": 33,
    },
]

if __name__ == "__main__":
    output = render_pdf(
        mock_data,
        output_path="mock_report.pdf",
        today=date(2026, 3, 5),
        projects=mock_projects,
    )
    print(f"Done: {output}")
