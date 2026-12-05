import requests
import streamlit as st

from config.settings import API_BASE_URL


def api_request(method: str, endpoint: str, **kwargs):
    headers = kwargs.pop("headers", {})

    token = st.session_state.get("access_token")

    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        response = requests.request(
            method=method,
            url=f"{API_BASE_URL}{endpoint}",
            headers=headers,
            timeout=30,
            **kwargs
        )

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

    except requests.RequestException:
        raise Exception("Unable to connect to the server. Please try again.")