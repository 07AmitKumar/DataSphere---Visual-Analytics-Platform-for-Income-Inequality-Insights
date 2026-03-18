import streamlit as st
from utils.navigation import render_topbar

def render_settings():
    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>⚙️ System Settings</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>Optimize your platform interface.</p>
</div>""", unsafe_allow_html=True)

    tab_appearance, tab_efficiency, tab_info = st.tabs([
        "🌗 Appearance", 
        "⚡ Efficiency", 
        "ℹ️ System Info"
    ])

    with tab_appearance:
        st.markdown("""<div class="premium-card" style="padding:2rem; margin-top:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:1rem;">Theme Configuration</h4>
            <p style="color:var(--text-mid); font-size:0.95rem; margin-bottom:2rem;">Customize the visual interface of the DataSphere analytical environment.</p>
            
            <div style="background:rgba(255,255,255,0.03); border:1px solid var(--glass-border); border-radius:16px; padding:1.5rem;">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1.5rem;">
                    <div>
                        <div style="color:var(--text); font-weight:700; font-size:1.1rem;">Visual Mode</div>
                        <div style="color:var(--text-dim); font-size:0.85rem;">Toggle between Obsidian Dark and Alabaster Light.</div>
                    </div>
                    <div style="display:flex; gap:0.8rem;">
                        <button onclick="window.location.reload()" style="background:var(--gold); color:#000; border:none; padding:0.6rem 1.5rem; border-radius:12px; font-weight:800; cursor:pointer; opacity:0.3; pointer-events:none;">Switch Theme</button>
                    </div>
                </div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

        # Theme Switcher
        st.markdown('<div class="theme-box" style="margin-top:0;">', unsafe_allow_html=True)
        col_t1, col_t2 = st.columns(2)
        with col_t1:
            st.markdown('<div style="font-size:0.9rem; font-weight:600; color:var(--text);">Switch Theme</div>', unsafe_allow_html=True)
            st.markdown('<div style="font-size:0.75rem; color:var(--text-dim);">Toggle between Light and Dark mode globally.</div>', unsafe_allow_html=True)
        
        with col_t2:
            btn_col1, btn_col2 = st.columns(2)
            with btn_col1:
                if st.button("☀️ Light", key="set_theme_light", use_container_width=True):
                    st.session_state.dark_mode = False
                    st.rerun()
            with btn_col2:
                if st.button("🌙 Dark", key="set_theme_dark", use_container_width=True):
                    st.session_state.dark_mode = True
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_efficiency:
        st.markdown(f"""<div class="premium-card" style="padding:2.2rem; margin-top:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:1rem;">Platform Engine</h4>
            <p style="color:var(--text-mid); font-size:0.95rem; margin-bottom:2rem;">Optimize rendering speed and information density.</p>
            
            <div style="background:rgba(255,255,255,0.03); border:1px solid var(--glass-border); border-radius:16px; padding:1.5rem; margin-bottom:1.5rem;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div style="font-weight:700; color:var(--text);">Compact Analytics View</div>
                        <div style="color:var(--text-dim); font-size:0.85rem;">Minimize padding for high-density analysis.</div>
                    </div>
                </div>
            </div>
            
            <div style="background:rgba(255,255,255,0.03); border:1px solid var(--glass-border); border-radius:16px; padding:1.5rem;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div style="font-weight:700; color:var(--text);">Fluid UI Animations</div>
                        <div style="color:var(--text-dim); font-size:0.85rem;">Smooth transitions and micro-interactions.</div>
                    </div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)
        
        # Real toggles overlaid or below
        st.markdown('<div style="margin-top:-3rem; padding:0 3.5rem;">', unsafe_allow_html=True)
        compact = st.toggle("Activate Compact Mode", value=st.session_state.get("compact_mode", False), key="toggle_compact")
        animations = st.toggle("Activate Micro-animations", value=st.session_state.get("animations_enabled", True), key="toggle_animations")
        st.markdown('</div>', unsafe_allow_html=True)

        if compact != st.session_state.get("compact_mode", False):
            st.session_state.compact_mode = compact
            st.rerun()
        if animations != st.session_state.get("animations_enabled", True):
            st.session_state.animations_enabled = animations
            st.rerun()

    with tab_info:
        st.markdown(f"""<div class="premium-card" style="padding:2.2rem; margin-top:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:1.5rem;">Platform Technical Details</h4>
            
            <div style="display:grid; grid-template-columns: 1fr 2fr; gap:15px; background:rgba(255,255,255,0.03); padding:1.5rem; border-radius:16px; border:1px solid var(--glass-border);">
                <div style="color:var(--text-dim); font-size:0.85rem; font-weight:700; text-transform:uppercase;">Version</div>
                <div style="color:var(--gold); font-weight:800; font-family:monospace;">2.5.0-LEGACY-HIFI</div>
                
                <div style="color:var(--text-dim); font-size:0.85rem; font-weight:700; text-transform:uppercase;">Engine</div>
                <div style="color:var(--text); font-weight:600;">Streamlit Cloud-Native</div>
                
                <div style="color:var(--text-dim); font-size:0.85rem; font-weight:700; text-transform:uppercase;">Status</div>
                <div style="color:var(--emerald); font-weight:800; display:flex; align-items:center; gap:6px;">
                    <span style="width:8px; height:8px; background:var(--emerald); border-radius:50%;"></span> OPTIMIZED
                </div>
                
                <div style="color:var(--text-dim); font-size:0.85rem; font-weight:700; text-transform:uppercase;">Last Sync</div>
                <div style="color:var(--text-mid); font-weight:500;">March 17, 2026</div>
            </div>
            
            <div class="insight-card" style="margin-top:2rem; background:rgba(16,185,129,0.05); border-left:4px solid var(--emerald);">
                <div style="color:var(--emerald); font-weight:800; font-size:0.9rem; margin-bottom:5px;">SYSTEM HEALTH</div>
                <div style="color:var(--text-mid); font-size:0.85rem;">All platform modules are operational. Latency is within nominal parameters (< 50ms).</div>
            </div>
        </div>""", unsafe_allow_html=True)
