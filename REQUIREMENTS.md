# 📋 Project Requirements & Integration Logic

This document outlines the core requirements for the **DataSphere** project and how they have been addressed through various implementation phases.

## 1. Core UI Requirements
- **Requirement**: Premium, high-end aesthetic that differentiates the product.
    - **Logic**: Implemented a Three.js-based 3D particle background with mouse parallax effects in `utils/ui_components.py`.
- **Requirement**: Fully responsive navigation with modern styling.
    - **Logic**: Developed a glassmorphism-style top navigation bar with advanced CSS blur filters and interactive popovers in `utils/navigation.py`.

## 2. Navigation & Sidebar
- **Requirement**: A sidebar that is hidden by default and comes with a "three-lines" (hamburger) menu.
    - **Logic**: Integrated a custom sliding sidebar component in `components/sidebar/`. The toggle is managed via a dedicated `render_sidebar_toggle()` function which renders the hamburger button (☰/✕) that controls `st.session_state.sidebar_open`.
- **Requirement**: Unified navigation across all application modules.
    - **Logic**: Centralized all page routing in `app.py` using a `PAGE_RENDERERS` dispatcher, ensuring consistent drawer and topbar access on all protected pages.

## 3. Data & Analytics
- **Requirement**: Automated data insights and statistical storytelling.
    - **Logic**: Developed the `Data Analyzer` module which uses `utils/insight_generator.py` to identify trends, outliers, and correlations automatically.
- **Requirement**: Side-by-side dashboard comparison.
    - **Logic**: Created the `compare.py` page allowing users to select and view two Power BI reports simultaneously for cross-metric analysis.

## 4. User Experience (UX)
- **Requirement**: Adaptive theme support (Light/Dark).
    - **Logic**: Pure CSS variable system (`styles/dark.css`, `styles/light.css`) that updates instantaneously without requiring JavaScript bridges.
- **Requirement**: Persistent user state and accessibility.
    - **Logic**: Implemented a SQLite-backed session management system for profiles, feedback, and admin controls.

## 5. Security & Administration
- **Requirement**: Role-based access control (Admin vs User).
    - **Logic**: Isolated authentication flows in `pages/auth.py`. Admin accounts have exclusive access to the system governance portal (`pages/admin.py`) for managing dashboards and user data.

## 6. Technical Specifications
- **Python Version**: 3.10.x or higher
- **Streamlit**: 1.32.0+ (Dynamic routing via session state)
- **Groq SDK**: 0.5.0+ (Llama-3.3-70b-versatile model)
- **Three.js**: R128 (via CDN for high-performance 3D rendering)

## 7. Folder Structure
- `/pages`: Individual application modules.
- `/utils`: Core logic (Auth, Chatbot Engine, Navigation, UI Components).
- `/data`: Source XLSX and CSV files.
- `/styles`: Dark/Light theme variable CSS.
- `app.py`: Main entry point and router.
- `chatbot_engine.py`: Groq AI integration logic.
- `database.db`: Local SQLite instance.

---
*Last Updated: March 2026*
