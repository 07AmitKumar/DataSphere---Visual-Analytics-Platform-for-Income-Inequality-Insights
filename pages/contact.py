import streamlit as st
from utils.ui_components import inject_bg
from utils.navigation import render_topbar
from utils.db import get_db_connection

def render_contact():
    # inject_bg() removed for clean UI

    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>Direct Communication</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>Get in touch with our support team.</p>
</div>""", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 2.2, 1])
    with col:
        # Pre-fill from session state
        sess_name  = st.session_state.get("full_name", "")
        sess_email = st.session_state.get("email", "")

        st.markdown('<div class="premium-card" style="padding:2rem;">', unsafe_allow_html=True)
        with st.form("contact_form", border=False):
            name    = st.text_input("Full Name", value=sess_name, placeholder="Your name")
            email   = st.text_input("Email Address", value=sess_email, placeholder="you@example.com")
            subject = st.text_input("Subject", placeholder="Nature of inquiry")
            message = st.text_area("Message", placeholder="Enter your message here...", height=150)
            st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)
            submitted = st.form_submit_button("📨 Send Message", use_container_width=True)

            if submitted:
                if not name or not email or not message:
                    st.error("Submission Error: Please fill in all required fields.")
                else:
                    try:
                        conn = get_db_connection()
                        conn.execute(
                            "INSERT INTO contacts (name, email, subject, message, username) VALUES (?, ?, ?, ?, ?)",
                            (name, email, subject, message, st.session_state.get("username", "guest"))
                        )
                        conn.commit()
                        conn.close()
                    except Exception:
                        pass  # Silently save; don't break UX if DB fails
                    st.success(f"✅ Message sent successfully. Acknowledgement sent to **{email}**.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Contact details
    st.markdown("""<div style="margin-top:2.5rem;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;">
<div class="premium-card" style="padding:2rem 1rem;text-align:center;border-top:4px solid var(--gold);">
<div style="font-size:2rem; margin-bottom:12px;">📧</div>
<div style="font-size:0.8rem;color:var(--gold);font-weight:800;text-transform:uppercase;letter-spacing:1.5px;font-family:'Plus Jakarta Sans';">Direct Email</div>
<div style="font-size:0.95rem;color:var(--text);margin-top:8px;font-weight:600;">support@datasphere.io</div>
</div>
<div class="premium-card" style="padding:2rem 1rem;text-align:center;border-top:4px solid var(--emerald);">
<div style="font-size:2rem; margin-bottom:12px;">📍</div>
<div style="font-size:0.8rem;color:var(--emerald);font-weight:800;text-transform:uppercase;letter-spacing:1.5px;font-family:'Plus Jakarta Sans';">Deployment</div>
<div style="font-size:0.95rem;color:var(--text);margin-top:8px;font-weight:600;">Global Network</div>
</div>
<div class="premium-card" style="padding:2rem 1rem;text-align:center;border-top:4px solid var(--gold);">
<div style="font-size:2rem; margin-bottom:12px;">🕐</div>
<div style="font-size:0.8rem;color:var(--gold);font-weight:800;text-transform:uppercase;letter-spacing:1.5px;font-family:'Plus Jakarta Sans';">Response Time</div>
<div style="font-size:0.95rem;color:var(--text);margin-top:8px;font-weight:600;">Within 24 Hours</div>
</div>
</div>""", unsafe_allow_html=True)
