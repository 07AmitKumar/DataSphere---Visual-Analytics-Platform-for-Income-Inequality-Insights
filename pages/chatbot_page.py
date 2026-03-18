import streamlit as st
from chatbot_engine import get_chat_response
from utils.ui_components import inject_custom_css, inject_bg


def render_chatbot_page():
    inject_custom_css()
    inject_bg()

    st.markdown("""
    <div style="text-align:center; margin-bottom:2rem;">
        <h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.5rem;">
            🤖 <span style="color:#000000;">DataSphere AI</span> Chatbot
        </h1>
        <p style="color:#000000;font-size:1.05rem;max-width:700px;margin:0 auto;">
            Get instant insights and guidance on global poverty analytics.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if "page_chat_history" not in st.session_state:
        st.session_state.page_chat_history = []

    # Display messages
    chat_container = st.container()
    with chat_container:
        if not st.session_state.page_chat_history:
            st.markdown("""
            <div style="background:rgba(201,168,76,0.06);border:1px solid rgba(201,168,76,0.2);border-radius:14px;padding:1.2rem 1.5rem;margin-bottom:1rem;">
                <p style="color:#000000;margin:0;font-size:0.95rem;">👋 Welcome! I'm your DataSphere analyst. Ask me about poverty trends, Gini index, GDP data, or how to use the platform.</p>
            </div>
            """, unsafe_allow_html=True)
        for msg in st.session_state.page_chat_history:
            with st.chat_message("user"):
                st.write(msg["user"])
            with st.chat_message("assistant"):
                st.write(msg["bot"])

    # Input
    user_input = st.chat_input("Ask me about the data...")
    if user_input:
        with st.chat_message("user"):
            st.write(user_input)
        with st.chat_message("assistant"):
            with st.spinner("Analyzing..."):
                response = get_chat_response(
                    user_input,
                    st.session_state.page_chat_history,
                    page_context="chatbot_page"
                )
            st.write(response)
        st.session_state.page_chat_history.append({"user": user_input, "bot": response})
        st.rerun()

    if st.session_state.page_chat_history:
        if st.button("🗑 Clear Conversation", key="clear_page_chat"):
            st.session_state.page_chat_history = []
            st.rerun()