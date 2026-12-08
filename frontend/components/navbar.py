import streamlit as st


def show_dashboard_header():

    user = st.session_state.get("user", {})

    if not isinstance(user, dict):
        user = {}

    name = user.get("name", "User")

    left, right = st.columns([3, 1])

    with left:
        st.markdown(
            f"""
            <div style="padding: 5px 0 15px;">
                <h2 style="color:#172554; margin-bottom:4px;">
                    Welcome back, {name}!
                </h2>
                <p style="color:#8490A5; margin-top:0;">
                    Here's what's happening with your resumes today.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with right:
        st.markdown(
            """
            <div style="
                text-align:right;
                padding-top:12px;
                color:#635BFF;
                font-size:14px;
                font-weight:600;
            ">
                AI Resume Workspace
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()