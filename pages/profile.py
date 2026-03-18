import streamlit as st
from utils.ui_components import inject_bg
from utils.navigation import render_topbar
from utils.db import get_db_connection

def render_profile():
    inject_bg()

    uname = st.session_state.get("username", "")
    fname = st.session_state.get("full_name") or uname
    email = st.session_state.get("email", "")

    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Inter,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>My Account</h2>
<p style='color:var(--text-dim);font-size:1.1rem;'>Manage your account information and preferences.</p>
</div>""", unsafe_allow_html=True)

    col_av, col_info = st.columns([1, 2.5], gap="large")

    with col_av:
        st.markdown(f"""<div class="premium-card" style="text-align:center; padding:2.5rem 1.5rem;">
<div style="width:100px;height:100px;background:linear-gradient(135deg, var(--gold), #f0c040);border-radius:30px;display:flex;align-items:center;
justify-content:center;font-size:2.5rem;font-weight:800;color:#000;margin:0 auto 1.5rem; box-shadow:0 10px 30px rgba(201,168,76,0.4); transform: rotate(-5deg);">
{uname[0].upper() if uname else "U"}
</div>
<div style="font-weight:800;color:var(--text);font-size:1.3rem; font-family:'Inter';">@{uname}</div>
</div>""", unsafe_allow_html=True)

    with col_info:
        st.markdown("""<div class="premium-card" style="padding:2.2rem;">""", unsafe_allow_html=True)
        info = [("Full Name", fname), ("Email Address", email or "—"), ("Account Status", "Active")]
        for label, val in info:
            st.markdown(f"""<div style="margin-bottom:1.5rem;">
<div style="font-size:0.75rem;color:var(--text-dim);font-weight:700;text-transform:uppercase;letter-spacing:0.1em;">{label}</div>
<div style="font-size:1.1rem;color:var(--text);margin-top:6px;font-weight:600;">{val}</div>
</div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""<div style='height:2rem;'></div>""", unsafe_allow_html=True)
    
    # Edit form below
    st.markdown("### ✏️ Edit Profile")
    with st.form("edit_profile_form", border=True):
        new_name  = st.text_input("Full Name", value=fname)
        new_email = st.text_input("Email", value=email)
        new_pw    = st.text_input("New Password (leave blank to keep current)", type="password")
        saved = st.form_submit_button("💾 Save Changes", use_container_width=True)
        if saved:
            try:
                conn = get_db_connection()
                c = conn.cursor()
                if new_pw:
                    import hashlib
                    pw_hash = hashlib.sha256(new_pw.encode()).hexdigest()
                    c.execute("UPDATE users SET full_name=?, email=?, password_hash=? WHERE username=?",
                              (new_name, new_email, pw_hash, uname))
                else:
                    c.execute("UPDATE users SET full_name=?, email=? WHERE username=?",
                              (new_name, new_email, uname))
                conn.commit()
                conn.close()
                st.session_state.full_name = new_name
                st.session_state.email = new_email
                st.success("✅ Profile updated successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"Could not update profile: {e}")
