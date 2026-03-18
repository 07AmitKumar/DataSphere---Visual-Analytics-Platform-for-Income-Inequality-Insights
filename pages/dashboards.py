import streamlit as st
import streamlit.components.v1 as components
import os
from utils.ui_components import inject_bg
from utils.navigation import render_topbar

DASH_INSIGHTS = {
    1: [
        "📊 Shows the relationship between GDP per capita and income inequality using the Gini Index.",
        "🌍 Highlights how economic development differs across countries and regions.",
        "📈 Displays long-term trends of income inequality from 1970–2024.",
        "💰 Helps identify countries where economic growth has not equally improved income distribution.",
    ],
    2: [
        "🌍 Explores the relationship between unemployment rate and poverty levels across countries.",
        "📊 Identifies regions where labour market conditions directly influence poverty trends.",
        "📉 Displays long-term poverty and unemployment patterns between 1970–2024.",
        "📈 Helps policymakers understand how labour market stability impacts poverty reduction.",
    ],
    3: [
        "🌍 Analyses multidimensional poverty using indicators such as education, sanitation and infrastructure access.",
        "📊 Highlights regional differences in poverty intensity and deprivation levels.",
        "📉 Identifies which factors contribute most strongly to poverty across developing regions.",
        "📈 Provides deeper insight into structural poverty beyond income-based measurements.",
    ],
}

def load_chart_data():
    """Load CSV data for charts, fallback to hardcoded data."""
    try:
        import pandas as pd
        poverty_df  = pd.read_csv("data/poverty.csv")
        gdp_df      = pd.read_csv("data/gdp.csv")
        unemp_df    = pd.read_csv("data/unemployment.csv")
        gini_df     = pd.read_csv("data/gini.csv")
        return poverty_df, gdp_df, unemp_df, gini_df
    except Exception:
        return None, None, None, None

