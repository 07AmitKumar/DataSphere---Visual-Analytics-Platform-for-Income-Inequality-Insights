import streamlit as st
from utils.ui_components import inject_bg

def render_about():
    # inject_bg() removed for clean UI
    
    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>📖 About DataSphere</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>The Global Intelligence Hub for Socio-Economic Data.</p>
</div>""", unsafe_allow_html=True)
    
    st.markdown("""<div class="premium-card">
        <h3 style="color:var(--gold-pale); font-family:Plus Jakarta Sans,sans-serif; font-weight:800; margin-bottom:1.2rem; font-size:1.5rem;">Our Mission</h3>
        <p style="color:var(--text-mid); line-height:1.8; font-size:1.05rem; margin-bottom:2rem;">
            DataSphere is a global intelligence hub dedicated to making complex socio-economic data accessible and actionable. 
            By centralizing high-quality datasets spanning over 50 years, we empower researchers, policymakers, and students 
            to visualize inequality, examine labor markets, and track progress toward the UN Sustainable Development Goals.
        </p>
        
        <div style="height:1px; background:var(--glass-border); margin:2.5rem 0;"></div>
        
        <h3 style="color:var(--gold-pale); font-family:Plus Jakarta Sans,sans-serif; font-weight:800; margin-bottom:1.5rem; font-size:1.5rem;">Platform Reach & Scope</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem; margin-bottom:2.5rem;">
            <div style="background:rgba(201,168,76,0.05); border:1px solid rgba(201,168,76,0.15); border-radius:20px; padding:2rem; text-align:center;">
                <div style="color:var(--gold); font-size:2.5rem; font-weight:800; margin-bottom:0.5rem;">160+</div>
                <div style="color:var(--text-dim); text-transform:uppercase; letter-spacing:1px; font-weight:700; font-size:0.8rem;">Countries Tracked</div>
            </div>
            <div style="background:rgba(99,102,241,0.05); border:1px solid rgba(99,102,241,0.15); border-radius:20px; padding:2rem; text-align:center;">
                <div style="color:#a78bfa; font-size:2.5rem; font-weight:800; margin-bottom:0.5rem;">54</div>
                <div style="color:var(--text-dim); text-transform:uppercase; letter-spacing:1px; font-weight:700; font-size:0.8rem;">Years of Data</div>
            </div>
            <div style="background:rgba(16,185,129,0.05); border:1px solid rgba(16,185,129,0.15); border-radius:20px; padding:2rem; text-align:center;">
                <div style="color:var(--emerald); font-size:2.5rem; font-weight:800; margin-bottom:0.5rem;">4</div>
                <div style="color:var(--text-dim); text-transform:uppercase; letter-spacing:1px; font-weight:700; font-size:0.8rem;">Core Datasets</div>
            </div>
        </div>
        
        <div style="height:1px; background:var(--glass-border); margin:2.5rem 0;"></div>
        
        <h3 style="color:var(--gold-pale); font-family:Plus Jakarta Sans,sans-serif; font-weight:800; margin-bottom:1.2rem; font-size:1.5rem;">Data Integrity & Sources</h3>
        <p style="color:var(--text-mid); line-height:1.8; font-size:1.05rem;">
            We maintain strict data integrity by sourcing our information directly from the World Bank, IMF, and United Nations development reports. 
            Our platform features rigorous data cleaning and normalization processes to ensure that when you compare a multidimensional poverty index 
            in Sub-Saharan Africa against the Gini Index in Latin America, you are comparing statistically sound figures.
        </p>
    </div>""", unsafe_allow_html=True)
