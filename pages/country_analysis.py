import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.ui_components import inject_custom_css, inject_bg
from utils.navigation import go as nav_go

def render_country_analysis():
    # ── Foundational Premium UI ──
    inject_custom_css()
    inject_bg()
    
    # Tracking State
    selected = st.session_state.get("selected_country", "South Africa")
    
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
        
        .hero-title { font-size: 2.5rem; font-weight: 800; margin: 0; color: var(--gold); }
        .hero-subtitle { opacity:0.8; font-weight:600; font-size: 1.1rem; color: var(--text-mid); }
        
        /* Custom Card Elements - Glassmorphism */
        [data-testid="stMetric"] {
            background: rgba(20, 20, 20, 0.6) !important;
            backdrop-filter: blur(12px) !important;
            border-radius: 20px !important;
            padding: 1.5rem !important;
            border: 1px solid var(--glass-border) !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3) !important;
        }
        [data-testid="stMetric"] label { color: var(--text-dim) !important; font-weight: 700 !important; text-transform: uppercase; letter-spacing: 1px; font-size: 0.75rem !important; }
        [data-testid="stMetric"] div[data-testid="stMetricValue"] { color: var(--gold) !important; font-weight: 800 !important; }
        
        .premium-card {
            background: rgba(26, 26, 26, 0.7);
            backdrop-filter: blur(10px);
            border-radius: 24px;
            padding: 2.5rem;
            border: 1px solid var(--glass-border);
            box-shadow: 0 15px 35px rgba(0,0,0,0.4);
            margin-bottom: 2rem;
        }
        .premium-card h3 { color: var(--gold-pale); font-family: 'Space Grotesk', sans-serif; font-weight: 700; }
        
        .insight-card {
            background: rgba(201, 168, 76, 0.04);
            border-radius: 16px;
            padding: 1.8rem;
            border: 1px solid rgba(201, 168, 76, 0.12);
            border-left: 4px solid var(--gold);
            margin-bottom: 1.5rem;
            transition: transform 0.3s ease;
        }
        .insight-card:hover { transform: translateY(-3px); background: rgba(201, 168, 76, 0.08); }
        .insight-card h4 { color: var(--gold); margin-bottom: 0.5rem; font-weight: 700; font-size: 1.1rem; }
        .insight-card p { color: var(--text-mid) !important; }
        </style>
        """, unsafe_allow_html=True)

    # ── Professional Debugging Bridge ──
    import streamlit.components.v1 as components
    components.html(f"""
    <script>
        const params = new URLSearchParams(window.parent.location.search);
        const country = params.get("country");
        console.log("Country Analysis Lab — Selection:", "{selected}");
        console.log("Raw URL Country Param:", country);
    </script>
    """, height=0)

    # Optional: Display a small notification if internal mapping failed
    if selected not in country_db and "selected_country" in st.session_state:
        st.toast(f"Loading analysis for: {selected}...", icon="🔄")

    # ─── 1. PREMIUM HEADER SECTION ───
    st.markdown(f"""
        <div class="premium-header">
            <div>
                <h1 class="hero-title">{selected or "Select a Country"}</h1>
                <p class="hero-subtitle"><i class="fas fa-map-marker-alt" style="color:#22d3ee"></i> Regional Analytical Hub</p>
            </div>
            <div id="btn-anchor"></div>
        </div>
    """, unsafe_allow_html=True)
    
    # Custom Back Button placement
    col_back_1, col_back_2 = st.columns([8, 2])
    with col_back_2:
        if st.button("← Back to Global Map", key="lab_back_btn", use_container_width=True):
            if "selected_country" in st.session_state:
                del st.session_state.selected_country
            nav_go("explore_map")

    # ─── DATA ENGINE (Sync with HTML reference) ───
    country_db = {
        "South Africa": {
            "region": "Sub-Saharan Africa", "gdp": 6994, "pop": "59.3M", "income": 4250,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [67.4, 66.8, 66.0, 65.0, 64.3, 63.8, 63.4, 63.2, 63.0],
            "pov_trend": [23.5, 22.8, 22.0, 21.2, 20.5, 19.8, 19.3, 19.0, 18.9],
            "income_dist": [15, 20, 25, 22, 18],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [63.0, 62.7, 62.3, 62.0, 61.5, 61.2],
            "insights": [
                {"title": "High Inequality Alert", "icon": "⚠️", "text": "South Africa has one of the highest Gini coefficients globally at 63.0. The top 10% controls approximately 65% of national wealth."},
                {"title": "Trend Analysis", "icon": "📈", "text": "Poverty declined slightly from 21.2% in 2016 to 18.9% in 2025, but progress remains slower than regional averages."},
                {"title": "Key Drivers", "icon": "⚙️", "text": "Structural issues including legacy of apartheid and skills mismatch in a 32.5% unemployment market."},
                {"title": "Predictive Outlook", "icon": "🤖", "text": "AI models project a marginal decrease to 61.5 by 2030 assuming targeted social protection interventions."}
            ]
        },
        "Brazil": {
            "region": "Latin America", "gdp": 8897, "pop": "212.6M", "income": 6200,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [58.9, 57.8, 56.7, 55.5, 54.8, 54.2, 53.8, 53.6, 53.4],
            "pov_trend": [12.5, 11.8, 10.9, 10.2, 9.5, 9.0, 8.7, 8.6, 8.5],
            "income_dist": [12, 18, 28, 25, 17],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [53.4, 52.8, 52.2, 51.5, 51.0, 50.8],
            "insights": [
                {"title": "Regional Shifts", "icon": "🌎", "text": "Brazil has seen significant inequality reduction over the last decade due to massive transfer programs."},
                {"title": "Poverty Reduction", "icon": "📊", "text": "Poverty rate dropped from 12.5% to 8.5%, showcasing effective agricultural wealth distribution."},
                {"title": "Economic Pulse", "icon": "🔥", "text": "Medium inequality detected (Gini 53.4). Focus remains on educational parity in northern rural zones."}
            ]
        },
        "India": {
            "region": "South Asia", "gdp": 2100, "pop": "1380M", "income": 1800,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [38.9, 38.2, 37.5, 37.0, 36.5, 36.2, 35.9, 35.8, 35.7],
            "pov_trend": [28.5, 26.8, 24.9, 23.2, 22.0, 21.5, 21.3, 21.2, 21.2],
            "income_dist": [18, 24, 28, 20, 10],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [35.7, 35.3, 34.9, 34.5, 34.0, 33.8],
            "insights": [
                {"title": "Digital Parity", "icon": "📱", "text": "Fintech penetration is narrowing the financial access gap between urban and rural populations."},
                {"title": "Middle Class Growth", "icon": "📈", "text": "The massive shift from Bottom 20% to the 40-60% bracket is driving consumer market expansion."},
                {"title": "Infrastructure Impact", "icon": "🏗️", "text": "Improved regional connectivity is reducing cost of living disparities across major state corridors."}
            ]
        },
        "United States": {
            "region": "North America", "gdp": 65297, "pop": "331M", "income": 52000,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [40.5, 40.8, 41.0, 41.2, 41.3, 41.4, 41.4, 41.4, 41.4],
            "pov_trend": [13.2, 12.8, 12.3, 11.9, 11.6, 11.5, 11.4, 11.4, 11.4],
            "income_dist": [10, 16, 24, 28, 22],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [41.4, 41.5, 41.5, 41.6, 41.6, 41.7],
            "insights": [
                {"title": "Post-Pandemic Gap", "icon": "🏦", "text": "Asset inflation has widened the wealth gap between equity owners and wage earners."},
                {"title": "Metric Stability", "icon": "⚖️", "text": "Gini index remains flat at 41.4, but real purchasing power for the bottom quartile is under pressure."},
                {"title": "Forecast Trend", "icon": "🔮", "text": "AI predicts a slight tightening of the labor market which may marginally improve median benchmarks."}
            ]
        },
        "China": {
            "region": "East Asia", "gdp": 12500, "pop": "1439M", "income": 8500,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [42.1, 41.5, 40.8, 40.0, 39.2, 38.8, 38.6, 38.5, 38.5],
            "pov_trend": [10.2, 8.5, 5.2, 2.1, 0.9, 0.6, 0.6, 0.6, 0.6],
            "income_dist": [14, 20, 26, 22, 18],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [38.5, 38.2, 37.9, 37.5, 37.2, 37.0], 
            "insights": [
                {"title": "Common Prosperity", "icon": "🐼", "text": "Aggressive policy shifts toward income redistribution are showing in the declining Gini trend."},
                {"title": "Poverty Eradication", "icon": "⭐", "text": "Rural-to-urban migration and massive infrastructure spend have pulled poverty to record lows (0.6%)."},
                {"title": "Demographic Shift", "icon": "👥", "text": "Aging population may increase social security budgets, impacting future fiscal redistribution."}
            ]
        },
        "Mexico": {
            "region": "Latin America", "gdp": 10100, "pop": "128.9M", "income": 5800,
            "gini_years": ['2010', '2012', '2014', '2016', '2018', '2020', '2022', '2024', '2025'],
            "gini_trend": [48.5, 47.9, 47.1, 46.5, 46.0, 45.4, 45.3, 45.4, 45.4],
            "pov_trend": [15.2, 14.5, 12.1, 10.5, 9.8, 8.5, 8.1, 7.9, 7.8],
            "income_dist": [12, 18, 28, 25, 17],
            "prediction_years": ['2025', '2026', '2027', '2028', '2029', '2030'],
            "prediction": [45.4, 45.1, 44.8, 44.2, 43.9, 43.5], 
            "insights": [
                {"title": "Trade Integration", "icon": "🇲🇽", "text": "Proximity to North American markets is stabilizing manufacturing wages for the middle income tier."},
                {"title": "Informal Economy", "icon": "🏙️", "text": "High levels of informal labor (55%) continue to challenge structured income redistribution programs."},
                {"title": "Regional Disparity", "icon": "🗺️", "text": "Significant wealth gap between the industrialized North and the more agricultural Southern states."}
            ]
        }
    }
    
    data = country_db.get(selected, country_db["South Africa"])

    # ─── 2. CORE METRICS GRID ───
    st.markdown('<div style="padding: 0 5%;">', unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    
    m1.metric("GDP per Capita", f"${data.get('gdp', 0):,}", "-2.3% vs LY")
    m2.metric("Population", str(data.get('pop', '0')), "+1.2% CAGR")
    m3.metric("Median Income", f"${data.get('income', 0):,}", "-1.8% vs LY")
    st.markdown('</div>', unsafe_allow_html=True)

    # ─── 3. INTERACTIVE VISUALIZATION DOCK ───
    st.markdown('<div style="padding: 2rem 5%;">', unsafe_allow_html=True)
    
    row1_c1, row1_c2 = st.columns(2)
    
    # Gini Trend Chart
    with row1_c1:
        st.markdown('<div class="premium-card"><h3 style="margin-bottom:1.5rem">Gini Index Trend</h3>', unsafe_allow_html=True)
        fig_gini = px.line(x=data.get('gini_years', []), y=data.get('gini_trend', []), markers=True)
        fig_gini.update_traces(line_color='#7c3aed', line_width=4, fill='tozeroy', fillcolor='rgba(124, 58, 237, 0.05)')
        fig_gini.update_layout(height=300, margin=dict(t=10,b=10), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_gini, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Poverty Rate Chart
    with row1_c2:
        st.markdown('<div class="premium-card"><h3 style="margin-bottom:1.5rem">Poverty Rate Trend (%)</h3>', unsafe_allow_html=True)
        fig_pov = px.line(x=data.get('gini_years', []), y=data.get('pov_trend', []), markers=True)
        fig_pov.update_traces(line_color='#06b6d4', line_width=4, fill='tozeroy', fillcolor='rgba(6, 182, 212, 0.05)')
        fig_pov.update_layout(height=300, margin=dict(t=10,b=10), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_pov, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    row2_c1, row2_c2 = st.columns(2)

    # Income Distribution (Bar Chart)
    with row2_c1:
        st.markdown('<div class="premium-card"><h3 style="margin-bottom:1.5rem">Income Distribution</h3>', unsafe_allow_html=True)
        dist_labels = ['Bottom 20%', '20-40%', '40-60%', '60-80%', 'Top 20%']
        fig_dist = px.bar(
            x=dist_labels, y=data.get('income_dist', [0,0,0,0,0]),
            color=dist_labels,
            color_discrete_map={
                'Bottom 20%': '#10b981', '20-40%': '#22d3ee', '40-60%': '#fbbf24', '60-80%': '#f97316', 'Top 20%': '#ef4444'
            }
        )
        fig_dist.update_layout(height=300, showlegend=False, margin=dict(t=10,b=10), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_dist, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Future Prediction (Forecasting Chart)
    with row2_c2:
        st.markdown('<div class="premium-card"><h3 style="margin-bottom:1.5rem">AI Future Prediction (Gini)</h3>', unsafe_allow_html=True)
        fig_pred = px.line(x=data.get('prediction_years', []), y=data.get('prediction', []), markers=True)
        fig_pred.update_traces(line=dict(color='#f97316', width=4, dash='dash'), fill='tozeroy', fillcolor='rgba(249, 115, 22, 0.05)')
        fig_pred.update_layout(height=300, margin=dict(t=10,b=10), plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_pred, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ─── 4. AI-GENERATED INSIGHTS SECTION ───
    st.markdown('<div class="premium-card" style="border-left: 6px solid #7c3aed">', unsafe_allow_html=True)
    st.subheader("🧠 AI-Generated Analytical Insights")
    ins_c1, ins_c2 = st.columns(2)
    
    insights_list = data.get('insights', [])
    if isinstance(insights_list, list):
        for i, ins in enumerate(insights_list):
            if isinstance(ins, dict):
                target_col = ins_c1 if (i % 2 == 0) else ins_c2
                with target_col:
                    st.markdown(f"""
                        <div class="insight-card">
                            <h4>{ins.get('icon', '')} {ins.get('title', '')}</h4>
                            <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">{ins.get('text', '')}</p>
                        </div>
                    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ─── 5. NATIVE BENCHMARKING TOOL ───
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.subheader("⚖️ Benchmarking & Correlation Tool")
    st.info("Compare selection against major regional peers.")
    
    b_col1, b_col2 = st.columns([1, 2])
    comp_country = b_col1.selectbox("Select Benchmark Target", [c for c in country_db.keys() if c != selected], key="bench_select")
    
    if comp_country:
        comp_data = country_db[comp_country]
        
        # Robust type extraction for current country
        gini_now = data.get('gini_trend', [0.0])
        pov_now = data.get('pov_trend', [0.0])
        cur_gini = float(gini_now[-1]) if isinstance(gini_now, list) and gini_now else 0.0
        cur_pov = float(pov_now[-1]) if isinstance(pov_now, list) and pov_now else 0.0
        cur_gdp = float(data.get('gdp', 0)) / 100
        
        # Robust type extraction for comparison country
        gini_bench = comp_data.get('gini_trend', [0.0])
        pov_bench = comp_data.get('pov_trend', [0.0])
        bench_gini = float(gini_bench[-1]) if isinstance(gini_bench, list) and gini_bench else 0.0
        bench_pov = float(pov_bench[-1]) if isinstance(pov_bench, list) and pov_bench else 0.0
        bench_gdp = float(comp_data.get('gdp', 0)) / 100

        fig_bench = go.Figure(data=[
            go.Bar(name=selected, x=['Gini', 'Poverty %', 'GDP (/100)'], y=[cur_gini, cur_pov, cur_gdp], marker_color='#7c3aed'),
            go.Bar(name=comp_country, x=['Gini', 'Poverty %', 'GDP (/100)'], y=[bench_gini, bench_pov, bench_gdp], marker_color='#cbd5e1')
        ])
        fig_bench.update_layout(barmode='group', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        b_col2.plotly_chart(fig_bench, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
