"""Standalone V3 read-only research viewer."""
import streamlit as st
st.set_page_config(page_title='Decentraland DAO V3',layout='wide')
from qc1_v3.ui import main
main()
