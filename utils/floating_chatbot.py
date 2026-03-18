import streamlit as st
import streamlit.components.v1 as components
from chatbot_engine import get_chat_response
import json
import re


def md_to_html(text):
    """Convert basic markdown to HTML for safe injection into HTML blocks."""
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = text.replace('\n', '<br>')
    return text


def render_floating_chatbot():
    if "fc_open"    not in st.session_state: st.session_state.fc_open    = False
    if "fc_history" not in st.session_state: st.session_state.fc_history = []

    # ── Handle chat input submission ──
    # st.chat_input must be called unconditionally (Streamlit rule)
    user_msg = st.chat_input("Talk to data bot", key="fc_chat_input")
    if user_msg and st.session_state.fc_open:
        resp = get_chat_response(
            user_msg, st.session_state.fc_history,
            page_context=st.session_state.get("page", "unknown")
        )
        st.session_state.fc_history.append({"user": user_msg, "bot": resp})
        st.rerun()

    # ── CSS: style everything ──
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* ── Move the native chat input bar to bottom-right inside the card ── */
    [data-testid="stBottom"] {
        position: fixed !important;
        bottom: 0px !important;
        right: 24px !important;
        width: 340px !important;
        left: auto !important;
        z-index: 9999999 !important;
        background: #fff !important;
        border-top: 1.5px solid #ebebeb !important;
        border-radius: 0 0 20px 20px !important;
        padding: 2px 0 4px 0 !important;
        box-shadow: 0 8px 30px rgba(0,0,0,.15) !important;
        margin: 0 !important;
    }
    [data-testid="stBottom"] > div {
        padding: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
    }
    [data-testid="stChatInput"] {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: .4rem .7rem !important;
        width: 100% !important;
        max-width: 100% !important;
    }
    [data-testid="stChatInput"] > div {
        width: 100% !important;
        max-width: 100% !important;
    }
    [data-testid="stChatInput"] textarea {
        font-size: .82rem !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #1a1a2e !important;
        background: transparent !important;
        width: 100% !important;
        min-height: 38px !important;
        line-height: 1.4 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder {
        color: #b8bcc8 !important; font-weight: 400 !important;
    }
    button[data-testid="stChatInputSubmitButton"] {
        background: linear-gradient(135deg,#c9a84c,#e8c96a) !important;
        border-radius: 50% !important; color: #fff !important;
        width: 34px !important; height: 34px !important;
    }

    /* ── Bubble button — fixed at bottom right ── */
    .fc-bubble-fixed {
        position: fixed !important;
        bottom: 24px !important;
        right: 24px !important;
        z-index: 9999999 !important;
    }
    .fc-bubble-fixed .stButton > button {
        width: 56px !important; height: 56px !important;
        border-radius: 50% !important;
        background: linear-gradient(135deg,#c9a84c,#e8c96a) !important;
        border: none !important; font-size: 1.5rem !important;
        box-shadow: 0 6px 20px rgba(201,168,76,.5),0 2px 8px rgba(0,0,0,.2) !important;
        color: #fff !important; padding: 0 !important;
        transition: transform .22s cubic-bezier(.34,1.56,.64,1), box-shadow .22s !important;
    }
    .fc-bubble-fixed .stButton > button:hover {
        transform: scale(1.12) translateY(-3px) !important;
        box-shadow: 0 12px 28px rgba(201,168,76,.55) !important;
    }

    /* ── Online dot ── */
    .fc-odot {
        position: fixed; bottom: 73px; right: 25px;
        width: 13px; height: 13px; background: #22c55e;
        border-radius: 50%; border: 2.5px solid #0d0d0d;
        z-index: 9999998; pointer-events: none;
        animation: fc-glow 2s ease-in-out infinite;
    }
    @keyframes fc-glow {
        0%,100% { box-shadow: 0 0 0 0 rgba(34,197,94,.6); }
        50%      { box-shadow: 0 0 0 6px rgba(34,197,94,0); }
    }

    /* ── Chat card shell ── */
    .fc-card {
        position: fixed !important;
        bottom: 90px !important;
        right: 24px !important;
        width: 340px !important;
        background: #f5f6fa;
        border-radius: 20px 20px 0 0;
        box-shadow: 0 -4px 30px rgba(0,0,0,.15), 0 20px 60px rgba(0,0,0,.2);
        overflow: hidden;
        display: flex; flex-direction: column;
        z-index: 9999998;
        animation: fc-pop .25s cubic-bezier(.34,1.56,.64,1);
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    @keyframes fc-pop {
        from { opacity:0; transform:scale(.88) translateY(14px); }
        to   { opacity:1; transform:scale(1) translateY(0); }
    }

    /* Header */
    .fc-hdr {
        background: linear-gradient(135deg,#c9a84c 0%,#e8c96a 55%,#c9a84c 100%);
        padding: .85rem 1rem;
        display: flex; align-items: center; justify-content: space-between;
        flex-shrink: 0;
    }
    .fc-hdr-l { display:flex; align-items:center; gap:.6rem; }
    .fc-av {
        width: 36px; height: 36px; border-radius: 50%;
        background: rgba(255,255,255,.25);
        display:flex; align-items:center; justify-content:center;
        font-size: 1.1rem; box-shadow: 0 2px 8px rgba(0,0,0,.15);
    }
    .fc-hn { font-size:.87rem; font-weight:800; color:#fff; }
    .fc-hs { font-size:.6rem; color:rgba(255,255,255,.88); font-weight:600;
             display:flex; align-items:center; gap:.3rem; margin-top:.04rem; }
    .fc-hsd { width:5px; height:5px; background:#fff; border-radius:50%;
              animation: fc-blink 1.5s ease-in-out infinite; }
    @keyframes fc-blink { 0%,100%{opacity:1;} 50%{opacity:.2;} }
    .fc-xbtn {
        background: rgba(255,255,255,.22); border:none; border-radius:50%;
        width:27px; height:27px; cursor:pointer; color:#fff;
        display:flex; align-items:center; justify-content:center;
        font-size:.75rem; transition:background .15s;
    }
    .fc-xbtn:hover { background:rgba(255,255,255,.4); }

    /* Messages */
    .fc-msgs {
        overflow-y: auto; padding: .85rem;
        display: flex; flex-direction: column; gap: .6rem;
        height: 280px; background: #f5f6fa;
        scrollbar-width: thin; scrollbar-color: #dde transparent;
    }
    .fc-msgs::-webkit-scrollbar { width:4px; }
    .fc-msgs::-webkit-scrollbar-thumb { background:#dde; border-radius:4px; }

    .fc-bm { display:flex; align-items:flex-start; gap:.4rem; align-self:flex-start; max-width:92%; }
    .fc-bav { width:26px; height:26px; border-radius:50%;
              background:linear-gradient(135deg,#c9a84c,#e8c96a);
              display:flex; align-items:center; justify-content:center;
              font-size:.68rem; flex-shrink:0; margin-top:2px; }
    .fc-bb { background:#ffffff !important; border-radius:4px 14px 14px 14px;
             padding:.5rem .75rem; font-size:.78rem; line-height:1.6;
             color:#000000 !important; box-shadow:0 2px 8px rgba(0,0,0,.07); word-break:break-word; }
    .fc-bb strong { color:#000000 !important; }
    .fc-bb em { color:#000000 !important; }

    .fc-um { display:flex; align-items:flex-end; gap:.4rem; align-self:flex-end; max-width:84%; }
    .fc-uav { width:26px; height:26px; border-radius:50%; background:#e4e6f0;
              display:flex; align-items:center; justify-content:center;
              font-size:.68rem; flex-shrink:0; }
    .fc-ub { background:linear-gradient(135deg,#c9a84c,#e8c96a);
             border-radius:14px 4px 14px 14px;
             padding:.5rem .75rem; font-size:.78rem; line-height:1.6;
             color:#fff; font-weight:600; word-break:break-word;
             box-shadow:0 3px 10px rgba(201,168,76,.4); }

    /* Suggestions */
    .fc-sugs { padding:.1rem .85rem .65rem; display:flex; flex-direction:column; gap:.28rem; background:#f5f6fa; }
    .fc-sug { background:#fff; border:1.5px solid #ead89a; border-radius:10px;
              padding:.38rem .7rem; font-size:.7rem; font-weight:600; color:#9a6f00;
              cursor:pointer; text-align:left; font-family:inherit; transition:all .15s; }
    .fc-sug:hover { background:#fef9ed; border-color:#c9a84c; }

    /* Powered */
    .fc-pw { text-align:center; padding:.28rem; font-size:.57rem; color:#c4c8d4;
             background:#fff; flex-shrink:0; }
    .fc-pw b { color:#c9a84c; }

    /* Shell (bubble + card wrapper) */
    .fc-shell {
        position: fixed !important; bottom: 24px !important; right: 24px !important;
        z-index: 9999999 !important; pointer-events: none;
    }
    .fc-shell * { pointer-events: auto; }
    .fc-bubble-row { display:flex; justify-content:flex-end; }
    </style>
    """, unsafe_allow_html=True)

    # ── Build messages HTML ──
    if st.session_state.fc_history:
        msgs_html = "".join(
            f'<div class="fc-um"><div class="fc-ub">{m["user"]}</div><div class="fc-uav">👤</div></div>'
            f'<div class="fc-bm"><div class="fc-bav">🤖</div><div class="fc-bb">{md_to_html(m["bot"])}</div></div>'
            for m in st.session_state.fc_history
        )
        sugs_html = ""
    else:
        msgs_html = '<div class="fc-bm"><div class="fc-bav">🤖</div><div class="fc-bb">👋 Hi! I\'m your <strong>DataSphere AI</strong>.<br>Ask me anything about global poverty, GDP, Gini index or the platform!</div></div>'
        sugs_html = """<div class="fc-sugs">
            <button class="fc-sug" onclick="fcSetInput(this)">What insights from Gini data?</button>
            <button class="fc-sug" onclick="fcSetInput(this)">Explain global poverty trends</button>
            <button class="fc-sug" onclick="fcSetInput(this)">How to use Compare feature?</button>
        </div>"""

    # Online dot
    st.markdown('<div class="fc-odot"></div>', unsafe_allow_html=True)

    if st.session_state.fc_open:
        card_html = (
            '<div class="fc-card">'
            '<div class="fc-hdr">'
            '<div class="fc-hdr-l">'
            '<div class="fc-av">🤖</div>'
            '<div>'
            '<div class="fc-hn">DataSphere AI</div>'
            '<div class="fc-hs"><span class="fc-hsd"></span>&nbsp;Online &bull; Ready to help</div>'
            '</div>'
            '</div>'
            '<button class="fc-xbtn" onclick="fcClose()">✕</button>'
            '</div>'
            f'<div class="fc-msgs" id="fc-msgs">{msgs_html}</div>'
            f'{sugs_html}'
            '<div class="fc-pw">Powered by <b>DataSphere</b></div>'
            '</div>'
        )
        st.markdown(card_html, unsafe_allow_html=True)

        # Inject JS separately via components.html so it actually executes
        components.html("""
        <script>
        function fcClose() {
            var card = window.parent.document.querySelector('.fc-card');
            if (card) card.style.display = 'none';
            var bottom = window.parent.document.querySelector('[data-testid="stBottom"]');
            if (bottom) bottom.style.display = 'none';
        }
        function fcSetInput(btn) {
            var ta = window.parent.document.querySelector('[data-testid="stChatInput"] textarea');
            if (ta) {
                var proto = Object.getOwnPropertyDescriptor(window.parent.HTMLTextAreaElement.prototype, 'value');
                proto.set.call(ta, btn.textContent);
                ta.dispatchEvent(new Event('input', {bubbles:true}));
                ta.focus();
            }
        }
        (function() {
            var m = window.parent.document.getElementById('fc-msgs');
            if (m) m.scrollTop = m.scrollHeight;
        })();
        </script>
        """, height=0)

        # Bubble fixed at bottom-right shows X when open
        st.markdown('<div class="fc-bubble-fixed">', unsafe_allow_html=True)
        if st.button("✕", key="fc_bubble_btn"):
            st.session_state.fc_open = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        # Hide the chat input bar when closed
        st.markdown("""
        <style>
        [data-testid="stBottom"] { display: none !important; }
        </style>
        """, unsafe_allow_html=True)

        # Bubble fixed at bottom-right
        st.markdown('<div class="fc-bubble-fixed">', unsafe_allow_html=True)
        if st.button("💬", key="fc_bubble_btn"):
            st.session_state.fc_open = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)