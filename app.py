"""Stable Streamlit entry point; scientific paths remain inside research/."""
import runpy
import sys
from pathlib import Path
import streamlit as st

APP = Path(__file__).resolve().parent / 'research/chapter4/dao_risk_simulator/app.py'
if str(APP.parent) not in sys.path:
    sys.path.insert(0, str(APP.parent))
mode = st.sidebar.selectbox('Chế độ ứng dụng', ('Mô phỏng hiện có', 'Nghiên cứu QC1', 'Kết quả V3'), key='application_mode')
if mode == 'Kết quả V3':
    st.set_page_config(page_title='Decentraland DAO · V3', layout='wide')
    from qc1_v3.ui import main
    main()
elif mode == 'Nghiên cứu QC1':
    st.set_page_config(page_title='Decentraland DAO · QC1', layout='wide')
    from qc1_research.ui import main
    main()
else:
    runpy.run_path(str(APP), run_name='__main__')
