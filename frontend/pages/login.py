import time
import streamlit as st
from services.auth_service import get_current_user, login_user


def show_login_page():

    verification_status = st.session_state.pop(
    "verification_status", None)

    if verification_status == "success":
        st.success("Email verified successfully! You can now login.")

    elif verification_status == "already_verified":
        st.info("Your email is already verified. Please login.")

    elif verification_status == "failed":
        st.error("Verification link is invalid or expired. Please try again.")

    reset_success = st.session_state.pop("reset_success", None)

    if reset_success:
        st.success(reset_success)
        st.info("You can now login using your new password.")


    st.markdown("""
    <style>
    .auth-container {
        max-width: 440px;
        margin: 20px auto 10px;
        text-align: center;
    }

    .auth-title {
        font-size: 30px;
        font-weight: 800;
        color: #172554;
        margin-bottom: 6px;
    }

    .auth-subtitle {
        color: #8490A5;
        font-size: 14px;
        margin-bottom: 20px;
    }

    .brand {
        color: #172554;
        font-size: 24px;
        font-weight: 800;
        margin-bottom: 25px;
    }

    .brand span {
        color: #635BFF;
    }
    
    .auth-footer-text {
        text-align: center;
        color: #8490A5;
        font-size: 14px;
        margin-top: 15px;
        margin-bottom: 10px;
    }
    </style>

    <div class="auth-container">
        <div class="brand">Resume<span>Lens</span></div>
        <div class="auth-title">Welcome back</div>
        <div class="auth-subtitle">
            Sign in to continue to your ResumeLens account.
        </div>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.3, 1])

    with center:
        with st.form("login_form", clear_on_submit=False):
            email = st.text_input(
                "Email address",
                placeholder="you@example.com"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)

            submitted = st.form_submit_button(
                "Sign In",
                type="primary",
                use_container_width=True
            )

            if submitted:
                clean_email = email.strip()

                if not clean_email or not password:
                    st.error("Please enter both email and password.")
                else:
                    with st.spinner("Signing in..."):
                        try:
                            response = login_user(
                                email=clean_email,
                                password=password
                            )

                            if isinstance(response, dict) and response.get("error"):
                                st.error(response["error"])
                            else:
                                access_token = response.get("access_token")

                                if not access_token:
                                    st.error("Login failed. Access token not received.")
                                else:
                                    st.session_state["access_token"] = access_token

                                    user = get_current_user()
                                    st.session_state["user"] = user
                                    st.session_state["is_authenticated"] = True
                                    st.session_state["page"] = "dashboard"
                                    st.rerun()
                                    
                                st.success("Signed in successfully!")
                                time.sleep(0.8)
                                st.session_state["page"] = "dashboard"
                                st.rerun()

                        except Exception as e:
                            st.error(f"Login failed: {str(e)}")

        st.markdown('<div class="auth-footer-text">Don\'t have an account?</div>', unsafe_allow_html=True)

        if st.button(
            "Forgot your password?",
            key="forgot_password_btn",
            type="tertiary"
        ):
            st.session_state["page"] = "forgot_password"
            st.rerun()

        if st.button("Create an account", key="to_signup_btn", use_container_width=True):
            st.session_state["page"] = "signup"
            st.rerun()

        if st.button("← Back to home", key="to_home_btn_login", use_container_width=True):
            st.session_state["page"] = "landing"
            st.rerun()