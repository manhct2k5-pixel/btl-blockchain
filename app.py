"""The current Adaptive Delegation demo without legacy navigation."""
import streamlit as st

st.set_page_config(page_title='DAO Governance Simulator', page_icon='◈', layout='wide', initial_sidebar_state='collapsed')

from dao_demo.delegation_views import delegation_page
from dao_demo.style import apply_style


def main():
    apply_style()
    st.html('<div class="mast"><div class="mast-brand"><span class="brand-symbol">D</span>'
        ' DECENTRALAND / GOVERNANCE SIMULATOR</div>'
        '<span class="mast-meta">Adaptive Delegation Governance · Nhóm 06 PTIT</span></div>')
    delegation_page()
    st.html('<div class="footer"><span>DAO GOVERNANCE SIMULATOR · ỦY QUYỀN THÍCH ỨNG</span>'
        '<span>Mạng DAO → Đối chứng & kết quả → Đề xuất cho DAO</span></div>')
    with st.expander('Về đề tài và nhóm thực hiện'):
        st.markdown('**Thiết kế và đánh giá cơ chế quản trị ủy quyền thích ứng tại Decentraland DAO bằng mô hình đa tác tử.**')
        st.caption('PTIT · Nhóm 06, Lớp 02 · Nguyễn Thị Thúy Toàn (B23DCTC103), Bùi Hà My (B23DCTC071), '
            'Phan Văn Mạnh (B23DCTC062). GVHD: TS. Lâm Đức Dương · TS. Trần Tuấn Anh.')
        st.caption('Mạng và hành vi là giả định nghiên cứu; bằng chứng lịch sử được phân biệt riêng. '
            'Ứng dụng không thực hiện giao dịch hoặc bỏ phiếu thật.')

if __name__ == '__main__':
    main()
