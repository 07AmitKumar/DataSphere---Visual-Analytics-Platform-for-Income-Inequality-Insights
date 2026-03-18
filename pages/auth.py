import streamlit as st
from utils.ui_components import inject_bg
from utils.auth import login_user, register_user

def go(page, **kw):
    st.session_state.page = page
    for k, v in kw.items():
        st.session_state[k] = v
    st.rerun()

def render_auth():
    inject_bg()

    # Fix: remove excess space that causes black/empty area at top
    st.markdown("""<style>
    /* Remove default Streamlit top padding on auth page */
    .block-container { padding-top: 1rem !important; padding-bottom: 1rem !important; }
    /* Hide the default sidebar toggle on auth page */
    [data-testid="collapsedControl"] { display: none !important; }
    /* Auth card styling */
    .auth-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(201,168,76,0.2);
        border-radius: 20px;
        padding: 2rem 1.8rem;
        margin-top: 0.5rem;
    }
    </style>""", unsafe_allow_html=True)

    # Logo centered
    st.markdown("""<div style="text-align:center;padding:1.5rem 0 0.5rem;">
<div style="display:inline-flex;align-items:center;gap:10px;">
<div style="width:40px;height:40px;background:linear-gradient(135deg,#c9a84c,#f0c040);
border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.3rem;">🌐</div>
<span style="font-family:'Space Grotesk',sans-serif;font-size:1.6rem;font-weight:800;color:#c9a84c;">DataSphere</span>
</div>
</div>""", unsafe_allow_html=True)

    tab = st.session_state.get("auth_tab", "login")

    # Centered narrow card using columns trick
    _, center_col, _ = st.columns([1, 1.2, 1])

    with center_col:
        if tab == "login":
            st.markdown("""<div style="text-align:center;margin-bottom:0.8rem;">
<div style="font-family:'Space Grotesk',sans-serif;font-size:1.3rem;font-weight:800;color:var(--text);">Welcome back 👋</div>
<div style="font-size:0.75rem;color:var(--text-dim);margin-top:2px;">Sign in to your DataSphere account</div>
</div>""", unsafe_allow_html=True)

            if st.session_state.get("reg_ok"):
                st.success(st.session_state.pop("reg_ok"))

            with st.form("login_form", border=True):
                # Admin vs User Toggle INSIDE the form to avoid glitch
                login_type = st.radio("Login As", ["👤 User", "🔐 Administrator"],
                                      horizontal=True, label_visibility="collapsed")
                st.markdown("<div style='height:0.3rem;'></div>", unsafe_allow_html=True)
                user = st.text_input("Username / Admin ID")
                pw   = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Sign In →", use_container_width=True)

                if submitted:
                    if not user or not pw:
                        st.error("Please fill in all fields.")
                    else:
                        success, res = login_user(user, pw)
                        if success:
                            is_admin = res.get("is_admin", False)
                            wants_admin = "Administrator" in login_type

                            # Enforce separation: admin portal → only admins; user portal → only regular users
                            if wants_admin and not is_admin:
                                st.error("❌ This account does not have administrator privileges. Please use the User login.")
                            elif not wants_admin and is_admin:
                                st.error("❌ Administrator accounts must use the Administrator login.")
                            else:
                                st.session_state.update({
                                    "logged_in": True, "username": res["username"],
                                    "full_name": res["full_name"], "email": res["email"],
                                    "is_admin": is_admin,
                                    "page": "admin" if is_admin else "home"
                                })
                                st.rerun()
                        else:
                            st.error(f"❌ {res}")

            st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
            if st.button("✨ New here? Create an account", use_container_width=True):
                st.session_state.auth_tab = "register"; st.rerun()

        else:  # register
            st.markdown("""
            <div style="text-align:center;margin-bottom:0.8rem;">
              <div style="font-family:'Space Grotesk',sans-serif;font-size:1.3rem;font-weight:800;color:var(--text);">Join DataSphere</div>
              <div style="font-size:0.75rem;color:var(--text-dim);margin-top:2px;">Create your free account</div>
            </div>
            """, unsafe_allow_html=True)

            with st.form("reg_form", border=True):
                name    = st.text_input("Full Name")
                email   = st.text_input("Email")
                user    = st.text_input("Username")
                pw      = st.text_input("Password", type="password")
                confirm = st.text_input("Confirm Password", type="password")
                submitted = st.form_submit_button("Create Account →", use_container_width=True)
                if submitted:
                    if not all([name, email, user, pw, confirm]):
                        st.error("Please fill in all fields.")
                    elif pw != confirm:
                        st.error("❌ Passwords do not match.")
                    else:
                        success, msg = register_user(user, pw, name, email)
                        if success:
                            st.session_state.reg_ok = "✅ Account created! Please sign in."
                            st.session_state.auth_tab = "login"; st.rerun()
                        else:
                            st.error(f"❌ {msg}")

            st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
            if st.button("← Already have an account? Sign In", use_container_width=True):
                st.session_state.auth_tab = "login"; st.rerun()

        # Back to landing
        st.markdown("<div style='text-align:center;margin-top:0.8rem;'>", unsafe_allow_html=True)
        if st.button("← Back to Home Page", use_container_width=True):
            go("landing")
        st.markdown("</div>", unsafe_allow_html=True)
