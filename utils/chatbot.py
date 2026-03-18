import streamlit as st
import streamlit.components.v1 as components
from chatbot_engine import get_chat_response
import json


def render_floating_chatbot():
    """
    Floating chatbot widget.
    NO Streamlit forms — zero UI leakage.
    Communication via st.query_params (Streamlit watches these automatically).
    The 'page' session state is preserved — we restore it before rerunning.
    """

    # Init state
    if "fc_open"    not in st.session_state: st.session_state.fc_open    = False
    if "fc_history" not in st.session_state: st.session_state.fc_history = []

    # ── Handle chatbot query params (checked every render) ──
    qp = st.query_params.to_dict()

    if "_fc_send" in qp:
        msg = qp.get("_fc_send", "").strip()
        st.query_params.clear()
        if msg:
            resp = get_chat_response(
                msg, st.session_state.fc_history,
                page_context=st.session_state.get("page", "unknown")
            )
            st.session_state.fc_history.append({"user": msg, "bot": resp})
        st.session_state.fc_open = True
        st.rerun()
        return

    if "_fc_clear" in qp:
        st.query_params.clear()
        st.session_state.fc_history = []
        st.session_state.fc_open    = True
        st.rerun()
        return

    if "_fc_close" in qp:
        st.query_params.clear()
        st.session_state.fc_open = False
        st.rerun()
        return

    # ── Build iframe data ──
    msgs_json  = json.dumps([
        item
        for m in st.session_state.fc_history
        for item in [
            {"role": "user", "text": m["user"]},
            {"role": "bot",  "text": m["bot"]}
        ]
    ])
    is_open_js = "true" if st.session_state.fc_open else "false"

    # Current base URL without chatbot params (safe for iframe to navigate to)
    # We embed the Streamlit port so iframe can address the parent correctly
    html = ("""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box;}
html,body{background:transparent;overflow:hidden;width:100%;height:100%;font-family:'Plus Jakarta Sans',sans-serif;}
#app{position:fixed;bottom:24px;right:24px;display:flex;flex-direction:column;align-items:flex-end;gap:12px;z-index:2147483647;}
#odot{position:fixed;bottom:74px;right:25px;width:13px;height:13px;background:#22c55e;border-radius:50%;border:2.5px solid #0a0a14;z-index:2147483646;pointer-events:none;animation:glow 2s ease-in-out infinite;}
@keyframes glow{0%,100%{box-shadow:0 0 0 0 rgba(34,197,94,.6);}50%{box-shadow:0 0 0 5px rgba(34,197,94,0);}}
#card{width:340px;background:#f5f6fa;border-radius:20px;box-shadow:0 20px 60px rgba(0,0,0,.25),0 4px 16px rgba(0,0,0,.12);overflow:hidden;display:none;flex-direction:column;transform-origin:bottom right;animation:pop .25s cubic-bezier(.34,1.56,.64,1);}
#card.open{display:flex;}
@keyframes pop{from{opacity:0;transform:scale(.85) translateY(14px);}to{opacity:1;transform:scale(1) translateY(0);}}
#hdr{background:linear-gradient(135deg,#c9a84c 0%,#e8c96a 55%,#c9a84c 100%);padding:.85rem 1rem;display:flex;align-items:center;justify-content:space-between;flex-shrink:0;}
.hl{display:flex;align-items:center;gap:.6rem;}
.hav{width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;font-size:1.2rem;box-shadow:0 2px 8px rgba(0,0,0,.15);}
.htitle{font-size:.88rem;font-weight:800;color:#fff;}
.hstatus{font-size:.6rem;color:rgba(255,255,255,.88);font-weight:600;display:flex;align-items:center;gap:.3rem;margin-top:.06rem;}
.hsdot{width:5px;height:5px;background:#fff;border-radius:50%;animation:blink 1.5s ease-in-out infinite;}
@keyframes blink{0%,100%{opacity:1;}50%{opacity:.25;}}
#xbtn{background:rgba(255,255,255,.22);border:none;border-radius:50%;width:27px;height:27px;cursor:pointer;color:#fff;font-size:.72rem;display:flex;align-items:center;justify-content:center;transition:background .15s;}
#xbtn:hover{background:rgba(255,255,255,.38);}
#msgs{flex:1;overflow-y:auto;padding:.9rem .85rem;display:flex;flex-direction:column;gap:.65rem;min-height:220px;max-height:300px;background:#f5f6fa;scrollbar-width:thin;scrollbar-color:#dde transparent;}
#msgs::-webkit-scrollbar{width:4px;}
#msgs::-webkit-scrollbar-thumb{background:#dde;border-radius:4px;}
.bm{display:flex;align-items:flex-start;gap:.45rem;align-self:flex-start;max-width:90%;}
.bav{width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#c9a84c,#e8c96a);display:flex;align-items:center;justify-content:center;font-size:.72rem;flex-shrink:0;margin-top:2px;box-shadow:0 2px 6px rgba(201,168,76,.3);}
.bbub{background:#fff;border-radius:4px 16px 16px 16px;padding:.55rem .8rem;font-size:.78rem;line-height:1.6;color:#1a1a2e;box-shadow:0 2px 8px rgba(0,0,0,.07);word-break:break-word;}
.um{display:flex;align-items:flex-end;gap:.45rem;align-self:flex-end;max-width:82%;}
.uav{width:28px;height:28px;border-radius:50%;background:#e4e6f0;display:flex;align-items:center;justify-content:center;font-size:.72rem;flex-shrink:0;}
.ubub{background:linear-gradient(135deg,#c9a84c,#e8c96a);border-radius:16px 4px 16px 16px;padding:.55rem .8rem;font-size:.78rem;line-height:1.6;color:#fff;font-weight:600;box-shadow:0 3px 10px rgba(201,168,76,.4);word-break:break-word;}
.typing{display:flex;gap:4px;padding:.3rem .4rem;align-items:center;}
.typing span{width:7px;height:7px;background:#ccc;border-radius:50%;animation:tdot .8s ease-in-out infinite;}
.typing span:nth-child(2){animation-delay:.16s;}
.typing span:nth-child(3){animation-delay:.32s;}
@keyframes tdot{0%,100%{transform:translateY(0);}50%{transform:translateY(-5px);}}
#sugs{padding:.1rem .85rem .7rem;display:flex;flex-direction:column;gap:.3rem;background:#f5f6fa;}
.sg{background:#fff;border:1.5px solid #ead89a;border-radius:10px;padding:.4rem .72rem;font-size:.7rem;font-weight:600;color:#9a6f00;cursor:pointer;text-align:left;font-family:inherit;transition:all .15s;}
.sg:hover{background:#fef9ed;border-color:#c9a84c;}
#irow{border-top:1.5px solid #ebebeb;padding:.6rem .8rem;background:#fff;display:flex;align-items:center;gap:.45rem;flex-shrink:0;}
#minp{flex:1;border:none;outline:none;font-size:.8rem;color:#1a1a2e;background:transparent;font-family:inherit;font-weight:500;}
#minp::placeholder{color:#b8bcc8;font-weight:400;}
#sbtn{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#c9a84c,#e8c96a);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:.85rem;color:#fff;box-shadow:0 3px 10px rgba(201,168,76,.45);transition:all .18s;flex-shrink:0;}
#sbtn:hover{transform:scale(1.12);}
.powered{text-align:center;padding:.3rem;font-size:.58rem;color:#c4c8d4;background:#fff;border-top:1px solid #f0f0f5;flex-shrink:0;}
.powered b{color:#c9a84c;}
#bubble{width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#c9a84c,#e8c96a);border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:1.4rem;box-shadow:0 6px 20px rgba(201,168,76,.5),0 2px 8px rgba(0,0,0,.2);transition:transform .22s cubic-bezier(.34,1.56,.64,1),box-shadow .22s;}
#bubble:hover{transform:scale(1.12) translateY(-3px);}
</style>
</head>
<body>
<div id="odot"></div>
<div id="app">
  <div id="card">
    <div id="hdr">
      <div class="hl">
        <div class="hav">&#129302;</div>
        <div>
          <div class="htitle">DataSphere AI</div>
          <div class="hstatus"><span class="hsdot"></span>&nbsp;Online &bull; Ready to help</div>
        </div>
      </div>
      <button id="xbtn" onclick="doClose()">&#10005;</button>
    </div>
    <div id="msgs"></div>
    <div id="sugs"></div>
    <div id="irow">
      <input id="minp" type="text" placeholder="Talk to data bot" autocomplete="off"/>
      <button id="sbtn" onclick="sendMsg()">&#9658;</button>
    </div>
    <div class="powered">Powered by <b>DataSphere</b></div>
  </div>
  <button id="bubble" onclick="doOpen()">&#128172;</button>
</div>

<script>
var MSGS    = """ + msgs_json + """;
var IS_OPEN = """ + is_open_js + """;
var SUGS    = ["What insights from Gini data?","Explain global poverty trends","How to use Compare feature?"];

/* Get the parent Streamlit URL and add a chatbot param, then set it.
   Streamlit's st.query_params watches URL changes and triggers rerun. */
function callStreamlit(paramKey, paramVal) {
  try {
    var parentUrl = new URL(window.parent.location.href);
    // IMPORTANT: preserve any existing params Streamlit needs
    // Remove old fc params first
    parentUrl.searchParams.delete('_fc_send');
    parentUrl.searchParams.delete('_fc_clear');
    parentUrl.searchParams.delete('_fc_close');
    // Set new one
    parentUrl.searchParams.set(paramKey, paramVal);
    // Navigate parent — Streamlit will catch _fc_* params and rerun
    // while preserving session state (page stays the same)
    window.parent.location.href = parentUrl.toString();
  } catch(e) {
    console.warn('callStreamlit error:', e);
  }
}

function addMsg(role, html) {
  var box = document.getElementById('msgs');
  var w   = document.createElement('div');
  if (role === 'user') {
    w.className = 'um';
    w.innerHTML = '<div class="ubub">' + html + '</div><div class="uav">&#128100;</div>';
  } else {
    w.className = 'bm';
    w.innerHTML = '<div class="bav">&#129302;</div><div class="bbub">' + html + '</div>';
  }
  box.appendChild(w);
  box.scrollTop = box.scrollHeight;
}

function showTyping() {
  var box = document.getElementById('msgs');
  var w   = document.createElement('div'); w.className='bm'; w.id='typing-ind';
  w.innerHTML='<div class="bav">&#129302;</div><div class="bbub"><div class="typing"><span></span><span></span><span></span></div></div>';
  box.appendChild(w); box.scrollTop=box.scrollHeight;
}

function sendMsg() {
  var inp = document.getElementById('minp');
  var txt = inp.value.trim(); if (!txt) return;
  inp.value = '';
  addMsg('user', txt); showTyping();
  document.getElementById('sugs').innerHTML = '';
  callStreamlit('_fc_send', txt);
}

function doOpen() {
  document.getElementById('card').classList.add('open');
  document.getElementById('bubble').style.display = 'none';
  document.getElementById('msgs').scrollTop = 9999;
}

function doClose() {
  document.getElementById('card').classList.remove('open');
  document.getElementById('bubble').style.display = 'flex';
  callStreamlit('_fc_close', '1');
}

window.addEventListener('load', function() {
  if (IS_OPEN) {
    document.getElementById('card').classList.add('open');
    document.getElementById('bubble').style.display = 'none';
  }
  var sugs = document.getElementById('sugs');
  if (MSGS.length === 0) {
    addMsg('bot', "&#128075; Hi! I'm your <strong>DataSphere AI</strong>.<br>Ask me anything about global poverty, GDP, Gini index or the platform!");
    SUGS.forEach(function(s) {
      var b = document.createElement('button'); b.className='sg'; b.textContent=s;
      b.onclick = function() { document.getElementById('minp').value=s; sugs.innerHTML=''; sendMsg(); };
      sugs.appendChild(b);
    });
  } else {
    MSGS.forEach(function(m){ addMsg(m.role, m.text); });
    sugs.innerHTML='';
  }
  document.getElementById('minp').addEventListener('keydown', function(e){
    if (e.key==='Enter') { e.preventDefault(); sendMsg(); }
  });
  document.getElementById('msgs').scrollTop = 9999;
});
</script>
</body>
</html>""")

    components.html(html, height=1, scrolling=False)