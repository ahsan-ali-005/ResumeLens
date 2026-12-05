import time
import streamlit as st
from services.auth_service import register_user


def show_signup_page():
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
        <div class="auth-title">Create your account</div>
        <div class="auth-subtitle">
            Start getting smarter insights from your resume.
        </div>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.3, 1])

    with center:
        with st.form("signup_form", clear_on_submit=False):
            name = st.text_input(
                "Full name",
                placeholder="Your name"
            )

            email = st.text_input(
                "Email address",
                placeholder="you@example.com"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            confirm_password = st.text_input(
                "Confirm password",
                type="password",
                placeholder="Confirm your password"
            )

            st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)

            submitted = st.form_submit_button(
                "Create Account",
                type="primary",
                use_container_width=True
            )

            if submitted:
                clean_name = name.strip()
                clean_email = email.strip()

                if not all([clean_name, clean_email, password, confirm_password]):
                    st.error("Please fill in all fields.")
                elif password != confirm_password:
                    st.error("Passwords do not match.")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters long.")
                else:
                    with st.spinner("Creating your account..."):
                        try:
                            response = register_user(
                                name=clean_name,
                                email=clean_email,
                                password=password
                            )

                            # Agar register_user dict return karta hai (e.g., {"success": True} ya {"error": "..."})
                            if isinstance(response, dict) and response.get("error"):
                                st.error(response["error"])
                            else:
                                st.success("Account created successfully! Redirecting to login...")
                                time.sleep(1.2)
                                st.session_state["page"] = "login"
                                st.rerun()

                        except Exception as e:
                            st.error(f"Registration failed: {str(e)}")

        st.markdown('<div class="auth-footer-text">Already have an account?</div>', unsafe_allow_html=True)

        if st.button("Sign in", key="to_login_btn", use_container_width=True):
            st.session_state["page"] = "login"
            st.rerun()

        if st.button("← Back to home", key="to_home_btn", use_container_width=True):
            st.session_state["page"] = "landing"
            st.rerun()