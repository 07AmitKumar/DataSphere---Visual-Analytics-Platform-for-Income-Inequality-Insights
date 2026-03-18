import streamlit as st
import streamlit.components.v1 as components
import json

def load_country_data():
    return [
        {"n": "Afghanistan", "lat": 33.9391, "lon": 67.7100, "pov": 49.4, "gdp": 508, "unp": 13.3, "gini": 29.0, "hdi": 0.48},
        {"n": "Albania", "lat": 41.1533, "lon": 20.1683, "pov": 14.3, "gdp": 6494, "unp": 11.5, "gini": 30.8, "hdi": 0.80},
        {"n": "Algeria", "lat": 28.0339, "lon": 1.6596, "pov": 5.5, "gdp": 4273, "unp": 11.4, "gini": 27.6, "hdi": 0.75},
        {"n": "Andorra", "lat": 42.5063, "lon": 1.5218, "pov": 0.0, "gdp": 41992, "unp": 1.7, "gini": 27.2, "hdi": 0.86},
        {"n": "Angola", "lat": -11.2027, "lon": 17.8739, "pov": 41.1, "gdp": 1917, "unp": 7.7, "gini": 51.3, "hdi": 0.58},
        {"n": "Argentina", "lat": -38.4161, "lon": -63.6167, "pov": 42.0, "gdp": 10729, "unp": 7.1, "gini": 42.3, "hdi": 0.84},
        {"n": "Australia", "lat": -25.2744, "lon": 133.7751, "pov": 13.6, "gdp": 61941, "unp": 3.7, "gini": 34.3, "hdi": 0.94},
        {"n": "Austria", "lat": 47.5162, "lon": 14.5501, "pov": 14.7, "gdp": 52137, "unp": 4.8, "gini": 30.2, "hdi": 0.92},
        {"n": "Bangladesh", "lat": 23.6850, "lon": 90.3563, "pov": 18.7, "gdp": 2457, "unp": 4.7, "gini": 32.4, "hdi": 0.66},
        {"n": "Belgium", "lat": 50.5039, "lon": 4.4699, "pov": 13.1, "gdp": 51241, "unp": 5.6, "gini": 27.2, "hdi": 0.93},
        {"n": "Botswana", "lat": -22.3285, "lon": 24.6849, "pov": 16.3, "gdp": 6738, "unp": 25.4, "gini": 53.3, "hdi": 0.71},
        {"n": "Brazil", "lat": -14.2350, "lon": -51.9253, "pov": 24.3, "gdp": 8920, "unp": 9.3, "gini": 48.9, "hdi": 0.75},
        {"n": "Canada", "lat": 56.1304, "lon": -106.3468, "pov": 6.4, "gdp": 52051, "unp": 5.3, "gini": 33.3, "hdi": 0.94},
        {"n": "Chile", "lat": -35.6751, "lon": -71.5430, "pov": 10.8, "gdp": 15355, "unp": 7.9, "gini": 44.9, "hdi": 0.86},
        {"n": "China", "lat": 35.8617, "lon": 104.1954, "pov": 0.6, "gdp": 12556, "unp": 5.5, "gini": 38.5, "hdi": 0.77},
        {"n": "Colombia", "lat": 4.5709, "lon": -74.2973, "pov": 39.3, "gdp": 6630, "unp": 11.2, "gini": 54.2, "hdi": 0.76},
        {"n": "Denmark", "lat": 56.2639, "lon": 9.5018, "pov": 12.3, "gdp": 67000, "unp": 4.5, "gini": 27.7, "hdi": 0.95},
        {"n": "Egypt", "lat": 26.8206, "lon": 30.8025, "pov": 29.7, "gdp": 3388, "unp": 7.1, "gini": 31.5, "hdi": 0.73},
        {"n": "Ethiopia", "lat": 9.1450, "lon": 40.4897, "pov": 23.5, "gdp": 1027, "unp": 3.9, "gini": 35.0, "hdi": 0.50},
        {"n": "France", "lat": 46.2276, "lon": 2.2137, "pov": 13.6, "gdp": 41243, "unp": 7.3, "gini": 32.4, "hdi": 0.90},
        {"n": "Germany", "lat": 51.1657, "lon": 10.4515, "pov": 14.8, "gdp": 48392, "unp": 3.0, "gini": 31.7, "hdi": 0.94},
        {"n": "Ghana", "lat": 7.9465, "lon": -1.0232, "pov": 23.4, "gdp": 2176, "unp": 4.6, "gini": 43.5, "hdi": 0.63},
        {"n": "India", "lat": 20.5937, "lon": 78.9629, "pov": 10.2, "gdp": 2410, "unp": 7.7, "gini": 35.7, "hdi": 0.64},
        {"n": "Indonesia", "lat": -0.7893, "lon": 113.9213, "pov": 9.5, "gdp": 4788, "unp": 5.8, "gini": 37.9, "hdi": 0.71},
        {"n": "Italy", "lat": 41.8719, "lon": 12.5674, "pov": 20.1, "gdp": 34158, "unp": 8.1, "gini": 35.2, "hdi": 0.89},
        {"n": "Japan", "lat": 36.2048, "lon": 138.2529, "pov": 15.7, "gdp": 33815, "unp": 2.6, "gini": 33.4, "hdi": 0.92},
        {"n": "Kenya", "lat": -0.0236, "lon": 37.9062, "pov": 33.4, "gdp": 2099, "unp": 5.5, "gini": 40.8, "hdi": 0.58},
        {"n": "Mexico", "lat": 23.6345, "lon": -102.5528, "pov": 36.3, "gdp": 11091, "unp": 3.2, "gini": 45.4, "hdi": 0.76},
        {"n": "Nigeria", "lat": 9.0820, "lon": 8.6753, "pov": 40.1, "gdp": 2184, "unp": 33.3, "gini": 35.1, "hdi": 0.54},
        {"n": "Norway", "lat": 60.4720, "lon": 8.4689, "pov": 12.7, "gdp": 89208, "unp": 3.4, "gini": 27.7, "hdi": 0.96},
        {"n": "Pakistan", "lat": 30.3753, "lon": 69.3451, "pov": 39.3, "gdp": 1597, "unp": 6.3, "gini": 29.6, "hdi": 0.54},
        {"n": "Russia", "lat": 61.5240, "lon": 105.3188, "pov": 12.1, "gdp": 15345, "unp": 3.9, "gini": 36.0, "hdi": 0.82},
        {"n": "Saudi Arabia", "lat": 23.8859, "lon": 45.0792, "pov": 0.0, "gdp": 30436, "unp": 6.0, "gini": 45.0, "hdi": 0.88},
        {"n": "South Africa", "lat": -30.5595, "lon": 22.9375, "pov": 55.5, "gdp": 6776, "unp": 32.9, "gini": 63.0, "hdi": 0.71},
        {"n": "Spain", "lat": 40.4637, "lon": -3.7492, "pov": 20.4, "gdp": 30103, "unp": 12.9, "gini": 34.3, "hdi": 0.91},
        {"n": "Thailand", "lat": 15.8700, "lon": 100.9925, "pov": 6.2, "gdp": 6909, "unp": 1.0, "gini": 35.0, "hdi": 0.80},
        {"n": "Turkey", "lat": 38.9637, "lon": 35.2433, "pov": 14.4, "gdp": 10661, "unp": 10.4, "gini": 41.9, "hdi": 0.84},
        {"n": "UK", "lat": 55.3781, "lon": -3.4360, "pov": 18.6, "gdp": 45853, "unp": 3.7, "gini": 35.1, "hdi": 0.93},
        {"n": "USA", "lat": 37.0902, "lon": -95.7129, "pov": 11.6, "gdp": 70248, "unp": 3.6, "gini": 41.1, "hdi": 0.92},
        {"n": "Vietnam", "lat": 14.0583, "lon": 108.2772, "pov": 4.8, "gdp": 3756, "unp": 2.4, "gini": 35.7, "hdi": 0.70}
    ]

