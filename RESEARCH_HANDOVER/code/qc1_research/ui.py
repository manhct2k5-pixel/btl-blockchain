"""QC1 workbench reading current experiment tables; never hardcodes findings."""
from dataclasses import asdict,replace
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from .core import ALPHAS,Config,aggregate,simulate

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'RESEARCH_HANDOVER'


def main():
    st.title('Nghiên cứu ngưỡng QC1')
    st.caption('Giới hạn đóng góp Yes vào ngưỡng; đa số dùng toàn bộ VP. Dữ liệu mô phỏng được ghi riêng với dữ liệu quan sát.')
    st.info('M0 chưa đạt kiểm định ngoài mẫu. Các kết luận ABM dưới đây có điều kiện trong mô hình giả định.')
    fit=OUT/'configs/FITTED_PARAMETERS.json'
    base=Config(**json.loads(fit.read_text(encoding='utf-8'))['config']) if fit.exists() else Config()
    left,right=st.columns(2)
    a=left.selectbox('α tối đa mỗi ví đóng góp vào ngưỡng',ALPHAS,index=3)
    concentration=right.selectbox('Mức tập trung VP',('low','medium','high'),index=1)
    k=left.selectbox('Số ví cùng chủ whale',(1,2,4,8,16))
    seed=int(right.number_input('Seed',min_value=0,max_value=2147483647,value=100000,step=1))
    if st.button('So sánh M0 và QC1',type='primary'):
        c=replace(base,alpha=a,concentration=concentration,wallets=k,seed=seed)
        rows=[];details=[]
        for label,cc in [('M0',replace(c,alpha='1')),('QC1',c)]:
            rr=simulate(cc)
            rows.append(dict(mechanism=label,**aggregate(rr)))
            details.extend(dict(mechanism=label,**r) for r in rr)
        st.session_state['qc1_result']=dict(config=asdict(c),summary=rows,rounds=details)
    result=st.session_state.get('qc1_result')
    if result:
        st.subheader('Kết quả cấu hình đã chạy')
        st.caption('Kết quả gắn với cấu hình đã lưu bên dưới; đổi lựa chọn cần bấm chạy lại.')
        st.json(result['config'],expanded=False)
        summary=pd.DataFrame(result['summary'])
        st.dataframe(summary[['mechanism','dominance','normal_pass','paralysis','manipulation','participation',
                              'wallet_hhi','owner_hhi','wallet_nakamoto','owner_nakamoto']],hide_index=True)
        st.download_button('Xuất cấu hình và kết quả JSON',json.dumps(result,ensure_ascii=False,indent=2),file_name='qc1_result.json',mime='application/json')
        st.download_button('Xuất từng kỳ CSV',pd.DataFrame(result['rounds']).to_csv(index=False).encode('utf-8-sig'),file_name='qc1_rounds.csv',mime='text/csv')
    hypothesis=OUT/'tables/Hypothesis_Testing.csv'
    feasible=OUT/'tables/Optimal_Alpha.csv'
    if hypothesis.exists():
        st.subheader('Kiểm định trên toàn bộ seed thực nghiệm')
        h=pd.read_csv(hypothesis,dtype={'alpha':str})
        st.dataframe(h[(h.alpha==a)&(h.concentration==concentration)&(h.wallets==k)],hide_index=True)
        st.caption('Một lần chạy seed trên giao diện không tự tạo bằng chứng giả thuyết; bảng kiểm định lấy từ kết quả MAIN đã lưu.')
    if feasible.exists():
        st.subheader('Miền α có đủ bằng chứng trong từng kịch bản')
        f=pd.read_csv(feasible,dtype={'alpha':str})
        st.dataframe(f[(f.concentration==concentration)&(f.wallets==k)],hide_index=True)
        st.caption('all_meet=True cần đồng thời H1, H2, H3; lưới hữu hạn, chưa xác nhận hiệu lực trên DAO thật.')
    annual=OUT/'tables/Annual_Statistics.csv'
    if annual.exists():
        with st.expander('Dữ liệu quan sát và phạm vi kiểm chứng'):
            st.dataframe(pd.read_csv(annual),hide_index=True)
            st.caption('formal_valid=0: chưa đủ bằng chứng lịch sử triển khai quy tắc. Owner metrics chỉ được biết trong mô hình tổng hợp.')
