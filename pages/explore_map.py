import streamlit as st
import streamlit.components.v1 as components
from utils.ui_components import inject_custom_css, inject_bg

def render_explore_map():
    inject_custom_css()
    inject_bg()
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<script src="https://d3js.org/d3.v7.min.js"></script>
<script src="https://unpkg.com/topojson@3"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
html,body{width:100%;background:transparent;color:#eee8d5;font-family:'Plus Jakarta Sans',sans-serif;overflow-x:hidden;overflow-y:auto;}html::-webkit-scrollbar,body::-webkit-scrollbar{width:0;display:none;}html,body{scrollbar-width:none;-ms-overflow-style:none;}
.wrap{padding:0.5rem;}
.map-card{background:rgba(14,14,14,0.85);backdrop-filter:blur(14px);border-radius:20px;padding:1.5rem;border:1px solid rgba(201,168,76,0.18);box-shadow:0 20px 50px rgba(0,0,0,0.5);}
.map-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:1rem;flex-wrap:wrap;gap:0.8rem;}
.map-title{font-family:'Syne',sans-serif;font-size:1.7rem;font-weight:800;color:#fff;}
.map-title span{color:#c9a84c;}
.map-sub{font-size:0.72rem;color:rgba(201,168,76,0.7);margin-top:0.25rem;font-weight:600;letter-spacing:0.08em;}
.map-meta{font-size:0.65rem;color:rgba(255,255,255,0.28);margin-top:0.15rem;}
.cntbadge{display:inline-block;background:rgba(201,168,76,0.12);border:1px solid rgba(201,168,76,0.25);border-radius:5px;padding:0.1rem 0.5rem;font-size:0.65rem;color:#c9a84c;font-weight:700;margin-left:0.4rem;vertical-align:middle;}
.legend{display:flex;gap:1rem;background:rgba(0,0,0,0.4);padding:0.5rem 1rem;border-radius:10px;border:1px solid rgba(255,255,255,0.06);align-self:flex-start;flex-wrap:wrap;}
.l-item{display:flex;align-items:center;gap:0.4rem;font-size:0.68rem;color:rgba(255,255,255,0.5);font-weight:700;text-transform:uppercase;}
.l-dot{width:9px;height:9px;border-radius:3px;}
#world-map{width:100%;height:440px;}
.country{stroke:rgba(255,255,255,0.08);stroke-width:0.5px;transition:all 0.3s;cursor:pointer;}
.country.no-data{cursor:default;opacity:0.5;}

/* TOOLTIP */
.tt{position:fixed;background:rgba(4,6,14,0.97);padding:0.9rem 1.1rem;border-radius:12px;border:1px solid rgba(201,168,76,0.35);box-shadow:0 16px 40px rgba(0,0,0,0.7);pointer-events:none;opacity:0;transition:opacity 0.15s,transform 0.15s;z-index:99999;min-width:220px;transform:translateY(6px);}
.tt.show{opacity:1;transform:translateY(0);}
.tt h3{font-family:'Syne',sans-serif;font-size:0.95rem;color:#fff;margin-bottom:0.5rem;padding-bottom:0.4rem;border-bottom:1px solid rgba(201,168,76,0.18);}
.tr{display:flex;justify-content:space-between;align-items:center;padding:0.18rem 0;font-size:0.73rem;gap:0.8rem;}
.tl{color:rgba(255,255,255,0.4);white-space:nowrap;}
.tv{font-weight:700;color:#c9a84c;white-space:nowrap;}
.tv.g{color:#10b981;}.tv.r{color:#ef4444;}.tv.y{color:#f59e0b;}
.th{margin-top:0.6rem;padding-top:0.45rem;border-top:1px solid rgba(255,255,255,0.06);font-size:0.65rem;color:rgba(201,168,76,0.45);text-align:center;font-weight:600;}
.tnd{color:rgba(255,255,255,0.3);font-size:0.75rem;text-align:center;padding:0.3rem 0;font-style:italic;}

/* DETAIL PANEL */
#dp{display:none;margin-top:1.2rem;background:rgba(8,10,18,0.92);border-radius:18px;border:1px solid rgba(201,168,76,0.18);padding:1.5rem;animation:su 0.35s ease;}
#dp.open{display:block;}
@keyframes su{from{opacity:0;transform:translateY(16px);}to{opacity:1;transform:translateY(0);}}
.ph{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:1.2rem;gap:1rem;flex-wrap:wrap;}
.pname{font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;color:#fff;}
.preg{font-size:0.75rem;color:#c9a84c;font-weight:600;margin-top:0.2rem;}
.cbtn{background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);color:#888;border-radius:8px;padding:0.35rem 0.8rem;cursor:pointer;font-size:0.75rem;font-weight:700;transition:all 0.2s;white-space:nowrap;}
.cbtn:hover{background:rgba(255,60,60,0.12);border-color:rgba(255,60,60,0.35);color:#f87171;}

/* KPI CARDS */
.krow{display:grid;grid-template-columns:repeat(4,1fr);gap:0.8rem;margin-bottom:1.4rem;}
.kbox{background:rgba(201,168,76,0.04);border:1px solid rgba(201,168,76,0.13);border-radius:12px;padding:0.8rem 1rem;text-align:center;}
.klbl{font-size:0.62rem;color:rgba(255,255,255,0.38);text-transform:uppercase;letter-spacing:0.08em;font-weight:700;margin-bottom:0.35rem;}
.kval{font-family:'Syne',sans-serif;font-size:1.35rem;font-weight:800;color:#c9a84c;}
.ksub{font-size:0.62rem;color:rgba(255,255,255,0.28);margin-top:0.15rem;}

/* HISTORICAL CHARTS - 3 col top row, 2 col bottom row */
.hgrid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.9rem;margin-bottom:1rem;}
.hgrid2{display:grid;grid-template-columns:1fr 1fr;gap:0.9rem;margin-bottom:1rem;}.hgrid2 .cbox{min-height:240px;}.hgrid .cbox{min-height:220px;}
.cbox{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:12px;padding:1rem;}
.ctitle{font-size:0.7rem;font-weight:700;color:rgba(255,255,255,0.55);text-transform:uppercase;letter-spacing:0.06em;margin-bottom:0.7rem;display:flex;align-items:center;gap:0.4rem;}
.badge{background:rgba(201,168,76,0.13);color:#c9a84c;font-size:0.57rem;padding:0.12rem 0.45rem;border-radius:3px;}
.badge.pred{background:rgba(99,102,241,0.13);color:#a5b4fc;}
canvas{max-height:180px;}

/* FORECAST SECTION */
.fsec{background:rgba(99,102,241,0.04);border:1px solid rgba(99,102,241,0.2);border-radius:14px;padding:1.2rem;margin-bottom:0.5rem;}
.fgrid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.9rem;margin-top:0.8rem;}
.fcard{background:rgba(255,255,255,0.02);border-radius:10px;padding:0.9rem;border:1px solid rgba(255,255,255,0.05);}
.fchead{font-size:0.65rem;font-weight:700;text-transform:uppercase;letter-spacing:0.07em;margin-bottom:0.5rem;display:flex;align-items:center;gap:0.4rem;}
.fdot{width:7px;height:7px;border-radius:50%;}
.fcanvas{max-height:150px!important;}

/* TREND SUMMARY */
.tsum{display:grid;grid-template-columns:repeat(3,1fr);gap:0.7rem;margin-top:0.9rem;}
.tsitem{background:rgba(255,255,255,0.02);border-radius:9px;padding:0.7rem;text-align:center;border:1px solid rgba(255,255,255,0.05);}
.tslbl{font-size:0.6rem;color:rgba(255,255,255,0.38);text-transform:uppercase;letter-spacing:0.06em;font-weight:700;margin-bottom:0.25rem;}
.tsnow{font-size:1rem;font-weight:800;font-family:'Syne',sans-serif;}
.tsarr{font-size:0.7rem;color:rgba(255,255,255,0.25);margin:0.15rem 0;}
.tsfut{font-size:0.9rem;font-weight:700;font-family:'Syne',sans-serif;}
.tstrend{font-size:0.6rem;margin-top:0.25rem;padding:0.15rem 0.45rem;border-radius:4px;display:inline-block;font-weight:700;}
.imp{background:rgba(16,185,129,0.13);color:#34d399;}
.wrs{background:rgba(239,68,68,0.13);color:#f87171;}
.stb{background:rgba(255,255,255,0.07);color:rgba(255,255,255,0.38);}
.pnote{font-size:0.63rem;color:rgba(165,180,252,0.4);text-align:center;font-style:italic;margin-top:0.7rem;}

@media(max-width:650px){.krow{grid-template-columns:1fr 1fr;}.hgrid,.hgrid2,.fgrid,.tsum{grid-template-columns:1fr;}}
</style>
</head>
<body>
<div class="wrap">
<div class="map-card">
  <div class="map-header">
    <div>
      <div class="map-title">Global <span>Analysis</span> Map <span class="cntbadge">166 countries</span></div>
      <div class="map-sub">&#9654; CLICK ANY HIGHLIGHTED COUNTRY FOR DATA &amp; 2030 FORECAST</div>
      <div class="map-meta">Source: World Bank / IMF &middot; Historical 2016&ndash;2020 &middot; Grey = no data</div>
    </div>
    <div class="legend">
      <div class="l-item"><div class="l-dot" style="background:#10b981;"></div>Low Gini &lt;37</div>
      <div class="l-item"><div class="l-dot" style="background:#c9a84c;"></div>Mid 37&ndash;50</div>
      <div class="l-item"><div class="l-dot" style="background:#ef4444;"></div>High &gt;50</div>
    </div>
  </div>

  <div id="world-map"></div>

  <div class="tt" id="tt"><h3 id="ttN"></h3><div id="ttB"></div></div>

  <div id="dp">
    <div class="ph">
      <div><div class="pname" id="pN"></div><div class="preg" id="pR"></div></div>
      <button class="cbtn" onclick="closePanel()">&#10005; Close</button>
    </div>

    <div class="krow">
      <div class="kbox"><div class="klbl">Gini Index</div><div class="kval" id="kG">-</div><div class="ksub">Inequality</div></div>
      <div class="kbox"><div class="klbl">Poverty Rate</div><div class="kval" id="kP">-</div><div class="ksub">% below $2.15/day</div></div>
      <div class="kbox"><div class="klbl">GDP per Capita</div><div class="kval" id="kD">-</div><div class="ksub">USD (2020)</div></div>
      <div class="kbox"><div class="klbl">Unemployment</div><div class="kval" id="kU">-</div><div class="ksub">% labor force</div></div>
    </div>

    <!-- Top row: Poverty | Unemployment | Gini -->
    <div class="hgrid">
      <div class="cbox"><div class="ctitle">📉 Poverty Rate <span class="badge">2016–2020</span></div><canvas id="cP"></canvas></div>
      <div class="cbox"><div class="ctitle">💼 Unemployment <span class="badge">2016–2020</span></div><canvas id="cU"></canvas></div>
      <div class="cbox"><div class="ctitle">⚖️ Gini Index <span class="badge">2016–2020</span></div><canvas id="cG"></canvas></div>
    </div>

    <!-- Bottom row: GDP over years (full width) | GDP Growth Rate -->
    <div class="hgrid2">
      <div class="cbox" style="grid-column:1/-1;">
        <div class="ctitle">💰 GDP per Capita <span class="badge">USD 2016–2020</span></div>
        <canvas id="cD" style="max-height:150px;"></canvas>
      </div>
      <div class="cbox">
        <div class="ctitle">📈 GDP Growth Rate <span class="badge">% year-on-year</span></div>
        <canvas id="cDG"></canvas>
      </div>
      <div class="cbox">
        <div class="ctitle">📊 Poverty Gap <span class="badge">% depth of poverty</span></div>
        <canvas id="cPG"></canvas>
      </div>
    </div>

    <!-- Forecast Section -->
    <div class="fsec">
      <div class="ctitle" style="margin-bottom:0.2rem;">🔮 Predictive Forecast 2021–2030 <span class="badge pred">AI Projection</span></div>
      <div style="font-size:0.65rem;color:rgba(255,255,255,0.3);">Each chart shows solid historical line + dashed 2030 projection</div>
      <div class="fgrid">
        <div class="fcard">
          <div class="fchead"><span class="fdot" style="background:#ef4444;"></span><span style="color:#f87171;">Poverty Rate %</span></div>
          <canvas id="fP" class="fcanvas"></canvas>
        </div>
        <div class="fcard">
          <div class="fchead"><span class="fdot" style="background:#a5b4fc;"></span><span style="color:#a5b4fc;">Unemployment %</span></div>
          <canvas id="fU" class="fcanvas"></canvas>
        </div>
        <div class="fcard">
          <div class="fchead"><span class="fdot" style="background:#c9a84c;"></span><span style="color:#c9a84c;">Gini Index</span></div>
          <canvas id="fG" class="fcanvas"></canvas>
        </div>
      </div>
      <div class="tsum" id="tsum"></div>
      <div class="pnote">&#9888; Linear regression on 2016–2020 data. Real outcomes depend on policy &amp; global conditions.</div>
    </div>
  </div>
</div>
</div>

<script>
const D={"United States of America":{"region":"North America","gini":41.4,"poverty":1.2,"gdp":63543,"unemp":8.1,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[40.1,40.5,40.8,41.1,41.4],"povH":[1.0,0.9,0.8,0.9,1.2],"gdpH":[57904,59928,62996,65280,63543],"unempH":[4.7,4.4,3.9,3.7,8.1]},"Canada":{"region":"North America","gini":33.3,"poverty":0.5,"gdp":43242,"unemp":9.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[33.5,33.4,33.3,33.2,33.3],"povH":[0.7,0.6,0.5,0.5,0.5],"gdpH":[42349,45002,46214,46212,43242],"unempH":[7.0,6.3,5.8,5.7,9.5]},"Mexico":{"region":"Latin America","gini":45.4,"poverty":2.9,"gdp":8329,"unemp":4.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[48.5,47.9,47.1,46.5,45.4],"povH":[5.4,4.8,4.1,3.5,2.9],"gdpH":[8201,9304,9673,9946,8329],"unempH":[3.9,3.4,3.3,3.5,4.5]},"Guatemala":{"region":"Central America","gini":48.3,"poverty":8.7,"gdp":4604,"unemp":2.5,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[50.2,49.8,49.3,48.8,48.3],"povH":[11.2,10.5,9.8,9.2,8.7],"gdpH":[4117,4310,4476,4605,4604],"unempH":[2.7,2.6,2.6,2.5,2.5]},"Honduras":{"region":"Central America","gini":52.1,"poverty":17.2,"gdp":2407,"unemp":6.3,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[53.5,53.1,52.8,52.4,52.1],"povH":[20.5,19.7,18.9,18.1,17.2],"gdpH":[2332,2455,2583,2668,2407],"unempH":[5.8,5.7,5.7,5.8,6.3]},"Costa Rica":{"region":"Central America","gini":49.3,"poverty":1.1,"gdp":11889,"unemp":19.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[48.5,48.7,49.0,49.2,49.3],"povH":[1.3,1.2,1.1,1.1,1.1],"gdpH":[10994,11543,12026,12227,11889],"unempH":[9.5,9.1,10.3,12.4,19.5]},"Panama":{"region":"Central America","gini":49.2,"poverty":3.7,"gdp":13674,"unemp":18.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[50.1,49.8,49.6,49.4,49.2],"povH":[4.8,4.3,3.9,3.7,3.7],"gdpH":[12991,13958,14922,15731,13674],"unempH":[5.9,6.1,6.0,7.1,18.5]},"Nicaragua":{"region":"Central America","gini":46.2,"poverty":3.8,"gdp":1900,"unemp":5.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[47.5,47.0,46.8,46.5,46.2],"povH":[5.2,4.8,4.4,4.1,3.8],"gdpH":[2052,2100,2028,1884,1900],"unempH":[6.2,3.7,5.6,6.2,5.4]},"El Salvador":{"region":"Central America","gini":38.6,"poverty":1.7,"gdp":4190,"unemp":6.9,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[39.5,39.2,38.9,38.7,38.6],"povH":[2.5,2.1,1.9,1.8,1.7],"gdpH":[3848,3972,4067,4187,4190],"unempH":[7.0,7.0,6.3,6.9,6.9]},"Cuba":{"region":"Caribbean","gini":38.0,"poverty":1.5,"gdp":8821,"unemp":1.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[38.5,38.3,38.1,38.0,38.0],"povH":[2.0,1.8,1.6,1.5,1.5],"gdpH":[8558,8722,8830,8903,8821],"unempH":[2.0,1.8,1.7,1.6,1.5]},"Haiti":{"region":"Caribbean","gini":41.1,"poverty":58.5,"gdp":1665,"unemp":13.7,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[41.6,41.4,41.3,41.2,41.1],"povH":[62.5,61.3,60.4,59.3,58.5],"gdpH":[1812,1826,1817,1773,1665],"unempH":[13.5,13.5,13.6,13.7,13.7]},"Dominican Republic":{"region":"Caribbean","gini":39.6,"poverty":2.4,"gdp":7832,"unemp":6.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[41.2,40.7,40.3,40.0,39.6],"povH":[3.5,3.1,2.8,2.6,2.4],"gdpH":[7025,7521,8161,8654,7832],"unempH":[7.1,5.5,5.7,6.0,6.2]},"Jamaica":{"region":"Caribbean","gini":35.7,"poverty":0.5,"gdp":4929,"unemp":7.2,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[36.5,36.2,36.0,35.8,35.7],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[4810,5006,5261,5480,4929],"unempH":[13.2,11.7,9.1,7.7,7.2]},"Trinidad and Tobago":{"region":"Caribbean","gini":40.3,"poverty":0.2,"gdp":15368,"unemp":4.3,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[40.8,40.6,40.5,40.4,40.3],"povH":[0.3,0.3,0.2,0.2,0.2],"gdpH":[15862,15411,16047,16506,15368],"unempH":[4.0,4.2,3.9,4.1,4.3]},"Brazil":{"region":"South America","gini":53.4,"poverty":6.5,"gdp":6797,"unemp":13.5,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[58.2,57.1,56.0,55.2,53.4],"povH":[12.1,10.8,9.2,8.0,6.5],"gdpH":[8727,9821,8920,8717,6797],"unempH":[11.5,12.8,12.3,11.9,13.5]},"Colombia":{"region":"South America","gini":51.3,"poverty":8.0,"gdp":5332,"unemp":12.0,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[52.4,51.9,51.5,51.1,51.3],"povH":[12.4,10.9,10.0,9.0,8.0],"gdpH":[5806,6273,6652,6426,5332],"unempH":[9.2,9.3,9.7,10.5,12.0]},"Argentina":{"region":"South America","gini":42.9,"poverty":1.7,"gdp":8442,"unemp":11.0,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[42.0,41.8,42.2,42.5,42.9],"povH":[1.9,1.8,1.8,1.8,1.7],"gdpH":[12654,14613,11633,9892,8442],"unempH":[8.5,8.4,9.2,9.8,11.0]},"Chile":{"region":"South America","gini":44.4,"poverty":1.3,"gdp":13231,"unemp":10.8,"incomeGroup":"High","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[47.2,46.5,45.8,45.1,44.4],"povH":[2.0,1.8,1.6,1.4,1.3],"gdpH":[13793,15002,16080,14896,13231],"unempH":[6.5,6.7,7.0,7.2,10.8]},"Peru":{"region":"South America","gini":43.8,"poverty":3.0,"gdp":6014,"unemp":7.7,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[44.7,44.3,44.0,43.8,43.8],"povH":[4.1,3.8,3.5,3.2,3.0],"gdpH":[6199,6697,6941,7017,6014],"unempH":[6.7,6.9,6.7,6.6,7.7]},"Venezuela":{"region":"South America","gini":44.8,"poverty":33.1,"gdp":1549,"unemp":7.0,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[46.0,45.5,45.1,44.9,44.8],"povH":[41.0,39.5,37.1,35.0,33.1],"gdpH":[9256,6040,3371,2299,1549],"unempH":[7.3,26.4,35.0,50.3,7.0]},"Ecuador":{"region":"South America","gini":47.3,"poverty":3.8,"gdp":5590,"unemp":5.9,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[46.0,46.5,47.0,47.2,47.3],"povH":[5.5,5.0,4.6,4.2,3.8],"gdpH":[5806,6019,6174,6136,5590],"unempH":[5.2,4.6,3.7,3.8,5.9]},"Bolivia":{"region":"South America","gini":42.2,"poverty":3.5,"gdp":3310,"unemp":7.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[46.5,45.0,43.8,42.8,42.2],"povH":[5.8,5.2,4.5,4.0,3.5],"gdpH":[3016,3210,3396,3552,3310],"unempH":[4.3,4.0,3.5,4.5,7.3]},"Paraguay":{"region":"South America","gini":45.7,"poverty":1.8,"gdp":5005,"unemp":7.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[47.9,47.5,46.9,46.3,45.7],"povH":[2.3,2.1,2.0,1.9,1.8],"gdpH":[4074,4375,4564,4958,5005],"unempH":[6.0,5.7,6.1,6.5,7.2]},"Uruguay":{"region":"South America","gini":39.7,"poverty":0.1,"gdp":15756,"unemp":10.1,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[41.0,40.5,39.8,39.7,39.7],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[15536,16576,17275,16191,15756],"unempH":[7.8,7.9,8.3,8.9,10.1]},"Guyana":{"region":"South America","gini":41.2,"poverty":3.2,"gdp":7838,"unemp":11.0,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[41.8,41.6,41.4,41.3,41.2],"povH":[3.8,3.6,3.4,3.3,3.2],"gdpH":[4484,4736,5093,6706,7838],"unempH":[12.4,12.0,11.8,11.4,11.0]},"Suriname":{"region":"South America","gini":57.9,"poverty":2.5,"gdp":5765,"unemp":9.2,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[58.5,58.3,58.1,58.0,57.9],"povH":[3.1,2.9,2.7,2.6,2.5],"gdpH":[6230,6197,6458,6672,5765],"unempH":[8.0,8.3,8.4,8.8,9.2]},"Germany":{"region":"Europe","gini":31.7,"poverty":0.1,"gdp":45724,"unemp":3.8,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[29.5,30.1,30.8,31.2,31.7],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[42117,44470,47603,46468,45724],"unempH":[4.1,3.8,3.4,3.2,3.8]},"France":{"region":"Europe","gini":31.6,"poverty":0.1,"gdp":38625,"unemp":8.0,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[29.3,29.5,30.1,30.8,31.6],"povH":[0.2,0.2,0.2,0.1,0.1],"gdpH":[36573,38477,40896,40494,38625],"unempH":[10.1,9.4,9.0,8.5,8.0]},"United Kingdom":{"region":"Europe","gini":35.1,"poverty":0.3,"gdp":40284,"unemp":4.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[33.2,33.5,34.0,34.5,35.1],"povH":[0.4,0.4,0.3,0.3,0.3],"gdpH":[40412,40322,43043,42944,40284],"unempH":[4.8,4.4,4.1,3.8,4.5]},"Italy":{"region":"Europe","gini":35.9,"poverty":0.3,"gdp":31714,"unemp":9.3,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[33.8,34.2,34.7,35.3,35.9],"povH":[0.4,0.4,0.4,0.3,0.3],"gdpH":[30921,32301,33933,33207,31714],"unempH":[11.7,11.2,10.6,9.9,9.3]},"Spain":{"region":"Europe","gini":34.3,"poverty":1.4,"gdp":27059,"unemp":15.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.5,34.1,33.7,33.3,34.3],"povH":[1.6,1.5,1.4,1.3,1.4],"gdpH":[26519,28181,30388,29600,27059],"unempH":[19.6,17.2,15.3,14.1,15.5]},"Portugal":{"region":"Europe","gini":33.5,"poverty":0.1,"gdp":22188,"unemp":6.9,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[35.5,34.8,33.5,32.8,33.5],"povH":[0.2,0.2,0.2,0.1,0.1],"gdpH":[20012,21600,23237,23162,22188],"unempH":[11.2,9.0,7.0,6.5,6.9]},"Netherlands":{"region":"Europe","gini":28.2,"poverty":0.1,"gdp":52331,"unemp":3.8,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[28.5,28.3,28.2,28.1,28.2],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[44952,48272,53016,52562,52331],"unempH":[6.0,4.9,3.8,3.4,3.8]},"Belgium":{"region":"Europe","gini":27.2,"poverty":0.1,"gdp":44530,"unemp":5.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[27.5,27.4,27.3,27.2,27.2],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[41411,43582,47290,46420,44530],"unempH":[7.8,7.1,6.0,5.4,5.6]},"Austria":{"region":"Europe","gini":30.5,"poverty":0.1,"gdp":48105,"unemp":5.4,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.4,30.4,30.4,30.5,30.5],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[44498,47290,51514,50039,48105],"unempH":[6.0,5.5,4.9,4.5,5.4]},"Switzerland":{"region":"Europe","gini":33.1,"poverty":0.0,"gdp":86602,"unemp":4.8,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[32.5,32.7,32.9,33.0,33.1],"povH":[0.1,0.1,0.0,0.0,0.0],"gdpH":[79888,80536,83717,83716,86602],"unempH":[4.9,4.8,4.7,4.4,4.8]},"Sweden":{"region":"Europe","gini":27.6,"poverty":0.5,"gdp":52274,"unemp":8.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[29.2,28.8,28.2,27.9,27.6],"povH":[0.7,0.6,0.6,0.5,0.5],"gdpH":[51165,53673,54628,55815,52274],"unempH":[6.9,6.7,6.3,6.8,8.5]},"Norway":{"region":"Europe","gini":26.8,"poverty":0.2,"gdp":67294,"unemp":4.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[26.5,26.6,26.7,26.8,26.8],"povH":[0.3,0.3,0.2,0.2,0.2],"gdpH":[70601,75490,81695,75419,67294],"unempH":[4.7,4.2,3.8,3.7,4.6]},"Denmark":{"region":"Europe","gini":28.8,"poverty":0.2,"gdp":61063,"unemp":5.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[28.7,28.6,28.7,28.7,28.8],"povH":[0.2,0.2,0.2,0.2,0.2],"gdpH":[53577,56444,61352,59800,61063],"unempH":[6.2,5.7,5.0,5.0,5.6]},"Finland":{"region":"Europe","gini":27.7,"poverty":0.1,"gdp":49334,"unemp":7.7,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[27.5,27.5,27.6,27.6,27.7],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[43090,46025,49866,48765,49334],"unempH":[8.8,8.6,7.4,6.7,7.7]},"Ireland":{"region":"Europe","gini":31.4,"poverty":0.2,"gdp":85268,"unemp":5.9,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[31.9,31.8,31.7,31.6,31.4],"povH":[0.3,0.2,0.2,0.2,0.2],"gdpH":[63027,71131,79572,80116,85268],"unempH":[7.9,6.7,5.8,5.0,5.9]},"Greece":{"region":"Europe","gini":33.0,"poverty":2.0,"gdp":17676,"unemp":16.3,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.3,33.6,33.0,32.5,33.0],"povH":[2.5,2.4,2.2,2.1,2.0],"gdpH":[18104,18690,19604,19524,17676],"unempH":[23.6,21.5,19.3,17.3,16.3]},"Poland":{"region":"Europe","gini":30.2,"poverty":0.1,"gdp":15694,"unemp":3.2,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.8,30.5,30.2,30.0,30.2],"povH":[0.5,0.3,0.2,0.1,0.1],"gdpH":[12321,13733,15366,15595,15694],"unempH":[6.2,5.0,3.9,3.3,3.2]},"Czech Republic":{"region":"Europe","gini":25.3,"poverty":0.0,"gdp":23480,"unemp":2.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[25.9,25.5,25.0,24.8,25.3],"povH":[0.1,0.1,0.0,0.0,0.0],"gdpH":[18553,20683,23078,23440,23480],"unempH":[4.0,2.9,2.2,2.0,2.6]},"Hungary":{"region":"Europe","gini":29.6,"poverty":0.5,"gdp":16103,"unemp":4.2,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[28.2,28.9,29.3,29.5,29.6],"povH":[0.8,0.5,0.5,0.5,0.5],"gdpH":[12752,14225,15920,16477,16103],"unempH":[5.1,4.2,3.7,3.4,4.2]},"Romania":{"region":"Europe","gini":35.8,"poverty":2.5,"gdp":12898,"unemp":5.0,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.7,35.0,35.2,35.5,35.8],"povH":[4.2,3.5,3.0,2.7,2.5],"gdpH":[9510,10867,12467,12866,12898],"unempH":[5.9,4.9,4.2,3.9,5.0]},"Slovakia":{"region":"Europe","gini":23.2,"poverty":0.0,"gdp":19440,"unemp":7.0,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[24.1,23.7,23.5,23.3,23.2],"povH":[0.1,0.1,0.0,0.0,0.0],"gdpH":[15989,17616,19459,19459,19440],"unempH":[9.7,8.1,6.5,5.8,7.0]},"Croatia":{"region":"Europe","gini":30.4,"poverty":0.5,"gdp":14902,"unemp":7.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.0,29.8,29.7,30.0,30.4],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[12323,13533,14868,15660,14902],"unempH":[13.1,11.2,8.5,6.6,7.5]},"Serbia":{"region":"Europe","gini":35.0,"poverty":0.7,"gdp":7666,"unemp":9.7,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[38.5,37.8,36.7,35.8,35.0],"povH":[2.1,1.6,1.2,0.9,0.7],"gdpH":[5685,6355,7202,7658,7666],"unempH":[15.3,13.5,12.7,10.9,9.7]},"Ukraine":{"region":"Europe","gini":26.0,"poverty":0.1,"gdp":3425,"unemp":9.5,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[25.5,25.6,25.8,26.0,26.0],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[2186,2641,3096,3659,3425],"unempH":[9.3,9.5,8.8,8.2,9.5]},"Belarus":{"region":"Europe","gini":25.2,"poverty":0.1,"gdp":6411,"unemp":4.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[27.2,26.5,25.9,25.5,25.2],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[5016,5762,6335,6662,6411],"unempH":[5.8,5.6,4.8,4.2,4.2]},"Bulgaria":{"region":"Europe","gini":41.3,"poverty":1.5,"gdp":10086,"unemp":5.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[38.0,39.0,39.8,40.5,41.3],"povH":[2.8,2.4,2.0,1.8,1.5],"gdpH":[7855,8792,9817,10298,10086],"unempH":[7.6,6.2,5.2,4.2,5.2]},"Lithuania":{"region":"Europe","gini":37.0,"poverty":0.4,"gdp":19998,"unemp":8.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[37.3,37.2,37.1,37.0,37.0],"povH":[0.5,0.5,0.4,0.4,0.4],"gdpH":[14894,17000,19278,19600,19998],"unempH":[7.9,7.1,6.2,6.3,8.5]},"Latvia":{"region":"Europe","gini":35.4,"poverty":0.5,"gdp":17826,"unemp":8.1,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.5,34.8,35.0,35.2,35.4],"povH":[0.7,0.6,0.5,0.5,0.5],"gdpH":[13979,15580,17810,17607,17826],"unempH":[9.6,8.7,7.4,6.3,8.1]},"Estonia":{"region":"Europe","gini":31.3,"poverty":0.3,"gdp":23272,"unemp":6.8,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[31.7,31.5,31.4,31.3,31.3],"povH":[0.4,0.3,0.3,0.3,0.3],"gdpH":[17575,20007,23236,23683,23272],"unempH":[6.8,5.8,5.4,4.4,6.8]},"Albania":{"region":"Europe","gini":33.2,"poverty":0.2,"gdp":5353,"unemp":12.3,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.0,33.8,33.5,33.3,33.2],"povH":[0.3,0.2,0.2,0.2,0.2],"gdpH":[4125,4538,5079,5352,5353],"unempH":[15.2,13.9,12.3,11.5,12.3]},"Bosnia and Herz.":{"region":"Europe","gini":33.0,"poverty":0.5,"gdp":6129,"unemp":17.4,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[33.5,33.4,33.3,33.1,33.0],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[4977,5395,5967,6157,6129],"unempH":[25.4,20.5,18.4,15.7,17.4]},"Moldova":{"region":"Europe","gini":26.0,"poverty":0.3,"gdp":4558,"unemp":3.4,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[26.5,26.3,26.1,26.0,26.0],"povH":[0.5,0.4,0.3,0.3,0.3],"gdpH":[2240,2573,3320,4409,4558],"unempH":[4.2,4.1,3.0,2.9,3.4]},"North Macedonia":{"region":"Europe","gini":33.5,"poverty":0.5,"gdp":5875,"unemp":16.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[33.7,33.6,33.6,33.5,33.5],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[5249,5660,6199,6074,5875],"unempH":[23.7,22.4,20.7,17.3,16.2]},"Slovenia":{"region":"Europe","gini":24.6,"poverty":0.0,"gdp":26143,"unemp":5.0,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[24.5,24.4,24.4,24.5,24.6],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[22022,24091,26534,26247,26143],"unempH":[8.0,6.6,5.1,4.5,5.0]},"Luxembourg":{"region":"Europe","gini":35.4,"poverty":0.0,"gdp":115871,"unemp":6.4,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[35.6,35.5,35.4,35.4,35.4],"povH":[0.1,0.1,0.0,0.0,0.0],"gdpH":[104003,107053,115267,114705,115871],"unempH":[6.3,5.6,5.3,5.4,6.4]},"Iceland":{"region":"Europe","gini":26.1,"poverty":0.2,"gdp":59263,"unemp":5.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[26.3,26.2,26.1,26.1,26.1],"povH":[0.2,0.2,0.2,0.2,0.2],"gdpH":[60521,70057,73191,67037,59263],"unempH":[3.0,2.8,2.7,3.6,5.6]},"Cyprus":{"region":"Europe","gini":33.0,"poverty":0.0,"gdp":26697,"unemp":7.2,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[33.5,33.3,33.1,33.0,33.0],"povH":[0.1,0.0,0.0,0.0,0.0],"gdpH":[23487,26215,29104,27947,26697],"unempH":[13.0,11.1,8.4,7.1,7.2]},"Malta":{"region":"Europe","gini":30.7,"poverty":0.0,"gdp":28793,"unemp":4.3,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.9,30.8,30.8,30.7,30.7],"povH":[0.1,0.1,0.0,0.0,0.0],"gdpH":[24173,26936,30025,30815,28793],"unempH":[4.7,4.0,3.7,3.5,4.3]},"Russia":{"region":"Europe","gini":37.5,"poverty":0.1,"gdp":10127,"unemp":5.8,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[37.7,37.6,37.5,37.5,37.5],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[8704,10751,11340,11585,10127],"unempH":[5.5,5.2,4.8,4.6,5.8]},"Kazakhstan":{"region":"Central Asia","gini":27.8,"poverty":0.0,"gdp":9122,"unemp":4.9,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[27.5,27.5,27.6,27.7,27.8],"povH":[0.1,0.0,0.0,0.0,0.0],"gdpH":[7713,9033,9813,9813,9122],"unempH":[5.0,4.9,4.9,4.8,4.9]},"Uzbekistan":{"region":"Central Asia","gini":35.3,"poverty":0.5,"gdp":1698,"unemp":9.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[35.7,35.6,35.5,35.4,35.3],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[1503,1570,1696,1724,1698],"unempH":[9.8,9.6,9.4,9.3,9.3]},"Azerbaijan":{"region":"Central Asia","gini":26.6,"poverty":0.1,"gdp":4748,"unemp":6.8,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[26.7,26.7,26.7,26.6,26.6],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[3876,4153,4793,4800,4748],"unempH":[5.0,5.0,4.9,4.9,6.8]},"Georgia":{"region":"Central Asia","gini":36.4,"poverty":2.4,"gdp":4266,"unemp":18.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[40.1,38.5,37.5,36.8,36.4],"povH":[4.2,3.8,3.3,2.9,2.4],"gdpH":[3836,4079,4732,4763,4266],"unempH":[11.8,11.6,12.7,11.6,18.5]},"Armenia":{"region":"Central Asia","gini":29.4,"poverty":1.8,"gdp":4230,"unemp":18.5,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[32.0,31.5,30.5,30.0,29.4],"povH":[3.5,3.0,2.6,2.2,1.8],"gdpH":[3528,3921,4319,4558,4230],"unempH":[18.0,17.8,20.4,17.7,18.5]},"Turkmenistan":{"region":"Central Asia","gini":40.8,"poverty":1.0,"gdp":7608,"unemp":3.8,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[40.9,40.9,40.8,40.8,40.8],"povH":[1.2,1.1,1.1,1.0,1.0],"gdpH":[6924,7040,7380,7608,7608],"unempH":[3.8,3.8,3.8,3.8,3.8]},"Kyrgyzstan":{"region":"Central Asia","gini":29.0,"poverty":1.3,"gdp":1173,"unemp":6.4,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[27.7,28.2,28.7,29.0,29.0],"povH":[2.0,1.8,1.6,1.4,1.3],"gdpH":[1077,1171,1278,1309,1173],"unempH":[7.3,6.9,6.1,6.2,6.4]},"Tajikistan":{"region":"Central Asia","gini":34.0,"poverty":2.6,"gdp":864,"unemp":7.0,"incomeGroup":"Low","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[34.5,34.4,34.2,34.1,34.0],"povH":[3.4,3.1,2.9,2.7,2.6],"gdpH":[797,836,887,920,864],"unempH":[7.8,7.5,7.3,7.1,7.0]},"Turkey":{"region":"Middle East","gini":41.9,"poverty":0.5,"gdp":8536,"unemp":13.1,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[41.9,43.6,42.5,41.9,41.9],"povH":[0.9,0.8,0.7,0.6,0.5],"gdpH":[10949,10546,9370,9121,8536],"unempH":[10.9,10.9,11.0,13.7,13.1]},"Saudi Arabia":{"region":"Middle East","gini":45.9,"poverty":0.0,"gdp":20110,"unemp":12.6,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[46.5,46.3,46.1,46.0,45.9],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[19949,20781,23338,23140,20110],"unempH":[5.6,6.0,6.0,5.7,12.6]},"Iran":{"region":"Middle East","gini":40.9,"poverty":0.5,"gdp":2756,"unemp":12.0,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[40.0,40.3,40.6,40.7,40.9],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[5268,5658,5036,3213,2756],"unempH":[12.5,12.1,13.9,16.8,12.0]},"Iraq":{"region":"Middle East","gini":29.5,"poverty":2.5,"gdp":4716,"unemp":14.2,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[29.5,29.5,29.5,29.5,29.5],"povH":[3.2,3.0,2.8,2.6,2.5],"gdpH":[4474,5095,5774,5832,4716],"unempH":[13.8,13.8,13.8,13.8,14.2]},"Syria":{"region":"Middle East","gini":55.8,"poverty":82.5,"gdp":533,"unemp":12.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[55.8,55.8,55.8,55.8,55.8],"povH":[82.5,82.5,82.5,82.5,82.5],"gdpH":[549,533,533,533,533],"unempH":[50.0,50.0,50.0,50.0,12.5]},"Jordan":{"region":"Middle East","gini":33.7,"poverty":0.1,"gdp":4248,"unemp":23.2,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[33.6,33.5,33.6,33.7,33.7],"povH":[0.2,0.2,0.1,0.1,0.1],"gdpH":[4095,4143,4179,4248,4248],"unempH":[15.3,18.0,18.6,19.1,23.2]},"Lebanon":{"region":"Middle East","gini":31.8,"poverty":23.0,"gdp":4136,"unemp":11.4,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[31.8,31.8,31.8,31.8,31.8],"povH":[5.0,7.5,10.0,15.0,23.0],"gdpH":[8313,8270,8019,7199,4136],"unempH":[6.0,6.5,7.0,8.5,11.4]},"Israel":{"region":"Middle East","gini":39.0,"poverty":0.7,"gdp":43641,"unemp":4.3,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.8,35.0,35.0,35.0,39.0],"povH":[0.9,0.8,0.7,0.7,0.7],"gdpH":[37292,40331,42823,43621,43641],"unempH":[4.8,4.2,4.0,3.8,4.3]},"United Arab Emirates":{"region":"Middle East","gini":32.5,"poverty":0.0,"gdp":38972,"unemp":2.1,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[32.5,32.5,32.5,32.5,32.5],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[40438,40433,43005,43103,38972],"unempH":[2.6,2.5,2.3,2.2,2.1]},"Qatar":{"region":"Middle East","gini":41.1,"poverty":0.0,"gdp":61793,"unemp":0.1,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[41.1,41.1,41.1,41.1,41.1],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[57744,59330,68795,63506,61793],"unempH":[0.1,0.1,0.1,0.1,0.1]},"Kuwait":{"region":"Middle East","gini":29.5,"poverty":0.0,"gdp":22183,"unemp":2.2,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[29.5,29.5,29.5,29.5,29.5],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[25886,29399,33993,34293,22183],"unempH":[2.2,2.2,2.2,2.2,2.2]},"Bahrain":{"region":"Middle East","gini":30.3,"poverty":0.0,"gdp":23647,"unemp":4.2,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.3,30.3,30.3,30.3,30.3],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[22353,23828,26119,26296,23647],"unempH":[3.7,3.8,3.8,3.8,4.2]},"Oman":{"region":"Middle East","gini":30.8,"poverty":0.0,"gdp":15440,"unemp":3.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[30.8,30.8,30.8,30.8,30.8],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[14851,15946,17879,17028,15440],"unempH":[3.0,3.0,3.2,3.5,3.5]},"Yemen":{"region":"Middle East","gini":36.7,"poverty":48.6,"gdp":824,"unemp":13.4,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[36.7,36.7,36.7,36.7,36.7],"povH":[42.0,44.0,46.0,47.0,48.6],"gdpH":[1183,854,824,824,824],"unempH":[13.4,13.4,13.4,13.4,13.4]},"Afghanistan":{"region":"South Asia","gini":29.4,"poverty":55.9,"gdp":516,"unemp":11.1,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[29.4,29.4,29.4,29.4,29.4],"povH":[55.9,55.9,55.9,55.9,55.9],"gdpH":[580,590,549,516,516],"unempH":[11.1,11.1,11.1,11.1,11.1]},"Palestine":{"region":"Middle East","gini":33.7,"poverty":13.3,"gdp":3664,"unemp":26.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[33.7,33.7,33.7,33.7,33.7],"povH":[13.3,13.3,13.3,13.3,13.3],"gdpH":[3664,3664,3664,3664,3664],"unempH":[26.4,27.0,28.0,25.3,26.4]},"India":{"region":"South Asia","gini":35.7,"poverty":10.2,"gdp":1900,"unemp":8.0,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[38.5,37.8,37.1,36.5,35.7],"povH":[17.5,15.2,13.1,11.8,10.2],"gdpH":[1732,1981,2101,2099,1900],"unempH":[5.5,5.4,5.3,5.4,8.0]},"Pakistan":{"region":"South Asia","gini":31.6,"poverty":4.0,"gdp":1194,"unemp":5.0,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[33.5,33.0,32.5,32.0,31.6],"povH":[6.8,5.9,5.1,4.5,4.0],"gdpH":[1445,1548,1473,1284,1194],"unempH":[5.9,5.8,5.8,4.6,5.0]},"Bangladesh":{"region":"South Asia","gini":32.4,"poverty":14.3,"gdp":1961,"unemp":5.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[32.4,32.3,32.2,32.1,32.4],"povH":[24.3,21.8,19.5,16.8,14.3],"gdpH":[1359,1528,1698,1856,1961],"unempH":[4.2,4.4,4.3,4.4,5.3]},"Sri Lanka":{"region":"South Asia","gini":39.3,"poverty":0.5,"gdp":3815,"unemp":5.1,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[39.8,39.7,39.6,39.4,39.3],"povH":[0.7,0.6,0.6,0.5,0.5],"gdpH":[3832,4073,4087,3853,3815],"unempH":[4.4,4.2,4.4,4.8,5.1]},"Nepal":{"region":"South Asia","gini":32.8,"poverty":5.0,"gdp":1155,"unemp":4.6,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[32.8,32.8,32.8,32.8,32.8],"povH":[8.5,7.5,6.5,5.5,5.0],"gdpH":[735,872,1004,1071,1155],"unempH":[3.4,3.3,3.4,4.3,4.6]},"Myanmar":{"region":"Southeast Asia","gini":30.7,"poverty":1.8,"gdp":1408,"unemp":0.5,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[30.5,30.5,30.6,30.7,30.7],"povH":[3.2,2.8,2.4,2.1,1.8],"gdpH":[1197,1296,1408,1408,1408],"unempH":[0.8,0.8,0.6,0.5,0.5]},"Bhutan":{"region":"South Asia","gini":37.4,"poverty":0.8,"gdp":3362,"unemp":3.4,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[37.4,37.4,37.4,37.4,37.4],"povH":[1.2,1.0,0.9,0.9,0.8],"gdpH":[2767,2992,3243,3378,3362],"unempH":[2.4,2.4,2.7,3.0,3.4]},"Maldives":{"region":"South Asia","gini":31.3,"poverty":0.0,"gdp":9889,"unemp":4.8,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[31.3,31.3,31.3,31.3,31.3],"povH":[0.1,0.0,0.0,0.0,0.0],"gdpH":[9208,9912,10946,11230,9889],"unempH":[4.7,4.6,4.4,4.5,4.8]},"China":{"region":"East Asia","gini":38.5,"poverty":0.5,"gdp":10500,"unemp":5.6,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[42.1,41.5,40.8,40.0,38.5],"povH":[4.5,3.1,1.9,0.8,0.5],"gdpH":[8069,8879,9977,10217,10500],"unempH":[4.0,3.9,3.8,3.6,5.6]},"Japan":{"region":"East Asia","gini":32.9,"poverty":0.7,"gdp":40113,"unemp":3.0,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[33.5,33.2,33.0,32.9,32.9],"povH":[1.1,0.9,0.8,0.7,0.7],"gdpH":[38972,38332,39159,40247,40113],"unempH":[3.1,2.8,2.4,2.4,3.0]},"South Korea":{"region":"East Asia","gini":31.4,"poverty":0.2,"gdp":31762,"unemp":3.9,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[35.5,35.5,35.5,31.4,31.4],"povH":[0.3,0.3,0.2,0.2,0.2],"gdpH":[27538,29743,31363,31762,31762],"unempH":[3.7,3.7,3.8,3.8,3.9]},"Indonesia":{"region":"Southeast Asia","gini":38.2,"poverty":3.6,"gdp":3870,"unemp":7.1,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[39.8,39.2,38.8,38.5,38.2],"povH":[7.2,6.2,5.5,4.8,3.6],"gdpH":[3605,3837,3894,4136,3870],"unempH":[5.6,5.5,5.3,5.2,7.1]},"Vietnam":{"region":"Southeast Asia","gini":35.7,"poverty":2.0,"gdp":2786,"unemp":2.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[35.7,35.4,35.2,35.0,35.7],"povH":[6.5,5.5,4.8,4.0,2.0],"gdpH":[2173,2343,2566,2716,2786],"unempH":[2.3,2.2,2.2,2.2,2.3]},"Thailand":{"region":"Southeast Asia","gini":43.3,"poverty":0.1,"gdp":7189,"unemp":1.7,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[44.5,44.2,43.8,43.5,43.3],"povH":[0.5,0.4,0.3,0.2,0.1],"gdpH":[5837,6336,7187,7808,7189],"unempH":[0.9,1.0,1.1,1.0,1.7]},"Philippines":{"region":"Southeast Asia","gini":42.3,"poverty":3.0,"gdp":3298,"unemp":10.4,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[44.5,44.0,43.8,43.0,42.3],"povH":[7.0,6.0,5.2,4.3,3.0],"gdpH":[2951,3102,3321,3485,3298],"unempH":[5.5,5.7,5.3,5.1,10.4]},"Malaysia":{"region":"Southeast Asia","gini":41.2,"poverty":0.2,"gdp":10192,"unemp":4.5,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[41.7,41.5,41.4,41.2,41.2],"povH":[0.4,0.3,0.2,0.2,0.2],"gdpH":[9503,9945,11373,11415,10192],"unempH":[3.5,3.4,3.3,3.3,4.5]},"Singapore":{"region":"Southeast Asia","gini":45.9,"poverty":0.0,"gdp":59797,"unemp":3.0,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[45.8,45.8,45.9,45.9,45.9],"povH":[0.0,0.0,0.0,0.0,0.0],"gdpH":[54941,57714,64582,65641,59797],"unempH":[2.1,2.2,2.1,2.3,3.0]},"Cambodia":{"region":"Southeast Asia","gini":37.9,"poverty":4.5,"gdp":1543,"unemp":0.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[37.9,37.9,37.9,37.9,37.9],"povH":[7.5,6.5,5.5,5.0,4.5],"gdpH":[1270,1384,1512,1643,1543],"unempH":[0.3,0.3,0.2,0.2,0.3]},"Laos":{"region":"Southeast Asia","gini":36.4,"poverty":4.0,"gdp":2628,"unemp":0.6,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[36.4,36.4,36.4,36.4,36.4],"povH":[6.5,5.8,5.2,4.5,4.0],"gdpH":[2046,2196,2362,2535,2628],"unempH":[0.6,0.6,0.6,0.6,0.6]},"Mongolia":{"region":"East Asia","gini":32.7,"poverty":1.5,"gdp":4036,"unemp":8.0,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[32.7,32.7,32.7,32.7,32.7],"povH":[3.0,2.5,2.0,1.8,1.5],"gdpH":[3713,3844,4046,4252,4036],"unempH":[7.9,8.0,7.8,7.8,8.0]},"Papua New Guinea":{"region":"Oceania","gini":41.9,"poverty":38.0,"gdp":2801,"unemp":2.7,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[41.9,41.9,41.9,41.9,41.9],"povH":[40.0,39.5,39.0,38.5,38.0],"gdpH":[2547,2647,2765,2801,2801],"unempH":[2.7,2.7,2.7,2.7,2.7]},"Timor-Leste":{"region":"Southeast Asia","gini":28.7,"poverty":22.0,"gdp":1381,"unemp":4.9,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[28.7,28.7,28.7,28.7,28.7],"povH":[28.0,26.0,24.0,23.0,22.0],"gdpH":[1547,1549,1519,1486,1381],"unempH":[4.9,4.9,4.9,4.9,4.9]},"Australia":{"region":"Oceania","gini":34.4,"poverty":0.4,"gdp":51759,"unemp":6.5,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[34.2,34.3,34.4,34.4,34.4],"povH":[0.5,0.5,0.4,0.4,0.4],"gdpH":[49927,53799,57374,54763,51759],"unempH":[5.7,5.6,5.3,5.2,6.5]},"New Zealand":{"region":"Oceania","gini":33.9,"poverty":0.3,"gdp":41791,"unemp":4.9,"incomeGroup":"High","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[36.2,35.8,35.5,34.9,33.9],"povH":[0.5,0.4,0.4,0.3,0.3],"gdpH":[38985,41792,43068,42084,41791],"unempH":[5.1,4.7,4.3,4.1,4.9]},"Egypt":{"region":"North Africa","gini":31.5,"poverty":4.5,"gdp":3548,"unemp":7.3,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[31.8,31.6,31.5,31.5,31.5],"povH":[7.0,6.5,5.5,5.0,4.5],"gdpH":[3478,2412,2549,3019,3548],"unempH":[12.5,12.0,11.0,7.9,7.3]},"Algeria":{"region":"North Africa","gini":27.6,"poverty":0.5,"gdp":3766,"unemp":12.2,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[27.6,27.6,27.6,27.6,27.6],"povH":[0.8,0.7,0.6,0.5,0.5],"gdpH":[3896,4085,4208,4049,3766],"unempH":[10.5,11.7,11.7,11.4,12.2]},"Morocco":{"region":"North Africa","gini":39.5,"poverty":1.0,"gdp":3283,"unemp":11.5,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[39.5,39.5,39.5,39.5,39.5],"povH":[1.6,1.4,1.2,1.1,1.0],"gdpH":[2862,3032,3240,3204,3283],"unempH":[9.4,10.2,9.8,9.2,11.5]},"Tunisia":{"region":"North Africa","gini":32.8,"poverty":0.2,"gdp":3317,"unemp":16.2,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[32.8,32.8,32.8,32.8,32.8],"povH":[0.4,0.3,0.3,0.2,0.2],"gdpH":[3683,3514,3500,3390,3317],"unempH":[15.5,15.5,15.5,14.9,16.2]},"Libya":{"region":"North Africa","gini":36.0,"poverty":2.5,"gdp":5502,"unemp":19.7,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[36.0,36.0,36.0,36.0,36.0],"povH":[3.0,2.8,2.7,2.6,2.5],"gdpH":[5502,5502,5502,5502,5502],"unempH":[19.7,19.7,19.7,19.7,19.7]},"Sudan":{"region":"North Africa","gini":34.2,"poverty":12.0,"gdp":441,"unemp":19.6,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[34.2,34.2,34.2,34.2,34.2],"povH":[14.0,13.5,13.0,12.5,12.0],"gdpH":[2229,1754,1042,642,441],"unempH":[19.6,19.6,19.6,19.6,19.6]},"Nigeria":{"region":"Sub-Saharan Africa","gini":43.0,"poverty":40.1,"gdp":2065,"unemp":4.3,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[44.5,44.1,43.8,43.4,43.0],"povH":[46.0,44.5,43.1,41.8,40.1],"gdpH":[2178,1969,2028,2230,2065],"unempH":[7.5,6.8,5.4,4.8,4.3]},"South Africa":{"region":"Sub-Saharan Africa","gini":63.0,"poverty":18.9,"gdp":5091,"unemp":29.2,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[65.4,64.8,64.1,63.7,63.0],"povH":[22.1,20.8,19.9,19.2,18.9],"gdpH":[5274,6161,6374,6001,5091],"unempH":[26.7,27.5,27.2,29.1,29.2]},"Ethiopia":{"region":"Sub-Saharan Africa","gini":35.0,"poverty":30.8,"gdp":936,"unemp":2.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[36.5,36.2,35.8,35.4,35.0],"povH":[38.5,36.1,34.2,32.3,30.8],"gdpH":[767,812,856,901,936],"unempH":[2.2,2.3,2.4,2.5,2.5]},"Kenya":{"region":"Sub-Saharan Africa","gini":40.8,"poverty":21.2,"gdp":1838,"unemp":5.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[40.8,40.8,40.8,40.8,40.8],"povH":[26.0,24.5,23.0,22.0,21.2],"gdpH":[1455,1595,1710,1817,1838],"unempH":[9.3,7.4,5.3,5.3,5.4]},"Tanzania":{"region":"Sub-Saharan Africa","gini":37.8,"poverty":26.4,"gdp":1076,"unemp":2.6,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[37.8,37.8,37.8,37.8,37.8],"povH":[30.0,28.5,27.5,27.0,26.4],"gdpH":[879,938,1010,1076,1076],"unempH":[2.6,2.6,2.6,2.6,2.6]},"Ghana":{"region":"Sub-Saharan Africa","gini":43.5,"poverty":13.7,"gdp":2202,"unemp":4.5,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[43.5,43.5,43.5,43.5,43.5],"povH":[18.0,16.5,15.5,14.5,13.7],"gdpH":[1909,2046,2202,2202,2202],"unempH":[4.5,4.5,4.5,4.5,4.5]},"Ivory Coast":{"region":"Sub-Saharan Africa","gini":41.5,"poverty":28.2,"gdp":2286,"unemp":3.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[41.5,41.5,41.5,41.5,41.5],"povH":[30.0,29.5,29.0,28.6,28.2],"gdpH":[1765,1913,2044,2165,2286],"unempH":[3.4,3.4,3.4,3.4,3.4]},"Cameroon":{"region":"Sub-Saharan Africa","gini":46.6,"poverty":24.0,"gdp":1600,"unemp":3.6,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[46.6,46.6,46.6,46.6,46.6],"povH":[26.0,25.5,25.0,24.5,24.0],"gdpH":[1369,1484,1586,1623,1600],"unempH":[3.6,3.6,3.6,3.6,3.6]},"Mozambique":{"region":"Sub-Saharan Africa","gini":54.0,"poverty":62.9,"gdp":497,"unemp":3.6,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[54.0,54.0,54.0,54.0,54.0],"povH":[65.0,64.0,63.5,63.0,62.9],"gdpH":[383,429,479,497,497],"unempH":[3.6,3.6,3.6,3.6,3.6]},"Zambia":{"region":"Sub-Saharan Africa","gini":57.1,"poverty":57.5,"gdp":1077,"unemp":5.3,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[57.1,57.1,57.1,57.1,57.1],"povH":[60.0,59.0,58.5,58.0,57.5],"gdpH":[1305,1270,1538,1305,1077],"unempH":[5.3,5.3,5.3,5.3,5.3]},"Zimbabwe":{"region":"Sub-Saharan Africa","gini":50.3,"poverty":29.3,"gdp":1464,"unemp":5.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[50.3,50.3,50.3,50.3,50.3],"povH":[32.0,31.5,30.5,30.0,29.3],"gdpH":[1464,1464,1464,1464,1464],"unempH":[5.4,5.4,5.4,5.4,5.4]},"Angola":{"region":"Sub-Saharan Africa","gini":51.3,"poverty":31.1,"gdp":1924,"unemp":7.7,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[51.3,51.3,51.3,51.3,51.3],"povH":[34.0,33.0,32.0,31.5,31.1],"gdpH":[4170,4131,3430,2789,1924],"unempH":[6.6,7.1,7.4,7.5,7.7]},"Uganda":{"region":"Sub-Saharan Africa","gini":42.8,"poverty":41.7,"gdp":887,"unemp":2.9,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[42.8,42.8,42.8,42.8,42.8],"povH":[44.0,43.0,42.5,42.0,41.7],"gdpH":[649,691,768,828,887],"unempH":[2.9,2.9,2.9,2.9,2.9]},"Senegal":{"region":"Sub-Saharan Africa","gini":40.3,"poverty":18.1,"gdp":1579,"unemp":3.3,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[40.3,40.3,40.3,40.3,40.3],"povH":[20.0,19.5,19.0,18.5,18.1],"gdpH":[1010,1126,1253,1399,1579],"unempH":[3.3,3.3,3.3,3.3,3.3]},"Mali":{"region":"Sub-Saharan Africa","gini":33.0,"poverty":50.5,"gdp":879,"unemp":7.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[33.0,33.0,33.0,33.0,33.0],"povH":[52.0,51.5,51.0,50.8,50.5],"gdpH":[803,853,896,938,879],"unempH":[7.0,7.0,7.0,7.0,7.0]},"Burkina Faso":{"region":"Sub-Saharan Africa","gini":35.3,"poverty":43.7,"gdp":837,"unemp":5.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.3,35.3,35.3,35.3,35.3],"povH":[45.0,44.5,44.0,43.8,43.7],"gdpH":[661,710,764,798,837],"unempH":[5.5,5.5,5.5,5.5,5.5]},"Niger":{"region":"Sub-Saharan Africa","gini":34.3,"poverty":50.6,"gdp":562,"unemp":0.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[34.3,34.3,34.3,34.3,34.3],"povH":[52.0,51.5,51.0,50.8,50.6],"gdpH":[374,397,411,533,562],"unempH":[0.5,0.5,0.5,0.5,0.5]},"Chad":{"region":"Sub-Saharan Africa","gini":43.3,"poverty":42.3,"gdp":760,"unemp":2.6,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[43.3,43.3,43.3,43.3,43.3],"povH":[44.0,43.5,43.0,42.5,42.3],"gdpH":[844,728,749,824,760],"unempH":[2.6,2.6,2.6,2.6,2.6]},"Guinea":{"region":"Sub-Saharan Africa","gini":33.7,"poverty":43.0,"gdp":1035,"unemp":4.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[33.7,33.7,33.7,33.7,33.7],"povH":[45.0,44.5,44.0,43.5,43.0],"gdpH":[751,830,918,987,1035],"unempH":[4.0,4.0,4.0,4.0,4.0]},"Sierra Leone":{"region":"Sub-Saharan Africa","gini":35.7,"poverty":56.8,"gdp":520,"unemp":4.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.7,35.7,35.7,35.7,35.7],"povH":[58.0,57.5,57.0,56.9,56.8],"gdpH":[486,503,506,518,520],"unempH":[4.5,4.5,4.5,4.5,4.5]},"Liberia":{"region":"Sub-Saharan Africa","gini":35.3,"poverty":44.6,"gdp":676,"unemp":2.8,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.3,35.3,35.3,35.3,35.3],"povH":[46.0,45.5,45.0,44.8,44.6],"gdpH":[671,726,676,676,676],"unempH":[2.8,2.8,2.8,2.8,2.8]},"Benin":{"region":"Sub-Saharan Africa","gini":47.8,"poverty":18.0,"gdp":1281,"unemp":1.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[47.8,47.8,47.8,47.8,47.8],"povH":[20.0,19.5,19.0,18.5,18.0],"gdpH":[881,976,1079,1174,1281],"unempH":[1.5,1.5,1.5,1.5,1.5]},"Togo":{"region":"Sub-Saharan Africa","gini":43.1,"poverty":30.0,"gdp":973,"unemp":2.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[43.1,43.1,43.1,43.1,43.1],"povH":[32.0,31.5,31.0,30.5,30.0],"gdpH":[637,697,765,806,973],"unempH":[2.0,2.0,2.0,2.0,2.0]},"Congo":{"region":"Sub-Saharan Africa","gini":48.9,"poverty":38.9,"gdp":1845,"unemp":6.2,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[48.9,48.9,48.9,48.9,48.9],"povH":[40.0,39.5,39.0,38.9,38.9],"gdpH":[1992,1892,1845,1845,1845],"unempH":[6.2,6.2,6.2,6.2,6.2]},"Dem. Rep. Congo":{"region":"Sub-Saharan Africa","gini":42.1,"poverty":77.0,"gdp":558,"unemp":4.6,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[42.1,42.1,42.1,42.1,42.1],"povH":[78.5,78.0,77.5,77.2,77.0],"gdpH":[432,463,511,547,558],"unempH":[4.6,4.6,4.6,4.6,4.6]},"Gabon":{"region":"Sub-Saharan Africa","gini":38.0,"poverty":3.4,"gdp":7477,"unemp":20.0,"incomeGroup":"Upper-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[38.0,38.0,38.0,38.0,38.0],"povH":[4.0,3.8,3.6,3.5,3.4],"gdpH":[7477,7477,7477,7477,7477],"unempH":[20.0,20.0,20.0,20.0,20.0]},"Central African Rep.":{"region":"Sub-Saharan Africa","gini":56.2,"poverty":71.0,"gdp":467,"unemp":6.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[56.2,56.2,56.2,56.2,56.2],"povH":[72.0,71.5,71.2,71.1,71.0],"gdpH":[389,413,437,456,467],"unempH":[6.5,6.5,6.5,6.5,6.5]},"Somalia":{"region":"Sub-Saharan Africa","gini":36.8,"poverty":69.0,"gdp":447,"unemp":19.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[36.8,36.8,36.8,36.8,36.8],"povH":[70.0,69.5,69.2,69.1,69.0],"gdpH":[430,436,441,444,447],"unempH":[19.0,19.0,19.0,19.0,19.0]},"Eritrea":{"region":"Sub-Saharan Africa","gini":35.3,"poverty":25.0,"gdp":794,"unemp":5.7,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.3,35.3,35.3,35.3,35.3],"povH":[26.0,25.5,25.2,25.1,25.0],"gdpH":[794,794,794,794,794],"unempH":[5.7,5.7,5.7,5.7,5.7]},"Djibouti":{"region":"Sub-Saharan Africa","gini":41.6,"poverty":21.1,"gdp":3527,"unemp":10.5,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[41.6,41.6,41.6,41.6,41.6],"povH":[22.0,21.8,21.5,21.3,21.1],"gdpH":[2832,3019,3173,3369,3527],"unempH":[10.5,10.5,10.5,10.5,10.5]},"Madagascar":{"region":"Sub-Saharan Africa","gini":42.6,"poverty":77.6,"gdp":518,"unemp":1.8,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[42.6,42.6,42.6,42.6,42.6],"povH":[78.5,78.2,78.0,77.8,77.6],"gdpH":[449,471,490,501,518],"unempH":[1.8,1.8,1.8,1.8,1.8]},"Malawi":{"region":"Sub-Saharan Africa","gini":44.7,"poverty":71.4,"gdp":545,"unemp":6.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[44.7,44.7,44.7,44.7,44.7],"povH":[73.0,72.5,72.0,71.7,71.4],"gdpH":[349,392,428,465,545],"unempH":[6.0,6.0,6.0,6.0,6.0]},"Rwanda":{"region":"Sub-Saharan Africa","gini":43.7,"poverty":53.4,"gdp":820,"unemp":0.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[43.7,43.7,43.7,43.7,43.7],"povH":[56.0,55.5,55.0,54.2,53.4],"gdpH":[725,773,822,820,820],"unempH":[0.5,0.5,0.5,0.5,0.5]},"Burundi":{"region":"Sub-Saharan Africa","gini":38.6,"poverty":65.2,"gdp":275,"unemp":1.4,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[38.6,38.6,38.6,38.6,38.6],"povH":[66.0,65.8,65.5,65.3,65.2],"gdpH":[305,278,271,271,275],"unempH":[1.4,1.4,1.4,1.4,1.4]},"Botswana":{"region":"Sub-Saharan Africa","gini":53.3,"poverty":16.1,"gdp":6635,"unemp":17.5,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[53.3,53.3,53.3,53.3,53.3],"povH":[18.0,17.5,17.0,16.5,16.1],"gdpH":[6634,7595,7740,8259,6635],"unempH":[17.6,17.6,17.6,17.6,17.5]},"Namibia":{"region":"Sub-Saharan Africa","gini":59.1,"poverty":13.4,"gdp":4293,"unemp":33.4,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[59.1,59.1,59.1,59.1,59.1],"povH":[15.0,14.5,14.0,13.7,13.4],"gdpH":[4839,5160,5273,5108,4293],"unempH":[28.1,33.4,33.4,33.4,33.4]},"Lesotho":{"region":"Sub-Saharan Africa","gini":44.9,"poverty":26.4,"gdp":1109,"unemp":24.4,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[44.9,44.9,44.9,44.9,44.9],"povH":[28.0,27.5,27.0,26.7,26.4],"gdpH":[1189,1216,1247,1183,1109],"unempH":[24.4,24.4,24.4,24.4,24.4]},"Eswatini":{"region":"Sub-Saharan Africa","gini":49.5,"poverty":40.0,"gdp":4321,"unemp":23.0,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[49.5,49.5,49.5,49.5,49.5],"povH":[41.0,40.8,40.5,40.2,40.0],"gdpH":[3826,4090,4175,4321,4321],"unempH":[23.0,23.0,23.0,23.0,23.0]},"Mauritius":{"region":"Sub-Saharan Africa","gini":36.8,"poverty":0.1,"gdp":9670,"unemp":7.5,"incomeGroup":"Upper-middle","risk":"Low","years":[2016,2017,2018,2019,2020],"giniH":[36.8,36.8,36.8,36.8,36.8],"povH":[0.2,0.1,0.1,0.1,0.1],"gdpH":[9359,9995,10817,11291,9670],"unempH":[7.3,7.1,6.9,6.7,7.5]},"Mauritania":{"region":"Sub-Saharan Africa","gini":32.6,"poverty":6.0,"gdp":1811,"unemp":9.7,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[32.6,32.6,32.6,32.6,32.6],"povH":[7.5,7.0,6.5,6.2,6.0],"gdpH":[1355,1470,1585,1689,1811],"unempH":[9.7,9.7,9.7,9.7,9.7]},"Comoros":{"region":"Sub-Saharan Africa","gini":45.0,"poverty":18.6,"gdp":1611,"unemp":6.7,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[45.0,45.0,45.0,45.0,45.0],"povH":[20.0,19.5,19.0,18.8,18.6],"gdpH":[1434,1479,1546,1579,1611],"unempH":[6.7,6.7,6.7,6.7,6.7]},"Eq. Guinea":{"region":"Sub-Saharan Africa","gini":44.0,"poverty":31.5,"gdp":6508,"unemp":6.3,"incomeGroup":"Upper-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[44.0,44.0,44.0,44.0,44.0],"povH":[33.0,32.5,32.0,31.8,31.5],"gdpH":[6508,6508,6508,6508,6508],"unempH":[6.3,6.3,6.3,6.3,6.3]},"Sao Tome and Principe":{"region":"Sub-Saharan Africa","gini":56.3,"poverty":24.3,"gdp":2207,"unemp":13.3,"incomeGroup":"Lower-middle","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[56.3,56.3,56.3,56.3,56.3],"povH":[25.0,24.8,24.5,24.4,24.3],"gdpH":[1868,1965,2063,2151,2207],"unempH":[13.3,13.3,13.3,13.3,13.3]},"Cape Verde":{"region":"Sub-Saharan Africa","gini":42.4,"poverty":3.7,"gdp":3658,"unemp":12.0,"incomeGroup":"Lower-middle","risk":"Moderate","years":[2016,2017,2018,2019,2020],"giniH":[42.4,42.4,42.4,42.4,42.4],"povH":[4.5,4.2,4.0,3.8,3.7],"gdpH":[3194,3394,3636,3807,3658],"unempH":[12.0,12.0,12.0,12.0,12.0]},"South Sudan":{"region":"Sub-Saharan Africa","gini":44.1,"poverty":82.3,"gdp":228,"unemp":12.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[44.1,44.1,44.1,44.1,44.1],"povH":[83.0,82.8,82.5,82.4,82.3],"gdpH":[1111,379,228,228,228],"unempH":[12.0,12.0,12.0,12.0,12.0]},"Gambia":{"region":"Sub-Saharan Africa","gini":35.9,"poverty":10.3,"gdp":834,"unemp":9.0,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.9,35.9,35.9,35.9,35.9],"povH":[12.0,11.5,11.0,10.7,10.3],"gdpH":[591,635,680,728,834],"unempH":[9.0,9.0,9.0,9.0,9.0]},"Guinea-Bissau":{"region":"Sub-Saharan Africa","gini":35.3,"poverty":53.0,"gdp":760,"unemp":2.5,"incomeGroup":"Low","risk":"High","years":[2016,2017,2018,2019,2020],"giniH":[35.3,35.3,35.3,35.3,35.3],"povH":[55.0,54.0,53.5,53.2,53.0],"gdpH":[576,603,649,732,760],"unempH":[2.5,2.5,2.5,2.5,2.5]}};

function gc(g){if(!g&&g!==0)return'rgba(255,255,255,0.05)';if(g<37)return'#10b981';if(g<50)return'#c9a84c';return'#ef4444';}
function rs(r){return r==='Low'?'g':r==='High'?'r':'y';}

function showTT(e,nm,d){
  const tt=document.getElementById('tt'),b=document.getElementById('ttB');
  document.getElementById('ttN').textContent=nm;
  if(d){
    const rc=rs(d.risk);
    b.innerHTML='<div class="tr"><span class="tl">Region</span><span class="tv">'+d.region+'</span></div>'+
      '<div class="tr"><span class="tl">Income Group</span><span class="tv">'+d.incomeGroup+'</span></div>'+
      '<div class="tr"><span class="tl">Gini Index</span><span class="tv">'+d.gini+'</span></div>'+
      '<div class="tr"><span class="tl">Poverty Rate</span><span class="tv">'+d.poverty+'%</span></div>'+
      '<div class="tr"><span class="tl">GDP per Capita</span><span class="tv">$'+d.gdp.toLocaleString()+'</span></div>'+
      '<div class="tr"><span class="tl">Unemployment</span><span class="tv">'+d.unemp+'%</span></div>'+
      '<div class="tr"><span class="tl">Risk</span><span class="tv '+rc+'">'+d.risk+'</span></div>'+
      '<div class="th">&#128197; Click for charts &amp; 2030 forecast</div>';
  }else{b.innerHTML='<div class="tnd">No data available</div>';}
  posTT(e);tt.classList.add('show');
}
function posTT(e){
  const t=document.getElementById('tt');
  t.style.left=Math.min(e.clientX+16,window.innerWidth-245)+'px';
  t.style.top=Math.min(e.clientY-15,window.innerHeight-330)+'px';
}
function hideTT(){document.getElementById('tt').classList.remove('show');}

let AC={};
function dc(id){if(AC[id]){AC[id].destroy();delete AC[id];}}

function baseOpts(color,isMoney,asp){
  return {
    responsive:true,maintainAspectRatio:true,aspectRatio:asp||2,
    animation:{duration:550,easing:'easeInOutQuart'},
    plugins:{legend:{display:true,labels:{color:'rgba(255,255,255,0.45)',font:{size:9},boxWidth:8,padding:6}},
      tooltip:{backgroundColor:'rgba(4,6,14,0.96)',titleColor:'#fff',bodyColor:color,borderColor:color+'55',borderWidth:1,cornerRadius:7,
        callbacks:{label:ctx=>ctx.raw===null?null:(isMoney?'$'+Math.round(ctx.raw).toLocaleString():ctx.raw+'%')}
      }
    },
    scales:{
      x:{ticks:{color:'rgba(255,255,255,0.3)',font:{size:9}},grid:{color:'rgba(255,255,255,0.04)'}},
      y:{ticks:{color:'rgba(255,255,255,0.3)',font:{size:9},callback:v=>v===null?'':isMoney?'$'+v.toLocaleString():v+'%'},grid:{color:'rgba(255,255,255,0.05)'}}
    }
  };
}

function mkLine(id,labels,data,color,label,isMoney,asp){
  dc(id);
  const o=baseOpts(color,isMoney,asp);
  AC[id]=new Chart(document.getElementById(id).getContext('2d'),{
    type:'line',
    data:{labels,datasets:[{label,data,borderColor:color,backgroundColor:color+'20',borderWidth:2.5,pointBackgroundColor:color,pointRadius:4,tension:0.4,fill:true}]},
    options:o
  });
}

function mkBar(id,labels,data,color,label){
  dc(id);
  AC[id]=new Chart(document.getElementById(id).getContext('2d'),{
    type:'bar',
    data:{labels,datasets:[{label,data,backgroundColor:data.map(v=>v>=0?color+'88':color+'44'),borderColor:color,borderWidth:1.5}]},
    options:{...baseOpts(color,false,2),plugins:{...baseOpts(color,false,2).plugins,legend:{display:false}}}
  });
}

function lf(vals,steps){
  const n=vals.length,sx=(n*(n-1))/2,sy=vals.reduce((a,b)=>a+b,0);
  const sxy=vals.reduce((a,v,i)=>a+i*v,0),sx2=vals.reduce((a,_,i)=>a+i*i,0);
  const s=(n*sxy-sx*sy)/(n*sx2-sx*sx),ic=(sy-s*sx)/n;
  return Array.from({length:steps},(_,i)=>Math.max(0,+(ic+s*(n+i)).toFixed(2)));
}

function mkForecast(id,histYrs,histVals,futYrs,futVals,color){
  dc(id);
  const allL=[...histYrs,...futYrs].map(String),n=histYrs.length;
  const pad=a=>[...a,...new Array(futYrs.length).fill(null)];
  const pf=a=>[...new Array(n).fill(null),...a];
  const o=baseOpts(color,false,2);
  o.plugins.legend.display=true;
  o.spanGaps=false;
  AC[id]=new Chart(document.getElementById(id).getContext('2d'),{
    type:'line',
    data:{labels:allL,datasets:[
      {label:'Actual',data:pad(histVals),borderColor:color,backgroundColor:color+'15',borderWidth:2.2,pointBackgroundColor:color,pointRadius:2.5,tension:0.4,fill:true},
      {label:'Forecast',data:pf(futVals),borderColor:color,backgroundColor:color+'06',borderWidth:1.8,borderDash:[5,4],pointBackgroundColor:color+'88',pointRadius:2.5,tension:0.4,fill:true}
    ]},
    options:o
  });
}

function buildTsum(d,fP,fG,fU){
  const L=a=>a[a.length-1];
  const ms=[
    {l:'Poverty Rate',n:d.poverty,f:L(fP),u:'%',c:'#ef4444',lib:true},
    {l:'Unemployment',n:d.unemp,f:L(fU),u:'%',c:'#a5b4fc',lib:true},
    {l:'Gini Index',n:d.gini,f:L(fG),u:'',c:'#c9a84c',lib:true}
  ];
  document.getElementById('tsum').innerHTML=ms.map(m=>{
    const df=m.f-m.n,ab=Math.abs(df).toFixed(1);
    const stb=Math.abs(df)<0.3,imp=(df<0&&m.lib)||(df>0&&!m.lib);
    const cls=stb?'stb':imp?'imp':'wrs';
    const txt=stb?'&#9866; Stable':imp?'&#9660; Improving':'&#9650; Worsening';
    const nf=m.u==='%'?m.n+'%':m.n;
    const ff=m.u==='%'?m.f.toFixed(1)+'%':m.f.toFixed(1);
    return '<div class="tsitem"><div class="tslbl">'+m.l+'</div>'+
      '<div class="tsnow" style="color:'+m.c+'">'+nf+'</div>'+
      '<div class="tsarr">&#8595; 2030</div>'+
      '<div class="tsfut" style="color:'+m.c+'">'+ff+'</div>'+
      '<span class="tstrend '+cls+'">'+txt+' ('+ab+m.u+')</span></div>';
  }).join('');
}

function openPanel(nm,d){
  document.getElementById('pN').textContent=nm;
  document.getElementById('pR').textContent=d.region+' \u00B7 '+d.incomeGroup+' income \u00B7 Risk: '+d.risk;
  document.getElementById('kG').textContent=d.gini;
  document.getElementById('kP').textContent=d.poverty+'%';
  document.getElementById('kD').textContent='$'+d.gdp.toLocaleString();
  document.getElementById('kU').textContent=d.unemp+'%';

  const panel=document.getElementById('dp');
  panel.classList.add('open');
  setTimeout(()=>{
    panel.scrollIntoView({behavior:'smooth',block:'nearest'});
    notifyHeight();
    setTimeout(notifyHeight, 800);
  },60);

  const yrs=d.years.map(String);
  mkLine('cP',yrs,d.povH,'#ef4444','Poverty %',false);
  mkLine('cU',yrs,d.unempH,'#f59e0b','Unemployment %',false);
  mkLine('cG',yrs,d.giniH,'#c9a84c','Gini Index',false);
  mkLine('cD',yrs,d.gdpH,'#10b981','GDP per Capita $',true,3.5);

  // GDP year-on-year growth rate
  const grow=d.gdpH.map((v,i)=>i===0?0:+((v-d.gdpH[i-1])/d.gdpH[i-1]*100).toFixed(2));
  mkBar('cDG',yrs,grow,'#38bdf8','GDP Growth %');

  // Poverty gap proxy (poverty * 0.35 approximation if not available)
  const pg=d.povH.map(v=>+(v*0.38).toFixed(2));
  mkLine('cPG',yrs,pg,'#fb923c','Poverty Gap %',false);

  // Forecast
  const fut=[2021,2022,2023,2024,2025,2026,2027,2028,2029,2030];
  const fP=lf(d.povH,fut.length),fG=lf(d.giniH,fut.length),fU=lf(d.unempH,fut.length);
  mkForecast('fP',d.years,d.povH,fut,fP,'#ef4444');
  mkForecast('fU',d.years,d.unempH,fut,fU,'#a5b4fc');
  mkForecast('fG',d.years,d.giniH,fut,fG,'#c9a84c');
  buildTsum(d,fP,fG,fU);
}

function notifyHeight(){
  const h = document.body.scrollHeight + 30;
  // Try multiple Streamlit message formats
  try { window.parent.postMessage({type:'streamlit:setFrameHeight', height:h}, '*'); } catch(e){}
  try { window.frameElement && (window.frameElement.style.height = h+'px'); } catch(e){}
}

function closePanel(){
  document.getElementById('dp').classList.remove('open');
  Object.keys(AC).forEach(k=>dc(k));
  setTimeout(notifyHeight,80);
}

window.onload=function(){
  const cont=document.getElementById('world-map'),w=cont.offsetWidth,h=440;
  const svg=d3.select('#world-map').append('svg').attr('width',w).attr('height',h);
  const proj=d3.geoNaturalEarth1().scale(w/5.5).translate([w/2,h/1.85]);
  const path=d3.geoPath().projection(proj);
  d3.json('https://unpkg.com/world-atlas@2.0.2/countries-110m.json').then(world=>{
    const feats=topojson.feature(world,world.objects.countries).features;
    svg.selectAll('.country').data(feats).enter().append('path')
      .attr('class',d=>'country '+(D[d.properties.name]?'has-data':'no-data'))
      .attr('d',path)
      .style('fill',d=>gc((D[d.properties.name]||{}).gini))
      .on('mouseover',(e,d)=>{
        const nm=d.properties.name,cd=D[nm];
        if(cd)d3.select(e.currentTarget).style('fill','#fffbeb').style('stroke','#c9a84c').style('stroke-width','1.5px');
        showTT(e,nm,cd||null);
      })
      .on('mousemove',e=>posTT(e))
      .on('mouseout',(e,d)=>{
        const nm=d.properties.name,cd=D[nm];
        d3.select(e.currentTarget).style('fill',gc(cd?cd.gini:null)).style('stroke','rgba(255,255,255,0.08)').style('stroke-width','0.5px');
        hideTT();
      })
      .on('click',(e,d)=>{const nm=d.properties.name,cd=D[nm];if(cd)openPanel(nm,cd);});
  });
  notifyHeight();
};
</script>
</body>
</html>"""
    # Hide iframe scrollbar via CSS injection
    st.markdown("""
    <style>
    iframe[title="components.v1.html"] {
        border: none !important;
    }
    /* Hide scrollbar inside the component iframe */
    </style>
    """, unsafe_allow_html=True)
    components.html(html_content, height=2200, scrolling=True)