import streamlit as st

from components.navbar import show_dashboard_header
from services.auth_service import get_current_user, change_password, logout_user


def clear_user_session():
    keys_to_clear = [
        "access_token",
        "user",
        "authenticated",
        "selected_resume_id",
        "selected_review_id",
        "pdf_url",
    ]

    for key in keys_to_clear:
        st.session_state.pop(key, None)


def show_profile_section():

    st.markdown("### Profile Information")

    try:
        user = get_current_user()

        col1, col2 = st.columns(2)

        with col1:
            st.text_input(
                "Full Name",
                value=user.get("name", ""),
                disabled=True
            )

        with col2:
            st.text_input(
                "Email Address",
                value=user.get("email", ""),
                disabled=True
            )

        if user.get("is_verified"):
            st.success("Email verified")
        else:
            st.warning("Email not verified")

    except Exception as e:
        st.error(f"Unable to load profile: {e}")


def show_change_password_section():

    st.markdown("---")
    st.markdown("### Change Password")

    st.caption(
        "After changing your password, you will need to log in again. "
        "Other active sessions will also be invalidated."
    )

    with st.form("change_password_form"):

        current_password = st.text_input(
            "Current Password",
            type="password"
        )

        new_password = st.text_input(
            "New Password",
            type="password",
            help="Password must contain at least 8 characters."
        )

        confirm_password = st.text_input(
            "Confirm New Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Update Password",
            type="primary"
        )

        if submitted:

            if not current_password or not new_password or not confirm_password:
                st.error("Please fill in all password fields.")

            elif len(new_password) < 8:
                st.error("New password must be at least 8 characters.")

            elif new_password != confirm_password:
                st.error("New passwords do not match.")

            elif current_password == new_password:
                st.error("New password must be different from current password.")

            else:
                try:
                    response = change_password(
                        current_password=current_password,
                        new_password=new_password,
                        confirm_password=confirm_password
                    )

                    st.success(
                        response.get(
                            "message",
                            "Password changed successfully."
                        )
                    )

                    clear_user_session()
                    st.session_state["page"] = "login"
                    st.rerun()

                except Exception as e:
                    st.error(str(e))


def show_account_section():

    st.markdown("---")
    st.markdown("### Account")

    st.write("Sign out of your ResumeLens account.")

    if st.button("Logout", type="secondary"):

        try:
            logout_user()
        except Exception as e:
            st.warning(f"Server logout returned an error: {e}")

        finally:
            clear_user_session()
            st.session_state["page"] = "login"
            st.rerun()


def show_settings_page():

    show_dashboard_header()

    st.title("Settings")
    st.caption("Manage your profile and account security.")

    show_profile_section()

    show_change_password_section()

    show_account_section()
