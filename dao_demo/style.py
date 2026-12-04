"""Visual language for the guided governance laboratory."""
import streamlit as st


def apply_style():
    st.html('''<style>
    :root {--ink:#14213d;--muted:#54657c;--line:#dce3ef;--blue:#2563eb;--purple:#7c3aed;--paper:#f5f7fb}
    .stApp {background:var(--paper);color:var(--ink);font-family:"Segoe UI",Arial,sans-serif}
    [data-testid="stHeader"] {background:rgba(245,247,251,.97)}
    .block-container {max-width:1350px;padding-top:4.4rem;padding-bottom:2.5rem}
    [data-testid="stVerticalBlock"] {gap:.65rem}
    [data-testid="stMarkdownContainer"],button,input,textarea {font-family:"Segoe UI",Arial,sans-serif}
    h1,h2,h3,h4 {font-family:"Segoe UI",Arial,sans-serif!important;color:var(--ink);letter-spacing:-.025em;line-height:1.2!important}
    h1 {font-size:clamp(2rem,3.6vw,3.3rem)!important;font-weight:750!important;max-width:900px;margin-bottom:.4rem!important}
    h2 {font-size:1.6rem!important} h3 {font-size:1.12rem!important}
    p {line-height:1.6} [data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p {color:#52627a!important;opacity:1!important}
    .mast {display:flex;align-items:center;justify-content:space-between;gap:1rem;margin:0 0 .75rem;font-size:.73rem;font-weight:750;letter-spacing:.15em;color:#536987}
    .mast-brand {display:flex;gap:.6rem;align-items:center}.brand-symbol {height:23px;width:23px;display:grid;place-items:center;background:var(--ink);color:white;letter-spacing:0;font-size:12px;border-radius:5px}
    .mast-meta {font-weight:500;letter-spacing:0;color:#66758b}
    .intro {font-size:1rem;max-width:780px;color:var(--muted);margin:.3rem 0 .5rem;line-height:1.55}
    [data-testid="stForm"] {background:#fff;border-color:var(--line);padding:1.25rem;border-radius:12px}
    [data-testid="stBaseButton-primary"],button[kind="primary"] {background:#2563eb!important;border-color:#2563eb!important;color:white!important;border-radius:6px;min-height:2.7rem}
    button:focus-visible {outline:3px solid #93b4fd!important;outline-offset:3px}
    [data-testid="stMetricValue"] {font-size:1.85rem;font-weight:700;color:var(--ink);white-space:normal;overflow-wrap:anywhere}
    [data-testid="stMetric"] {border-top:2px solid var(--line);padding:.8rem 0}
    [data-testid="stExpander"] {background:transparent;border-color:var(--line);border-radius:8px}
    .eyebrow {font-size:.68rem;font-weight:750;letter-spacing:.16em;color:#70809a;text-transform:uppercase;margin-bottom:.4rem}
    .method-note {display:flex;gap:.8rem;align-items:baseline;border-left:3px solid #2563eb;background:#eaf0ff;padding:.8rem 1rem;margin:.2rem 0 .8rem;color:#334e7b;font-size:.84rem;line-height:1.6}
    .footer {border-top:1px solid var(--line);padding-top:1rem;margin-top:2rem;color:#687994;font-size:.7rem;display:flex;justify-content:space-between;gap:1rem}
    .method-note strong {white-space:nowrap}
    [data-testid="stTabs"] [role="tablist"] {gap:1.2rem}[data-testid="stTabs"] [role="tab"] {font-size:.9rem;min-height:2.8rem}
    @media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
    @media(max-width:700px){.block-container{padding:4.1rem 1rem 2rem}.mast{font-size:.6rem;letter-spacing:.04em;align-items:flex-start}.mast-meta{font-size:.6rem;max-width:120px;text-align:right}h1{font-size:2rem!important}.intro{font-size:.9rem}.method-note{flex-direction:column;gap:.25rem}.method-note strong{white-space:normal}.footer{flex-direction:column;gap:.25rem}}
    </style>''')
