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


def forgot_password(email: str):
    return api_request(
        "POST",
        "/auth/forgot-password",
        json={"email": email}
    )


def reset_password(token: str, new_password: str, confirm_password: str):
    return api_request(
        "POST",
        "/auth/reset-password",
        json={
            "token": token,
            "new_password": new_password,
            "confirm_password": confirm_password
        }
    )

def logout_user():
    return api_request(
        "POST",
        "/auth/logout"
    )


def change_password(
    current_password: str,
    new_password: str,
    confirm_password: str
):
    return api_request(
        method="POST",
        endpoint="/auth/change-password",
        json={
            "current_password": current_password,
            "new_password": new_password,
            "confirm_password": confirm_password
        }
    )