import threading
import streamlit as st
from pages.landing import show_landing_page
from pages.login import show_login_page
from pages.signup import show_signup_page
from pages.dashboard import show_dashboard_page
from components.sidebar import show_sidebar
from pages.forgot_password import show_forgot_password_page
from pages.reset_password import show_reset_password_page
from pages.reviews import show_reviews_page
from pages.resumes import show_resumes_page
from pages.settings import show_settings_page
from services.api_client import wake_backend


st.set_page_config(
    page_title="ResumeLens | AI Resume Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "backend_ping_sent" not in st.session_state:
    st.session_state["backend_ping_sent"] = True
    threading.Thread(target=wake_backend, daemon=True).start()


verification = st.query_params.get("verification")

if verification:
    st.session_state["verification_status"] = verification
    st.session_state["page"] = "login"
    st.query_params.clear()


requested_page = st.query_params.get("page")
reset_token = st.query_params.get("token")

if requested_page == "reset-password" and reset_token:
    st.session_state["reset_token"] = reset_token
    st.session_state["page"] = "reset_password"
    st.query_params.clear()
    

st.markdown("""
<style>
    .stApp {
        background-color: #FBFCFF;
        color: #172554;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stForm"] {
        background: white;
        border: 1px solid #E8EAF2;
        border-radius: 16px;
        padding: 25px;
        box-shadow: 0 8px 30px rgba(29, 41, 76, 0.04);
    }

    [data-testid="stWidgetLabel"] p {
        color: #344054 !important;
        font-weight: 600 !important;
    }

    /* --- INPUT FIELDS KO WHITE KARNE KE LIYE --- */
    div[data-baseweb="input"],
    div[data-baseweb="base-input"],
    input {
        background-color: #FFFFFF !important;
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    div[data-baseweb="input"] {
        border: 1px solid #DDE1EB !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="input"]:focus-within {
        border-color: #635BFF !important;
        box-shadow: 0 0 0 1px #635BFF !important;
    }

    input::placeholder {
        color: #98A2B3 !important;
        -webkit-text-fill-color: #98A2B3 !important;
    }

    /* Password eye icon container */
    div[data-baseweb="input"] button {
        background-color: transparent !important;
        color: #667085 !important;
    }

    /* --- PRIMARY BUTTONS (Sign In & Create Account) -> #635BFF --- */
    button[kind="primary"],
    button[kind="primaryFormSubmit"],
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-primaryFormSubmit"] {
        background-color: #635BFF !important;
        border: 1px solid #635BFF !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        min-height: 46px !important;
    }

    button[kind="primary"]:hover,
    button[kind="primaryFormSubmit"]:hover,
    [data-testid="stBaseButton-primary"]:hover,
    [data-testid="stBaseButton-primaryFormSubmit"]:hover {
        background-color: #5148E5 !important;
        border-color: #5148E5 !important;
        color: #FFFFFF !important;
    }

    /* --- SECONDARY BUTTONS (Back to home, Sign in toggle) --- */
    button[kind="secondary"],
    [data-testid="stBaseButton-secondary"] {
        background-color: #FFFFFF !important;
        color: #172554 !important;
        border: 1px solid #DDE1EB !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        min-height: 44px !important;
    }

    button[kind="secondary"]:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        background-color: #F8F9FD !important;
        border-color: #635BFF !important;
        color: #635BFF !important;
    }

        h1, h2, h3 { overflow-wrap: anywhere; }
    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        white-space: normal !important;
        overflow-wrap: anywhere;
    }

    @media (max-width: 640px) {
        .block-container { padding: 3.5rem 1rem 2rem !important; }
        [data-testid="stMain"] h1 { font-size: 1.75rem !important; }
        [data-testid="stMain"] h2 { font-size: 1.4rem !important; }
        [data-testid="stMain"] h3 { font-size: 1.15rem !important; }
        [data-testid="stMetricValue"] { font-size: 1.6rem !important; }
        [data-testid="stForm"] { padding: 16px; }

        [data-testid="stMain"] [data-testid="stElementContainer"]:has(.stButton, .stLinkButton),
        [data-testid="stMain"] .stButton,
        [data-testid="stMain"] .stButton button,
        [data-testid="stMain"] .stLinkButton,
        [data-testid="stMain"] .stLinkButton a {
            width: 100% !important;
        }

        /* stops iPhone zooming in when you tap an input */
        input, textarea { font-size: 16px !important; }
    }
</style>
""", unsafe_allow_html=True)


if "page" not in st.session_state:
    st.session_state["page"] = "landing"

dashboard_pages = ["dashboard", "resumes", "reviews", "settings"]

if st.session_state["page"] in dashboard_pages:
    if not st.session_state.get("access_token"):
        st.session_state["page"] = "login"
        st.session_state["is_authenticated"] = False

if st.session_state["page"] in dashboard_pages:
    show_sidebar()

if st.session_state["page"] == "landing":
    show_landing_page()

elif st.session_state["page"] == "login":
    show_login_page()

elif st.session_state["page"] == "signup":
    show_signup_page()
    
elif st.session_state["page"] == "dashboard":
    show_dashboard_page()

elif st.session_state["page"] == "forgot_password":
    show_forgot_password_page()

elif st.session_state["page"] == "reset_password":
    show_reset_password_page()

elif st.session_state["page"] == "reviews":
    show_reviews_page()

elif st.session_state["page"] == "resumes":
    show_resumes_page()

elif st.session_state["page"] == "settings":
    show_settings_page()