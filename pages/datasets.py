import streamlit as st
import io
import os
from utils.ui_components import inject_bg
from utils.navigation import render_topbar

# All dataset definitions
DATASETS = [
    {
        "name":    "Full Cleaned Poverty Dataset",
        "icon":    "📊",
        "desc":    "Complete cleaned dataset used across all 3 dashboards — includes GDP, Gini index, poverty rates, unemployment and multidimensional indicators for 160+ countries (1970–2024).",
        "file":    "Cleaned_Dataset.xlsx",
        "csv_alt": "data/poverty.csv",
        "csv_name":"poverty_full_dataset.csv",
        "is_xlsx": True,
    },
    {
        "name":    "Poverty Rates (Global)",
        "icon":    "🌍",
        "desc":    "Poverty headcount ratios and poverty gaps for 160+ countries from 1970–2024. Featured in 'Global Poverty & Labor Market Insights'.",
        "file":    "data/poverty.csv",
        "csv_name":"poverty.csv",
        "is_xlsx": False,
    },
    {
        "name":    "GDP per Capita",
        "icon":    "💰",
        "desc":    "GDP per capita (current USD) and GDP growth rates. Country-level data over 50+ years. Featured in 'Global Income Inequality & Economic Development Overview'.",
        "file":    "data/gdp.csv",
        "csv_name":"gdp.csv",
        "is_xlsx": False,
    },
    {
        "name":    "Multidimensional Poverty",
        "icon":    "📉",
        "desc":    "Complex indicators for health, education, and standard of living (including cooking fuel, sanitation, drinking water, electricity, housing and assets). Featured in 'Multidimensional Poverty Deep Dive'.",
        "file":    "data/multi_poverty.csv",
        "csv_name":"unemployment.csv",
        "is_xlsx": False,
    },
    {
        "name":    "Unemployment Rates",
        "icon":    "📉",
        "desc":    "National unemployment rates across 160+ countries — annual figures 1991–2024. Used in Dashboard 2.",
        "file":    "data/unemployment.csv",
        "csv_name":"unemployment.csv",
        "is_xlsx": False,
    },
    {
        "name":    "Gini Index (Inequality)",
        "icon":    "⚖️",
        "desc":    "Gini coefficient — income inequality measure for countries from 1960–2024. Used in 'Global Income Inequality & Economic Development Overview'.",
        "file":    "data/gini.csv",
        "csv_name":"gini.csv",
        "is_xlsx": False,
    },
]

def render_datasets():
    # inject_bg() removed for clean UI

    # Search Section (Premium Glass)
    st.markdown("""<div class="premium-card" style="padding: 3.5rem 2.5rem; text-align: center;">
<h1 style="color:var(--gold); font-family:'Plus Jakarta Sans'; font-weight:800; margin-bottom:0.8rem; font-size:2.8rem;">Discover Open Data</h1>
<p style="color:var(--text-dim); margin-bottom:2.5rem; font-size:1.2rem; max-width:700px; margin-left:auto; margin-right:auto;">Explore, analyze and download global socio-economic data from the world's most trusted sources.</p>
<div style="display:flex; justify-content:center; gap:0.8rem; flex-wrap:wrap;">
<div style="background:rgba(201,168,76,0.1); border:1px solid var(--gold-dim); border-radius:30px; padding:0.4rem 1.2rem; color:var(--gold); font-size:0.85rem; font-weight:700;">#Poverty</div>
<div style="background:rgba(201,168,76,0.1); border:1px solid var(--gold-dim); border-radius:30px; padding:0.4rem 1.2rem; color:var(--gold); font-size:0.85rem; font-weight:700;">#GDP</div>
<div style="background:rgba(201,168,76,0.1); border:1px solid var(--gold-dim); border-radius:30px; padding:0.4rem 1.2rem; color:var(--gold); font-size:0.85rem; font-weight:700;">#Inequality</div>
<div style="background:rgba(201,168,76,0.1); border:1px solid var(--gold-dim); border-radius:30px; padding:0.4rem 1.2rem; color:var(--gold); font-size:0.85rem; font-weight:700;">#Employment</div>
</div>
</div>""", unsafe_allow_html=True)

    # Statistics Section (Refined)
    cols_stat = st.columns(4)
    stat_data = [
        {"val": "160+", "label": "Countries", "color": "var(--gold)"},
        {"val": "54", "label": "Years", "color": "#a78bfa"},
        {"val": "1.2K+", "label": "Downloads", "color": "var(--emerald)"},
        {"val": "4", "label": "Active APIs", "color": "#22d3ee"}
    ]
    for i, s in enumerate(stat_data):
        with cols_stat[i]:
            st.markdown(f"""
                <div style="background:rgba(30,30,30,0.4); border:1px solid var(--glass-border); border-radius:20px; padding:1.5rem; text-align:center; backdrop-filter:blur(10px);">
                    <div style="color:{s['color']}; font-size:1.8rem; font-weight:800;">{s['val']}</div>
                    <div style="color:var(--text-dim); text-transform:uppercase; letter-spacing:1px; font-weight:700; font-size:0.65rem;">{s['label']}</div>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:2.5rem;'></div>", unsafe_allow_html=True)

    # Real Streamlit Search Input
    search_query = st.text_input("Search bar", placeholder="Search datasets (e.g. poverty, gdp)...", label_visibility="collapsed")
    
    st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)

    filtered = [ds for ds in DATASETS if search_query.lower() in str(ds["name"]).lower() or search_query.lower() in str(ds["desc"]).lower()]

    if not filtered:
        st.info("No datasets match your search. Try 'poverty' or 'gdp'.")
        return

    # Dataset Grid
    for ds in filtered:
        with st.container():
            st.markdown(f"""
                <div class="insight-card" style="background:rgba(255,255,255,0.02); margin-bottom:1rem;">
                    <div style="display:flex; align-items:center; gap:1rem; margin-bottom:0.8rem;">
                        <span style="font-size:1.5rem;">{ds['icon']}</span>
                        <h4 style="margin:0; color:var(--gold-pale);">{ds['name']}</h4>
                    </div>
                    <p style="color:var(--text-mid); margin-bottom:1.5rem !important;">{ds['desc']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            btn_cols = st.columns([1, 1, 3])
            
            if ds.get("is_xlsx"):
                with btn_cols[0]:
                    if os.path.exists(ds["file"]):
                        with open(ds["file"], "rb") as f:
                            st.download_button("📊 XLSX", data=f.read(), file_name=ds["file"], mime="application/vnd.ms-excel", use_container_width=True, key=f"dl_xlsx_{ds['name']}")
                with btn_cols[1]:
                    alt = ds.get("csv_alt", "")
                    if os.path.exists(alt):
                        with open(alt, "rb") as f:
                            st.download_button("📄 CSV", data=f.read(), file_name=ds["csv_name"], mime="text/csv", use_container_width=True, key=f"dl_csv_alt_{ds['name']}")
            else:
                with btn_cols[0]:
                    if os.path.exists(ds["file"]):
                        with open(ds["file"], "rb") as f:
                            st.download_button("📄 CSV", data=f.read(), file_name=ds["csv_name"], mime="text/csv", use_container_width=True, key=f"dl_csv_{ds['name']}")
                with btn_cols[1]:
                    st.button("🔗 API", disabled=True, use_container_width=True, key=f"api_{ds['name']}")
            
            st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)
