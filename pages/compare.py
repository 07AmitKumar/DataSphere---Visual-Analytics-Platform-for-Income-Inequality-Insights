import streamlit as st
import streamlit.components.v1 as components
import os
from utils.ui_components import inject_custom_css, inject_bg
from utils.navigation import go as nav_go
from utils.db import get_db_connection

def get_dashboards():
    try:
        conn = get_db_connection()
        rows = conn.execute("SELECT name, url FROM dashboards").fetchall()
        conn.close()
        return {r[0]: r[1] for r in rows}
    except Exception:
        return {
            "Dashboard 1 – Income Inequality & Economic Development": "https://app.powerbi.com/view?r=eyJrIjoiMGJlMGI0YTItYmFlMS00YzEwLTllYjUtYzhhZWRmYzIyYmI3IiwidCI6Ijk2NDk5NjE1LWRiN2YtNDIzYi04NGZkLTQ3ZGIwMTM1ZDJiNyJ9",
            "Dashboard 2 – Global Poverty & Labor Market Insights": "https://app.powerbi.com/view?r=eyJrIjoiNjA3YmU3MTktYjY1ZS00YzU0LTk0ZjktYjBkMTNlYjU1ZDU3IiwidCI6Ijk2NDk5NjE1LWRiN2YtNDIzYi04NGZkLTQ3ZGIwMTM1ZDJiNyJ9",
        }

DASH_URLS = get_dashboards()
DASH_OPTIONS = list(DASH_URLS.keys())

def render_compare():
    # ── Foundational Premium UI ──
    inject_custom_css()
    inject_bg()
    
    # Hide default menu items for cleaner look
    st.markdown("""
        <style>
        #MainMenu, header, footer, [data-testid="stToolbar"] {display:none!important;}
        .main .block-container { padding-top: 0 !important; max-width: 100% !important; padding-left: 0 !important; padding-right: 0 !important; }
        
        /* Premium Font & Global Style */
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
        .stApp { font-family: 'Plus Jakarta Sans', sans-serif; background: transparent !important; }
        
        /* Premium Header Styling */
        .premium-header {
            background: linear-gradient(135deg, #080808 0%, #141414 100%);
            padding: 2.5rem 5%;
            color: var(--text-bright);
            border-bottom: 2px solid var(--gold-dim);
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            margin-bottom: 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .hero-title { font-size: 2.2rem; font-weight: 800; margin: 0; color: var(--gold); }
        .hero-subtitle { opacity:0.8; font-weight:600; font-size: 1.1rem; color: var(--text-mid); }
        
        /* Premium Card styling for Comparison */
        .compare-card {
            background: rgba(26, 26, 26, 0.75);
            backdrop-filter: blur(12px);
            border-radius: 20px; 
            padding: 1.8rem;
            box-shadow: 0 15px 35px rgba(0,0,0,0.4); 
            border: 1px solid var(--glass-border);
            margin-bottom: 2rem;
        }
        
        .download-center {
            background: rgba(201, 168, 76, 0.03); 
            backdrop-filter: blur(8px);
            border-radius: 20px; 
            padding: 1.8rem;
            border: 1px dashed var(--gold-dim); 
            margin-top: 2.5rem;
        }
        
        /* Custom Selectbox styling hack */
        div[data-testid="stSelectbox"] label { font-weight: 700; color: var(--text-mid); font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; }
        </style>
        """, unsafe_allow_html=True)

    # ─── 1. PREMIUM HEADER SECTION ───
    st.markdown(f"""
        <div class="premium-header">
            <div>
                <h1 class="hero-title">Analytical Benchmarking</h1>
                <p class="hero-subtitle"><i class="fas fa-columns" style="color:#c9a84c"></i> Multi-Source Correlation Tool</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="padding: 0 5%;">', unsafe_allow_html=True)
    
    # ─── 2. CONTROL PANEL ───
    st.markdown('<div class="compare-card">', unsafe_allow_html=True)
    st.markdown("<h3 style='margin-bottom:1rem; color:#1e293b;'>🔎 Cross-Dashboard Controls</h3>", unsafe_allow_html=True)
    
    ctrl_a, ctrl_b = st.columns(2)
    with ctrl_a:
        dash_a = st.selectbox("Dashboard Selection Alpha", DASH_OPTIONS, key="compare_a_new")
    with ctrl_b:
        # Default to second option if exists
        idx_b = 1 if len(DASH_OPTIONS) > 1 else 0
        dash_b = st.selectbox("Dashboard Selection Beta", DASH_OPTIONS, index=idx_b, key="compare_b_new")
    st.markdown('</div>', unsafe_allow_html=True)

    if dash_a == dash_b:
        st.warning("⚠️ Selective redundancy detected. Please choose different dashboards for correlation.")
    else:
        # ─── 3. DUAL-VIEWPORT LAB ───
        view_a, view_b = st.columns(2)
        
        with view_a:
            st.markdown(f"""
                <div style='background:#1e293b; color:white; padding:0.6rem 1.2rem; border-radius:12px 12px 0 0; font-weight:700; font-size:0.85rem;'>
                    VIEWPORT A: {dash_a}
                </div>
            """, unsafe_allow_html=True)
            components.iframe(DASH_URLS[dash_a], height=650, scrolling=True)
            
        with view_b:
            st.markdown(f"""
                <div style='background:#334155; color:white; padding:0.6rem 1.2rem; border-radius:12px 12px 0 0; font-weight:700; font-size:0.85rem;'>
                    VIEWPORT B: {dash_b}
                </div>
            """, unsafe_allow_html=True)
            components.iframe(DASH_URLS[dash_b], height=650, scrolling=True)

        # ─── 4. DOWNLOAD CENTER ───
        st.markdown('<div class="download-center">', unsafe_allow_html=True)
        st.markdown("<h4 style='color:#334155; margin-bottom:1rem;'>📥 Professional Analytical Reports</h4>", unsafe_allow_html=True)
        
        report_cols = st.columns(3)
        report_labels = [
            ("Alpha vs Labor", "reports/comparison_1_2.pdf", "Benchmarking_A_Labor.pdf"),
            ("Labor vs Poverty", "reports/comparison_2_3.pdf", "Benchmarking_Labor_Poverty.pdf"),
            ("Alpha vs Poverty", "reports/comparison_1_3.pdf", "Benchmarking_A_Poverty.pdf"),
        ]
        
        for col, (label, path, fname) in zip(report_cols, report_labels):
            with col:
                if os.path.exists(path) and os.path.getsize(path) > 1000:
                    with open(path, "rb") as f:
                        data = f.read()
                    st.download_button(
                        label=f"📋 {label}",
                        data=data,
                        file_name=fname,
                        mime="application/pdf",
                        use_container_width=True,
                        key=f"dl_premium_{fname}"
                    )
                else:
                    st.button(f"⏳ {label} (Queued)", disabled=True, use_container_width=True, key=f"pend_prem_{fname}")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<div style='height:4rem;'></div>", unsafe_allow_html=True)