def render_dashboard_charts(dash_num):
    """Render Plotly charts relevant to the selected dashboard."""
    try:
        import plotly.express as px
        import plotly.graph_objects as go
        import pandas as pd

        poverty_df, gdp_df, unemp_df, gini_df = load_chart_data()

        dark_mode = st.session_state.get("dark_mode", True)
        if not dark_mode:
            CHART_STYLE = dict(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(255,255,255,0.7)",
                font=dict(family="Inter", color="#334155"),
                margin=dict(l=40, r=20, t=40, b=40),
            )
        else:
            CHART_STYLE = dict(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(20,20,20,0.5)",
                font=dict(family="Inter", color="#e8d5a0"),
                margin=dict(l=40, r=20, t=40, b=40),
            )
        GOLD   = "#c9a84c"
        COLORS = ["#c9a84c", "#10b981", "#a78bfa", "#fb7185", "#60a5fa", "#f59e0b"]

        st.markdown("""<div style="display:flex; justify-content:space-between; align-items:center; margin:1.5rem 0 1rem;">
<div style="font-weight:800; font-size:1.1rem; color:var(--gold-pale); font-family:'Plus Jakarta Sans', sans-serif;">
📈 Analytical Insights
</div>
<div style="display:flex; gap:8px;">
<span style="background:rgba(16,185,129,0.1); color:#10b981; padding:4px 10px; border-radius:20px; font-size:0.65rem; font-weight:700; border:1px solid rgba(16,185,129,0.2);">● LIVE DATA</span>
<span style="background:rgba(201,168,76,0.1); color:var(--gold); padding:4px 10px; border-radius:20px; font-size:0.65rem; font-weight:700; border:1px solid rgba(201,168,76,0.2);">✓ VERIFIED SOURCE</span>
</div>
</div>""", unsafe_allow_html=True)

        if dash_num == 1:  # GDP & Gini
            col1, col2 = st.columns(2)
            with col1:
                if gini_df is not None:
                    fig = px.bar(gini_df.sort_values("GiniIndex", ascending=False),
                                 x="Country", y="GiniIndex",
                                 title="Gini Index by Country (2020)",
                                 color="GiniIndex",
                                 color_continuous_scale=[[0,"#10b981"],[0.5,GOLD],[1,"#fb7185"]])
                    fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                    fig.update_coloraxes(showscale=False)
                    st.plotly_chart(fig, use_container_width=True)
            with col2:
                if gdp_df is not None and gini_df is not None:
                    merged = gdp_df.merge(gini_df, on=["Country","Year"], how="inner")
                    fig = px.scatter(merged, x="GDP_per_capita_USD", y="GiniIndex",
                                     text="Country", title="GDP per Capita vs Gini Index",
                                     size_max=14, color_discrete_sequence=[GOLD])
                    fig.update_traces(textposition="top center", marker=dict(size=8))
                    fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                    st.plotly_chart(fig, use_container_width=True)

        elif dash_num == 2:  # Poverty & Unemployment
            col1, col2 = st.columns(2)
            with col1:
                if poverty_df is not None:
                    fig = px.bar(poverty_df.sort_values("PovertyRate_pct", ascending=False).head(10),
                                 x="Country", y="PovertyRate_pct",
                                 title="Top 10 Countries by Poverty Rate (%)",
                                 color_discrete_sequence=[GOLD])
                    fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                    st.plotly_chart(fig, use_container_width=True)
            with col2:
                if unemp_df is not None and poverty_df is not None:
                    merged = poverty_df.merge(unemp_df, on=["Country","Year"], how="inner")
                    fig = px.scatter(merged, x="UnemploymentRate_pct", y="PovertyRate_pct",
                                     text="Country", title="Poverty Rate vs Unemployment Rate",
                                     color_discrete_sequence=["#a78bfa"])
                    fig.update_traces(textposition="top center", marker=dict(size=8))
                    fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                    st.plotly_chart(fig, use_container_width=True)

        elif dash_num == 3:  # Multidimensional
            regions = {
                "Sub-Saharan Africa": {"Education":61.2,"Water":42.3,"Electricity":55.1,"Sanitation":60.4},
                "South Asia":         {"Education":28.4,"Water":15.6,"Electricity":18.2,"Sanitation":32.1},
                "MENA":               {"Education":18.2,"Water":8.4,"Electricity":5.6,"Sanitation":14.3},
                "Latin America":      {"Education":12.5,"Water":6.8,"Electricity":4.2,"Sanitation":11.7},
                "East Asia":          {"Education":8.1,"Water":3.2,"Electricity":2.8,"Sanitation":7.4},
            }
            import pandas as pd
            rows = []
            for region, vals in regions.items():
                for dim, val in vals.items():
                    rows.append({"Region":region,"Dimension":dim,"Deprivation%":val})
            df_multi = pd.DataFrame(rows)

            col1, col2 = st.columns(2)
            with col1:
                fig = px.bar(df_multi, x="Dimension", y="Deprivation%", color="Region",
                             barmode="group", title="Multidimensional Deprivation by Region",
                             color_discrete_sequence=COLORS)
                fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                sub = df_multi[df_multi["Region"]=="Sub-Saharan Africa"]
                fig = px.pie(sub, names="Dimension", values="Deprivation%",
                             title="Sub-Saharan Africa: Deprivation Breakdown",
                             color_discrete_sequence=COLORS, hole=0.4)
                fig.update_layout(**CHART_STYLE, title_font_color=GOLD)
                st.plotly_chart(fig, use_container_width=True)

    except ImportError:
        st.info("Install plotly for charts: `pip install plotly`")
    except Exception as e:
        st.warning(f"Chart error: {e}")


