from services.api_client import api_request


def get_resumes():
    return api_request(
        method="GET",
        endpoint="/resumes"
    )


def get_resume(resume_id: str):
    return api_request(
        method="GET",
        endpoint=f"/resumes/{resume_id}"
    )


def delete_resume(resume_id: str):
    return api_request(
        method="DELETE",
        endpoint=f"/resumes/{resume_id}"
    )