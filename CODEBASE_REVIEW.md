# DataSphere — Codebase Review

> A deep architectural and stylistic review of the DataSphere Global Analytical Platform. Covers design patterns, key file responsibilities, technical tradeoffs, and improvement recommendations.

---

## 1. Overall Architecture

DataSphere is built on **Streamlit (Python)** but fundamentally transcends the framework's default limitations through aggressive HTML, CSS, and JavaScript injection. The result is a product that looks and behaves like a bespoke React SPA while remaining deployable as a single `streamlit run app.py` command.

### Core Architectural Patterns

**Single-Page Application (SPA) Router**
Rather than Streamlit's native `pages/` directory structure (which creates a rigid sidebar), `app.py` implements a custom session-state router. The active view is tracked via `st.session_state.page` and conditionally calls render functions like `render_home()`, `render_dashboards()`, etc. Navigation never triggers a full browser reload — it calls `st.rerun()` with an updated page key.

**Dynamic Layout Engine**
`app.py` acts as a layout compositor. Depending on the page type, it selectively injects layers:
- **Public pages** (landing): CSS only, no navbar, no chatbot
- **Auth page**: Stripped UI, no particles, no topbar
- **Protected pages**: Full stack — CSS + particles + topbar + content + floating chatbot

**CSS Variable Theming**
Dark and light mode are implemented entirely through CSS variable swapping via `styles/dark.css` and `styles/light.css`. Switching themes updates the `:root` variable set without any page reload.

**Floating Chatbot Architecture**
The AI chatbot operates as an independent rendering layer appended after every protected page render. It uses `st.chat_input` (Streamlit native) repositioned via CSS `position: fixed` overrides on `[data-testid="stBottom"]`, with the chat card rendered as raw HTML via `st.markdown(..., unsafe_allow_html=True)`.

---

## 2. File-by-File Analysis

### `app.py` — The Router

**Responsibility:** Entry point, session state initializer, URL param handler, page compositor.

The router handles several URL parameter patterns for deep-linking (`?nav=home`, `?_fc_send=...` for chatbot triggers, `?country=...` for country analysis). After processing, it clears `st.query_params` to keep URLs clean.

```
Strengths:
  ✓ Clean conditional routing — easy to trace the execution path
  ✓ Protected route guard automatically redirects unauthenticated users to auth
  ✓ Chatbot is globally rendered with a try/except — gracefully degrades if missing

Weaknesses:
  ✗ st.rerun() on every navigation causes brief UI flickers on slow connections
  ✗ The URL param handler block is long — could be extracted to utils/router.py
```

---

### `chatbot_engine.py` — AI Core

**Responsibility:** Connects to Groq API, builds conversation context, returns AI responses.

Uses Groq's `llama-3.3-70b-versatile` model with a dynamically constructed system prompt that includes the current page context and dataset summary.

```
Strengths:
  ✓ Context-aware — knows which page the user is on and adjusts responses
  ✓ Conversation history passed as message array — true multi-turn dialogue
  ✓ Graceful fallback if GROQ_API_KEY is missing

Weaknesses:
  ✗ No token limit management — long conversations could hit API context limits
  ✗ No response streaming — user waits for full response before seeing anything
```

---

### `utils/db.py` & `utils/auth.py` — Data Persistence

**Responsibility:** SQLite connection management, schema initialization, user CRUD, feedback, dashboard URL storage.

