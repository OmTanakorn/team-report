# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`teams-report` fetches standup messages from a Microsoft Teams channel via the Graph API, parses them, and renders a PDF report using Jinja2 + WeasyPrint.

## Environment Setup

Copy `.env.example` to `.env` and fill in the required values:

```
AZURE_CLIENT_ID=your-client-id
AZURE_TENANT_ID=your-tenant-id
TEAMS_TEAM_ID=your-team-id
TEAMS_CHANNEL_ID=19:xxxx@thread.tacv2
TEAMS_CHANNEL_NAME=Report
OUTPUT_PDF=report.pdf
```

Dependencies are managed with `uv`:

```bash
uv sync          # install dependencies
uv run python main.py   # run with real Teams data (triggers browser login on first run)
uv run python mock_run.py  # run with mock data (no auth needed, outputs mock_report.pdf)
```

## Architecture

The pipeline is a linear 4-stage flow:

1. **`auth.py`** — MSAL `PublicClientApplication` with file-based token cache (`msal_cache.json`). First run opens a browser for interactive login; subsequent runs use the cached token silently.

2. **`graph.py`** — Thin `httpx` wrapper around the Microsoft Graph API v1.0. Exposes functions for fetching channel messages, replies, and user profile photos.

3. **`parser.py`** — Converts raw Graph API message dicts into structured dicts. Strips HTML, parses ISO datetimes, and extracts standup sections (`today`, `next`, `mood`) by matching header lines with regex.

4. **`renderer.py`** — Renders `template.html` with Jinja2, then calls WeasyPrint to write a PDF.

**`mock_run.py`** bypasses auth and the Graph API entirely — useful for iterating on the template or parser without network access.

## Key Design Details

- Standup messages must follow a three-section format with `Today:`, `Next:`, and `Mood:` headers (case-insensitive). Lines after each header are captured until the next header.
- Profile photos are fetched per-user and embedded as base64 in the PDF. This is optional — `parse_message` only fetches if a `token` is passed.
- `get_channel_messages` uses `$expand=replies` but the main loop also calls `get_message_replies` for messages without replies, as the expand doesn't always return them.
- MSAL scopes required: `ChannelMessage.Read.All`, `Chat.Read`, `User.Read`, `Team.ReadBasic.All`.
