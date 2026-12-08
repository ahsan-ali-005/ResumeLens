import streamlit as st

from components.navbar import show_dashboard_header


def show_dashboard_page():

    show_dashboard_header()

    st.markdown("### Your Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Resumes", "0", help="Your uploaded resumes")

    with col2:
        st.metric("Total Reviews", "0", help="Your completed AI reviews")

    with col3:
        st.metric("Average Score", "—", help="Average resume review score")

    st.markdown("---")
    st.markdown("### Get Started")

    st.markdown(
        "Upload your resume and let AI analyze it against your target job."
    )

    if st.button(
        "＋ Upload Your First Resume",
        type="primary",
        use_container_width=False
    ):
        st.session_state["page"] = "resumes"
        st.rerun()

    st.markdown("---")

    st.markdown("### Recent Reviews")

    st.info(
        "No reviews yet. Upload a resume and start your first AI review."
    )
