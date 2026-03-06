"""
auth.py — MSAL token management with file-based cache.

Login methods (controlled via AUTH_METHOD env var):
  - "interactive" (default): opens a browser window automatically
  - "device_code": prints a URL + code, for headless/server environments
"""

import os
import msal

CACHE_FILE = "msal_cache.json"

CLIENT_ID = os.environ.get("AZURE_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("AZURE_CLIENT_SECRET", "")
TENANT_ID = os.environ.get("AZURE_TENANT_ID", "")
AUTH_METHOD = os.environ.get("AUTH_METHOD", "interactive")  # "interactive" | "device_code"

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPES = [
    "ChannelMessage.Read.All",
    "Chat.Read",
    "User.Read",
    "Team.ReadBasic.All",
]


def _load_cache() -> msal.SerializableTokenCache:
    cache = msal.SerializableTokenCache()
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            cache.deserialize(f.read())
    return cache


def _save_cache(cache: msal.SerializableTokenCache) -> None:
    if cache.has_state_changed:
        with open(CACHE_FILE, "w") as f:
            f.write(cache.serialize())


def _login_interactive(app: msal.PublicClientApplication) -> dict:
    """Open a browser window for the user to sign in."""
    print("Opening browser for Microsoft login...")
    return app.acquire_token_interactive(scopes=SCOPES)


def _login_device_code(app: msal.PublicClientApplication) -> dict:
    """Print a device code + URL; user signs in on any device."""
    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        raise RuntimeError(f"Failed to create device flow: {flow.get('error_description', flow.get('error'))}")
    print(flow["message"])  # e.g. "To sign in, use a web browser to open https://microsoft.com/devicelogin and enter XXXXXXXX"
    return app.acquire_token_by_device_flow(flow)


def get_access_token() -> str:
    cache = _load_cache()

    app = msal.PublicClientApplication(
        client_id=CLIENT_ID,
        authority=AUTHORITY,
        token_cache=cache,
    )

    # Try silent first (from cache)
    accounts = app.get_accounts()
    result = None
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])

    # Fall back to the configured login method
    if not result or "access_token" not in result:
        if AUTH_METHOD == "device_code":
            result = _login_device_code(app)
        else:
            result = _login_interactive(app)

    _save_cache(cache)

    if "access_token" not in result:
        error = result.get("error_description", result.get("error", "Unknown error"))
        raise RuntimeError(f"Failed to acquire token: {error}")

    return result["access_token"]
