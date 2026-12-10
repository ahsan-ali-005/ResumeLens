from services.api_client import api_request


def get_dashboard_summary():
    return api_request(
        method="GET",
        endpoint="/dashboard/summary"
    )