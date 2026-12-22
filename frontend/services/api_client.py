import time
from urllib.parse import urlparse
import requests
import streamlit as st

from config.settings import API_BASE_URL

WAKING_MESSAGE = "Server is waking up, please wait a minute and try again."
WAKE_API = "https://snapdeploy.dev/api/public/wake"
RETRY_STATUS = (502, 503, 504)
MAX_ATTEMPTS = 15
WAIT_SECONDS = 10


def _is_sleeping(response) -> bool:
    return (
        response.status_code == 503
        and response.headers.get("X-Wake-Page") == "true"
    )


def _send_wake_signal():
    subdomain = (urlparse(API_BASE_URL).hostname or "").split(".")[0]

    if not subdomain:
        return

    try:
        requests.post(
            f"{WAKE_API}/{subdomain}",
            headers={"Content-Type": "application/json"},
            timeout=10,
        )
    except requests.RequestException:
        pass


def wake_backend():
    """Wakes the backend only if it is currently sleeping."""
    try:
        response = requests.get(f"{API_BASE_URL}/", timeout=10)

        if _is_sleeping(response):
            _send_wake_signal()
    except requests.RequestException:
        pass


def api_request(method: str, endpoint: str, **kwargs):
    headers = kwargs.pop("headers", {})

    token = st.session_state.get("access_token")

    if token:
        headers["Authorization"] = f"Bearer {token}"

    # File uploads are not retried (file data would already be consumed)
    can_retry = "files" not in kwargs
    attempts = MAX_ATTEMPTS if can_retry else 1

    response = None
    wake_sent = False
    notice = st.empty()

    for attempt in range(attempts):
        try:
            response = requests.request(
                method=method,
                url=f"{API_BASE_URL}{endpoint}",
                headers=headers,
                timeout=30,
                **kwargs
            )

            if response.status_code not in RETRY_STATUS:
                break

            if not wake_sent and _is_sleeping(response):
                _send_wake_signal()
                wake_sent = True

        except (requests.ConnectionError, requests.Timeout):
            response = None

        if attempt < attempts - 1:
            notice.info(
                "Server is waking up, please wait. This can take up to 90 seconds..."
            )
            time.sleep(WAIT_SECONDS)

    notice.empty()

    if response is None or response.status_code in RETRY_STATUS:
        raise Exception(WAKING_MESSAGE)

    try:
        data = response.json()
    except ValueError:
        data = {}

    if not response.ok:
        if isinstance(data, dict):
            message = data.get("detail") or data.get("message")
        else:
            message = None

        raise Exception(message or "Something went wrong.")

    return data