`init_db()` runs on import and handles schema creation plus lightweight migrations (e.g., adding the `url` column to dashboards if it doesn't exist). Authentication uses SHA-256 hashing via Python's `hashlib`.

```
Strengths:
  ✓ Zero external dependencies — SQLite ships with Python, deploy anywhere
  ✓ Self-migrating schema — safe to update without manual DB changes
  ✓ Role-based access via is_admin flag in users table

Weaknesses:
  ✗ SHA-256 without salt is vulnerable to rainbow table attacks in production
     → Recommended upgrade: bcrypt or werkzeug.security.generate_password_hash()
  ✗ Every DB call opens and closes a new connection — consider st.cache_resource
     for a connection pool to improve performance under rapid navigation
```

---

### `utils/floating_chatbot.py` — Floating AI Widget

**Responsibility:** Renders the bottom-right floating chatbot bubble and chat card across all protected pages.

Implements a sophisticated CSS hack: Streamlit's native `[data-testid="stBottom"]` chat input bar is repositioned to `position: fixed; bottom: 0; right: 24px` via injected CSS, making it appear to be part of the custom chat card. A markdown helper `md_to_html()` converts bot responses from markdown (`**bold**`, `*italic*`, newlines) into safe HTML before injection.

```
Strengths:
  ✓ Fully custom UI — looks nothing like a default Streamlit component
  ✓ md_to_html() prevents raw asterisks showing in bot responses
  ✓ Card HTML built via string concatenation (not f-string multiline) — 
    prevents Streamlit from truncating or mis-rendering the HTML block
  ✓ Suggestion buttons pre-fill the chat input via JavaScript DOM manipulation

Weaknesses:
  ✗ The CSS position hacks are fragile — a Streamlit version update that
    renames data-testid attributes could break the layout
  ✗ JS runs inside components.html (separate iframe) and uses window.parent
    to reach the main document — works in most browsers but is not guaranteed
```

---

### `pages/landing.py` — Public Entry

**Responsibility:** First page visitors see. Interactive 3D globe, hero section, stats, feature cards, CTA.

Built entirely with injected HTML/CSS and `components.html` for the Three.js globe. Uses `Bebas Neue`, `DM Sans`, and `DM Mono` fonts. Features include ambient orbs, a scanline animation, a live data ticker, and a draggable WebGL globe with star field.

```
Strengths:
  ✓ Visually distinctive — does not resemble a default Streamlit app at all
  ✓ Globe is fully interactive (drag to rotate, mouse-controlled velocity)
  ✓ All navigation buttons are real Streamlit st.button() calls — no JS routing

Weaknesses:
  ✗ Heavy HTML string in Python — difficult to maintain as design evolves
  ✗ Google Fonts import inside <style> tags may flicker on first load
```

---

### `pages/home.py` — Authenticated Hub

**Responsibility:** Post-login home page. Metrics strip, interactive 3D globe with country markers, analytical dashboard cards.

The globe renders 40+ country markers color-coded by poverty rate (green = low, gold = medium, red = high). Click any marker to open a persistent "Selected Country" panel. Hover shows a detailed tooltip. The metrics strip shows 4 live animated progress bars.

```
Strengths:
  ✓ Globe has bump mapping, specular mapping, atmosphere glow, and a rotating ring
  ✓ Click-to-inspect panel persists until another country is clicked
  ✓ Metrics strip bars animate on load via CSS @keyframes bar-grow
  ✓ Dashboard cards have spring-physics hover animations on icon + arrow

Weaknesses:
  ✗ Country dataset is hardcoded in Python — should be loaded from data/ CSVs
  ✗ Globe canvas does not resize dynamically on window resize (partial handler only)
```

---

### `pages/dashboards.py` — Analytics Core

**Responsibility:** Three analytical modules — Income Inequality, Global Poverty, Data Analyzer.

Renders Plotly charts from local CSV files (`data/gdp.csv`, `data/gini.csv`, `data/poverty.csv`, `data/unemployment.csv`). Falls back to hardcoded data if CSVs are unavailable.

```
Strengths:
  ✓ Charts are interactive — hover, zoom, pan all work via Plotly
  ✓ Clean module separation — each dashboard is a distinct analytical lens
  ✓ PDF report download links to pre-generated files in /reports

Weaknesses:
  ✗ PDF reports in /reports are static — they won't reflect live data changes
  ✗ No caching on CSV loads — pd.read_csv() runs on every page render
     → Fix: @st.cache_data on data loading functions
```

---

### `utils/navigation.py` — Top Navigation Bar

**Responsibility:** Renders the sticky top navbar with popover dropdowns for Dashboards, Services, and profile actions.

Uses `st.columns` with heavily overridden CSS targeting `[data-testid="stPopover"]` and `[data-testid="stPopoverBody"]` to turn Streamlit popovers into dropdown menus.

```
Strengths:
  ✓ Fully functional dropdowns without any custom JS
  ✓ Active page highlighting via conditional CSS class injection

Weaknesses:
  ✗ CSS selectors target internal Streamlit testids — upgrade-fragile
  ✗ Mobile layout collapses poorly — no responsive breakpoint handling
```

---

### `styles/style.css` — Global Design System

**Responsibility:** Root CSS variable definitions, base resets, input/button/form overrides, animation keyframes, card and layout classes.

Defines the entire visual language: `--gold`, `--gold-bright`, `--gold-dim`, `--glass-bg`, `--glass-border`, `--emerald`, plus full typography scale and reusable utility classes.

```
Strengths:
  ✓ CSS variables make theming consistent across all pages
  ✓ Comprehensive — covers inputs, textareas, selects, buttons, popovers, alerts
  ✓ Animation library included (fadeUp, shimmer, boxIn, logoPulse, etc.)

Weaknesses:
  ✗ Some variables (--bg, --text, --card-bg) are referenced but defined in
    dark.css / light.css — must ensure both theme files are always loaded together
```

---

## 3. Data Flow

```
User Action
    │
    ▼
st.session_state.page updated
    │
    ▼
app.py router calls render_*()
    │
    ├─► inject_custom_css()       →  styles/style.css + dark/light.css
    ├─► inject_bg()               →  Three.js particle canvas
    ├─► render_topbar()           →  utils/navigation.py
    ├─► render_[page]()           →  pages/[page].py
    │       │
    │       ├─► st.markdown(HTML) →  Custom UI components
    │       ├─► components.html() →  Three.js / JS widgets
    │       ├─► pd.read_csv()     →  data/*.csv
    │       └─► get_chat_response() → chatbot_engine.py → Groq API
    │
    └─► render_floating_chatbot() →  utils/floating_chatbot.py
```

---

## 4. Security Notes

| Area | Current State | Recommendation |
|---|---|---|
| Password Hashing | SHA-256 (no salt) | Upgrade to `bcrypt` or `werkzeug.security` |
| API Key Storage | `.env` file via `python-dotenv` | ✓ Correct — never hardcoded |
| Session Auth | `st.session_state.logged_in` | Add server-side token validation for production |
| Admin Access | `is_admin` flag in SQLite | ✓ Correct — checked on every admin page render |
| SQL Queries | String formatting | Use parameterized queries (`?` placeholders) consistently |

---

## 5. Performance Recommendations

1. **Cache CSV Loads** — Add `@st.cache_data` to all `pd.read_csv()` calls in dashboards and analyzer pages. This eliminates repeated disk reads on every interaction.

2. **Cache DB Connection** — Replace per-call `get_db_connection()` open/close with `@st.cache_resource` to maintain a single SQLite connection across reruns.

3. **Stream AI Responses** — Groq supports streaming. Implement `stream=True` in `chatbot_engine.py` and use `st.write_stream()` so users see responses token-by-token instead of waiting.

4. **Lazy Load Dashboards** — Each dashboard module currently loads all chart data upfront. Use `st.tabs` with lazy content or only load data when a tab is selected.

5. **Compress Globe Data** — The 40-country hardcoded dict in `home.py` should be loaded from `data/` CSVs with `@st.cache_data` so adding countries only requires updating the CSV.

---

## 6. Scalability Path

```
Current (Prototype)          →    Production-Ready
─────────────────────────────────────────────────────
SQLite (local file)          →    PostgreSQL / Supabase
SHA-256 password hashing     →    bcrypt + salting
Static PDF reports           →    Dynamic report generation via ReportLab
Hardcoded country data       →    Live World Bank API integration
Single-file CSS injection    →    Componentized CSS modules
No response streaming        →    Groq streaming + st.write_stream()
Local deployment             →    Streamlit Cloud / Docker / Railway
```

---

## 7. Overall Assessment

DataSphere is an exceptionally polished prototype that successfully forces Streamlit into behaving like a modern full-stack web application. The custom routing, CSS variable theming, Three.js globe integration, and AI chatbot layer represent engineering well beyond what typical Streamlit projects attempt.

The codebase is clean, modular, and readable. The separation between `pages/`, `utils/`, `styles/`, and `data/` is logical and consistent. The primary technical debt is in security (password hashing) and performance (missing caching), both of which are straightforward to address for a production deployment.

**Rating: 8.5 / 10 for a prototype. Production-ready after security and caching upgrades.**

---

*© 2026 DataSphere · Codebase Review Document*