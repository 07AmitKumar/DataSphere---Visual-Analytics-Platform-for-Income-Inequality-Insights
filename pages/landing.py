import streamlit as st
import streamlit.components.v1 as components

def go(page, **kw):
    st.session_state.page = page
    for k, v in kw.items():
        st.session_state[k] = v
    st.rerun()

def render_landing():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:ital,wght@0,300;0,400;0,500;0,700;1,300&family=DM+Mono:wght@400;500&display=swap');

    [data-testid="stHeader"], [data-testid="stFooter"],
    #MainMenu, footer, header { display: none !important; }

    html, body, [class*="css"] {
        background: #05050a !important;
        color: #e8dcc8 !important;
        font-family: 'DM Sans', sans-serif !important;
    }

    .main .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    /* ── NOISE GRAIN OVERLAY ── */
    body::before {
        content: '';
        position: fixed; inset: 0;
        background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.04'/%3E%3C/svg%3E");
        pointer-events: none; z-index: 0; opacity: 0.35;
    }

    /* ── AMBIENT ORBS ── */
    .orb-field {
        position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden;
    }
    .orb {
        position: absolute; border-radius: 50%;
        filter: blur(120px); animation: drift linear infinite;
    }
    .orb-1 {
        width: 600px; height: 600px;
        background: radial-gradient(circle, rgba(201,168,76,0.12) 0%, transparent 70%);
        top: -200px; left: -150px; animation-duration: 18s;
    }
    .orb-2 {
        width: 500px; height: 500px;
        background: radial-gradient(circle, rgba(16,185,129,0.07) 0%, transparent 70%);
        bottom: -100px; right: -100px; animation-duration: 22s; animation-delay: -8s;
    }
    .orb-3 {
        width: 400px; height: 400px;
        background: radial-gradient(circle, rgba(139,105,20,0.1) 0%, transparent 70%);
        top: 50%; left: 50%; transform: translate(-50%,-50%); animation-duration: 26s; animation-delay: -14s;
    }
    @keyframes drift {
        0%   { transform: translate(0,0) scale(1); }
        33%  { transform: translate(40px, -30px) scale(1.08); }
        66%  { transform: translate(-30px, 20px) scale(0.95); }
        100% { transform: translate(0,0) scale(1); }
    }

    /* ── SCANLINE ── */
    .scanline {
        position: fixed; top: 0; left: 0; right: 0;
        height: 2px; background: linear-gradient(90deg, transparent, rgba(201,168,76,0.15), transparent);
        animation: scan 8s linear infinite; pointer-events: none; z-index: 1;
    }
    @keyframes scan { from { top: -2px; } to { top: 100vh; } }

    /* ── NAV ── */
    .ds-nav {
        position: relative; z-index: 10;
        display: flex; align-items: center; justify-content: space-between;
        padding: 2rem 4rem;
        border-bottom: 1px solid rgba(201,168,76,0.08);
    }
    .ds-logo-mark {
        display: flex; align-items: center; gap: 14px;
    }
    .ds-logo-icon {
        width: 44px; height: 44px; border-radius: 12px;
        background: linear-gradient(135deg, #c9a84c, #7a5a10);
        display: flex; align-items: center; justify-content: center;
        font-size: 1.3rem;
        box-shadow: 0 0 24px rgba(201,168,76,0.35), inset 0 1px 0 rgba(255,255,255,0.15);
    }
    .ds-logo-text {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 1.8rem; letter-spacing: 0.05em;
        color: #c9a84c;
        text-shadow: 0 0 30px rgba(201,168,76,0.4);
    }
    .ds-logo-sub {
        font-family: 'DM Mono', monospace;
        font-size: 0.55rem; color: rgba(201,168,76,0.45);
        text-transform: uppercase; letter-spacing: 3px;
        margin-top: 3px;
    }
    .ds-nav-pill {
        font-family: 'DM Mono', monospace;
        font-size: 0.65rem; color: rgba(201,168,76,0.5);
        text-transform: uppercase; letter-spacing: 2px;
        padding: 6px 16px; border: 1px solid rgba(201,168,76,0.15);
        border-radius: 100px;
        background: rgba(201,168,76,0.04);
    }

    /* ── HERO ── */
    .hero-wrap {
        position: relative; z-index: 2;
        padding: 5rem 4rem 3rem;
        display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center;
    }
    .hero-eyebrow {
        display: inline-flex; align-items: center; gap: 8px;
        font-family: 'DM Mono', monospace;
        font-size: 0.65rem; color: #c9a84c;
        text-transform: uppercase; letter-spacing: 3px;
        padding: 6px 14px; border: 1px solid rgba(201,168,76,0.25);
        border-radius: 100px; background: rgba(201,168,76,0.06);
        margin-bottom: 2rem;
        animation: fadeUp 0.6s ease both;
    }
    .eyebrow-dot {
        width: 6px; height: 6px; background: #10b981;
        border-radius: 50%; animation: pulse 2s ease-in-out infinite;
        box-shadow: 0 0 8px rgba(16,185,129,0.8);
    }
    @keyframes pulse { 0%,100%{opacity:1;transform:scale(1);} 50%{opacity:0.5;transform:scale(1.5);} }

    .hero-h1 {
        font-family: 'Bebas Neue', sans-serif;
        font-size: clamp(3.5rem, 7vw, 6.5rem);
        line-height: 0.95; letter-spacing: 0.02em;
        color: #f0e8d0;
        margin-bottom: 1.5rem;
        animation: fadeUp 0.7s 0.1s ease both;
    }
    .hero-h1 .accent {
        display: block;
        background: linear-gradient(135deg, #f0c040 0%, #c9a84c 40%, #8a5a10 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
        text-shadow: none;
        filter: drop-shadow(0 0 40px rgba(201,168,76,0.3));
    }
    .hero-p {
        font-size: 1rem; font-weight: 300;
        color: rgba(232,220,200,0.65); line-height: 1.8;
        max-width: 480px; margin-bottom: 2.5rem;
        animation: fadeUp 0.7s 0.2s ease both;
    }

    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(28px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    /* ── BUTTON OVERRIDES ── */
    .stButton > button {
        font-family: 'DM Sans', sans-serif !important;
        font-weight: 700 !important;
        font-size: 0.9rem !important;
        border-radius: 12px !important;
        transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        cursor: pointer !important;
        letter-spacing: 0.02em !important;
    }

    /* Primary gold button */
    [data-testid="column"]:nth-child(1) .stButton > button,
    .cta-primary .stButton > button {
        background: linear-gradient(135deg, #c9a84c, #8a5a10) !important;
        border: none !important;
        color: #05050a !important;
        box-shadow: 0 4px 20px rgba(201,168,76,0.35) !important;
    }
    [data-testid="column"]:nth-child(1) .stButton > button:hover,
    .cta-primary .stButton > button:hover {
        transform: translateY(-3px) scale(1.02) !important;
        box-shadow: 0 10px 30px rgba(201,168,76,0.5) !important;
    }

    /* Ghost button */
    [data-testid="column"]:nth-child(2) .stButton > button {
        background: transparent !important;
        border: 1px solid rgba(201,168,76,0.3) !important;
        color: #c9a84c !important;
    }
    [data-testid="column"]:nth-child(2) .stButton > button:hover {
        background: rgba(201,168,76,0.08) !important;
        border-color: #c9a84c !important;
        transform: translateY(-2px) !important;
    }

    /* ── STATS BAR ── */
    .stats-bar {
        display: flex; gap: 0; margin-top: 3rem;
        border: 1px solid rgba(201,168,76,0.12);
        border-radius: 16px; overflow: hidden;
        background: rgba(201,168,76,0.03);
        animation: fadeUp 0.7s 0.4s ease both;
    }
    .stat-item {
        flex: 1; padding: 1.2rem 1.5rem; text-align: center;
        border-right: 1px solid rgba(201,168,76,0.08);
        transition: background 0.3s;
    }
    .stat-item:last-child { border-right: none; }
    .stat-item:hover { background: rgba(201,168,76,0.06); }
    .stat-val {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 2.2rem; letter-spacing: 0.04em;
    }
    .stat-lbl {
        font-family: 'DM Mono', monospace;
        font-size: 0.58rem; color: rgba(201,168,76,0.45);
        text-transform: uppercase; letter-spacing: 2px; margin-top: 2px;
    }

    /* ── GLOBE SECTION ── */
    .globe-container {
        position: relative;
        animation: fadeUp 0.8s 0.3s ease both;
    }
    .globe-ring {
        position: absolute; inset: -20px;
        border: 1px solid rgba(201,168,76,0.08);
        border-radius: 50%;
        animation: rotate 30s linear infinite;
    }
    .globe-ring-2 {
        position: absolute; inset: -50px;
        border: 1px dashed rgba(201,168,76,0.05);
        border-radius: 50%;
        animation: rotate 50s linear infinite reverse;
    }
    @keyframes rotate { from{transform:rotate(0deg);} to{transform:rotate(360deg);} }

    /* ── DIVIDER ── */
    .section-divider {
        display: flex; align-items: center; gap: 1.5rem;
        padding: 1rem 4rem; margin: 2rem 0;
    }
    .divider-line { flex: 1; height: 1px; background: linear-gradient(90deg, transparent, rgba(201,168,76,0.15), transparent); }
    .divider-label {
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem; color: rgba(201,168,76,0.35);
        text-transform: uppercase; letter-spacing: 3px; white-space: nowrap;
    }

    /* ── FEATURE CARDS ── */
    .features-grid {
        display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.5px;
        background: rgba(201,168,76,0.08);
        border: 1px solid rgba(201,168,76,0.08);
        border-radius: 20px; overflow: hidden;
        margin: 0 4rem;
    }
    .feat-card {
        background: #07070e; padding: 2.5rem;
        transition: all 0.3s ease; position: relative; overflow: hidden;
    }
    .feat-card::before {
        content: '';
        position: absolute; inset: 0;
        background: linear-gradient(135deg, var(--card-accent, rgba(201,168,76,0.04)) 0%, transparent 60%);
        opacity: 0; transition: opacity 0.3s;
    }
    .feat-card:hover::before { opacity: 1; }
    .feat-card:hover { background: #0b0b14; }
    .feat-icon {
        font-size: 2rem; margin-bottom: 1.2rem; display: block;
        filter: drop-shadow(0 0 12px var(--icon-glow, rgba(201,168,76,0.4)));
    }
    .feat-tag {
        font-family: 'DM Mono', monospace;
        font-size: 0.58rem; text-transform: uppercase; letter-spacing: 2px;
        color: var(--feat-color, #c9a84c);
        margin-bottom: 0.5rem; display: block;
    }
    .feat-title {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 1.5rem; letter-spacing: 0.04em;
        color: #f0e8d0; margin-bottom: 0.75rem;
    }
    .feat-desc {
        font-size: 0.85rem; font-weight: 300;
        color: rgba(232,220,200,0.55); line-height: 1.7;
    }
    .feat-insight {
        margin-top: 1.5rem; padding: 0.8rem 1rem;
        border-left: 2px solid var(--feat-color, #c9a84c);
        background: rgba(255,255,255,0.02); border-radius: 0 8px 8px 0;
    }
    .feat-insight-label {
        font-family: 'DM Mono', monospace;
        font-size: 0.58rem; text-transform: uppercase; letter-spacing: 2px;
        color: var(--feat-color, #c9a84c); margin-bottom: 4px; display: block;
    }
    .feat-insight-text { font-size: 0.82rem; color: rgba(232,220,200,0.75); }

    /* ── TICKER ── */
    .ticker-wrap {
        overflow: hidden; padding: 1.2rem 0;
        border-top: 1px solid rgba(201,168,76,0.08);
        border-bottom: 1px solid rgba(201,168,76,0.08);
        background: rgba(201,168,76,0.02);
        margin: 3rem 0; position: relative; z-index: 2;
    }
    .ticker-track {
        display: flex; gap: 4rem;
        animation: ticker 25s linear infinite;
        width: max-content;
    }
    .ticker-item {
        display: flex; align-items: center; gap: 8px; white-space: nowrap;
        font-family: 'DM Mono', monospace;
        font-size: 0.68rem; color: rgba(201,168,76,0.4);
        text-transform: uppercase; letter-spacing: 1.5px;
    }
    .ticker-item span { color: rgba(201,168,76,0.7); }
    @keyframes ticker { from { transform: translateX(0); } to { transform: translateX(-50%); } }

    /* ── CTA SECTION ── */
    .cta-section {
        position: relative; z-index: 2;
        margin: 2rem 4rem 5rem; padding: 5rem 4rem;
        border-radius: 24px; text-align: center;
        border: 1px solid rgba(201,168,76,0.12);
        background: linear-gradient(135deg, rgba(201,168,76,0.04) 0%, rgba(7,7,14,0) 60%);
        overflow: hidden;
    }
    .cta-section::before {
        content: '';
        position: absolute; top: -80px; left: 50%; transform: translateX(-50%);
        width: 600px; height: 300px;
        background: radial-gradient(ellipse, rgba(201,168,76,0.08) 0%, transparent 70%);
        pointer-events: none;
    }
    .cta-h {
        font-family: 'Bebas Neue', sans-serif;
        font-size: clamp(3rem, 6vw, 5rem);
        letter-spacing: 0.04em; color: #f0e8d0;
        line-height: 1; margin-bottom: 1rem;
    }
    .cta-h em {
        font-style: normal;
        background: linear-gradient(135deg, #f0c040, #c9a84c);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .cta-sub {
        font-size: 0.95rem; font-weight: 300;
        color: rgba(232,220,200,0.5); margin-bottom: 3rem;
    }

    /* ── FOOTER ── */
    .ds-footer {
        position: relative; z-index: 2;
        padding: 2rem 4rem;
        border-top: 1px solid rgba(201,168,76,0.07);
        display: flex; align-items: center; justify-content: space-between;
    }
    .footer-copy {
        font-family: 'DM Mono', monospace;
        font-size: 0.6rem; color: rgba(201,168,76,0.2);
        text-transform: uppercase; letter-spacing: 2px;
    }
    .footer-dots { display: flex; gap: 6px; }
    .footer-dot {
        width: 4px; height: 4px; border-radius: 50%;
        background: rgba(201,168,76,0.2);
    }
    .footer-dot:first-child { background: rgba(16,185,129,0.5); animation: pulse 2s ease-in-out infinite; }

    /* Responsive */
    @media (max-width: 768px) {
        .hero-wrap { grid-template-columns: 1fr; padding: 3rem 1.5rem; }
        .features-grid { grid-template-columns: 1fr; margin: 0 1.5rem; }
        .ds-nav { padding: 1.5rem; }
        .cta-section { margin: 1rem 1.5rem; padding: 3rem 1.5rem; }
        .ds-footer { padding: 1.5rem; flex-direction: column; gap: 1rem; }
    }
    </style>
    """, unsafe_allow_html=True)

    # ── AMBIENT FIELD ──
    st.markdown("""
    <div class="orb-field">
        <div class="orb orb-1"></div>
        <div class="orb orb-2"></div>
        <div class="orb orb-3"></div>
    </div>
    <div class="scanline"></div>
    """, unsafe_allow_html=True)

    # ── NAV ──
    st.markdown("""
    <div class="ds-nav">
        <div class="ds-logo-mark">
            <div class="ds-logo-icon">🌐</div>
            <div>
                <div class="ds-logo-text">DataSphere</div>
                <div class="ds-logo-sub">Global Analytical Framework</div>
            </div>
        </div>
        <div class="ds-nav-pill">⬤ &nbsp;Live Data · 2026</div>
    </div>
    """, unsafe_allow_html=True)

    # ── HERO ──
    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-left">
            <div class="hero-eyebrow"><span class="eyebrow-dot"></span>World Bank · IMF · UN Data</div>
            <h1 class="hero-h1">
                Unlocking<br/>
                <span class="accent">Poverty Insights</span><br/>
                Worldwide
            </h1>
            <p class="hero-p">
                Analyze the world's most critical socio-economic challenges. 
                Decades of data from 160+ nations, synthesized into 
                actionable intelligence.
            </p>
        </div>
        <div class="hero-right" style="display:flex; justify-content:center; align-items:center;">
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Buttons + Globe side by side using columns
    col_left, col_right = st.columns([1.1, 1], gap="large")

    with col_left:
        st.markdown("<div style='padding: 0 4rem; position:relative; z-index:5;'>", unsafe_allow_html=True)
        b1, b2, _ = st.columns([1, 1.2, 0.8])
        with b1:
            if st.button("🔐  Log In", use_container_width=True, key="hero_login"):
                go("auth", auth_tab="login")
        with b2:
            if st.button("✦  Create Account", use_container_width=True, key="hero_signup"):
                go("auth", auth_tab="register")

        # Stats bar
        st.markdown("""
        <div class="stats-bar">
            <div class="stat-item">
                <div class="stat-val" style="color:#c9a84c;">160+</div>
                <div class="stat-lbl">Nations</div>
            </div>
            <div class="stat-item">
                <div class="stat-val" style="color:#10b981;">54+</div>
                <div class="stat-lbl">Years</div>
            </div>
            <div class="stat-item">
                <div class="stat-val" style="color:#a78bfa;">3</div>
                <div class="stat-lbl">Dashboards</div>
            </div>
            <div class="stat-item">
                <div class="stat-val" style="color:#f87171;">4</div>
                <div class="stat-lbl">Datasets</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        # Interactive 3D Globe
        components.html("""
        <div style="position:relative; display:flex; align-items:center; justify-content:center; height:420px;">
            <div style="position:absolute; inset:-30px; border:1px solid rgba(201,168,76,0.07); border-radius:50%; animation:rotate 30s linear infinite;"></div>
            <div style="position:absolute; inset:-60px; border:1px dashed rgba(201,168,76,0.04); border-radius:50%; animation:rotate 50s linear infinite reverse;"></div>
            <canvas id="globe-canvas" style="width:380px; height:380px; border-radius:50%; box-shadow: 0 0 80px rgba(201,168,76,0.12), 0 0 0 1px rgba(201,168,76,0.1);"></canvas>
        </div>

        <style>
        @keyframes rotate { from{transform:rotate(0deg);} to{transform:rotate(360deg);} }
        </style>

        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <script>
        (function() {
            const canvas = document.getElementById("globe-canvas");
            const W = 380, H = 380;
            const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
            renderer.setSize(W, H);
            renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

            const scene = new THREE.Scene();
            const camera = new THREE.PerspectiveCamera(38, W/H, 0.1, 100);
            camera.position.z = 2.8;

            // Lights
            const amb = new THREE.AmbientLight(0x332200, 0.6);
            scene.add(amb);
            const sun = new THREE.DirectionalLight(0xffeebb, 1.4);
            sun.position.set(5, 3, 5);
            scene.add(sun);
            const rim = new THREE.DirectionalLight(0xc9a84c, 0.4);
            rim.position.set(-5, -2, -3);
            scene.add(rim);

            // Globe
            const geo = new THREE.SphereGeometry(1, 64, 64);
            const loader = new THREE.TextureLoader();
            const tex = loader.load("https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg");
            const mat = new THREE.MeshPhongMaterial({
                map: tex, shininess: 20,
                specular: new THREE.Color(0x4a3000)
            });
            const earth = new THREE.Mesh(geo, mat);
            scene.add(earth);

            // Atmosphere glow
            const atmGeo = new THREE.SphereGeometry(1.04, 64, 64);
            const atmMat = new THREE.MeshPhongMaterial({
                color: 0xc9a84c, transparent: true, opacity: 0.04,
                side: THREE.FrontSide, depthWrite: false
            });
            scene.add(new THREE.Mesh(atmGeo, atmMat));

            // Star field
            const starGeo = new THREE.BufferGeometry();
            const starCount = 800;
            const positions = new Float32Array(starCount * 3);
            for (let i = 0; i < starCount * 3; i++) {
                positions[i] = (Math.random() - 0.5) * 100;
            }
            starGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
            const starMat = new THREE.PointsMaterial({ color: 0xc9a84c, size: 0.08, transparent: true, opacity: 0.4 });
            scene.add(new THREE.Points(starGeo, starMat));

            // Mouse drag
            let isDragging = false, prevX = 0, prevY = 0, velX = 0;
            canvas.addEventListener('mousedown', e => { isDragging = true; prevX = e.clientX; prevY = e.clientY; });
            window.addEventListener('mouseup', () => { isDragging = false; });
            window.addEventListener('mousemove', e => {
                if (!isDragging) return;
                const dx = e.clientX - prevX;
                velX = dx * 0.005;
                earth.rotation.y += velX;
                earth.rotation.x += (e.clientY - prevY) * 0.003;
                prevX = e.clientX; prevY = e.clientY;
            });

            function animate() {
                requestAnimationFrame(animate);
                if (!isDragging) { earth.rotation.y += 0.0018; }
                renderer.render(scene, camera);
            }
            animate();
        })();
        </script>
        """, height=440)

    # ── TICKER ──
    st.markdown("""
    <div class="ticker-wrap">
        <div class="ticker-track">
            <div class="ticker-item">🌍 Global Poverty Rate <span>9.2%</span></div>
            <div class="ticker-item">📊 Avg Gini Index <span>37.3</span></div>
            <div class="ticker-item">💼 Youth Unemployment <span>+2.4%</span></div>
            <div class="ticker-item">🏦 GDP Coverage <span>160 Nations</span></div>
            <div class="ticker-item">📅 Data Span <span>1970–2024</span></div>
            <div class="ticker-item">⚡ Real-Time Analysis <span>Active</span></div>
            <div class="ticker-item">🌍 Global Poverty Rate <span>9.2%</span></div>
            <div class="ticker-item">📊 Avg Gini Index <span>37.3</span></div>
            <div class="ticker-item">💼 Youth Unemployment <span>+2.4%</span></div>
            <div class="ticker-item">🏦 GDP Coverage <span>160 Nations</span></div>
            <div class="ticker-item">📅 Data Span <span>1970–2024</span></div>
            <div class="ticker-item">⚡ Real-Time Analysis <span>Active</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── SECTION LABEL ──
    st.markdown("""
    <div class="section-divider">
        <div class="divider-line"></div>
        <div class="divider-label">// Analytical Modules</div>
        <div class="divider-line"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── FEATURE CARDS ──
    st.markdown("""
    <div class="features-grid">
        <div class="feat-card" style="--card-accent: rgba(201,168,76,0.06);">
            <span class="feat-icon">📈</span>
            <span class="feat-tag" style="--feat-color:#c9a84c; color:#c9a84c;">Poverty Analysis</span>
            <div class="feat-title">Poverty Trends</div>
            <p class="feat-desc">Tracking extreme poverty ($2.15/day) across 5 decades with deep regional segmentation and trend forecasting.</p>
            <div class="feat-insight" style="border-color:#c9a84c; --feat-color:#c9a84c;">
                <span class="feat-insight-label" style="color:#c9a84c;">Latest Insight</span>
                <div class="feat-insight-text">Global poverty dropped to 9.2% in 2023, the lowest recorded rate.</div>
            </div>
        </div>
        <div class="feat-card" style="--card-accent: rgba(167,139,250,0.06);">
            <span class="feat-icon">⚖️</span>
            <span class="feat-tag" style="color:#a78bfa;">Wealth Distribution</span>
            <div class="feat-title">Inequality Gap</div>
            <p class="feat-desc">Gini Index analysis identifying nations with extreme wealth concentration and low social mobility.</p>
            <div class="feat-insight" style="border-color:#a78bfa;">
                <span class="feat-insight-label" style="color:#a78bfa;">Risk Factor</span>
                <div class="feat-insight-text">Avg Gini remains 37.3 globally, signaling deep structural instability.</div>
            </div>
        </div>
        <div class="feat-card" style="--card-accent: rgba(16,185,129,0.06);">
            <span class="feat-icon">💼</span>
            <span class="feat-tag" style="color:#10b981;">Labor Markets</span>
            <div class="feat-title">Employment Data</div>
            <p class="feat-desc">Unemployment correlations with poverty cycles in developing economies across 54+ years of records.</p>
            <div class="feat-insight" style="border-color:#10b981;">
                <span class="feat-insight-label" style="color:#10b981;">Employment Alert</span>
                <div class="feat-insight-text">Youth unemployment is up 2.4% in high-risk zones this quarter.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height:5rem;'></div>", unsafe_allow_html=True)

    # ── CTA ──
    st.markdown("""
    <div class="cta-section">
        <div class="hero-eyebrow" style="justify-content:center; margin-bottom:1.5rem;">
            <span class="eyebrow-dot"></span>Join researchers worldwide
        </div>
        <div class="cta-h">Ready to <em>Begin?</em></div>
        <p class="cta-sub">Access 54 years of global socio-economic data across 160+ nations.</p>
    </div>
    """, unsafe_allow_html=True)

    _, mid, _ = st.columns([1, 0.7, 1])
    with mid:
        st.markdown('<div class="cta-primary">', unsafe_allow_html=True)
        if st.button("🚀  Begin Exploration", use_container_width=True, key="cta_join"):
            go("auth", auth_tab="register")
        st.markdown('</div>', unsafe_allow_html=True)

    # ── FOOTER ──
    st.markdown("""
    <div class="ds-footer">
        <div class="footer-copy">© 2026 DataSphere Poverty Analytics · All Rights Reserved</div>
        <div class="footer-dots">
            <div class="footer-dot"></div>
            <div class="footer-dot"></div>
            <div class="footer-dot"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)