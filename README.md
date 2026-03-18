# 🌐 DataSphere — Global Analytical Framework
[![Live Demo](https://img.shields.io/badge/🚀%20Live%20Demo-DataSphere-c9a84c?style=for-the-badge)](https://datasphere---visual-analytics-platform-for-income-inequality.streamlit.app/)

> A high-performance socio-economic analytics platform that transforms 54 years of global poverty, inequality, and labor data into interactive intelligence.

---

## ✦ What is DataSphere?

DataSphere is a full-stack analytical web application built with **Python + Streamlit**, designed to explore and understand the world's most critical socio-economic challenges. It centralizes datasets from the **World Bank**, **IMF**, and **UN** into a single unified intelligence hub — combining 3D geospatial visualization, AI-powered analysis, and deep-dive dashboards into one seamless experience.

It doesn't look or feel like a typical Streamlit app. Every element — navigation, animations, typography, the floating chatbot, the interactive globe — has been custom-engineered from scratch using injected HTML, CSS, and JavaScript.

---

## ✦ Key Features

| Feature | Description |
|---|---|
| 🌍 **Interactive 3D Globe** | Drag-to-rotate Three.js globe with 40+ country markers, hover tooltips, and click-to-inspect panels |
| 🤖 **AI Chatbot Analyst** | Floating AI assistant powered by **Groq (Llama 3.3 70B)** — answers natural language questions about the live dataset |
| 📊 **3 Analytical Dashboards** | Income Inequality, Global Poverty, and Data Analyzer with Plotly visualizations |
| 🗺️ **Explore Map** | Regional geospatial exploration across 160+ nations |
| 🔍 **Country Analysis** | Deep-dive per-country breakdowns with historical trend lines |
| ⚖️ **Compare Tool** | Side-by-side multi-country metric comparison |
| 📁 **Dataset Browser** | Browse and inspect the raw underlying data |
| 🔐 **Auth System** | Secure registration and login with role-based access (User / Admin) |
| ⚙️ **Admin Portal** | Manage users, review feedback, and control dashboard URLs |
| 🎨 **Dark / Light Mode** | Full theme switching with dynamic CSS variable manipulation |

---

## ✦ Tech Stack

```
Frontend / Backend   →   Streamlit (Python) + Custom HTML/CSS/JS injection
AI Layer             →   Groq Cloud API · Llama 3.3 70B
3D Visualization     →   Three.js (r128) · WebGL
Charts               →   Plotly Express · Altair
Database             →   SQLite 3 (users.db)
Styling              →   Vanilla CSS · CSS Variables · Glassmorphism
Fonts                →   Bebas Neue · DM Sans · DM Mono · Outfit
Data Sources         →   World Bank · IMF · UN (CSV + XLSX)
```

---

## ✦ Project Structure

```
DataSphere/
│
├── app.py                      # Entry point · SPA router · session state engine
├── chatbot_engine.py           # Groq API integration · context-aware responses
├── chatbot.css                 # Floating chatbot stylesheet
│
├── pages/
│   ├── landing.py              # Public landing page · 3D globe preview
│   ├── auth.py                 # Login & registration portal
│   ├── home.py                 # Dashboard home · metrics strip · globe
│   ├── dashboards.py           # 3 analytical dashboard modules
│   ├── compare.py              # Multi-country comparison tool
│   ├── data_analyzer.py        # Automated correlation & outlier detection
│   ├── explore_map.py          # Regional geospatial explorer
│   ├── country_analysis.py     # Per-country deep-dive analysis
│   ├── datasets.py             # Raw dataset browser
│   ├── chatbot_page.py         # Full-page AI chatbot view
│   ├── about.py                # About the platform
│   ├── about_dataset.py        # Dataset documentation
│   ├── profile.py              # User profile management
│   ├── settings.py             # App preferences & theme control
│   ├── feedback.py             # User feedback submission
│   ├── contact.py              # Contact form
│   └── admin.py                # Admin control panel
│
├── utils/
│   ├── ui_components.py        # Global CSS injection · background particles
│   ├── navigation.py           # Top navbar (custom Streamlit column hack)
│   ├── floating_chatbot.py     # Floating AI chatbot bubble (bottom-right)
│   ├── chatbot.py              # Chatbot helper utilities
│   ├── db.py                   # SQLite connection · schema init · migrations
│   ├── auth.py                 # Password hashing · session management
│   ├── charts.py               # Reusable Plotly chart builders
│   ├── insights.py             # Automated data insight generation
│   ├── insight_generator.py    # AI insight pipeline
│   ├── context.py              # Page context builder for AI
│   ├── report_generator.py     # PDF report generation
│   └── navigation.py           # Top navigation bar renderer
│
├── data/
│   ├── gdp.csv                 # GDP per capita · 1970–2024
│   ├── gini.csv                # Gini Index · income inequality
│   ├── poverty.csv             # Poverty headcount ratio
│   └── unemployment.csv        # Unemployment rate data
│
├── styles/
│   ├── style.css               # Global design system · CSS variables
│   ├── dark.css                # Dark mode theme tokens
│   └── light.css               # Light mode theme tokens
│
├── reports/                    # Pre-generated PDF dashboard exports
├── requirements.txt            # Python dependencies
├── .env                        # API keys (not committed)
└── run_app.bat                 # Windows one-click launcher
```

---

## ✦ Quick Start

### Prerequisites
- Python **3.10+**
- A [Groq API Key](https://console.groq.com/keys) (free tier available)

### 1 — Clone & Install

```bash
git clone https://github.com/your-username/datasphere.git
cd datasphere
pip install -r requirements.txt
```

### 2 — Configure Environment

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 3 — Launch

```bash
streamlit run app.py
```

Or on Windows, double-click `run_app.bat`.

The app will open at `http://localhost:8501`

---

## ✦ User Journey

```
Landing Page  →  Sign Up / Log In  →  Home (Globe + Metrics)
     ↓
  Dashboards  →  Income Inequality  ·  Global Poverty  ·  Data Analyzer
     ↓
  Explore     →  Explore Map  ·  Country Analysis  ·  Compare
     ↓
  AI Tools    →  Chatbot Page  ·  Floating Chatbot (any page)
     ↓
  Account     →  Profile  ·  Settings  ·  Feedback  ·  Contact
     ↓
  Admin       →  User Management  ·  Dashboard Control  ·  Feedback Review
```

---

## ✦ Coverage

- 🌍 **160+ Nations** with geo-coordinates and socio-economic indicators
- 📅 **54 Years** of historical data (1970 – 2024)
- 📈 **5 Core Indicators** — Poverty Rate, GDP per Capita, Unemployment, Gini Index, HDI
- 📄 **17 Pages** across public, authenticated, and admin zones
- 🤖 **1 AI Model** — Groq Llama 3.3 70B with live dataset context

---

## ✦ License

This project is licensed under the **MIT License**.

---

*© 2026 DataSphere Poverty Analytics · Built with Python, Streamlit & Three.js*