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
    .hero h1 {margin:0!important;padding:0!important}.hero .intro {margin:.55rem 0 .25rem}
    .intro {font-size:1rem;max-width:780px;color:var(--muted);margin:.3rem 0 .5rem;line-height:1.55}
    .st-key-demo_page {width:100%!important;margin:0;padding:.3rem 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
    .st-key-demo_page [role="radiogroup"] {display:flex;gap:1rem;justify-content:space-between}
    .st-key-demo_page [role="radiogroup"] label {padding:.45rem .7rem;border-radius:6px;font-weight:650;font-size:.95rem;color:var(--muted)}
    .st-key-demo_page [role="radiogroup"] label:has(input:checked) {background:#e8edfd;color:#1d4ed8}
    [data-testid="stForm"] {background:#fff;border-color:var(--line);padding:1.25rem;border-radius:12px}
    [data-testid="stBaseButton-primary"],button[kind="primary"] {background:#2563eb!important;border-color:#2563eb!important;color:white!important;border-radius:6px;min-height:2.7rem}
    button:focus-visible {outline:3px solid #93b4fd!important;outline-offset:3px}
    [data-testid="stMetricValue"] {font-size:1.85rem;font-weight:700;color:var(--ink);white-space:normal;overflow-wrap:anywhere}
    [data-testid="stMetric"] {border-top:2px solid var(--line);padding:.8rem 0}
    [data-testid="stExpander"] {background:transparent;border-color:var(--line);border-radius:8px}
    .eyebrow {font-size:.68rem;font-weight:750;letter-spacing:.16em;color:#70809a;text-transform:uppercase;margin-bottom:.4rem}
    .step-tag {display:inline-flex;align-items:center;gap:.5rem;color:#2563eb;font-size:.7rem;font-weight:700;letter-spacing:.08em;margin-bottom:0}
    .source-tag {font-size:.69rem;letter-spacing:.07em;font-weight:700;padding:.25rem .55rem;background:#edf2ff;color:#315486;border:1px solid #dce5fd;border-radius:4px;white-space:nowrap}
    .stage {background:#fff;border:1px solid var(--line);border-radius:12px;padding:1.3rem;margin-bottom:1rem}
    .stage-top {display:flex;justify-content:space-between;align-items:center;gap:1rem;margin-bottom:1rem}
    .stage-title {font-size:.93rem;font-weight:700}.stage-sub {font-size:.78rem;color:var(--muted);margin-top:.2rem}
    .wallet-deck {display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:.75rem}
    .wallet {border:1px solid #dce5f3;background:#f8faff;border-radius:9px;padding:.8rem .75rem;position:relative;transition:opacity .2s,background .2s}
    .wallet.whale {border-color:#a5b9eb;background:#f1f5ff}.wallet.removed {opacity:.45;background:#f2f2f2;border-style:dashed;filter:grayscale(1)}
    .wallet-top {display:flex;justify-content:space-between;align-items:center;font-size:.74rem;color:#52647f;margin-bottom:.8rem;gap:.3rem}
    .wallet-icon {height:25px;width:29px;border:1.5px solid #7290bc;border-radius:5px;display:grid;place-items:center;color:#42618e;font-weight:700;font-size:.72rem;background:#fff}
    .wallet-name {font-size:.8rem;font-weight:650;margin-bottom:.25rem;overflow-wrap:anywhere}
    .wallet-vp {font-size:1.45rem;font-weight:750;letter-spacing:-.025em;line-height:1.2}.wallet-vp span {font-size:.67rem;font-weight:500;color:var(--muted)}
    .vote-label {font-size:.7rem;font-weight:650;display:inline-block;margin:.5rem 0 .65rem;color:#2563eb}.vote-label.no {color:#be3455}.vote-label.abstain {color:#65748b}
    .wallet-counted {font-size:.68rem;color:var(--muted);border-top:1px solid #e0e6f0;padding-top:.5rem}.wallet-counted b {display:block;color:#7c3aed;font-size:.9rem;margin-top:.15rem}
    .removed-stamp {position:absolute;top:45%;left:10%;right:10%;transform:rotate(-12deg);text-align:center;font-weight:750;font-size:.72rem;border:1px solid #ad701c;color:#8c5b1d;background:#fff7df;padding:.3rem}
    .mechanism-grid {display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:.3rem 0 1rem}
    .mechanism {background:#fff;border:1px solid var(--line);border-top:3px solid var(--blue);border-radius:8px;padding:1.1rem}.mechanism.qc1 {border-top-color:var(--purple)}
    .mech-top {display:flex;align-items:center;justify-content:space-between;gap:.6rem}.mech-label {font-size:.75rem;font-weight:750;color:var(--blue)}.qc1 .mech-label {color:var(--purple)}
    .mech-title {font-size:1rem;font-weight:700;margin:.2rem 0 .9rem}
    .status {font-size:.59rem;font-weight:800;letter-spacing:.04em;padding:.25rem .45rem;border-radius:4px;background:#e9f6ef;color:#167047;white-space:nowrap}.status.fail {background:#fff1e9;color:#a74b19}
    .tally-number {font-size:1.8rem;font-weight:750;line-height:1.1;letter-spacing:-.03em}.tally-number small {font-size:.75rem;font-weight:500;color:var(--muted);letter-spacing:0}
    .meter-wrap {position:relative;margin:1.25rem 0 .65rem;padding-top:.3rem}.meter {height:13px;display:flex;background:#edf1f7;border-radius:4px;overflow:hidden}.meter-seg {height:100%;animation:meter-fill .28s ease-out}.meter-marker {position:absolute;top:0;height:23px;border-left:1.5px dashed #52647a}.meter-marker span {position:absolute;top:-15px;left:-8px;font-size:.64rem;color:#52647a;background:#fff;padding:0 2px}
    .tally-formula {font-size:.75rem;color:#566680;line-height:1.7;min-height:2.2rem;overflow-wrap:anywhere}
    .majority-line {font-size:.75rem;margin-top:.8rem;padding-top:.65rem;border-top:1px solid #e9edf4;color:#52647a}.majority-line b {color:var(--ink)}
    .comparison {display:grid;grid-template-columns:1fr 1fr;gap:.6rem;margin-top:.8rem}.compare-item {background:#f5f7fb;padding:.6rem;border-radius:5px;font-size:.69rem;color:#52647a}.compare-item b {display:block;margin-top:.2rem;font-size:.78rem;color:#14213d}
    .insight {border-left:3px solid #7c3aed;background:#f0ebff;padding:1rem 1.15rem;border-radius:0 8px 8px 0;margin:.3rem 0 1rem;color:#3c315d;font-size:.88rem;line-height:1.7}.insight strong {color:#4c2c8b}.insight.caution {border-color:#d97706;background:#fff5e6;color:#73511c}
    .control-note {font-size:.78rem;color:var(--muted);line-height:1.7;padding:.7rem 0}.cap-box {border-left:2px solid #7c3aed;padding:.45rem .75rem;background:#f0ebff;margin:.1rem 0 .3rem;line-height:1.45}.cap-box strong {font-size:1.2rem;color:#6935c0;display:block;line-height:1.5}.cap-box span {font-size:.7rem;color:#685383}
    .round-strip {display:flex;flex-wrap:wrap;gap:6px;margin:.8rem 0 1.2rem}.round {width:34px;height:34px;display:grid;place-items:center;border-radius:5px;background:#e9f5ef;color:#24714e;border:1px solid #c9e8d8;font-size:.7rem;font-weight:650}.round.blocked {background:#fff1df;color:#a46113;border-color:#efd2a6}.round.failed {background:#eceff5;color:#758299;border-color:#dce2ec}.round.selected {outline:2px solid #2563eb;outline-offset:2px}
    .footer {border-top:1px solid var(--line);padding-top:1rem;margin-top:2rem;color:#687994;font-size:.7rem;display:flex;justify-content:space-between;gap:1rem}
    .matrix-mobile-hint {display:none}.method-note {display:flex;gap:.8rem;align-items:baseline;border-left:3px solid #2563eb;background:#eaf0ff;padding:.8rem 1rem;margin:.2rem 0 .8rem;color:#334e7b;font-size:.84rem;line-height:1.6}
    .method-note strong {white-space:nowrap}.run-stamp {display:flex;flex-direction:column;gap:.4rem;background:#edf2fb;border:1px solid #d8e3f4;border-radius:6px;padding:.8rem 1rem;margin:.5rem 0 .2rem;color:#31496e;font-size:.8rem;line-height:1.65}.run-stamp b {font-size:.69rem;letter-spacing:.08em;color:#2563eb}
    .matrix-scroll {overflow-x:auto;width:100%;border:1px solid var(--line);border-radius:8px;background:white;margin:.7rem 0 .6rem}.alpha-matrix {border-collapse:separate;border-spacing:4px;width:100%;min-width:820px;table-layout:fixed}.alpha-matrix caption {caption-side:top;text-align:left;padding:.9rem 1rem .6rem;color:#536987;font-size:.77rem;font-weight:650}.alpha-matrix th {font-size:.76rem;text-align:center;padding:.65rem .4rem;color:#435778;font-weight:700}.alpha-matrix th:first-child {width:115px;text-align:left;padding-left:.8rem}.alpha-matrix td {text-align:center;border-radius:5px;padding:.8rem .35rem;vertical-align:top;font-size:.73rem;line-height:1.7}.alpha-matrix td b {display:block;font-size:.85rem;margin-bottom:.25rem}.alpha-matrix td span,.alpha-matrix small {display:block;font-size:.69rem}.alpha-matrix td small {margin-top:.3rem}.matrix-empty {background:#e9edf3;color:#526078}.matrix-legend {display:flex;gap:1.2rem;flex-wrap:wrap;font-size:.76rem;color:#435571;margin:.7rem 0 .3rem}.matrix-legend span {display:flex;align-items:center;gap:.4rem}.matrix-legend i {height:11px;width:11px;border:1px solid;border-radius:2px}.insight ul {margin:.35rem 0 0;padding-left:1.2rem}.insight li+li {margin-top:.35rem}
    .case-heading {border-left:3px solid #2563eb;padding:1rem 1.25rem;background:#fff;border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line);margin:.5rem 0 1rem}.case-heading h3 {font-size:1.4rem!important;margin:0 0 .5rem;line-height:1.5!important}.case-heading p {font-size:.8rem;color:#52627a;margin:0}.evidence-boundary {background:#14213d;padding:1.5rem 1.7rem;border-radius:8px;color:#eef3ff;margin:1rem 0}.evidence-boundary .eyebrow {color:#b5c8ed}.evidence-boundary h3 {color:#fff!important;font-size:1.3rem!important;line-height:1.5!important;margin:.35rem 0 .6rem}.evidence-boundary p {color:#d5e0f4;font-size:.9rem;line-height:1.8;margin:0}
    [data-testid="stTabs"] [role="tablist"] {gap:1.2rem}[data-testid="stTabs"] [role="tab"] {font-size:.9rem;min-height:2.8rem}
    @keyframes meter-fill {from{opacity:.35}to{opacity:1}}
    @media(max-width:700px){.matrix-mobile-hint {display:block;font-size:.75rem;color:#435778;margin:.5rem 0 0}}
    @media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
    @media(max-width:700px){.block-container{padding:4.1rem 1rem 2rem}.mast{font-size:.6rem;letter-spacing:.08em;margin-bottom:.8rem}.mast-meta{font-size:.6rem;max-width:110px;text-align:right}h1{font-size:2rem!important}.intro{font-size:.9rem}.st-key-demo_page [role="radiogroup"]{gap:.2rem;flex-wrap:wrap}.st-key-demo_page [role="radiogroup"] label{font-size:.72rem;padding:.35rem .2rem}.wallet-deck{grid-template-columns:repeat(2,minmax(0,1fr))}.stage{padding:.9rem}.mechanism-grid{grid-template-columns:1fr}.wallet-vp{font-size:1.25rem}.stage-top{align-items:flex-start}.source-tag{font-size:.58rem}.footer{flex-direction:column;gap:.25rem}.comparison{gap:.4rem}.method-note{flex-direction:column;gap:.25rem}.method-note strong{white-space:normal}.matrix-legend{gap:.6rem;font-size:.69rem}.case-heading{padding:1rem}.case-heading h3{font-size:1.2rem!important}.evidence-boundary{padding:1.1rem}.run-stamp{font-size:.75rem}}
    </style>''')
