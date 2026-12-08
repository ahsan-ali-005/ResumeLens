import streamlit as st
from services.auth_service import forgot_password


def show_forgot_password_page():

    st.markdown(
        "<h2 style='text-align:center;color:#172554;'>Forgot Password?</h2>"
        "<p style='text-align:center;color:#8490A5;'>"
        "Enter your registered email to receive a password reset link."
        "</p>",
        unsafe_allow_html=True
    )

    left, center, right = st.columns([1, 1.3, 1])

    with center:
        with st.form("forgot_password_form"):

            email = st.text_input(
                "Email address",
                placeholder="you@example.com"
            )

            submitted = st.form_submit_button(
                "Send Reset Link",
                type="primary",
                use_container_width=True
            )

            if submitted:
                clean_email = email.strip()

                if not clean_email:
                    st.error("Please enter your email address.")
                else:
                    with st.spinner("Sending reset link..."):
                        try:
                            response = forgot_password(clean_email)
                            st.success(
                                response.get(
                                    "message",
                                    "If an account exists, a reset link has been sent."
                                )
                            )
                        except Exception as e:
                            st.error(str(e))

        if st.button("← Back to Login", use_container_width=True):
            st.session_state["page"] = "login"
            st.rerun()