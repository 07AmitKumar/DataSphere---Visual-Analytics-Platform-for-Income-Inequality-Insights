import streamlit as st
from utils.ui_components import inject_bg
from utils.navigation import render_topbar
from utils.db import get_db_connection

def render_admin():
    # inject_bg() removed for clean UI

    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>⚙️ Administrative Hub</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>System governance, feedback oversight, and user management.</p>
</div>""", unsafe_allow_html=True)

    tab_users, tab_dash, tab_feedback, tab_contact, tab_settings = st.tabs([
        "👥 Users", 
        "📊 Dashboards", 
        "💬 Feedback", 
        "📬 Contacts",
        "⚙️ System"
    ])

    with tab_users:
        st.markdown("""<div style="margin-top:1.5rem; margin-bottom:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800;">User Management</h4>
        </div>""", unsafe_allow_html=True)
        try:
            conn = get_db_connection()
            c = conn.cursor()
            rows = c.execute("SELECT username, full_name, email FROM users").fetchall()
            conn.close()

            if rows:
                for row in rows:
                    uname, full_name, email = row
                    cols = st.columns([4, 1])
                    with cols[0]:
                        st.markdown(f"""<div class="premium-card" style="display:flex; align-items:center; gap:20px; padding:1.2rem; margin-bottom:1rem; border-left:4px solid var(--gold);">
<div style="width:45px; height:45px; background:rgba(201,168,76,0.1); border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:1.2rem; color:var(--gold);">👤</div>
<div>
<div style="font-weight:800; color:var(--text); font-size:1rem; font-family:'Plus Jakarta Sans';">@{uname}</div>
<div style="color:var(--text-dim); font-size:0.8rem; font-weight:500;">{full_name} · <span style="color:var(--gold-pale);">{email or 'system-user@datasphere.io'}</span></div>
</div>
</div>""", unsafe_allow_html=True)
                    with cols[1]:
                        st.markdown('<div style="margin-top:0.8rem;">', unsafe_allow_html=True)
                        if st.button("🗑️ Revoke", key=f"del_{uname}", use_container_width=True):
                            conn2 = get_db_connection()
                            conn2.execute("DELETE FROM users WHERE username=?", (uname,))
                            conn2.commit()
                            conn2.close()
                            st.success(f"Access Revoked: @{uname}")
                            st.rerun()
                        st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("Registry is currently empty.")
        except Exception as e:
            st.error(f"Management Error: {e}")

    with tab_dash:
        st.markdown("""<div style="margin-top:1.5rem; margin-bottom:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800;">Analytical Infrastructure</h4>
        </div>""", unsafe_allow_html=True)
        
        try:
            conn = get_db_connection()
            rows = conn.execute("SELECT id, name, url FROM dashboards").fetchall()
            
            # If empty, add default dashboards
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
            
            for row in rows:
                dash_id, dash_name, dash_url = row
                cols = st.columns([4, 1])
                with cols[0]:
                    st.markdown(f"""<div class="premium-card" style="padding:1.2rem; margin-bottom:1rem; border-left:4px solid var(--emerald);">
<div style="display:flex; align-items:center; gap:15px;">
<div style="width:40px; height:40px; background:rgba(16,185,129,0.1); border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:1.1rem; color:var(--emerald);">📊</div>
<div>
<div style="font-weight:700; color:var(--text); font-size:1rem; font-family:'Plus Jakarta Sans';">{dash_name}</div>
<div style="font-size:0.75rem; color:var(--text-dim); font-family:monospace; margin-top:3px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; max-width:400px;">{dash_url}</div>
</div>
</div>
</div>""", unsafe_allow_html=True)
                with cols[1]:
                    st.markdown('<div style="margin-top:1rem;">', unsafe_allow_html=True)
                    if st.button("Decommission", key=f"rm_dash_{dash_id}", use_container_width=True):
                        conn.execute("DELETE FROM dashboards WHERE id=?", (dash_id,))
                        conn.commit()
                        st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("<div style='height:2rem;'></div>", unsafe_allow_html=True)
            st.markdown('<div class="premium-card" style="padding:2rem;">', unsafe_allow_html=True)
            st.markdown('<h5 style="color:var(--gold); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:1.2rem;">Deploy New Module</h5>', unsafe_allow_html=True)
            with st.form("add_dash_form", border=False):
                new_name = st.text_input("Dashboard Name")
                new_url  = st.text_input("Dashboard URL (Power BI)")
                st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)
                if st.form_submit_button("Save Dashboard", use_container_width=True):
                    if new_name and new_url:
                        conn.execute("INSERT INTO dashboards (name, url) VALUES (?, ?)", (new_name, new_url))
                        conn.commit()
                        st.success(f"Infrastructure Active: '{new_name}'")
                        st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            
            conn.close()
            
        except Exception as e:
            st.error(f"Infrastructure Error: {e}")

    with tab_feedback:
        st.markdown("""<div style="margin-top:1.5rem; margin-bottom:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800;">User Feedback</h4>
        </div>""", unsafe_allow_html=True)
        try:
            conn = get_db_connection()
            c = conn.cursor()
            rows = c.execute("SELECT username, email, dashboard, rating, comment, timestamp FROM feedback ORDER BY timestamp DESC").fetchall()
            conn.close()
            
            if rows:
                for row in rows:
                    uname, email, dash, rating, comment, ts = row
                    st.markdown(f"""<div class="premium-card" style="padding:1.5rem; margin-bottom:1.5rem; border-right:4px solid var(--gold);">
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem;">
<div style="font-weight:800; color:var(--text); font-size:1.05rem; font-family:'Plus Jakarta Sans';">{dash}</div>
<div style="background:rgba(201,168,76,0.1); color:var(--gold); padding:4px 12px; border-radius:30px; font-size:0.75rem; font-weight:800; border:1px solid rgba(201,168,76,0.2);">Rating: {rating}/5 ⭐</div>
</div>
<div style="color:var(--text-mid); font-size:1rem; line-height:1.6; font-style:italic; background:rgba(255,255,255,0.02); padding:1rem; border-radius:12px;">"{comment or 'No feedback provided.'}"</div>
<div style="margin-top:1rem; font-size:0.75rem; color:var(--text-dim); text-transform:uppercase; letter-spacing:1.5px; font-weight:600;">
    Source: <span style="color:var(--text); font-weight:800;">@{uname}</span> ({email}) · <span style="color:var(--gold-pale);">{ts}</span>