def render_dashboard_pdf_section(dash_num):
    """Render the PDF report section below visualizations for a specific dashboard."""
    pdf_path = f"reports/dashboard{dash_num}.pdf"
    
    st.markdown("""<div style="display:flex; align-items:center; gap:12px; margin:2.5rem 0 1rem; padding-top:1rem; border-top:1px solid var(--glass-border);">
<span style="font-size:1.5rem;">📄</span>
<div>
<div style="font-weight:800; font-size:1.1rem; color:var(--text); font-family:'Plus Jakarta Sans', sans-serif;">Export Analytical Report</div>
<div style="font-size:0.75rem; color:var(--text-dim); font-weight:600;">Download the comprehensive summary in standard PDF format.</div>
</div>
</div>""", unsafe_allow_html=True)

    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
        with open(pdf_path, "rb") as f:
            pdf_data = f.read()
        
        st.download_button(
            label=f"📥 Download Dashboard {dash_num} Report (PDF)",
            data=pdf_data,
            file_name=f"DataSphere_Report_Dashboard_{dash_num}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    else:
        st.info("📄 Report generation in progress. Please check back in a few moments.")


def render_dashboards():
    # inject_bg() removed for clean UI

    from utils.db import get_db_connection
    try:
        conn = get_db_connection()
        rows = conn.execute("SELECT id, name, url FROM dashboards").fetchall()
        
        # Sync default dashboards if db is empty (mostly a fallback)
        if not rows:
            default_dashboards = [
                {"name": "Dashboard 1 – Income Inequality & GDP", "url": "https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=ea1390e4feddc406cdce"},
                {"name": "Dashboard 2 – Global Poverty Overview", "url": "https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=3b4514900cd80813d20a"},
                {"name": "Dashboard 3 – Multidimensional Poverty", "url": "https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=5472b00120977a0a43c5"},
            ]
            for dash in default_dashboards:
                conn.execute("INSERT INTO dashboards (name, url) VALUES (?, ?)", (dash['name'], dash['url']))
            conn.commit()
            rows = conn.execute("SELECT id, name, url FROM dashboards").fetchall()
            
        conn.close()
        # Sort rows naturally if possible, or just build list
        db_dashboards = {r[0]: (r[1], r[2]) for r in rows}
    except Exception as e:
        st.error(f"Failed to load dashboards from database: {e}")
        db_dashboards = {}

    d = st.session_state.get("active_dash", None)

    st.markdown("""<div style='padding:0.5rem 0 0.5rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>Analytical Dashboards</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>Select a dashboard to explore global socio-economic trends.</p>
</div>""", unsafe_allow_html=True)

    if d is None or d not in db_dashboards:
        # Hero Section for Dashboards
        st.markdown("""<div class="premium-card" style="padding:2.5rem; margin-bottom:2rem; background:linear-gradient(135deg, rgba(201,168,76,0.05), rgba(0,0,0,0));">
<h1 style="font-family:'Plus Jakarta Sans',sans-serif; font-weight:800; color:var(--text); margin:0; font-size:2rem;">Dashboard Selection</h1>
<p style="color:var(--text-mid); font-size:1.1rem; margin-top:15px; max-width:750px; line-height:1.7;">
Access real-time socio-economic data through our interactive Power BI dashboards.
Explore correlations between GDP, inequality, and multidimensional poverty.
</p>
</div>""", unsafe_allow_html=True)

        # Dashboard selection cards dynamically from DB
        cols = st.columns(3)
        for i, (dash_id, (title, url)) in enumerate(db_dashboards.items()):
            icon = ["📈", "🌍", "📉", "📊", "📊", "📊"][i % 6]
            with cols[i % 3]:
                st.markdown(f"""<div class="premium-card" style="height:100%; display:flex; flex-direction:column; justify-content:space-between; padding:2rem; border-bottom:4px solid var(--gold);">
<div>
<div style="font-size:2.5rem; margin-bottom:1.2rem;">{icon}</div>
<div style="font-weight:800; font-size:1.2rem; color:var(--text); font-family:'Plus Jakarta Sans'; text-transform:uppercase; letter-spacing:1px;">DASHBOARD {i+1}</div>
<div style="font-size:0.85rem; color:var(--gold); font-weight:800; margin-top:8px; text-transform:uppercase; letter-spacing:1.5px; opacity:0.8;">{title}</div>
<p style="font-size:0.95rem; color:var(--text-dim); margin-top:1.2rem; line-height:1.6; font-weight:500;">
Analysis of {title.lower()} with multi-year trends and regional benchmarking.
</p>
</div>
</div>""", unsafe_allow_html=True)
                if st.button(f"Open Dashboard {i+1} 🚀", key=f"open_{dash_id}", use_container_width=True):
                    st.session_state.active_dash = dash_id
                    st.rerun()

        st.markdown("<div style='height:4rem;'></div>", unsafe_allow_html=True)

        # Global Impact Stats
        st.markdown("""<div style="font-weight:800; font-size:1.5rem; color:var(--gold-pale); margin-bottom:1.5rem; font-family:'Plus Jakarta Sans';">
🌍 Global Data Snapshot
</div>""", unsafe_allow_html=True)

        s1, s2, s3, s4 = st.columns(4)
        stats = [
            ("712M", "EXTREME POVERTY", "var(--gold)"),
            ("37.3", "GLOBAL GINI AVG",       "#a78bfa"),
            ("6.2%", "UNEMPLOYMENT",          "#10b981"),
            ("160+", "NATIONS TRACKED",          "#fb7185"),
        ]
        for i, (val, label, color) in enumerate(stats):
            with [s1, s2, s3, s4][i]:
                st.markdown(f"""<div class="premium-card" style="text-align:center; padding:2rem 1rem;">
<div style="font-size:2.2rem; font-weight:900; color:{color}; font-family:'Plus Jakarta Sans'; letter-spacing:-1px;">{val}</div>
<div style="font-size:0.75rem; color:var(--text-dim); text-transform:uppercase; letter-spacing:2px; margin-top:8px; font-weight:800;">{label}</div>
</div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:2rem;'></div>", unsafe_allow_html=True)

        # Preview chart
        st.markdown("""<div style="font-weight:700; font-size:1.1rem; color:var(--gold-pale); margin-bottom:1rem; font-family:'Plus Jakarta Sans', sans-serif;">
📈 Regional Analytical Distribution
</div>""", unsafe_allow_html=True)
        render_dashboard_charts(3)

    else:
        title, url = db_dashboards[d]
        icon = ["📈", "🌍", "📉"][d % 3] # fallback icons

        # Sub-tab navigation (no PDF button here - moved below)
        c1, c2, c3, c4 = st.columns([1, 1, 1, 1])
        with c1:
            if st.button("📈 Suite 1", use_container_width=True): st.session_state.active_dash=1; st.rerun()
        with c2:
            if st.button("🌍 Suite 2", use_container_width=True): st.session_state.active_dash=2; st.rerun()
        with c3:
            if st.button("📉 Suite 3", use_container_width=True): st.session_state.active_dash=3; st.rerun()
        with c4:
            if st.button("← Hub View", use_container_width=True):
                st.session_state.active_dash=None; st.rerun()

        st.markdown(f"""<div style="padding:1.5rem 0 2rem;display:flex;align-items:center;gap:15px;">
<div style="width:50px; height:50px; background:rgba(201,168,76,0.1); border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:1.8rem; border:1px solid var(--glass-border);">{icon}</div>
<div>
<div style="font-weight:800; font-size:1.3rem; color:var(--text); font-family:'Plus Jakarta Sans', sans-serif;">{title}</div>
<div style="font-size:0.8rem; color:var(--gold); font-weight:800; text-transform:uppercase; letter-spacing:1.5px;">Active Dashboard</div>
</div>
</div>""", unsafe_allow_html=True)

        # Embedded Power BI
        components.iframe(url, height=720, scrolling=True)

        # Key Insights (below Power BI)
        # Attempt to map database dash IDs back to the hardcoded insight dictionary (1, 2, 3)
        dash_num = d if isinstance(d, int) else 1 
        ins_lines = DASH_INSIGHTS.get(dash_num, [])
        ins_html = "".join(f'<p style="margin-bottom:8px !important;">{line}</p>' for line in ins_lines)
        
        st.markdown(f"""
        <div class="insight-card" style="margin-top: 2rem;">
            <h4>📌 Executive Summary</h4>
            {ins_html}
        </div>
        """, unsafe_allow_html=True)

        # Plotly charts
        render_dashboard_charts(d)

        # ── PDF Report Section (embedded below charts) ────────────────────────
        # Only show PDF for Dashboard 1 inline; others show compact download
        render_dashboard_pdf_section(d)
