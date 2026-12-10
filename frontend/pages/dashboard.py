import streamlit as st
from datetime import datetime
from components.navbar import show_dashboard_header
from services.dashboard_service import get_dashboard_summary


def format_date(value):
    if not value:
        return "N/A"

    try:
        date = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return date.strftime("%d %b %Y")
    except (ValueError, AttributeError):
        return str(value)


def show_recent_review(review):

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        with col1:
            st.markdown(f"**{review.get('target_job', 'Untitled Job')}**")
            st.caption(
                f"Resume: {review.get('resume_filename', 'Unknown')}"
            )
            st.caption(
                f"Created: {format_date(review.get('created_at'))}"
            )

        with col2:
            status = review.get("status", "pending").lower()

            if status == "done":
                score = review.get("overall_score")
                st.metric(
                    "Score",
                    f"{score}/10" if score is not None else "N/A"
                )
                st.success("Completed")

            elif status == "pending":
                st.info("Processing")

            else:
                st.error("Failed")

        if st.button(
            "View Review",
            key=f"dashboard_review_{review['id']}"
        ):
            st.session_state["selected_resume_id"] = review["resume_id"]
            st.session_state["selected_review_id"] = review["id"]
            st.session_state["page"] = "reviews"
            st.rerun()


def show_dashboard_page():

    show_dashboard_header()

    st.markdown("### Your Overview")

    try:
        summary = get_dashboard_summary()

        total_resumes = summary.get("total_resumes", 0)
        total_reviews = summary.get("total_reviews", 0)
        average_score = summary.get("average_score")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Resumes", total_resumes)

        with col2:
            st.metric("Total Reviews", total_reviews)

        with col3:
            st.metric(
                "Average Score",
                f"{average_score}/10"
                if average_score is not None
                else "—"
            )

        st.markdown("---")

        st.markdown("### Quick Actions")

        if st.button(
            "＋ Upload Resume",
            type="primary"
        ):
            st.session_state["page"] = "resumes"
            st.rerun()

        st.markdown("---")

        st.markdown("### Recent Reviews")

        recent_reviews = summary.get("recent_reviews", [])

        if recent_reviews:
            for review in recent_reviews:
                show_recent_review(review)

        else:
            st.info(
                "No reviews yet. Upload a resume and start your first AI review."
            )

    except Exception as e:
        st.error(f"Unable to load dashboard: {e}")

        if st.button("Retry"):
            st.rerun()