import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.markdown("""
            <div style="padding: 10px 0 20px;">
                <span style="font-size: 25px; font-weight: 800; color: #172554;">
                    Resume<span style="color: #635BFF;">Lens</span>
                </span>
                <div style="font-size: 11px; color: #8490A5; letter-spacing: 1px;">
                    AI RESUME INTELLIGENCE
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.divider()

        st.markdown("##### WORKSPACE")

        current_page = st.session_state.get("page", "dashboard")

        nav_items = [
            ("Overview", "dashboard"),
            ("My Resumes", "resumes"),
            ("Review History", "reviews"),
            ("Settings", "settings"),
        ]

        for label, page in nav_items:

            if st.button(
                label,
                key=f"nav_{page}",
                type="primary" if current_page == page else "secondary",
                use_container_width=True
            ):
                st.session_state["page"] = page
                st.rerun()

        st.divider()

        user = st.session_state.get("user", {})

        st.markdown("##### YOUR ACCOUNT")

        if isinstance(user, dict):
            st.write(user.get("name", "User"))
            st.caption(user.get("email", ""))
        else:
            st.write("Your Workspace")

        st.divider()

        if st.button(
            "Log out",
            key="logout_btn",
            use_container_width=True
        ):
            try:
                from services.auth_service import logout_user
                logout_user()

            except Exception as e:
                st.error(f"Logout error: {str(e)}")

            finally:
                st.session_state.clear()
                st.session_state["page"] = "login"
                st.rerun()