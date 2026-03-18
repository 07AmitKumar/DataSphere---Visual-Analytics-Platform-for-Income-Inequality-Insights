import streamlit as st

def render_about_dataset():
    st.markdown("""
<style>
.about-hero {
    padding: 1rem 0 2rem;
    margin-bottom: 2rem;
}
.about-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: var(--gold);
    font-weight: 800;
    font-size: 2.5rem;
    margin: 0;
}
.concept-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800;
    font-size: 1.25rem;
    margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="about-hero">
    <h1 class="about-title">ℹ️ Dataset Methodology</h1>
    <p style="color:var(--text-dim); font-size:1.1rem; font-weight:600; line-height:1.6; max-width: 850px;">
        This intelligence hub is powered by high-fidelity socio-economic records sourced from the <b>World Bank Open Data</b> platform, 
        representing over 50 years of verified development progress.
    </p>
</div>
""", unsafe_allow_html=True)

    col1, col2 = st.columns([1.6, 1], gap="large")

    with col1:
        st.markdown(f"""
<div class="premium-card" style="padding:2.5rem;">
    <h2 style="color:var(--text); font-size:1.6rem; margin-bottom:2rem; font-family:'Plus Jakarta Sans'; font-weight:800;">📊 Intelligence Framework</h2>
    
    <div style="margin-bottom:2rem; padding:1.2rem; background:rgba(255,255,255,0.02); border-radius:16px; border:1px solid var(--glass-border);">
        <h3 class="concept-title" style="color:var(--gold);">Gini Index (Inequality)</h3>
        <p style="color:var(--text-mid); line-height:1.7; font-size:1rem; margin:0;">The primary measure of statistical dispersion representing income or wealth inequality within a nation. 0 is perfect equality, 100 is perfect inequality.</p>
    </div>
    
    <div style="margin-bottom:2rem; padding:1.2rem; background:rgba(255,255,255,0.02); border-radius:16px; border:1px solid var(--glass-border);">
        <h3 class="concept-title" style="color:var(--emerald);">GDP per Capita (PPP)</h3>
        <p style="color:var(--text-mid); line-height:1.7; font-size:1rem; margin:0;">Gross Domestic Product per person, adjusted for purchasing power parity (PPP), providing a clear picture of relative economic health and standard of living.</p>
    </div>
    
    <div style="padding:1.2rem; background:rgba(255,255,255,0.02); border-radius:16px; border:1px solid var(--glass-border);">
        <h3 class="concept-title" style="color:#a78bfa;">Poverty Headcount Ratio</h3>
        <p style="color:var(--text-mid); line-height:1.7; font-size:1rem; margin:0;">The percentage of the population living below the international poverty line ($2.15/day). Essential for tracking global deprivation and development needs.</p>
    </div>
</div>
""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
<div class="premium-card" style="padding:2.5rem; background: rgba(201,168,76,0.03); height: 100%;">
    <h2 style="color:var(--text); font-size:1.6rem; margin-bottom:2rem; font-family:'Plus Jakarta Sans'; font-weight:800;">📈 Analytical Rigor</h2>
    <div style="display:flex; flex-direction:column; gap:20px;">
        <div style="display:flex; align-items:center; gap:12px;">
            <div style="color:var(--gold); font-size:1.2rem;">🛡️</div>
            <div style="color:var(--text-mid); font-weight:600;"><b>160+ Nations</b> Benchmarked</div>
        </div>
        <div style="display:flex; align-items:center; gap:12px;">
            <div style="color:var(--gold); font-size:1.2rem;">⏳</div>
            <div style="color:var(--text-mid); font-weight:600;"><b>50+ Years</b> of Records</div>
        </div>
        <div style="display:flex; align-items:center; gap:12px;">
            <div style="color:var(--gold); font-size:1.2rem;">🏛️</div>
            <div style="color:var(--text-mid); font-weight:600;"><b>World Bank</b> Verified</div>
        </div>
        <div style="display:flex; align-items:center; gap:12px;">
            <div style="color:var(--gold); font-size:1.2rem;">🔄</div>
            <div style="color:var(--text-mid); font-weight:600;"><b>Daily</b> Synced Updates</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<div style='height:3rem;'></div>", unsafe_allow_html=True)
    st.markdown('<h2 style="color:var(--gold-pale); font-size:1.8rem; margin-bottom:1.5rem; font-family:\'Plus Jakarta Sans\'; font-weight:800;">❔ Intelligence FAQ</h2>', unsafe_allow_html=True)
    
    fcol1, fcol2 = st.columns(2, gap="large")
    with fcol1:
        st.markdown("""
<div class="premium-card" style="padding:1.5rem; border-top:3px solid var(--gold);">
    <div style="font-weight:800; color:var(--text); margin-bottom:0.8rem; font-size:1.1rem;">Where does this data come from?</div>
    <div style="color:var(--text-dim); font-size:0.95rem; line-height:1.6;">Data is fetched directly from the World Bank API via standardized protocols, ensuring the most accurate and up-to-date global indicators.</div>
</div>
""", unsafe_allow_html=True)
    with fcol2:
        st.markdown("""
<div class="premium-card" style="padding:1.5rem; border-top:3px solid var(--emerald);">
    <div style="font-weight:800; color:var(--text); margin-bottom:0.8rem; font-size:1.1rem;">Can I download the raw data?</div>
    <div style="color:var(--text-dim); font-size:0.95rem; line-height:1.6;">Yes. Use the "Intelligence Center" to explore, filtered by nation or indicator, and download the curated World Bank datasets for offline analysis.</div>
</div>
""", unsafe_allow_html=True)

if __name__ == "__main__":
    st.set_page_config(layout="wide")
    render_about_dataset()
