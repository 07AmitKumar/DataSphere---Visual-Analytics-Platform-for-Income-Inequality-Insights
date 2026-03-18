import streamlit as st



def go(page, **kw):
    """Navigate to a page via session state."""
    if page == "logout":
        for k in ["logged_in", "username", "full_name", "email", "active_dash",
                  "is_admin", "logout_confirm"]:
            st.session_state.pop(k, None)
        st.session_state.page = "landing"
    else:
        st.session_state.page = page
        for k, v in kw.items():
            st.session_state[k] = v
    st.rerun()


def render_topbar(active_page="home"):
    username     = st.session_state.get("username", "Guest")
    display_name = st.session_state.get("full_name") or username
    dark_mode    = st.session_state.get("dark_mode", True)

    # ── Logout confirmation ────────────────────────────────────────────────
    if st.session_state.get("logout_confirm", False):
        st.markdown("""
        <style>
        .logout-overlay {
            position: fixed; inset: 0;
            background: rgba(0,0,0,0.7);
            z-index: 9999999;
            display: flex; align-items: center; justify-content: center;
        }
        .logout-box {
            background: var(--card-bg);
            border: 2px solid var(--gold);
            border-radius: 18px;
            padding: 2.5rem 2rem 1.5rem;
            text-align: center;
        }
        </style>
        """, unsafe_allow_html=True)
        st.warning("Are you sure you want to logout?")
        if st.button("Yes, Log Out"): go("logout")
        if st.button("No, Stay"): st.session_state.logout_confirm = False; st.rerun()

    # ── Topbar CSS (Restoration & Stability) ──────────────────────────────
    st.markdown("""<style>
        /* Hide default header */
        header[data-testid="stHeader"] { height: 0; display: none; }
        
        /* Stable Sticky Topbar */
        [data-testid="stHorizontalBlock"]:has(button[key^="nb_"]),
        [data-testid="stHorizontalBlock"]:has(div[data-testid="stPopover"]) {
            background: rgba(10,10,10,0.95) !important;
            backdrop-filter: blur(15px);
            border-bottom: 1px solid var(--gold-dim);
            padding: 10px 40px !important;
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            z-index: 99999 !important;
            display: flex !important;
            align-items: center !important;
            box-shadow: 0 2px 20px rgba(0,0,0,0.5);
        }

        /* Nav item shared styling - all navbar buttons including popovers */
        button[key^="nb_"],
        div[data-testid="stPopover"] button,
        div[data-testid="stPopover"] > div > button,
        [data-testid="stPopover"] button[kind="secondary"],
        [data-testid="stPopover"] button[data-testid="baseButton-secondary"] {
            white-space: nowrap !important;
            font-size: 0.95rem !important;
            font-weight: 600 !important;
            padding: 0.5rem 1.2rem !important;
            border-radius: 8px !important;
            color: #f5f0e8 !important;
            background: transparent !important;
            border: 1px solid rgba(201,168,76,0.3) !important;
        }

        button[key^="nb_"]:hover,
        div[data-testid="stPopover"] button:hover,
        div[data-testid="stPopover"] > div > button:hover,
        [data-testid="stPopover"] button[kind="secondary"]:hover,
        [data-testid="stPopover"] button[data-testid="baseButton-secondary"]:hover {
            color: var(--gold) !important;
            background: rgba(201,168,76,0.10) !important;
            border-color: var(--gold) !important;
            box-shadow: 0 0 10px rgba(201,168,76,0.18) !important;
        }

        /* Branding link */
        button[key="nb_brand"] {
            color: var(--gold) !important;
            font-weight: 800 !important;
            font-size: 1.1rem !important;
            border-color: rgba(201,168,76,0.5) !important;
        }

        /* Adjust main content for fixed header */
        .main .block-container {
            padding-top: 5.5rem !important;
        }

        /* Popover content styling */
        div[data-testid="stPopoverBody"] {
            background: rgba(15,15,15,0.98) !important;
            backdrop-filter: blur(20px);
            border: 1px solid var(--gold-dim) !important;
            border-radius: 12px !important;
        }
    </style>""", unsafe_allow_html=True)

    # ── Topbar Columns (Refined & Balanced) ─────────────────────────────
    # [Logo, Spacer, Home, Dashboards, Compare, Services, Connect, Profile]
    cols = st.columns([2.2, 0.3, 1, 1.2, 1, 1.2, 1, 1.8])
    c_brand, c_spacer, c_home, c_dash, c_cmp, c_services, c_conn, c_profile = cols

    with c_brand:
        if st.button("🌐 DataSphere", key="nb_brand"): go("home")
    
    # c_spacer is empty to provide visual gap
    
    with c_home:
        if st.button("Home", key="nb_home"): go("home")
    
    with c_dash:
        with st.popover("Dashboards"):
            if st.button("📊 General Poverty Dashboard", width="stretch", key="sub_d1"): go("dashboards", active_dash=1)
            if st.button("🌍 Regional Insights Dashboard", width="stretch", key="sub_d2"): go("dashboards", active_dash=2)
            if st.button("📉 Trend Analysis Dashboard", width="stretch", key="sub_d3"): go("dashboards", active_dash=3)
            st.divider()
            if st.button("📂 All Dashboards View", width="stretch", key="sub_da"): go("dashboards", active_dash=None)

    with c_cmp:
       if st.button("Compare", key="nb_compare"): go("compare")
    
    with c_services:
        with st.popover("Services"):
            st.markdown('<div style="font-size:0.75rem; color:var(--text-dim); margin-bottom:0.5rem; font-weight:700; text-transform:uppercase;">AI Hub</div>', unsafe_allow_html=True)
            if st.button("🔍 Smart Data Analyzer", width="stretch", key="sub_serv_ana"): go("data_analyzer")
            st.divider()
            
            st.markdown('<div style="font-size:0.75rem; color:var(--text-dim); margin-bottom:0.5rem; font-weight:700; text-transform:uppercase;">Geospatial Analysis</div>', unsafe_allow_html=True)
            if st.button("🌍 Country Intelligence", width="stretch", key="sub_serv_country"): 
                go("explore_map")
            st.divider()
            
            st.markdown('<div style="font-size:0.75rem; color:var(--text-dim); margin-bottom:0.4rem; font-weight:700; text-transform:uppercase;">Data Repository</div>', unsafe_allow_html=True)
            if st.button("📦 Browse Datasets", width="stretch", key="sub_serv_data"): go("datasets")
            if st.button("ℹ️ About Dataset", width="stretch", key="sub_serv_about"): go("about_dataset")
        
    with c_conn:
        with st.popover("Connect"):
            if st.button("✉️ Contact Support", width="stretch", key="sub_con"): go("contact")
            if st.button("📝 Provide Feedback", width="stretch", key="sub_feed"): go("feedback")
            
    with c_profile:
        is_admin = st.session_state.get("is_admin", False)
        with st.popover(f"👤 {display_name}"):
            if st.button("View Profile", width="stretch", key="sub_prof"): go("profile")
            if st.button("⚙️ App Settings", width="stretch", key="sub_settings"): go("settings")
            if is_admin:
                st.divider()
                if st.button("🛡️ Admin Panel", width="stretch", key="sub_admin"): go("admin")
            st.divider()
            if st.button("🚪 Logout", width="stretch", key="sub_logout"):
                st.session_state.logout_confirm = True
                st.rerun()