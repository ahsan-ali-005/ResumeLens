import streamlit as st
from services.auth_service import reset_password


def show_reset_password_page():

    st.markdown(
        "<h2 style='text-align:center;color:#172554;'>Reset Password</h2>"
        "<p style='text-align:center;color:#8490A5;'>"
        "Create a new password for your account."
        "</p>",
        unsafe_allow_html=True
    )

    token = st.session_state.get("reset_token")

    if not token:
        st.error("Reset link is missing. Please request a new link.")
        if st.button("Back to Login"):
            st.session_state["page"] = "login"
            st.rerun()
        return

    left, center, right = st.columns([1, 1.3, 1])

    with center:
        with st.form("reset_password_form"):

            new_password = st.text_input(
                "New Password",
                type="password",
                placeholder="Enter new password"
            )

            confirm_password = st.text_input(
                "Confirm New Password",
                type="password",
                placeholder="Confirm new password"
            )

            submitted = st.form_submit_button(
                "Reset Password",
                type="primary",
                use_container_width=True
            )

            if submitted:
                if not new_password or not confirm_password:
                    st.error("Please fill in both fields.")

                elif len(new_password) < 8:
                    st.error("Password must be at least 8 characters.")

                elif new_password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    with st.spinner("Updating your password..."):
                        try:
                            response = reset_password(
                                token=token,
                                new_password=new_password,
                                confirm_password=confirm_password
                            )

                            st.session_state.pop("reset_token", None)
                            st.session_state["reset_success"] = response.get(
                                "message",
                                "Password has been reset successfully."
                            )
                            st.session_state["page"] = "login"
                            st.rerun()

                        except Exception as e:
                            st.error(str(e))
