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

if __name__ == "__main__":
    output = render_pdf(mock_data, output_path="mock_report.pdf", today=date(2026, 3, 5))
    print(f"Done: {output}")
