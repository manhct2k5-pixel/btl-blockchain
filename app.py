"""Streamlit entry point for the guided Decentraland governance laboratory."""
import streamlit as st

st.set_page_config(page_title='Governance Lab · Decentraland DAO', page_icon='◈', layout='wide', initial_sidebar_state='collapsed')

# Compatibility import for existing research-facing callers.
from dao_demo.engine import run_live_abm as _run_live_abm
from dao_demo.views import main

if __name__ == '__main__':
    main()
