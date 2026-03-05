"""
graph.py — Microsoft Graph API wrapper
"""

from typing import Any
import httpx

GRAPH_BASE = "https://graph.microsoft.com/v1.0"


def _headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


def get_my_chats(token: str) -> list[dict]:
    """Return all chats the signed-in user is part of."""
    url = f"{GRAPH_BASE}/me/chats?$expand=members"
    response = httpx.get(url, headers=_headers(token))
    response.raise_for_status()
    return response.json().get("value", [])


def get_chat_messages(token: str, chat_id: str, top: int = 50) -> list[dict]:
    """Return recent messages from a chat thread."""
    url = f"{GRAPH_BASE}/me/chats/{chat_id}/messages?$top={top}"
    response = httpx.get(url, headers=_headers(token))
    response.raise_for_status()
    return response.json().get("value", [])


def get_team_channels(token: str, team_id: str) -> list[dict]:
    """Return all channels in a team."""
    url = f"{GRAPH_BASE}/teams/{team_id}/channels"
    response = httpx.get(url, headers=_headers(token))
    response.raise_for_status()
    return response.json().get("value", [])


def get_channel_messages(token: str, team_id: str, channel_id: str, top: int = 50) -> list[dict]:
    """Return recent messages from a team channel."""
    url = (
        f"{GRAPH_BASE}/teams/{team_id}/channels/{channel_id}/messages"
        f"?$top={top}&$expand=replies"
    )
    response = httpx.get(url, headers=_headers(token))
    response.raise_for_status()
    return response.json().get("value", [])


def get_message_replies(token: str, team_id: str, channel_id: str, message_id: str) -> list[dict]:
    """Return all replies to a specific channel message."""
    url = f"{GRAPH_BASE}/teams/{team_id}/channels/{channel_id}/messages/{message_id}/replies"
    response = httpx.get(url, headers=_headers(token))
    response.raise_for_status()
    return response.json().get("value", [])


def get_user_photo_base64(token: str, user_id: str) -> str | None:
    """Return user profile photo as base64 string, or None if unavailable."""
    import base64
    url = f"{GRAPH_BASE}/users/{user_id}/photo/$value"
    response = httpx.get(url, headers={**_headers(token), "Accept": "image/jpeg"})
    if response.status_code != 200:
        return None
    return base64.b64encode(response.content).decode("utf-8")
