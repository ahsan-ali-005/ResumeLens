import streamlit as st
from datetime import datetime
from components.navbar import show_dashboard_header
from services.resume_service import get_resumes
from services.review_service import get_resume_reviews, get_review


def normalize_list(data, key):
    """Handle both direct lists and dictionary responses."""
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
        return date.strftime("%d %b %Y, %I:%M %p")
    except (ValueError, TypeError, AttributeError):
        return str(value)


def show_review_details(review_id):
    try:
        review = get_review(review_id)

        st.markdown("---")
        if st.button("← Back to Review History"):
            st.session_state.pop("selected_review_id", None)
            st.rerun()


        st.markdown("## Review Details")
        st.markdown(f"**Target Job:** {review.get('target_job', '—')}")

        status = review.get("status", "unknown")
        st.caption(f"Status: {status.capitalize()}")

        if status == "pending":
            st.info("Your AI review is still processing. Refresh the page to check again.")
            return

        if status == "failed":
            st.error("This review could not be completed.")
            if review.get("error"):
                st.write(review["error"])
            return

        score = review.get("overall_score")

        if score is not None:
            st.metric("Overall Score", f"{score}/10")

        details = review.get("details") or {}

        if not details:
            st.info("No detailed analysis is available for this review.")
            return


        st.markdown("### AI Summary")
        st.write(details.get("summary", "No summary available."))

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Strengths")
            for item in details.get("strengths", []):
                st.markdown(f"- {item}")

        with col2:
            st.markdown("### Weaknesses")
            for item in details.get("weaknesses", []):
                st.markdown(f"- {item}")


        st.markdown("### Missing Skills")
        missing_skills = details.get("missing_skills", [])

        if missing_skills:
            for skill in missing_skills:
                st.markdown(f"- {skill}")
        else:
            st.success("No missing skills reported.")


        st.markdown("### Keyword Match")
        keyword_match = details.get("keyword_match") or {}

        matched = keyword_match.get("matched", [])
        missing = keyword_match.get("missing", [])

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Matched Keywords**")
            if matched:
                for keyword in matched:
                    st.markdown(f"- {keyword}")
            else:
                st.info("No matched keywords.")

        with col2:
            st.markdown("**Missing Keywords**")
            if missing:
                for keyword in missing:
                    st.markdown(f"- {keyword}")
            else:
                st.success("No missing keywords.")


        st.markdown("### Section Feedback")
        section_feedback = details.get("section_feedback", [])

        for section in section_feedback:
            with st.expander(section.get("section", "Section").title()):
                col1, col2 = st.columns([1, 3])

                with col1:
                    st.metric(
                        "Section Score",
                        f"{section.get('score', 0)}/10"
                    )

                with col2:
                    st.write(section.get("comment", "No feedback available."))


        st.markdown("### Improvement Suggestions")
        suggestions = details.get("suggestions", [])

        for index, suggestion in enumerate(suggestions, start=1):
            with st.expander(
                f"{index}. {suggestion.get('issue', 'Improvement')}"
            ):
                st.markdown(
                    f"**Section:** {suggestion.get('section', 'general').title()}"
                )

                st.markdown(
                    f"**Priority:** {suggestion.get('priority', 'medium').upper()}"
                )

                st.markdown("**Recommended Fix**")
                st.write(suggestion.get("fix", "No fix provided."))

        with st.expander("Job Description"):
            st.write(review.get("job_description", "Not available."))

    except Exception as e:
        st.error(f"Unable to load review details: {e}")


def show_reviews_page():
    show_dashboard_header()

    st.title("Review History")
    st.caption("View and manage your previous AI resume reviews.")
    
    if st.button("← My Resumes"):
        st.session_state.pop("selected_review_id", None)
        st.session_state["page"] = "resumes"
        st.rerun()

    selected_review_id = st.session_state.get("selected_review_id")

    if selected_review_id:
        show_review_details(selected_review_id)
        return

    try:
        resumes_data = get_resumes()
        resumes = normalize_list(resumes_data, "resumes")

        if not resumes:
            st.info("You haven't uploaded any resumes yet.")
            if st.button("Go to My Resumes", type="primary"):
                st.session_state["page"] = "resumes"
                st.rerun()
            return

        resume_options = {
            resume.get("filename", f"Resume {resume.get('id')}"): resume.get("id")
            for resume in resumes
            if resume.get("id")
        }

        if not resume_options:
            st.warning("No valid resume records were found.")
            return

        saved_resume_id = st.session_state.get("selected_resume_id")

        default_resume_name = next(
            (
                name for name, resume_id in resume_options.items()
                if str(resume_id) == str(saved_resume_id)
            ),
            list(resume_options.keys())[0]
        )

        if (
            "review_resume_selector" not in st.session_state
            or st.session_state["review_resume_selector"] not in resume_options
            or (
                saved_resume_id
                and str(resume_options.get(
                    st.session_state["review_resume_selector"]
                )) != str(saved_resume_id)
            )
        ):
            st.session_state["review_resume_selector"] = default_resume_name

        selected_resume_name = st.selectbox(
            "Select Resume",
            options=list(resume_options.keys()),
            key="review_resume_selector"
        )

        selected_resume_id = resume_options[selected_resume_name]

        st.markdown("---")

        reviews_data = get_resume_reviews(selected_resume_id)
        reviews = normalize_list(reviews_data, "reviews")

        if not reviews:
            st.info("No reviews found for this resume.")
            return

        st.markdown(f"### {len(reviews)} Reviews")

        for review in reviews:
            review_id = review.get("id")
            target_job = review.get("target_job", "Untitled Job")
            status = review.get("status", "unknown")
            score = review.get("overall_score")
            created_at = format_date(review.get("created_at"))

            with st.container(border=True):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**{target_job}**")
                    st.caption(f"Created: {created_at}")

                with col2:
                    if score is not None:
                        st.metric("Score", f"{score}/10")
                    else:
                        st.caption("Score: —")

                if status == "done":
                    st.success("Completed")
                elif status == "pending":
                    st.info("Processing")
                elif status == "failed":
                    st.error("Failed")
                else:
                    st.caption(f"Status: {status}")

                if st.button(
                    "View Full Review",
                    key=f"view_review_{review_id}",
                    disabled=not review_id
                ):
                    st.session_state["selected_review_id"] = str(review_id)
                    st.rerun()

    except Exception as e:
        st.error(f"Unable to load review history: {e}")
