import streamlit as st
import pandas as pd
from utils.charts import (
    create_bar_chart, create_histogram, create_scatter_plot,
    create_correlation_heatmap, create_box_plot
)
from utils.insights import get_basic_metrics, get_statistical_insights, get_correlations
from utils.report_generator import generate_pdf_report
from utils.insight_generator import generate_automated_insights


def render_data_analyzer():
    # Reduced top padding to 0.5rem since the navbar already adds 5.5rem
    st.markdown("""
<div style="padding: 0.5rem 0 1.5rem;">
    <h1 style="font-family:'Plus Jakarta Sans',sans-serif; color:var(--gold); font-weight:800; margin-bottom:0.5rem; font-size:2.5rem;">🔍 Data Analysis Engine</h1>
    <p style="color:var(--text-dim); font-size:1.1rem; font-weight:600; line-height:1.6; max-width: 850px;">
        Harness the power of AI to transform raw data into clear insights. 
        Identify key socio-economic drivers and regional trends with optimized analytics.
    </p>
</div>

<div class="premium-card" style="padding:2.5rem; margin-bottom:3rem;">
    <h2 style="color:var(--text); font-size:1.6rem; margin-bottom:2rem; font-family:'Plus Jakarta Sans'; font-weight:800;">🚀 Analysis Features</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem;">
        <div style="background:rgba(255,255,255,0.02); padding:1.5rem; border-radius:16px; border:1px solid var(--glass-border);">
            <h3 style="color:var(--gold); font-size:1.2rem; margin-bottom:0.8rem; font-family:'Plus Jakarta Sans'; font-weight:800;">1. Executive Summary</h3>
            <p style="color:var(--text-mid); font-size:1rem; line-height:1.6;">Uncover the key drivers in your data. Automated drafting of summaries and metric highlights.</p>
        </div>
        <div style="background:rgba(255,255,255,0.02); padding:1.5rem; border-radius:16px; border:1px solid var(--glass-border);">
            <h3 style="color:var(--emerald); font-size:1.2rem; margin-bottom:0.8rem; font-family:'Plus Jakarta Sans'; font-weight:800;">2. Pattern Recognition</h3>
            <p style="color:var(--text-mid); font-size:1rem; line-height:1.6;">Identify correlations between variables like GDP growth and poverty using advanced statistical tools.</p>
        </div>
        <div style="background:rgba(255,255,255,0.02); padding:1.5rem; border-radius:16px; border:1px solid var(--glass-border);">
            <h3 style="color:#a78bfa; font-size:1.2rem; margin-bottom:0.8rem; font-family:'Plus Jakarta Sans'; font-weight:800;">3. PDF Export</h3>
            <p style="color:var(--text-mid); font-size:1rem; line-height:1.6;">Generate comprehensive reports for policy review or research with a single click.</p>
        </div>
    </div>
    <div style="margin-top: 2rem; padding-top: 2rem; border-top: 1px solid var(--glass-border);">
        <p style="color:var(--gold-pale); font-weight: 800; text-transform:uppercase; letter-spacing:1px; font-size:0.85rem;">🛡️ NOTE: Drag and drop your datasets below to begin analysis.</p>
    </div>
</div>
""", unsafe_allow_html=True)

    # ── Source Input ───────────────────────────────────────────────────────
    st.markdown('<h3 style="color:var(--text); font-size:1.2rem; margin-bottom:1rem;">📂 Source Input</h3>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success(f"Successfully loaded: {uploaded_file.name}")
            
            # ── Metrics Cards ──────────────────────────────────────────────────────
            metrics = get_basic_metrics(df)
            m_col1, m_col2, m_col3, m_col4, m_col5 = st.columns(5)
            m_col1.metric("Rows", metrics['rows'])
            m_col2.metric("Columns", metrics['cols'])
            m_col3.metric("Missing Values", metrics['missing_values'])
            m_col4.metric("Numeric", metrics['numeric_cols'])
            m_col5.metric("Categorical", metrics['categorical_cols'])

            # ── Tabs Navigation ──────────────────────────────────────────────────
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📁 Data Preview", "📈 Visualizations", "💡 Stats", "🧠 AI Insights", "📥 Export Report"
            ])

            with tab1:
                st.subheader("Dataset Explorer")
                # Using standard Streamlit dataframe as AgGrid installation was unstable
                st.dataframe(df, width="stretch", height=400)

            with tab2:
                st.subheader("Automated Visualizations")
                
                # Distribution Analysis
                num_cols = df.select_dtypes(include=['number']).columns
                cat_cols = df.select_dtypes(include=['object', 'category']).columns
                
                v_col1, v_col2 = st.columns(2)
                
                with v_col1:
                    if len(num_cols) > 0:
                        sel_num = st.selectbox("Select Numeric Column for Distribution", num_cols)
                        st.plotly_chart(create_histogram(df, sel_num), use_container_width=True)
                        st.plotly_chart(create_box_plot(df, sel_num), use_container_width=True)
                
                with v_col2:
                    if len(cat_cols) > 0:
                        sel_cat = st.selectbox("Select Categorical Column", cat_cols)
                        st.plotly_chart(create_bar_chart(df, sel_cat), use_container_width=True)
                
                st.divider()
                st.subheader("Relationship Analysis")
                if len(num_cols) >= 2:
                    r_col1, r_col2 = st.columns([1, 2])
                    with r_col1:
                        x_ax = st.selectbox("X-Axis", num_cols, index=0)
                        y_ax = st.selectbox("Y-Axis", num_cols, index=1 if len(num_cols)>1 else 0)
                    with r_col2:
                        st.plotly_chart(create_scatter_plot(df, x_ax, y_ax), use_container_width=True)
                
                st.subheader("Correlation Heatmap")
                heatmap = create_correlation_heatmap(df)
                if heatmap:
                    st.plotly_chart(heatmap, use_container_width=True)

            with tab3:
                st.subheader("Statistical Table")
                
                insights_data = get_statistical_insights(df)
                corrs = get_correlations(df)
                
                if corrs:
                    st.markdown("### 🔍 Correlation Summary")
                    for c in corrs:
                        st.info(c)
                
                st.markdown("### 📊 Descriptive Statistics")
                if isinstance(insights_data[0], dict):
                    ins_df = pd.DataFrame(insights_data)
                    st.table(ins_df)
                else:
                    st.write(insights_data[0])

            with tab4:
                st.subheader("🤖 AI Data Analyst")
                if st.button("Generate AI Insights", key="gen_insights"):
                    with st.spinner("Analyzing patterns..."):
                        generated_insights = generate_automated_insights(df)
                        
                        col_ins1, col_ins2 = st.columns(2)
                        
                        sections = [
                            ("col_ins1", "📂 Dataset Overview", generated_insights["overview"]),
                            ("col_ins1", "📊 Statistical Highlights", generated_insights["statistical"]),
                            ("col_ins2", "🔗 Correlation Summary", generated_insights["correlation"]),
                            ("col_ins2", "📈 Distribution Patterns", generated_insights["distribution"]),
                            ("col_ins2", "🚨 Outlier Detection", generated_insights["outliers"]),
                            ("col_ins2", "🛡️ Data Quality Report", generated_insights["quality"])
                        ]

                        for col_id, title, lines in sections:
                            target_col = col_ins1 if col_id == "col_ins1" else col_ins2
                            with target_col:
                                content_html = "".join([f"<p>{line}</p>" for line in lines])
                                st.markdown(f"""
                                <div class="insight-card">
                                    <h4>{title}</h4>
                                    {content_html}
                                </div>
                                """, unsafe_allow_html=True)
                        
                        st.session_state['last_insights'] = generated_insights
                elif 'last_insights' in st.session_state:
                    # Show previous if exists
                    generated_insights = st.session_state['last_insights']
                    col_ins1, col_ins2 = st.columns(2)
                    sections = [
                        ("col_ins1", "📂 Dataset Overview", generated_insights["overview"]),
                        ("col_ins1", "📊 Statistical Highlights", generated_insights["statistical"]),
                        ("col_ins2", "🔗 Correlation Summary", generated_insights["correlation"]),
                        ("col_ins2", "📈 Distribution Patterns", generated_insights["distribution"]),
                        ("col_ins2", "🚨 Outlier Detection", generated_insights["outliers"]),
                        ("col_ins2", "🛡️ Data Quality Report", generated_insights["quality"])
                    ]

                    for col_id, title, lines in sections:
                        target_col = col_ins1 if col_id == "col_ins1" else col_ins2
                        with target_col:
                            content_html = "".join([f"<p>{line}</p>" for line in lines])
                            st.markdown(f"""
                            <div class="insight-card">
                                <h4>{title}</h4>
                                {content_html}
                            </div>
                            """, unsafe_allow_html=True)

            with tab5:
                st.subheader("Generate Data Report")
                st.write("Download a comprehensive PDF summary of your data analysis.")
                
                if st.button("Generate PDF Report"):
                    with st.spinner("Preparing your report..."):
                        # Get automated insights if they haven't been generated yet
                        if 'last_insights' not in st.session_state:
                            st.session_state['last_insights'] = generate_automated_insights(df)
                        
                        pdf_buffer = generate_pdf_report(
                            df, 
                            metrics, 
                            insights_data, 
                            st.session_state['last_insights']
                        )
                        st.download_button(
                            label="📥 Download PDF Report",
                            data=pdf_buffer,
                            file_name=f"DataSphere_Report_{uploaded_file.name}.pdf",
                            mime="application/pdf"
                        )

        except Exception as e:
            st.error(f"Error analyzing file: {str(e)}")
    else:
        st.info("Please upload a CSV or Excel file to begin.")
