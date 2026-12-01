"""Read-only V3 evidence viewer; old research remains accessible in its own mode."""
from pathlib import Path
import pandas as pd
import streamlit as st
from .common import OUT
from .mechanism import ALPHAS

def main():
    st.title('Decentraland DAO: kết quả nghiên cứu V3')
    st.caption('Đơn vị tác tử: ví biểu quyết. Cơ chế QC1 chỉ giới hạn đóng góp vào ngưỡng; đa số dùng VP gốc.')
    st.warning('Chưa đủ bằng chứng đề xuất α cho DAO thực tế. Phản thực tế lịch sử và mô phỏng giả định được trình bày riêng.')
    if not (OUT/'REPLAY_SUMMARY.csv').exists():
        st.info('Chạy python -m qc1_v3.replay để tạo kết quả.');return
    tabs=st.tabs(['Lịch sử','Kiểm định hành vi','Kịch bản giả định','Nguồn và phạm vi'])
    with tabs[0]:
        a=st.selectbox('Giới hạn α',ALPHAS,key='v3_alpha')
        d=pd.read_csv(OUT/'REPLAY_SUMMARY.csv');r=d[d.alpha==a]
        st.dataframe(r,use_container_width=True,hide_index=True)
        st.markdown('Tỷ lệ thông qua lịch sử là chỉ tiêu đại diện; chưa xác minh nhãn đề xuất bình thường cho H2.')
        replay=pd.read_csv(OUT/'HISTORICAL_REPLAY_V3.csv');types=['Tất cả']+sorted(replay.type.unique())
        typ=st.selectbox('Loại đề xuất',types,key='v3_type');subset=replay[replay.alpha==a]
        if typ!='Tất cả':subset=subset[subset.type==typ]
        st.dataframe(subset,hide_index=True)
        st.download_button('Tải kết quả lịch sử CSV',subset.to_csv(index=False).encode('utf-8-sig'),'historical_v3.csv','text/csv')
        regions=pd.read_csv(OUT/'CONTINUOUS_ALPHA_REGIONS.csv')
        st.write('Các khoảng khả thi trên chỉ tiêu đại diện, khảo sát nghiệm chính xác:')
        st.dataframe(regions[regions.historical_proxy_feasible],hide_index=True)
    with tabs[1]:
        for name in ['VALIDATION_GATE_V3','TEMPORAL_VALIDATION_V3','BENCHMARK_COMPARISON']:
            p=OUT/(name+'.csv')
            if p.exists():st.subheader(name.replace('_',' '));st.dataframe(pd.read_csv(p),hide_index=True)
        st.caption('Các biến điều kiện đầu vào không được tính là thành công dự báo. Dữ liệu đã được xem ở V1/V2.')
    with tabs[2]:
        p=OUT/'ROBUST_SCENARIO_REGIONS.csv'
        if p.exists():st.dataframe(pd.read_csv(p),hide_index=True)
        else:st.info('Mô phỏng đang được hoàn tất; chưa có bảng tổng hợp cuối.')
        detail=OUT/'EXPERIMENT_SUMMARY_V3.csv'
        if detail.exists():
            import json
            d=pd.read_csv(detail)
            c=st.selectbox('Mức tập trung VP',sorted(d.concentration.unique()),format_func=lambda x:('Thấp','Vừa','Cao')[x],key='v3_concentration')
            p=st.selectbox('Mức tham gia',sorted(d.participation.unique()),format_func=lambda x:('Thấp','Vừa','Cao')[x],key='v3_participation')
            response=st.selectbox('Giả định phản ứng',sorted(d.response.unique()),key='v3_response')
            chosen=d[(d.concentration==c)&(d.participation==p)&(d.response==response)&(d.alpha==a)]
            st.dataframe(chosen,hide_index=True)
            st.info('H2 về đề xuất bình thường và H3 chính sách: chưa đủ bằng chứng. H1_proxy/H2_proxy trong bảng chỉ là kiểm tra điểm ước lượng trên giả định.')
            if len(chosen):
                row=chosen.iloc[0];st.metric('Suy giảm tỷ lệ thông qua',f'{row.L:.1%}')
                if row.L>.05:st.warning('Kịch bản vượt biên mất thông qua 5 điểm phần trăm; có nguy cơ đình trệ.')
            config=dict(alpha=a,concentration=int(c),participation=int(p),response=response,scope='hypothetical_conditional',normal_labels=False)
            st.download_button('Xuất cấu hình và kết quả V3',json.dumps(dict(config=config,result=chosen.to_dict('records')),ensure_ascii=False,indent=2,default=str).encode('utf-8'),'v3_configuration_results.json','application/json')
        st.caption('Phản ứng QC1 là giả định độ nhạy. Random seed đo sai số mô phỏng, không tăng số quan sát DAO.')
    with tabs[3]:
        st.dataframe(pd.read_csv(OUT/'GOVERNANCE_RULE_REGISTRY_V3.csv'),hide_index=True)
        for name in ('PREREGISTRATION_V3.json','COMPLETION_STATUS_V3.json'):
            p=OUT/name
            if p.exists():st.download_button('Tải '+name,p.read_bytes(),name)
        p=OUT/'research_results_v3.xlsx'
        if p.exists():st.download_button('Tải workbook V3',p.read_bytes(),p.name)
