import streamlit as st
from datetime import datetime
from components.navbar import show_dashboard_header
from services.resume_service import get_resumes, delete_resume
from services.review_service import create_new_review, create_resume_review
from services.resume_service import get_resume


def normalize_list(data, key):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        return data.get(key, [])

    return []


def format_date(value):
    if not value:
        return "—"

    try:
        date = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return date.strftime("%d %b %Y")
    except (ValueError, TypeError, AttributeError):
        return str(value)


def show_new_resume_form():
    st.markdown("### Upload New Resume")
    st.caption("Upload a PDF and provide the job details to start your first AI review.")

    with st.form("new_resume_form"):
        uploaded_file = st.file_uploader(
            "Upload Resume (PDF)",
            type=["pdf"]
        )

        target_job = st.text_input(
            "Target Job",
            placeholder="e.g. Python Developer"
        )

        job_description = st.text_area(
            "Job Description",
            placeholder="Paste the complete job description here...",
            height=180
        )

        submitted = st.form_submit_button(
            "Upload & Start Review",
            type="primary",
            use_container_width=True
        )


        if submitted:
            if not uploaded_file:
                st.error("Please upload your resume PDF.")
            elif not target_job.strip():
                st.error("Please enter a target job.")
            elif not job_description.strip():
                st.error("Please enter the job description.")
            else:
                try:
                    with st.spinner("Uploading resume and starting AI review..."):
                        create_new_review(
                            file=uploaded_file,
                            target_job=target_job.strip(),
                            job_description=job_description.strip()
                        )

                    st.session_state["resumes_flash"] = (
                        "Resume uploaded successfully. Your AI review is processing."
                    )
                    st.rerun()

                except Exception as e:
                    st.error(f"Unable to upload resume: {e}")



def show_existing_resume_review(resume_id):
    with st.expander("Create Another Review"):
        with st.form(f"existing_review_{resume_id}"):
            target_job = st.text_input(
                "Target Job",
                placeholder="e.g. Backend Developer",
                key=f"target_job_{resume_id}"
            )

            job_description = st.text_area(
                "Job Description",
                placeholder="Paste the job description here...",
                height=150,
                key=f"job_description_{resume_id}"
            )

            submitted = st.form_submit_button(
                "Start New Review",
                type="primary",
                use_container_width=True
            )

            if submitted:
                if not target_job.strip():
                    st.error("Please enter a target job.")
                elif not job_description.strip():
                    st.error("Please enter the job description.")
                else:
                    try:
                        with st.spinner("Creating your new AI review..."):
                            create_resume_review(
                                resume_id=str(resume_id),
                                target_job=target_job.strip(),
                                job_description=job_description.strip()
                            )

                        st.session_state["resumes_flash"] = (
                            "New review created successfully. It is processing."
                        )
                        st.rerun()

                    except Exception as e:
                        st.error(f"Unable to create review: {e}")



def show_resume_card(resume):
    resume_id = resume.get("id")
    filename = resume.get("filename", "Untitled Resume")
    created_at = format_date(resume.get("created_at"))

    with st.container(border=True):
        st.markdown(f"### {filename}")
        st.caption(f"Uploaded: {created_at}")

        # View PDF
        if st.button("View PDF", key=f"view_pdf_{resume_id}"):
            try:
                with st.spinner("Preparing your resume PDF..."):
                    resume_details = get_resume(str(resume_id))

                pdf_url = resume_details.get("pdf_url")

                if pdf_url:
                    st.session_state[f"pdf_url_{resume_id}"] = pdf_url
                else:
                    st.error("PDF URL is not available.")

            except Exception as e:
                st.error(f"Unable to open PDF: {e}")

        pdf_url = st.session_state.get(f"pdf_url_{resume_id}")

        if pdf_url:
            st.link_button("Open Resume PDF", pdf_url)

        # View Review History
        if st.button("View Review History", key=f"history_{resume_id}"):
            st.session_state["selected_resume_id"] = str(resume_id)
            st.session_state["page"] = "reviews"
            st.rerun()

        # Create another review for this resume
        show_existing_resume_review(resume_id)

        # Delete Resume
        confirm_key = f"confirm_delete_{resume_id}"

        if st.button(
            "Delete Resume",
            key=f"delete_resume_{resume_id}",
            type="secondary"
        ):
            st.session_state[confirm_key] = True
            st.rerun()

        if st.session_state.get(confirm_key):
            st.warning("Are you sure you want to delete this resume?")

            col1, col2 = st.columns(2)

            with col1:
                if st.button(
                    "Confirm Delete",
                    key=f"confirm_delete_button_{resume_id}",
                    type="primary"
                ):
                    try:
                        delete_resume(str(resume_id))

                        st.session_state.pop(confirm_key, None)
                        st.session_state.pop(f"pdf_url_{resume_id}", None)
                        st.session_state["resumes_flash"] = (
                            "Resume deleted successfully."
                        )
                        st.rerun()

                    except Exception as e:
                        st.error(f"Unable to delete resume: {e}")

            with col2:
                if st.button(
                    "Cancel",
                    key=f"cancel_delete_{resume_id}"
                ):
                    st.session_state.pop(confirm_key, None)
                    st.rerun()



def show_resumes_page():
    show_dashboard_header()

    st.title("My Resumes")
    st.caption("Upload, manage and review your resumes.")

    flash = st.session_state.pop("resumes_flash", None)

    if flash:
        st.success(flash)

    show_new_resume_form()

    st.markdown("---")
    st.markdown("### Your Uploaded Resumes")

    try:
        resumes_data = get_resumes()
        resumes = normalize_list(resumes_data, "resumes")

        if not resumes:
            st.info("You haven't uploaded any resumes yet.")
            return

        st.caption(f"{len(resumes)} uploaded resumes")

        for resume in resumes:
            show_resume_card(resume)

    except Exception as e:
        st.error(f"Unable to load your resumes: {e}")