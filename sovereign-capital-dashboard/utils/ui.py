import streamlit as st

GOLD = "#D4AF37"

def page_config(title: str, icon: str):
    st.set_page_config(page_title=title, page_icon=icon, layout="wide",
                       menu_items={"About": "Sovereign Capital Flow Dashboard: curated, sourced data on de-dollarisation, reserves, CBDCs and sovereign capital."})
    css()

def css():
    st.markdown(f"""
    <style>
    /* ---- layout & typography ---- */
    .block-container {{ padding-top: 2.2rem; max-width: 1280px; }}
    h1 {{ font-weight: 700; letter-spacing: -0.02em; padding-bottom: .35rem;
        border-bottom: 1px solid #262a33; margin-bottom: 1rem; }}
    h2, h3 {{ font-weight: 600; letter-spacing: -0.01em; }}
    h2 {{ margin-top: 1.6rem; }}
    #MainMenu, footer {{ visibility: hidden; }}
    /* ---- tabs ---- */
    button[data-baseweb="tab"] {{ font-weight: 600; letter-spacing: .01em; }}
    button[data-baseweb="tab"][aria-selected="true"] {{ color: {GOLD}; }}
    div[data-baseweb="tab-highlight"] {{ background-color: {GOLD}; }}
    /* ---- tables & charts ---- */
    div[data-testid="stDataFrame"] {{ border: 1px solid #262a33; border-radius: 10px; overflow: hidden; }}
    div[data-testid="stPlotlyChart"] {{ background: #0f1218; border: 1px solid #1d212a;
        border-radius: 12px; padding: 6px; }}
    section[data-testid="stSidebar"] {{ border-right: 1px solid #1d212a; }}
    div[data-testid="stMetricLabel"] {{ color: #9aa0ab; text-transform: uppercase;
        font-size: .7rem; letter-spacing: .06em; }}
    div[data-testid="stMetricValue"] {{ font-weight: 700; }}
    div[data-testid="stMetric"]:hover {{ border-color: {GOLD}55; }}
    hr {{ border-color: #1d212a; }}
    div[data-testid="stMetric"] {{
        background: linear-gradient(160deg,#151922,#10131a); border: 1px solid #262a33;
        border-radius: 12px; padding: 14px 16px; transition: border-color .2s;
    }}
    .quote {{
        border-left: 3px solid {GOLD}; padding: 8px 16px; margin: 8px 0 20px 0;
        color: #c9c9c9; font-style: italic; background: #101218;
        border-radius: 0 8px 8px 0;
    }}
    .src {{ color:#8a8f98; font-size:0.78rem; margin-top:6px; }}
    .chip {{ display:inline-block; padding:2px 10px; border-radius:999px;
        font-size:0.72rem; font-weight:700; letter-spacing:.04em; }}
    .chip-hot {{ background:#3a2a12; color:{GOLD}; border:1px solid {GOLD}; }}
    .chip-ok  {{ background:#12301f; color:#5ee08a; border:1px solid #2c6b46; }}
    .chip-neg {{ background:#331418; color:#ff7a7a; border:1px solid #7a2f36; }}
    </style>
    """, unsafe_allow_html=True)

def source_note(text: str):
    st.markdown(f"<div class='src'>📌 {text}</div>", unsafe_allow_html=True)

def quote(text: str):
    st.markdown(f"<div class='quote'>{text}</div>", unsafe_allow_html=True)