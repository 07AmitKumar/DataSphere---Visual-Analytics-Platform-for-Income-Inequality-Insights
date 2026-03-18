import streamlit as st

# ── Page Config — must be very first Streamlit call ──────────────────────────
st.set_page_config(
    page_title="DataSphere — Poverty Analytics",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from utils.ui_components import inject_custom_css
from pages.landing   import render_landing
from pages.auth      import render_auth
from pages.home      import render_home
from pages.dashboards import render_dashboards
from pages.compare   import render_compare
from pages.datasets  import render_datasets
from pages.profile   import render_profile
from pages.feedback  import render_feedback
from pages.admin     import render_admin
from pages.contact   import render_contact
from pages.about     import render_about
from pages.data_analyzer import render_data_analyzer
from pages.about_dataset import render_about_dataset
from pages.settings import render_settings
from pages.explore_map import render_explore_map
from pages.country_analysis import render_country_analysis
from pages.chatbot_page import render_chatbot_page

# ── Session State Defaults ────────────────────────────────────────────────────
for key, val in {
    "page": "landing",
    "logged_in": False,
    "dark_mode": True,
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

# Check if the URL has a ?nav= or ?page= parameter (set by map or external links)
params = st.query_params

# ── Handle floating chatbot params FIRST (before page router) ──
if "_fc_send" in params:
    from chatbot_engine import get_chat_response
    msg = params.get("_fc_send", "").strip()
    st.query_params.clear()
    if "fc_history" not in st.session_state:
        st.session_state.fc_history = []
    if msg:
        resp = get_chat_response(msg, st.session_state.fc_history,
                                 page_context=st.session_state.get("page", "unknown"))
        st.session_state.fc_history.append({"user": msg, "bot": resp})
    st.session_state.fc_open = True
    st.rerun()

if "_fc_clear" in params:
    st.query_params.clear()
    st.session_state.fc_history = []
    st.session_state.fc_open = True
    st.rerun()

if "_fc_close" in params:
    st.query_params.clear()
    st.session_state.fc_open = False
    st.rerun()

if "_fc_toggle" in params:
    st.query_params.clear()
    st.session_state.fc_open = not st.session_state.get("fc_open", False)
    st.rerun()

if "nav" in params or "page" in params:
    nav_intent = params.get("nav") or params.get("page")
    country_intent = params.get("country")
    
    # Save the selected country to session state if it was provided
    if country_intent:
        st.session_state.selected_country = country_intent
    
    if nav_intent == "login":
        st.session_state.page = "auth"
        st.session_state.auth_tab = "login"
    elif nav_intent == "signup":
        st.session_state.page = "auth"
        st.session_state.auth_tab = "register"
    elif nav_intent in ("home", "dashboards", "compare", "datasets", "profile", "feedback", "contact", "admin", "about", "data_analyzer", "settings", "about_dataset", "explore_map", "country_analysis", "chatbot_page"):
        st.session_state.page = nav_intent
    
    # Clean up URL after processing
    st.query_params.clear()
    st.rerun()

# ── Simple Router — pure session state, zero JS bridges ──────────────────────
PROTECTED = {"home","dashboards","compare","datasets",
             "profile","feedback","contact","admin","about", "data_analyzer", "settings", "about_dataset", "explore_map", "country_analysis", "chatbot_page"}

page = st.session_state.page

# ── Dynamic Layout Engine (React-Style) ─────────────────────────────────────
if page == "landing":
    inject_custom_css()
    render_landing()

elif page == "auth" or (page in PROTECTED and not st.session_state.get("logged_in", False)):
    # Auth Layout: No Navbar, No Chatbot, No Background Particles
    if page in PROTECTED:
        st.session_state.page = "auth"
        st.rerun()
    
    inject_custom_css()
    # Explicitly clear any residual background effects or top spacing
    st.markdown("<style>.main .block-container { padding-top: 1rem !important; }</style>", unsafe_allow_html=True)
    render_auth()

elif page in PROTECTED:
    # Main Layout: Nav + Particles + Content + Chatbot
    inject_custom_css()
    from utils.ui_components import inject_bg
    inject_bg()
    
    from utils.navigation import render_topbar
    render_topbar(page)

    # Content Area
    if   page == "home":       render_home()
    elif page == "dashboards": render_dashboards()
    elif page == "compare":    render_compare()
    elif page == "datasets":   render_datasets()
    elif page == "profile":    render_profile()
    elif page == "feedback":   render_feedback()
    elif page == "contact":    render_contact()
    elif page == "about":      render_about()
    elif page == "admin":      render_admin()
    elif page == "data_analyzer": render_data_analyzer()
    elif page == "settings": render_settings()
    elif page == "about_dataset": render_about_dataset()
    elif page == "explore_map": render_explore_map()
    elif page == "country_analysis": render_country_analysis()
    elif page == "chatbot_page": render_chatbot_page()

    # ── Floating Chatbot Bubble (bottom-right corner) ──
    try:
        from utils.floating_chatbot import render_floating_chatbot
        render_floating_chatbot()
    except ModuleNotFoundError:
        pass  # floating_chatbot.py not installed yet

else:
    # Fallback to landing
    st.session_state.page = "landing"
    st.rerun()