"""
main.py — Entry point for teams-report
"""

import os
import sys
from datetime import date

from dotenv import load_dotenv

load_dotenv()

from auth import get_access_token
from graph import get_channel_messages, get_message_replies
from parser import parse_messages
from renderer import render_pdf

# Configure via environment variables or edit directly
TEAM_ID = os.environ.get("TEAMS_TEAM_ID", "")
CHANNEL_ID = os.environ.get("TEAMS_CHANNEL_ID", "")
CHANNEL_NAME = os.environ.get("TEAMS_CHANNEL_NAME", "Report")
OUTPUT_PDF = os.environ.get("OUTPUT_PDF", "report.pdf")


def main() -> None:
    if not TEAM_ID or not CHANNEL_ID:
        print(
            "Error: TEAMS_TEAM_ID and TEAMS_CHANNEL_ID environment variables are required."
        )
        sys.exit(1)

    print("Acquiring access token...")
    token = get_access_token()

    print(f"Fetching messages from channel: {CHANNEL_NAME}")
    messages = get_channel_messages(token, TEAM_ID, CHANNEL_ID)

    for msg in messages:
        if not msg.get("replies"):
            msg["replies"] = get_message_replies(token, TEAM_ID, CHANNEL_ID, msg["id"])

    parsed = parse_messages(messages)
    for p in parsed:
        p["channel"] = CHANNEL_NAME

    print(f"Total messages collected: {len(parsed)}")

    print(f"Rendering PDF → {OUTPUT_PDF}")
    output = render_pdf(parsed, output_path=OUTPUT_PDF, today=date.today())
    print(f"Done: {output}")


if __name__ == "__main__":
    main()
