from services.api_client import api_request


def register_user(name: str, email: str, password: str):
    return api_request(
        method="POST",
        endpoint="/auth/register",
        json={
            "name": name,
            "email": email,
            "password": password
        }
    )


def login_user(email: str, password: str):
    return api_request(
        method="POST",
        endpoint="/auth/login",
        data={
            "username": email,
            "password": password
        }
    )


def get_current_user():
    return api_request(
        method="GET",
        endpoint="/auth/me"
    )