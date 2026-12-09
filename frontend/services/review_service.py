from services.api_client import api_request


def create_new_review(file, target_job: str, job_description: str):

    return api_request(
        method="POST",
        endpoint="/review/new",
        files={
            "file": (
                file.name,
                file.getvalue(),
                "application/pdf"
            )
        },
        data={
            "target_job": target_job,
            "job_description": job_description
        }
    )


def create_resume_review(
    resume_id: str,
    target_job: str,
    job_description: str
):

    return api_request(
        method="POST",
        endpoint=f"/review/{resume_id}",
        data={
            "target_job": target_job,
            "job_description": job_description
        }
    )

def get_resume_reviews(resume_id: str):
    return api_request(
        method="GET",
        endpoint=f"/resumes/{resume_id}/reviews"
    )


def get_review(review_id: str):
    return api_request(
        method="GET",
        endpoint=f"/review/{review_id}"
    )