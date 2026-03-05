"""
parser.py — Extract name / standup sections from Graph API message objects
"""

import re
from datetime import datetime
from typing import Any


def _strip_html(html: str) -> str:
    text = re.sub(r"<[^>]+>", "", html or "")
    text = text.replace("&nbsp;", " ")
    text = text.replace("&amp;", "&")
    text = text.replace("&lt;", "<")
    text = text.replace("&gt;", ">")
    text = text.replace("&quot;", '"')
    text = text.replace("&#39;", "'")
    # normalize \r\n → \n
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text.strip()


def _parse_datetime(iso_str: str | None) -> datetime | None:
    if not iso_str:
        return None
    try:
        return datetime.fromisoformat(iso_str.rstrip("Z"))
    except ValueError:
        return None


def _parse_standup(content: str) -> dict[str, list[str]]:
    """Extract Today / Next / Mood sections from standup message."""
    sections: dict[str, list[str]] = {"today": [], "next": [], "mood": []}
    current = None

    for line in content.splitlines():
        line = line.strip().lstrip("-").strip()
        if not line:
            continue

        lower = line.lower()
        if re.match(r"^today[:\s]*$", lower):
            current = "today"
        elif re.match(r"^next[:\s]*$", lower):
            current = "next"
        elif re.match(r"^mood[:\s]*$", lower):
            current = "mood"
        elif current:
            sections[current].append(line)

    return sections


def parse_message(msg: dict[str, Any], token: str | None = None) -> dict[str, Any]:
    sender = msg.get("from") or {}
    user = sender.get("user") or {}
    name = user.get("displayName") or "Unknown"
    user_id = user.get("id")

    body = msg.get("body") or {}
    raw_content = body.get("content", "")
    content_type = body.get("contentType", "text")

    content = _strip_html(raw_content) if content_type == "html" else raw_content.strip()
    standup = _parse_standup(content)

    # Fetch profile photo if token provided
    photo_b64 = None
    if token and user_id:
        from graph import get_user_photo_base64
        photo_b64 = get_user_photo_base64(token, user_id)

    replies_raw = msg.get("replies") or []
    replies = [parse_message(r) for r in replies_raw]

    return {
        "id": msg.get("id", ""),
        "sender": name,
        "user_id": user_id,
        "photo_b64": photo_b64,
        "content": content,
        "standup": standup,
        "created_at": _parse_datetime(msg.get("createdDateTime")),
        "replies": replies,
    }


def parse_messages(messages: list[dict[str, Any]], token: str | None = None) -> list[dict[str, Any]]:
    parsed = []
    for msg in messages:
        p = parse_message(msg, token=token)
        if p["content"]:
            parsed.append(p)
    return parsed
