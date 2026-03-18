import streamlit as st
import os

def inject_custom_css():
    dark_mode = st.session_state.get("dark_mode", True)

    # 1. Load the base functional CSS (layout, fonts, animations, structure)
    try:
        with open("styles/style.css", encoding="utf-8") as f:
            base_css = f.read()
        st.markdown(f"<style>{base_css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass
    
    # 2. Load the theme variables (colors only)
    theme_file = "styles/dark.css" if dark_mode else "styles/light.css"
    try:
        with open(theme_file, encoding="utf-8") as f:
            theme_css = f.read()
        st.markdown(f"<style>{theme_css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

    # 3. Streamlit-specific overrides to enforce the theme variables
    compact = st.session_state.get("compact_mode", False)
    animations = st.session_state.get("animations_enabled", True)
    
    st.markdown(f"""<style>
        .block-container {{
            padding: { "0.1rem 0.5rem 1rem" if compact else "0.2rem 1rem 2rem" } !important;
            max-width: { "1400px" if compact else "1200px" } !important;
            margin: auto !important;
        }}
        header {{ visibility: hidden !important; display: none !important; }}
        #MainMenu {{ visibility: hidden !important; }}
        footer {{ visibility: hidden !important; }}
        
        .stApp {{ background: var(--bg) !important; color: var(--text) !important; font-family: 'Plus Jakarta Sans', sans-serif !important; }}
        .stMarkdown p, .stMarkdown span {{ color: var(--text) !important; }}
        .stMetricValue {{ color: var(--text) !important; }}

        /* ── DATASPHERE PREMIUM DESIGN SYSTEM ── */
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
        
        .premium-card {{
            background: rgba(26, 26, 26, 0.7);
            backdrop-filter: blur(10px);
            border-radius: 24px;
            padding: 2.2rem;
            border: 1px solid var(--glass-border);
            box-shadow: 0 15px 35px rgba(0,0,0,0.4);
            margin-bottom: 2rem;
        }}
        
        .insight-card {{
            background: rgba(201, 168, 76, 0.04);
            border-radius: 16px;
            padding: 1.5rem 1.8rem;
            border: 1px solid rgba(201, 168, 76, 0.12);
            border-left: 4px solid var(--gold);
            margin-bottom: 1.2rem;
            transition: all 0.3s ease;
        }}
        .insight-card:hover {{ 
            transform: translateY(-3px); 
            background: rgba(201, 168, 76, 0.08); 
            border-color: rgba(201, 168, 76, 0.3);
        }}
        .insight-card h4 {{ color: var(--gold); margin-bottom: 0.5rem; font-weight: 700; font-size: 1.1rem; }}
        .insight-card p {{ color: var(--text-mid) !important; margin: 0 !important; font-size: 0.95rem; line-height: 1.6; }}

        /* Metric Overrides for Glass Look */
        [data-testid="stMetric"] {{
            background: rgba(20, 20, 20, 0.6) !important;
            backdrop-filter: blur(12px) !important;
            border-radius: 20px !important;
            padding: 1.2rem !important;
            border: 1px solid var(--glass-border) !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3) !important;
        }}
        [data-testid="stMetric"] label {{ 
            color: var(--text-dim) !important; 
            font-weight: 700 !important; 
            text-transform: uppercase; 
            letter-spacing: 1px; 
            font-size: 0.7rem !important; 
        }}
        [data-testid="stMetricValue"] {{ color: var(--gold) !important; font-weight: 800 !important; }}

        /* Animation control */
        { "" if animations else "* { transition: none !important; animation: none !important; }" }

        /* ── CHATBOT ULTIMATE OVERRIDE (TARGETS HEIGHT 608) ── */
        /* This rule 'steamrolls' any global flex centering by forcing absolute anchors */
        iframe[height="608"], 
        iframe[title="streamlit_components.v1.html_component"]:has([height="608"]) {{
            position: fixed !important;
            bottom: 20px !important;
            right: 20px !important;
            left: auto !important;   /* Force out of center */
            top: auto !important;
            transform: none !important; /* Removes Streamlit's centering transforms */
            z-index: 100000000 !important;
            width: 400px !important;
            height: 608px !important;
            margin: 0 !important;
            padding: 0 !important;
            background: transparent !important;
            border: none !important;
            pointer-events: auto !important;
        }}
        
        /* Stop the Streamlit wrapper from centering this specific element */
        div[data-testid="stHtml"]:has(iframe[height="608"]) {{
            position: fixed !important;
            bottom: 0 !important;
            right: 0 !important;
            left: auto !important;
            width: 0 !important;
            height: 0 !important;
            display: block !important;  /* Stops flex centering */
            overflow: visible !important;
            pointer-events: none !important;
            z-index: 100000000 !important;
        }}

        div[data-testid="stVerticalBlock"]:has(iframe[height="608"]),
        div[data-testid="stVerticalBlock"]:has(iframe[height="100"]) {{
            position: static !important;
            display: block !important;
        }}
        
        /* Anchor the chatbot iframe container itself to the corner */
        iframe[height="100"][width="100"] {{
            position: fixed !important;
            bottom: 20px !important;
            right: 20px !important;
            z-index: 1000000 !important;
            border: none !important;
        }}
    </style>""", unsafe_allow_html=True)


def inject_bg():
    """Injects a live 3-D particle background via Three.js."""
    st.markdown("""
<style>
#threejs-bg {
    position: fixed !important;
    inset: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    z-index: 0 !important;
    pointer-events: none !important;
    overflow: hidden !important;
}
#threejs-bg canvas {
    display: block !important;
    width: 100% !important;
    height: 100% !important;
}
/* keep Streamlit content above canvas */
[data-testid="stAppViewContainer"] > section,
.block-container,
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"] {
    position: relative !important;
    z-index: 1 !important;
}
</style>

<div id="threejs-bg"></div>

<script>
(function() {
  if (document.getElementById('ds-threejs-loaded')) return;
  var s = document.createElement('script');
  s.id = 'ds-threejs-loaded';
  s.src = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
  s.onload = function() { initThreeBG(); };
  document.head.appendChild(s);

  function initThreeBG() {
    var container = document.getElementById('threejs-bg');
    if (!container) return;

    /* --- Scene --- */
    var scene    = new THREE.Scene();
    var W = window.innerWidth, H = window.innerHeight;
    var camera   = new THREE.PerspectiveCamera(60, W / H, 0.1, 2000);
    camera.position.z = 500;

    var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setSize(W, H);
    renderer.setClearColor(0x000000, 0);
    container.appendChild(renderer.domElement);

    /* --- Particles --- */
    var COUNT  = 1800;
    var geo    = new THREE.BufferGeometry();
    var pos    = new Float32Array(COUNT * 3);
    var colors = new Float32Array(COUNT * 3);
    var sizes  = new Float32Array(COUNT);

    var palette = [
      new THREE.Color(0xc9a84c),  // gold
      new THREE.Color(0x6366f1),  // indigo
      new THREE.Color(0x10b981),  // emerald
      new THREE.Color(0xffffff),  // white
    ];

    for (var i = 0; i < COUNT; i++) {
      pos[i*3]   = (Math.random() - 0.5) * 1400;
      pos[i*3+1] = (Math.random() - 0.5) * 1400;
      pos[i*3+2] = (Math.random() - 0.5) * 800;
      var c = palette[Math.floor(Math.random() * palette.length)];
      colors[i*3]   = c.r;
      colors[i*3+1] = c.g;
      colors[i*3+2] = c.b;
      sizes[i] = Math.random() * 3.5 + 0.8;
    }

    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('color',    new THREE.BufferAttribute(colors, 3));
    geo.setAttribute('size',     new THREE.BufferAttribute(sizes, 1));

    /* circle texture */
    var canvas2 = document.createElement('canvas');
    canvas2.width = canvas2.height = 64;
    var ctx = canvas2.getContext('2d');
    var grd = ctx.createRadialGradient(32,32,0, 32,32,32);
    grd.addColorStop(0,   'rgba(255,255,255,1)');
    grd.addColorStop(0.4, 'rgba(255,255,255,0.6)');
    grd.addColorStop(1,   'rgba(255,255,255,0)');
    ctx.fillStyle = grd;
    ctx.fillRect(0,0,64,64);
    var tex = new THREE.CanvasTexture(canvas2);

    var mat = new THREE.PointsMaterial({
      size: 3,
      map: tex,
      vertexColors: true,
      transparent: true,
      opacity: 0.82,
      sizeAttenuation: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
    });

    var points = new THREE.Points(geo, mat);
    scene.add(points);

    /* --- Floating orbs (3 glowing spheres) --- */
    var orbData = [
      { color: 0xc9a84c, x: -300, y: 200,  z: -200, r: 55, speed: 0.0007 },
      { color: 0x5b21b6, x:  320, y: -150, z: -300, r: 70, speed: 0.0005 },
      { color: 0x064e3b, x:   80, y:  280, z: -150, r: 45, speed: 0.0009 },
    ];
    var orbs = orbData.map(function(d) {
      var g = new THREE.SphereGeometry(d.r, 32, 32);
      var m = new THREE.MeshBasicMaterial({
        color: d.color,
        transparent: true,
        opacity: 0.09,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
      });
      var mesh = new THREE.Mesh(g, m);
      mesh.position.set(d.x, d.y, d.z);
      mesh._speed = d.speed;
      mesh._phase = Math.random() * Math.PI * 2;
      scene.add(mesh);
      return mesh;
    });

    /* --- Mouse parallax --- */
    var mouse = { x: 0, y: 0 };
    document.addEventListener('mousemove', function(e) {
      mouse.x = (e.clientX / window.innerWidth  - 0.5) * 2;
      mouse.y = (e.clientY / window.innerHeight - 0.5) * 2;
    });

    /* --- Resize --- */
    window.addEventListener('resize', function() {
      W = window.innerWidth; H = window.innerHeight;
      camera.aspect = W / H;
      camera.updateProjectionMatrix();
      renderer.setSize(W, H);
    });

    /* --- Animate --- */
    var clock = new THREE.Clock();
    function animate() {
      requestAnimationFrame(animate);
      var t = clock.getElapsedTime();

      /* slowly rotate particle cloud */
      points.rotation.y = t * 0.018;
      points.rotation.x = t * 0.007;

      /* mouse parallax on camera */
      camera.position.x += (mouse.x * 40 - camera.position.x) * 0.03;
      camera.position.y += (-mouse.y * 30 - camera.position.y) * 0.03;
      camera.lookAt(scene.position);

      /* bob the orbs */
      orbs.forEach(function(o) {
        o.position.y += Math.sin(t * o._speed * 1000 + o._phase) * 0.25;
        o.material.opacity = 0.07 + Math.sin(t * 0.6 + o._phase) * 0.04;
      });

      renderer.render(scene, camera);
    }
    animate();
  }
})();
</script>
""", unsafe_allow_html=True)





def apply_theme():
    """Deprecated: Themes are handled inside inject_custom_css now."""
    pass