def render_home():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Outfit:wght@300;400;500;600;700;800&family=DM+Mono:wght@400;500&display=swap');

    [data-testid="stHeader"], [data-testid="stFooter"],
    #MainMenu, footer, header { display: none !important; }

    html, body, [class*="css"] {
        background: #060810 !important;
        color: #d8d0c0 !important;
        font-family: 'Outfit', sans-serif !important;
    }
    .main .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    /* ── AMBIENT BACKGROUND ── */
    .home-bg {
        position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden;
    }
    .bg-orb-1 {
        position: absolute; width: 900px; height: 900px;
        top: -300px; left: -200px;
        background: radial-gradient(circle, rgba(201,168,76,0.06) 0%, transparent 65%);
        animation: slow-drift 20s ease-in-out infinite alternate;
    }
    .bg-orb-2 {
        position: absolute; width: 700px; height: 700px;
        bottom: -200px; right: -150px;
        background: radial-gradient(circle, rgba(16,185,129,0.05) 0%, transparent 65%);
        animation: slow-drift 26s ease-in-out infinite alternate-reverse;
    }
    .bg-grid {
        position: absolute; inset: 0;
        background-image:
            linear-gradient(rgba(201,168,76,0.025) 1px, transparent 1px),
            linear-gradient(90deg, rgba(201,168,76,0.025) 1px, transparent 1px);
        background-size: 60px 60px;
    }
    .bg-scan {
        position: absolute; top: 0; left: 0; right: 0; height: 1px;
        background: linear-gradient(90deg, transparent, rgba(201,168,76,0.2), transparent);
        animation: scan-down 12s linear infinite;
    }
    @keyframes slow-drift {
        from { transform: translate(0, 0) scale(1); }
        to   { transform: translate(30px, 20px) scale(1.05); }
    }
    @keyframes scan-down { from { top: 0; } to { top: 100vh; } }

    /* ── HEADER ── */
    .home-header {
        position: relative; z-index: 10;
        padding: 3rem 4rem 1.5rem;
        display: flex; align-items: flex-end; justify-content: space-between;
        border-bottom: 1px solid rgba(201,168,76,0.08);
    }
    .header-left {}
    .header-greeting {
        font-family: 'DM Mono', monospace;
        font-size: 0.62rem; color: rgba(201,168,76,0.5);
        text-transform: uppercase; letter-spacing: 3px;
        margin-bottom: 0.4rem;
        animation: fadeUp 0.5s ease both;
    }
    .header-title {
        font-family: 'Bebas Neue', sans-serif;
        font-size: clamp(3rem, 6vw, 5.5rem);
        letter-spacing: 0.04em; line-height: 1;
        color: #f0e8d5;
        animation: fadeUp 0.5s 0.08s ease both;
    }
    .header-title .gold {
        background: linear-gradient(135deg, #f0c040, #c9a84c, #8a5a10);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
        filter: drop-shadow(0 0 30px rgba(201,168,76,0.25));
    }
    .header-desc {
        font-size: 0.95rem; font-weight: 300;
        color: rgba(216,208,192,0.55); line-height: 1.7;
        max-width: 560px; margin-top: 1rem;
        animation: fadeUp 0.5s 0.15s ease both;
    }
    .header-right {
        display: flex; flex-direction: column; align-items: flex-end; gap: 8px;
        animation: fadeUp 0.5s 0.2s ease both;
    }
    .live-indicator {
        display: flex; align-items: center; gap: 8px;
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem; color: #10b981;
        text-transform: uppercase; letter-spacing: 2px;
        padding: 6px 14px; border: 1px solid rgba(16,185,129,0.25);
        border-radius: 100px; background: rgba(16,185,129,0.05);
    }
    .live-dot {
        width: 6px; height: 6px; background: #10b981;
        border-radius: 50%; animation: live-pulse 2s ease-in-out infinite;
        box-shadow: 0 0 8px rgba(16,185,129,0.8);
    }
    @keyframes live-pulse { 0%,100%{opacity:1;transform:scale(1);} 50%{opacity:0.4;transform:scale(1.5);} }
    .header-stat-row {
        display: flex; gap: 1.5rem;
    }
    .h-stat {
        text-align: right;
    }
    .h-stat-val {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 1.5rem; color: #c9a84c; letter-spacing: 0.05em;
    }
    .h-stat-lbl {
        font-family: 'DM Mono', monospace;
        font-size: 0.52rem; color: rgba(201,168,76,0.35);
        text-transform: uppercase; letter-spacing: 2px;
    }

    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(20px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    /* ── METRICS STRIP ── */
    .metrics-strip {
        position: relative; z-index: 5;
        display: grid; grid-template-columns: repeat(4, 1fr);
        border-bottom: 1px solid rgba(201,168,76,0.08);
        animation: fadeUp 0.5s 0.25s ease both;
    }
    .metric-cell {
        padding: 1.5rem 2.5rem;
        border-right: 1px solid rgba(201,168,76,0.08);
        transition: background 0.3s;
        cursor: default;
    }
    .metric-cell:last-child { border-right: none; }
    .metric-cell:hover { background: rgba(201,168,76,0.03); }
    .metric-tag {
        font-family: 'DM Mono', monospace;
        font-size: 0.55rem; text-transform: uppercase; letter-spacing: 2.5px;
        margin-bottom: 6px;
    }
    .metric-num {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 2.4rem; letter-spacing: 0.05em; line-height: 1;
    }
    .metric-sub {
        font-size: 0.72rem; font-weight: 300;
        color: rgba(216,208,192,0.4); margin-top: 4px;
    }
    .metric-bar {
        height: 2px; border-radius: 2px; margin-top: 10px;
        position: relative; overflow: hidden;
        background: rgba(255,255,255,0.05);
    }
    .metric-bar-fill {
        position: absolute; left: 0; top: 0; bottom: 0;
        border-radius: 2px;
        animation: bar-grow 1.5s 0.5s cubic-bezier(0.34, 1.56, 0.64, 1) both;
    }
    @keyframes bar-grow { from { width: 0 !important; } }

    /* ── GLOBE SECTION ── */
    .globe-section {
        position: relative; z-index: 5;
        padding: 0;
        animation: fadeUp 0.6s 0.3s ease both;
    }
    .globe-section-label {
        display: flex; align-items: center; gap: 1rem;
        padding: 1.5rem 4rem 0;
    }
    .section-tag {
        font-family: 'DM Mono', monospace;
        font-size: 0.58rem; text-transform: uppercase; letter-spacing: 3px;
        color: rgba(201,168,76,0.4);
    }
    .section-line {
        flex: 1; height: 1px;
        background: linear-gradient(90deg, rgba(201,168,76,0.15), transparent);
    }

    /* ── DASHBOARD CARDS ── */
    .dashboards-section {
        position: relative; z-index: 5;
        padding: 0 4rem 2rem;
        animation: fadeUp 0.6s 0.4s ease both;
    }
    .section-header {
        display: flex; align-items: baseline; gap: 1rem;
        margin-bottom: 2rem; padding-top: 1rem;
    }
    .section-title {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 2.8rem; letter-spacing: 0.04em;
        color: #f0e8d5;
    }
    .section-title .gold { color: #c9a84c; }
    .section-count {
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem; color: rgba(201,168,76,0.35);
        text-transform: uppercase; letter-spacing: 2px;
        padding: 4px 10px; border: 1px solid rgba(201,168,76,0.12);
        border-radius: 100px;
    }

    .db-grid {
        display: grid; grid-template-columns: repeat(3, 1fr); gap: 1px;
        background: rgba(201,168,76,0.07);
        border: 1px solid rgba(201,168,76,0.07);
        border-radius: 20px; overflow: hidden;
    }
    .db-card {
        background: #07080f;
        padding: 2.5rem;
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative; overflow: hidden;
        cursor: default;
    }
    .db-card::after {
        content: '';
        position: absolute; inset: 0;
        background: linear-gradient(135deg, var(--card-glow, rgba(201,168,76,0.04)) 0%, transparent 55%);
        opacity: 0; transition: opacity 0.35s;
    }
    .db-card:hover::after { opacity: 1; }
    .db-card:hover { background: #0a0b14; }
    .db-card-num {
        font-family: 'DM Mono', monospace;
        font-size: 0.55rem; color: rgba(201,168,76,0.3);
        text-transform: uppercase; letter-spacing: 3px;
        margin-bottom: 1.5rem; display: block;
    }
    .db-icon-wrap {
        width: 52px; height: 52px; border-radius: 14px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.6rem; margin-bottom: 1.5rem;
        border: 1px solid var(--card-border, rgba(201,168,76,0.15));
        background: var(--card-icon-bg, rgba(201,168,76,0.05));
        transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    .db-card:hover .db-icon-wrap { transform: scale(1.12) rotate(-4deg); }
    .db-card-title {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 1.7rem; letter-spacing: 0.04em;
        margin-bottom: 0.6rem; line-height: 1;
    }
    .db-card-desc {
        font-size: 0.85rem; font-weight: 300;
        color: rgba(216,208,192,0.5); line-height: 1.7;
        margin-bottom: 2rem;
    }
    .db-card-footer {
        display: flex; align-items: center; justify-content: space-between;
        padding-top: 1.2rem;
        border-top: 1px solid rgba(255,255,255,0.05);
    }
    .db-stat {
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem; color: rgba(216,208,192,0.3);
        text-transform: uppercase; letter-spacing: 1.5px;
    }
    .db-arrow {
        width: 28px; height: 28px; border-radius: 50%;
        border: 1px solid rgba(255,255,255,0.1);
        display: flex; align-items: center; justify-content: center;
        font-size: 0.75rem; color: rgba(255,255,255,0.3);
        transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    }
    .db-card:hover .db-arrow {
        border-color: var(--card-accent, #c9a84c);
        color: var(--card-accent, #c9a84c);
        transform: scale(1.2) rotate(-30deg);
        box-shadow: 0 0 12px var(--card-glow-strong, rgba(201,168,76,0.3));
    }

    /* ── STREAMLIT BUTTON OVERRIDES ── */
    .stButton > button {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.82rem !important;
        border-radius: 10px !important;
        transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        letter-spacing: 0.04em !important;
        text-transform: uppercase !important;
        padding: 0.6rem 1rem !important;
    }
    /* Dashboard 1 - violet */
    [data-testid="column"]:nth-child(1) .stButton > button {
        background: rgba(167,139,250,0.08) !important;
        border: 1px solid rgba(167,139,250,0.25) !important;
        color: #a78bfa !important;
    }
    [data-testid="column"]:nth-child(1) .stButton > button:hover {
        background: rgba(167,139,250,0.15) !important;
        border-color: #a78bfa !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(167,139,250,0.2) !important;
    }
    /* Dashboard 2 - gold */
    [data-testid="column"]:nth-child(2) .stButton > button {
        background: rgba(201,168,76,0.08) !important;
        border: 1px solid rgba(201,168,76,0.25) !important;
        color: #c9a84c !important;
    }
    [data-testid="column"]:nth-child(2) .stButton > button:hover {
        background: rgba(201,168,76,0.15) !important;
        border-color: #c9a84c !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(201,168,76,0.2) !important;
    }
    /* Dashboard 3 - emerald */
    [data-testid="column"]:nth-child(3) .stButton > button {
        background: rgba(16,185,129,0.08) !important;
        border: 1px solid rgba(16,185,129,0.25) !important;
        color: #10b981 !important;
    }
    [data-testid="column"]:nth-child(3) .stButton > button:hover {
        background: rgba(16,185,129,0.15) !important;
        border-color: #10b981 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(16,185,129,0.2) !important;
    }

    /* ── FOOTER ── */
    .home-footer {
        position: relative; z-index: 5;
        padding: 1.5rem 4rem;
        border-top: 1px solid rgba(201,168,76,0.06);
        display: flex; align-items: center; justify-content: space-between;
        margin-top: 2rem;
    }
    .footer-text {
        font-family: 'DM Mono', monospace;
        font-size: 0.55rem; color: rgba(201,168,76,0.18);
        text-transform: uppercase; letter-spacing: 2px;
    }
    .footer-status {
        display: flex; align-items: center; gap: 6px;
        font-family: 'DM Mono', monospace;
        font-size: 0.55rem; color: rgba(16,185,129,0.4);
        text-transform: uppercase; letter-spacing: 2px;
    }
    .footer-dot {
        width: 5px; height: 5px; border-radius: 50%;
        background: #10b981; opacity: 0.5;
        animation: live-pulse 2s ease-in-out infinite;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── AMBIENT BACKGROUND ──
    st.markdown("""
    <div class="home-bg">
        <div class="bg-grid"></div>
        <div class="bg-orb-1"></div>
        <div class="bg-orb-2"></div>
        <div class="bg-scan"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── HEADER ──
    st.markdown("""
    <div class="home-header">
        <div class="header-left">
            <div class="header-greeting">// Command Center · DataSphere v2.0</div>
            <div class="header-title">
                Welcome to <span class="gold">DataSphere</span>
            </div>
            <div class="header-desc">
                The central hub for global socio-economic analysis. Explore interactive geospatial data,
                dive into deep insights, and uncover historical trends with data-driven precision.
            </div>
        </div>
        <div class="header-right">
            <div class="live-indicator"><span class="live-dot"></span>All Systems Live</div>
            <div class="header-stat-row">
                <div class="h-stat">
                    <div class="h-stat-val">160+</div>
                    <div class="h-stat-lbl">Nations</div>
                </div>
                <div class="h-stat">
                    <div class="h-stat-val">54yr</div>
                    <div class="h-stat-lbl">Data span</div>
                </div>
                <div class="h-stat">
                    <div class="h-stat-val">40+</div>
                    <div class="h-stat-lbl">Indicators</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── METRICS STRIP ──
    st.markdown("""
    <div class="metrics-strip">
        <div class="metric-cell">
            <div class="metric-tag" style="color:#c9a84c;">Global Poverty Rate</div>
            <div class="metric-num" style="color:#c9a84c;">9.2%</div>
            <div class="metric-sub">of world population · 2023</div>
            <div class="metric-bar"><div class="metric-bar-fill" style="width:9.2%; background:linear-gradient(90deg,#c9a84c,#f0c040);"></div></div>
        </div>
        <div class="metric-cell">
            <div class="metric-tag" style="color:#a78bfa;">Avg Gini Index</div>
            <div class="metric-num" style="color:#a78bfa;">37.3</div>
            <div class="metric-sub">global inequality measure</div>
            <div class="metric-bar"><div class="metric-bar-fill" style="width:37.3%; background:linear-gradient(90deg,#a78bfa,#c4b5fd);"></div></div>
        </div>
        <div class="metric-cell">
            <div class="metric-tag" style="color:#f87171;">Youth Unemployment</div>
            <div class="metric-num" style="color:#f87171;">+2.4%</div>
            <div class="metric-sub">rise in high-risk zones</div>
            <div class="metric-bar"><div class="metric-bar-fill" style="width:24%; background:linear-gradient(90deg,#f87171,#fca5a5);"></div></div>
        </div>
        <div class="metric-cell">
            <div class="metric-tag" style="color:#10b981;">Avg HDI Score</div>
            <div class="metric-num" style="color:#10b981;">0.74</div>
            <div class="metric-sub">human development index</div>
            <div class="metric-bar"><div class="metric-bar-fill" style="width:74%; background:linear-gradient(90deg,#10b981,#34d399);"></div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── GLOBE SECTION LABEL ──
    st.markdown("""
    <div class="globe-section-label">
        <div class="section-tag">// 3D Socio-Economic Globe · Interactive</div>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── 3D GLOBE ──
    country_data = load_country_data()
    data_json = json.dumps(country_data)

    GLOBE_HTML = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Mono:wght@400;500&family=Outfit:wght@400;600&display=swap" rel="stylesheet">
        <style>
            * {{ margin:0; padding:0; box-sizing:border-box; }}
            body {{ background: transparent; overflow: hidden; font-family: 'Outfit', sans-serif; }}

            #globe-shell {{
                width: 100%; height: 600px; position: relative;
                background: linear-gradient(180deg, rgba(6,8,16,0) 0%, rgba(6,8,16,0.3) 100%);
            }}

            #canvas-container {{
                width: 100%; height: 100%; cursor: grab; position: relative;
            }}
            #canvas-container:active {{ cursor: grabbing; }}
            #canvas-container canvas {{ display: block; width: 100% !important; height: 100% !important; }}

            /* Tooltip */
            #tooltip {{
                position: absolute; display: none;
                padding: 14px 18px;
                background: rgba(4, 6, 16, 0.95);
                border: 1px solid rgba(201,168,76,0.4);
                color: #d8d0c0; border-radius: 12px;
                pointer-events: none; z-index: 100;
                backdrop-filter: blur(12px);
                box-shadow: 0 12px 40px rgba(0,0,0,0.7), 0 0 0 1px rgba(201,168,76,0.1);
                min-width: 200px;
                animation: tt-in 0.15s ease-out both;
            }}
            @keyframes tt-in {{ from {{ opacity:0; transform:translateY(6px) scale(0.97); }} to {{ opacity:1; transform:translateY(0) scale(1); }} }}
            .tt-country {{
                font-family: 'Bebas Neue', sans-serif;
                font-size: 1.2rem; letter-spacing: 0.05em;
                color: #c9a84c; margin-bottom: 10px;
                padding-bottom: 8px;
                border-bottom: 1px solid rgba(201,168,76,0.15);
            }}
            .tt-row {{
                display: flex; justify-content: space-between;
                align-items: center; font-size: 0.75rem;
                margin-bottom: 5px; gap: 16px;
            }}
            .tt-label {{ color: rgba(216,208,192,0.45); font-weight: 400; }}
            .tt-val {{ font-weight: 600; font-family: 'DM Mono', monospace; font-size: 0.7rem; }}
            .tt-badge {{
                display: inline-block; padding: 1px 7px; border-radius: 4px;
                font-size: 0.62rem; font-family: 'DM Mono', monospace;
                letter-spacing: 1px; text-transform: uppercase;
            }}

            /* Overlays */
            .globe-overlay-tl {{
                position: absolute; top: 24px; left: 24px; z-index: 10; pointer-events: none;
            }}
            .globe-badge {{
                display: inline-flex; align-items: center; gap: 8px;
                font-family: 'DM Mono', monospace;
                font-size: 0.6rem; color: #10b981;
                text-transform: uppercase; letter-spacing: 2px;
                padding: 5px 12px;
                border: 1px solid rgba(16,185,129,0.2);
                border-radius: 100px; background: rgba(16,185,129,0.05);
                margin-bottom: 10px;
            }}
            .badge-dot {{
                width: 6px; height: 6px; background: #10b981; border-radius: 50%;
                box-shadow: 0 0 8px rgba(16,185,129,0.8);
                animation: blink 2s ease-in-out infinite;
            }}
            @keyframes blink {{ 0%,100%{{opacity:1;}} 50%{{opacity:0.3;}} }}
            .globe-title {{
                font-family: 'Bebas Neue', sans-serif;
                font-size: 1.6rem; letter-spacing: 0.06em; color: #f0e8d5;
                text-shadow: 0 2px 20px rgba(0,0,0,0.8);
            }}
            .globe-title span {{ color: #c9a84c; }}

            /* Legend */
            .globe-legend {{
                position: absolute; top: 24px; right: 24px; z-index: 10; pointer-events: none;
                background: rgba(4,6,16,0.75);
                border: 1px solid rgba(201,168,76,0.15);
                border-radius: 12px; padding: 12px 16px;
                backdrop-filter: blur(8px);
            }}
            .legend-title {{
                font-family: 'DM Mono', monospace;
                font-size: 0.52rem; color: rgba(201,168,76,0.35);
                text-transform: uppercase; letter-spacing: 2px; margin-bottom: 8px;
            }}
            .legend-item {{
                display: flex; align-items: center; gap: 8px;
                font-size: 0.7rem; color: rgba(216,208,192,0.6); margin-bottom: 5px;
            }}
            .legend-item:last-child {{ margin-bottom: 0; }}
            .ldot {{ width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }}

            /* Controls hint */
            .controls-hint {{
                position: absolute; bottom: 20px; left: 50%; transform: translateX(-50%);
                font-family: 'DM Mono', monospace;
                font-size: 0.55rem; color: rgba(216,208,192,0.2);
                text-transform: uppercase; letter-spacing: 2px;
                padding: 5px 14px;
                border: 1px solid rgba(255,255,255,0.05);
                border-radius: 100px; white-space: nowrap;
                pointer-events: none;
            }}

            /* Selected panel */
            #selected-panel {{
                position: absolute; bottom: 24px; right: 24px; z-index: 10;
                background: rgba(4,6,16,0.9); border: 1px solid rgba(201,168,76,0.25);
                border-radius: 14px; padding: 16px 20px; min-width: 220px;
                backdrop-filter: blur(12px);
                display: none;
                animation: tt-in 0.2s ease-out both;
            }}
            #selected-panel .sp-title {{
                font-family: 'Bebas Neue', sans-serif;
                font-size: 1.3rem; letter-spacing: 0.05em; color: #c9a84c; margin-bottom: 2px;
            }}
            #selected-panel .sp-sub {{
                font-family: 'DM Mono', monospace;
                font-size: 0.55rem; color: rgba(201,168,76,0.35);
                text-transform: uppercase; letter-spacing: 2px; margin-bottom: 12px;
            }}
            #selected-panel .sp-row {{
                display: flex; justify-content: space-between;
                font-size: 0.75rem; margin-bottom: 6px;
            }}
            #selected-panel .sp-label {{ color: rgba(216,208,192,0.4); }}
            #selected-panel .sp-val {{ font-family: 'DM Mono', monospace; font-size: 0.68rem; font-weight: 500; }}
        </style>
    </head>
    <body>
        <div id="globe-shell">
            <div id="canvas-container">
                <div id="tooltip"></div>
            </div>

            <div class="globe-overlay-tl">
                <div class="globe-badge"><span class="badge-dot"></span>Live Global Explorer</div>
                <div class="globe-title">3D Socio-Economic <span>Globe</span></div>
            </div>

            <div class="globe-legend">
                <div class="legend-title">Poverty Rate</div>
                <div class="legend-item"><span class="ldot" style="background:#10b981;box-shadow:0 0 6px rgba(16,185,129,0.6);"></span>Low · &lt;15%</div>
                <div class="legend-item"><span class="ldot" style="background:#c9a84c;box-shadow:0 0 6px rgba(201,168,76,0.6);"></span>Medium · 15–30%</div>
                <div class="legend-item"><span class="ldot" style="background:#f87171;box-shadow:0 0 6px rgba(248,113,113,0.6);"></span>High · &gt;30%</div>
            </div>

            <div class="controls-hint">Drag to Rotate · Click Markers for Details</div>

            <div id="selected-panel">
                <div class="sp-title" id="sp-name">—</div>
                <div class="sp-sub">Selected Country</div>
                <div class="sp-row"><span class="sp-label">Poverty Rate</span><span class="sp-val" id="sp-pov">—</span></div>
                <div class="sp-row"><span class="sp-label">GDP / Capita</span><span class="sp-val" id="sp-gdp">—</span></div>
                <div class="sp-row"><span class="sp-label">Unemployment</span><span class="sp-val" id="sp-unp">—</span></div>
                <div class="sp-row"><span class="sp-label">Gini Index</span><span class="sp-val" id="sp-gini">—</span></div>
                <div class="sp-row"><span class="sp-label">HDI Score</span><span class="sp-val" id="sp-hdi">—</span></div>
            </div>
        </div>

        <script>
        const data = {data_json};
        const container = document.getElementById('canvas-container');
        const tooltip   = document.getElementById('tooltip');
        const selPanel  = document.getElementById('selected-panel');

        // Scene
        const scene    = new THREE.Scene();
        const W = container.offsetWidth, H = 600;
        const camera   = new THREE.PerspectiveCamera(42, W/H, 0.1, 1000);
        const renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
        renderer.setSize(W, H);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        container.appendChild(renderer.domElement);

        camera.position.z = 2.6;

        // Lights
        scene.add(new THREE.AmbientLight(0x334455, 1.0));
        const sun = new THREE.DirectionalLight(0xfff0cc, 1.2);
        sun.position.set(5, 3, 5); scene.add(sun);
        const rim = new THREE.DirectionalLight(0xc9a84c, 0.3);
        rim.position.set(-4, -2, -3); scene.add(rim);

        // Globe group
        const globeGroup = new THREE.Group();
        scene.add(globeGroup);

        // Earth
        const texLoader = new THREE.TextureLoader();
        const earthMat = new THREE.MeshPhongMaterial({{
            map: texLoader.load('https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg'),
            bumpMap: texLoader.load('https://threejs.org/examples/textures/planets/earth_bump_2048.jpg'),
            bumpScale: 0.04,
            specularMap: texLoader.load('https://threejs.org/examples/textures/planets/earth_specular_2048.jpg'),
            specular: new THREE.Color(0x443300), shininess: 8
        }});
        globeGroup.add(new THREE.Mesh(new THREE.SphereGeometry(1, 64, 64), earthMat));

        // Atmosphere
        const atmMat = new THREE.MeshBasicMaterial({{
            color: 0x3366aa, transparent: true, opacity: 0.08, side: THREE.BackSide
        }});
        globeGroup.add(new THREE.Mesh(new THREE.SphereGeometry(1.025, 64, 64), atmMat));

        // Gold glow ring
        const ringGeo = new THREE.TorusGeometry(1.06, 0.002, 8, 200);
        const ringMat = new THREE.MeshBasicMaterial({{ color: 0xc9a84c, transparent: true, opacity: 0.15 }});
        const ring = new THREE.Mesh(ringGeo, ringMat);
        ring.rotation.x = Math.PI / 2;
        globeGroup.add(ring);

        // Stars
        const starVerts = [];
        for (let i = 0; i < 1200; i++) {{
            starVerts.push((Math.random()-0.5)*200, (Math.random()-0.5)*200, (Math.random()-0.5)*200);
        }}
        const starGeo = new THREE.BufferGeometry();
        starGeo.setAttribute('position', new THREE.Float32BufferAttribute(starVerts, 3));
        scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({{ color: 0xc9a84c, size: 0.12, transparent: true, opacity: 0.25 }})));

        // Markers
        const markerGeo = new THREE.SphereGeometry(0.016, 10, 10);
        const markers = [];

        data.forEach(country => {{
            let clr = 0x10b981;
            if (country.pov > 30) clr = 0xf87171;
            else if (country.pov > 15) clr = 0xc9a84c;

            const mat = new THREE.MeshBasicMaterial({{ color: clr }});
            const m = new THREE.Mesh(markerGeo, mat);
            const phi   = (90 - country.lat) * (Math.PI/180);
            const theta = (country.lon + 180) * (Math.PI/180);
            m.position.set(
                -(1.015 * Math.sin(phi) * Math.cos(theta)),
                1.015 * Math.cos(phi),
                1.015 * Math.sin(phi) * Math.sin(theta)
            );
            m.userData = country;
            globeGroup.add(m);
            markers.push(m);
        }});

        // Interaction
        let isDragging = false, prevX = 0, prevY = 0;
        const raycaster = new THREE.Raycaster();
        raycaster.params.Points.threshold = 0.02;
        const mouse = new THREE.Vector2();

        container.addEventListener('mousedown', e => {{ isDragging = true; prevX = e.offsetX; prevY = e.offsetY; }});
        window.addEventListener('mouseup', () => {{ isDragging = false; }});

        container.addEventListener('mousemove', e => {{
            if (isDragging) {{
                globeGroup.rotation.y += (e.offsetX - prevX) * 0.005;
                globeGroup.rotation.x += (e.offsetY - prevY) * 0.005;
                globeGroup.rotation.x = Math.max(-Math.PI/2.2, Math.min(Math.PI/2.2, globeGroup.rotation.x));
                prevX = e.offsetX; prevY = e.offsetY;
                tooltip.style.display = 'none';
                return;
            }}
            mouse.x = (e.offsetX / container.offsetWidth) * 2 - 1;
            mouse.y = -(e.offsetY / container.offsetHeight) * 2 + 1;
            raycaster.setFromCamera(mouse, camera);
            const hits = raycaster.intersectObjects(markers);
            if (hits.length > 0) {{
                const c = hits[0].object.userData;
                const povColor = c.pov > 30 ? '#f87171' : c.pov > 15 ? '#c9a84c' : '#10b981';
                tooltip.innerHTML = `
                    <div class="tt-country">${{c.n}}</div>
                    <div class="tt-row"><span class="tt-label">Poverty Rate</span><span class="tt-val" style="color:${{povColor}}">${{c.pov}}%</span></div>
                    <div class="tt-row"><span class="tt-label">GDP / Capita</span><span class="tt-val" style="color:#f0e8d5">$${{c.gdp.toLocaleString()}}</span></div>
                    <div class="tt-row"><span class="tt-label">Unemployment</span><span class="tt-val" style="color:#f0e8d5">${{c.unp}}%</span></div>
                    <div class="tt-row"><span class="tt-label">Gini Index</span><span class="tt-val" style="color:#a78bfa">${{c.gini}}</span></div>
                    <div class="tt-row"><span class="tt-label">HDI Score</span><span class="tt-val" style="color:#10b981">${{c.hdi}}</span></div>
                `;
                tooltip.style.display = 'block';
                const tx = Math.min(e.offsetX + 16, container.offsetWidth - 220);
                const ty = Math.max(e.offsetY - 20, 10);
                tooltip.style.left = tx + 'px';
                tooltip.style.top  = ty + 'px';
                container.style.cursor = 'pointer';
            }} else {{
                tooltip.style.display = 'none';
                container.style.cursor = isDragging ? 'grabbing' : 'grab';
            }}
        }});

        container.addEventListener('click', e => {{
            mouse.x = (e.offsetX / container.offsetWidth) * 2 - 1;
            mouse.y = -(e.offsetY / container.offsetHeight) * 2 + 1;
            raycaster.setFromCamera(mouse, camera);
            const hits = raycaster.intersectObjects(markers);
            if (hits.length > 0) {{
                const c = hits[0].object.userData;
                const povColor = c.pov > 30 ? '#f87171' : c.pov > 15 ? '#c9a84c' : '#10b981';
                document.getElementById('sp-name').textContent = c.n;
                document.getElementById('sp-pov').textContent  = c.pov + '%';
                document.getElementById('sp-pov').style.color  = povColor;
                document.getElementById('sp-gdp').textContent  = '$' + c.gdp.toLocaleString();
                document.getElementById('sp-unp').textContent  = c.unp + '%';
                document.getElementById('sp-gini').textContent = c.gini;
                document.getElementById('sp-hdi').textContent  = c.hdi;
                selPanel.style.display = 'block';
            }}
        }});

        // Animate
        function animate() {{
            requestAnimationFrame(animate);
            if (!isDragging) globeGroup.rotation.y += 0.0012;
            ring.rotation.z += 0.002;
            renderer.render(scene, camera);
        }}
        animate();

        window.addEventListener('resize', () => {{
            const W2 = container.offsetWidth;
            camera.aspect = W2 / H;
            camera.updateProjectionMatrix();
            renderer.setSize(W2, H);
        }});
        </script>
    </body>
    </html>
    """

    components.html(GLOBE_HTML, height=620, scrolling=False)

    # ── DASHBOARDS SECTION ──
    st.markdown("""
    <div class="dashboards-section">
        <div class="section-header">
            <div class="section-title">Analytical <span class="gold">Dashboards</span></div>
            <div class="section-count">03 Modules</div>
        </div>
        <div class="db-grid">
            <div class="db-card" style="--card-glow:rgba(167,139,250,0.05); --card-border:rgba(167,139,250,0.2); --card-icon-bg:rgba(167,139,250,0.06); --card-accent:#a78bfa; --card-glow-strong:rgba(167,139,250,0.3);">
                <span class="db-card-num">Module · 01</span>
                <div class="db-icon-wrap">⚖️</div>
                <div class="db-card-title" style="color:#a78bfa;">Income Inequality</div>
                <p class="db-card-desc">Tracking global wealth distribution, GDP growth, and historical Gini Index trends across 160+ nations.</p>
                <div class="db-card-footer">
                    <span class="db-stat">Gini · GDP · Wealth</span>
                    <div class="db-arrow" style="--card-accent:#a78bfa;">→</div>
                </div>
            </div>
            <div class="db-card" style="--card-glow:rgba(201,168,76,0.05); --card-border:rgba(201,168,76,0.2); --card-icon-bg:rgba(201,168,76,0.06); --card-accent:#c9a84c; --card-glow-strong:rgba(201,168,76,0.3);">
                <span class="db-card-num">Module · 02</span>
                <div class="db-icon-wrap">📊</div>
                <div class="db-card-title" style="color:#c9a84c;">Global Poverty</div>
                <p class="db-card-desc">Analysis of multidimensional poverty across regions and primary labor market impacts since 1970.</p>
                <div class="db-card-footer">
                    <span class="db-stat">Poverty · HDI · Regions</span>
                    <div class="db-arrow" style="--card-accent:#c9a84c;">→</div>
                </div>
            </div>
            <div class="db-card" style="--card-glow:rgba(16,185,129,0.05); --card-border:rgba(16,185,129,0.2); --card-icon-bg:rgba(16,185,129,0.06); --card-accent:#10b981; --card-glow-strong:rgba(16,185,129,0.3);">
                <span class="db-card-num">Module · 03</span>
                <div class="db-icon-wrap">🔍</div>
                <div class="db-card-title" style="color:#10b981;">Data Analyzer</div>
                <p class="db-card-desc">Deep dive into raw metrics, trend correlations, and regional comparisons with precision tooling.</p>
                <div class="db-card-footer">
                    <span class="db-stat">Trends · Correlations · Raw</span>
                    <div class="db-arrow" style="--card-accent:#10b981;">→</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── STREAMLIT BUTTONS ──
    st.markdown("<div style='padding: 0 4rem; position:relative; z-index:5;'>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="small")
    with col1:
        if st.button("⚖️  Open Income Inequality", key="btn_inequality", use_container_width=True):
            st.session_state.page = "dashboards"
            st.rerun()
    with col2:
        if st.button("📊  Open Global Poverty", key="btn_poverty", use_container_width=True):
            st.session_state.page = "dashboards"
            st.rerun()
    with col3:
        if st.button("🔍  Open Data Analyzer", key="btn_analyzer", use_container_width=True):
            st.session_state.page = "data_analyzer"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    # ── FOOTER ──
    st.markdown("""
    <div class="home-footer">
        <div class="footer-text">© 2026 DataSphere · Global Analytical Framework · All Rights Reserved</div>
        <div class="footer-status"><span class="footer-dot"></span>Systems Operational</div>
    </div>
    """, unsafe_allow_html=True)