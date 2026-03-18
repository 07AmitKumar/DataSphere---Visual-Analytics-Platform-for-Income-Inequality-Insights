import streamlit as st
from utils.ui_components import inject_bg
from utils.navigation import render_topbar
from utils.db import get_db_connection


def render_feedback():
    # inject_bg() removed for clean UI

    st.markdown("""<div style='padding:1rem 0 2rem;'>
<h2 style='font-family:Plus Jakarta Sans,sans-serif;font-weight:800;color:var(--gold);margin:0;font-size:2.2rem;'>User Experience Feedback</h2>
<p style='color:var(--text-dim);font-size:1.1rem;font-weight:600;'>Share your insights to help evolve our analytical platform.</p>
</div>""", unsafe_allow_html=True)

    _, col, _ = st.columns([1, 2.2, 1])
    with col:
        st.markdown('<div class="premium-card" style="padding:2rem;">', unsafe_allow_html=True)
        with st.form("feedback_form", border=False):
            dash = st.selectbox(
                "Analytical Module",
                ["Dashboard 1 – Income Inequality & GDP",
                 "Dashboard 2 – Global Poverty & Unemployment",
                 "Dashboard 3 – Multidimensional Poverty",
                 "General Platform Feedback"]
            )
            rating = st.selectbox("Experience Rating (1–5)", [5, 4, 3, 2, 1],
                                   format_func=lambda x: f"{x} — {'⭐' * x}")
            comment = st.text_area("Observations & Insights",
                                   placeholder="What patterns did you notice or what can be optimized?",
                                   height=120)
            st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)
            submitted = st.form_submit_button("📨 Submit Feedback Report", use_container_width=True)

            if submitted:
                try:
                    conn = get_db_connection()
                    c = conn.cursor()
                    
                    user_email = st.session_state.get("email", "Anonymous")
                    uname = st.session_state.get("username", "Anonymous")
                    
                    c.execute(
                        "INSERT INTO feedback (username, email, dashboard, rating, comment) VALUES (?, ?, ?, ?, ?)",
                        (uname, user_email, dash, rating, comment)
                    )
                    conn.commit()
                    conn.close()
                    st.success("✅ Feedback report submitted successfully.")
                except Exception as e:
                    st.error(f"❌ Submission failed: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Public Feedback Wall ──────────────────────────────────────────────────
    st.markdown("<div style='height:3rem;'></div>", unsafe_allow_html=True)
    st.markdown("""<div style="font-weight:800; font-size:1.6rem; color:var(--gold-pale); margin-bottom:1.5rem; font-family:'Plus Jakarta Sans';">
        💬 Global User Feed
    </div>""", unsafe_allow_html=True)

    try:
        conn = get_db_connection()
        c = conn.cursor()
        rows = c.execute("SELECT username, dashboard, rating, comment, timestamp FROM feedback ORDER BY timestamp DESC LIMIT 20").fetchall()
        conn.close()

        if rows:
            # Display in columns for better grid layout
            f_col1, f_col2 = st.columns(2)
            for i, row in enumerate(rows):
                uname, dash, rating, comment, ts = row
                stars = "⭐" * int(rating) if rating else ""
                with [f_col1, f_col2][i % 2]:
                    st.markdown(f"""<div class="premium-card" style="padding:1.5rem; margin-bottom:1rem; border-left:4px solid var(--gold);">
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.8rem;">
<div style="font-size:1rem; font-weight:800; color:var(--text); font-family:'Plus Jakarta Sans';">@{uname}</div>
<div style="font-size:0.8rem; color:var(--gold); font-weight:700;">{stars}</div>
</div>
<div style="font-size:0.75rem; color:var(--gold-pale); margin-bottom:0.8rem; text-transform:uppercase; letter-spacing:1px; font-weight:700;">{dash}</div>
<div style="font-size:0.95rem; color:var(--text-mid); line-height:1.6; font-style:italic;">"{comment or 'No comment provided.'}"</div>
<div style="font-size:0.7rem; color:var(--text-dim); margin-top:1rem; font-weight:500;">{ts}</div>
</div>""", unsafe_allow_html=True)
        else:
            st.info("No feedback submitted yet. Be the first!")
    except Exception as e:
        st.warning(f"Could not load feedback wall: {e}")