</div>
</div>""", unsafe_allow_html=True)
            else:
                st.info("No feedback entries available.")
                
        except Exception as e:
            st.error(f"Moderation Error: {e}")

    with tab_contact:
        st.markdown("""<div style="margin-top:1.5rem; margin-bottom:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800;">User Messages</h4>
        </div>""", unsafe_allow_html=True)
        try:
            conn = get_db_connection()
            c = conn.cursor()
            rows = c.execute("SELECT name, email, subject, message, username, timestamp FROM contacts ORDER BY timestamp DESC").fetchall()
            conn.close()

            if rows:
                for row in rows:
                    name, email, subject, message, uname, ts = row
                    st.markdown(f"""<div class="premium-card" style="padding:1.5rem; margin-bottom:1.5rem; border-left:4px solid #a78bfa;">
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem;">
<div style="font-weight:800; color:var(--text); font-size:1.05rem; font-family:'Plus Jakarta Sans';">📌 {subject or 'UNCATEGORIZED'}</div>
<div style="font-size:0.7rem; color:var(--text-dim); font-weight:700; text-transform:uppercase; letter-spacing:1px; background:rgba(167,139,250,0.1); padding:4px 10px; border-radius:30px;">{ts}</div>
</div>
<div style="color:var(--text-mid); font-size:1rem; line-height:1.6; margin-bottom:1.2rem;">{message}</div>
<div style="font-size:0.8rem; color:var(--text-dim); border-top:1px solid rgba(255,255,255,0.05); padding-top:1rem;">
    From: <strong style="color:var(--text);">{name}</strong> (<span style="color:#a78bfa;">{email}</span>) · User Identity: <strong style="color:var(--text);">@{uname}</strong>
</div>
</div>""", unsafe_allow_html=True)
            else:
                st.info("No messages received.")
        except Exception as e:
            st.error(f"Error loading messages: {e}")

    with tab_settings:
        st.markdown("""<div style="margin-top:1.5rem; margin-bottom:1.5rem;">
            <h4 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800;">Platform Optimization</h4>
        </div>""", unsafe_allow_html=True)
        
        st.markdown("""<div class="premium-card" style="padding:2.2rem; margin-bottom:2rem;">
            <h5 style="color:var(--gold); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:0.8rem;">Global Aesthetic Override</h5>
            <p style="color:var(--text-dim); font-size:0.95rem; margin-bottom:1.8rem;">Adjust the platform's visual personality for the current administrative session.</p>
            
            <div style="background:rgba(255,255,255,0.03); border:1px solid var(--glass-border); border-radius:16px; padding:1.5rem;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div style="color:var(--text); font-weight:700; font-size:1rem; font-family:'Plus Jakarta Sans';">Session Theme Control</div>
                        <div style="color:var(--text-dim); font-size:0.85rem;">Force a specific visual environment for moderation.</div>
                    </div>
                </div>
                <div style="margin-top:1.5rem; display:flex; gap:1rem;">
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

        # Theme Switcher Buttons
        st.markdown('<div style="margin-top:-5.5rem; margin-left:3.5rem; width:fit-content; display:flex; gap:1rem;">', unsafe_allow_html=True)
        if st.button("☀️ Light Environment", key="admin_theme_light"):
            st.session_state.dark_mode = False
            st.rerun()
        if st.button("🌙 Dark Environment", key="admin_theme_dark"):
            st.session_state.dark_mode = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:2rem;'></div>", unsafe_allow_html=True)
        st.markdown(f"""<div class="premium-card" style="padding:2rem;">
            <h5 style="color:var(--gold-pale); font-family:Plus Jakarta Sans; font-weight:800; margin-bottom:1.5rem;">🚀 Platform Infrastructure Status</h5>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:15px;">
                <div style="background:rgba(255,255,255,0.03); padding:1.2rem; border-radius:12px; border:1px solid var(--glass-border);">
                    <div style="font-size:0.7rem; color:var(--text-dim); text-transform:uppercase; font-weight:800; letter-spacing:1px; margin-bottom:5px;">Engine Version</div>
                    <div style="font-weight:800; color:var(--gold); font-family:monospace; font-size:1.1rem;">2.5.0-LEGACY-HIFI</div>
                </div>
                <div style="background:rgba(255,255,255,0.03); padding:1.2rem; border-radius:12px; border:1px solid var(--glass-border);">
                    <div style="font-size:0.7rem; color:var(--text-dim); text-transform:uppercase; font-weight:800; letter-spacing:1px; margin-bottom:5px;">Dashboard Settings</div>
                    <div style="font-weight:800; color:var(--emerald); font-size:1rem;">PRODUCTION-MOCKED</div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)
