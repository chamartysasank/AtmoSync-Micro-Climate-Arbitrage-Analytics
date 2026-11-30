"""Original, self-contained UI assets and shared presentation helpers."""
from html import escape
import streamlit as st

COLORS = {'CRITICAL':'#fb7185','HIGH':'#fb923c','MEDIUM':'#facc15','LOW':'#2dd4bf','REROUTE':'#fb7185','MONITOR':'#facc15','NO_ACTION':'#2dd4bf'}

def theme():
    st.markdown('''<style>
    .stApp {background: radial-gradient(ellipse at 90% 0%,#17374a 0%,#0b1420 48%);}
    [data-testid="stSidebar"] {background:#101e2e;border-right:1px solid #294153;}
    .block-container {padding-top:2.6rem;max-width:1500px;}
    [data-testid="stMetric"] {background:#142435;border:1px solid #294153;border-radius:14px;padding:15px;}
    [data-testid="stMetricValue"] {color:#d8fdf6;}
    h1,h2,h3 {letter-spacing:-.035em;} .atmo-hero {position:relative;overflow:hidden;min-height:180px;border:1px solid #315667;border-radius:20px;padding:28px;background:linear-gradient(110deg,#112d40 0%,#123e45 100%);margin-bottom:18px;}
    .atmo-copy {position:relative;z-index:2;max-width:65%;} .atmo-kicker {font-size:11px;letter-spacing:.19em;color:#83f4da;font-weight:700;}
    .atmo-title {font-size:clamp(24px,3vw,42px);font-weight:750;line-height:1.12;margin:12px 0;color:#f1fafa;}
    .atmo-sub {font-size:14px;color:#b8d5df;} .atmo-art {position:absolute;right:0;bottom:0;width:43%;height:100%;opacity:.8;}
    .atmo-truck {animation:atmo-drive 8s ease-in-out infinite;} .atmo-dash {animation:atmo-flow 3s linear infinite;}
    @keyframes atmo-drive {0%,100%{transform:translateX(-28px)}50%{transform:translateX(25px)}}
    @keyframes atmo-flow {to{stroke-dashoffset:-60}} @media(prefers-reduced-motion:reduce){.atmo-truck,.atmo-dash{animation:none}}
    .atmo-card {background:#142435;border:1px solid #294153;border-radius:12px;padding:14px;margin-bottom:10px;} .atmo-small {font-size:12px;color:#a7bdce;} .atmo-big {font-size:24px;font-weight:700;color:#e7f0f7;}
    </style>''', unsafe_allow_html=True)

def hero():
    # Original vector illustration, no external images or network dependencies.
    st.markdown('''<div class="atmo-hero"><div class="atmo-copy"><div class="atmo-kicker">COLD-CHAIN INTELLIGENCE PLATFORM</div><div class="atmo-title">AtmoSync<br>Micro-Climate Arbitrage</div><div class="atmo-sub">Cold-chain intelligence · Shipment risk · Market decisions</div></div>
    <svg class="atmo-art" viewBox="0 0 440 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke="#6bdacb" opacity=".25"><path d="M0 145H440M0 165H440M20 0V190M100 0V190M180 0V190M260 0V190M340 0V190M420 0V190"/><circle cx="310" cy="85" r="72"/><circle cx="310" cy="85" r="50"/></g><path class="atmo-dash" d="M-30 157H470" stroke="#80e4d3" stroke-width="3" stroke-dasharray="18 12"/><g class="atmo-truck"><rect x="45" y="67" width="205" height="73" rx="7" fill="#1b6570" stroke="#80e4d3" stroke-width="2"/><g stroke="#78b9c1" opacity=".6"><path d="M60 73v60m20-60v60m20-60v60m20-60v60m20-60v60m20-60v60m20-60v60m20-60v60m20-60v60"/></g><path d="M254 90h43l28 28v22h-71Z" fill="#2dd4bf"/><path d="M263 96h30l18 20h-48Z" fill="#123044"/><rect x="40" y="140" width="290" height="8" rx="4" fill="#9bd6d1"/><g fill="#0b1420" stroke="#9bcacb" stroke-width="4"><circle cx="85" cy="149" r="14"/><circle cx="215" cy="149" r="14"/><circle cx="300" cy="149" r="14"/></g><g transform="translate(146 100)"><path d="M0-25C-10-25-10-12-20-3C-42 20 0 43 20 19C35 3 10-15 0-25Z" fill="#6da946"/><path d="M0-17C-6-17-8-6-15 1C-28 17 0 31 14 15C24 4 7-10 0-17Z" fill="#d2e89c"/><circle cy="9" r="10" fill="#9b673d"/></g><path d="M227 78v25m-11-19 22 13m0-13-22 13" stroke="#c7f8fc" stroke-width="2"/></g></svg></div>''',unsafe_allow_html=True)

def status_style(df):
    def paint(v):
        c=COLORS.get(str(v)); return f'color: {c}; font-weight: bold' if c else ''
    columns=[c for c in df.columns if c in ('Risk','Action','risk_category','recommended_action','severity','category','arrival_status')]
    return df.style.applymap(paint, subset=columns) if columns else df.style

def decision_card(container, route, benefit):
    st.markdown(f'<div class="atmo-card"><div class="atmo-small">PRIORITY DECISION · {escape(str(container))}</div><div class="atmo-big">{escape(str(route))}</div><div style="color:#2dd4bf;font-weight:700">${benefit:,.0f} estimated benefit</div></div>',unsafe_allow_html=True)
