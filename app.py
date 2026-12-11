from datetime import date, timedelta

import pandas as pd
import streamlit as st


CHANNELS = ("Tìm kiếm", "Truy cập trực tiếp", "Mạng xã hội")
START = date(2026, 11, 1)
END = date(2026, 11, 30)


def demo_data() -> pd.DataFrame:
    rows = []
    for offset in range((END - START).days + 1):
        for index, channel in enumerate(CHANNELS):
            sessions = 100 + index * 37 + (offset * 23 + index * 11) % 97
            leads = sessions // (10 + index * 2)
            rows.append(
                {
                    "Ngày": pd.Timestamp(START + timedelta(days=offset)),
                    "Kênh": channel,
                    "Phiên": sessions,
                    "Lead": leads,
                    "Đơn mẫu": leads // 4,
                }
            )
    return pd.DataFrame(rows)


st.set_page_config(page_title="Tổng quan kênh số", layout="wide")
st.title("Tổng quan kênh số")
st.info("Dữ liệu giả dùng để thử mở báo cáo và quyền truy cập.")

date_panel, channel_panel = st.columns(2)
with date_panel:
    selected_dates = st.date_input("Khoảng ngày", (START, END), START, END)
with channel_panel:
    selected_channels = st.multiselect("Kênh", CHANNELS, default=CHANNELS)

if len(selected_dates) != 2 or not selected_channels:
    st.info("Chọn đủ hai ngày và ít nhất một kênh để xem báo cáo.")
    st.stop()

from_date, to_date = map(pd.Timestamp, selected_dates)
data = demo_data()
subset = data.loc[data["Ngày"].between(from_date, to_date) & data["Kênh"].isin(selected_channels)]
metrics = ("Phiên", "Lead", "Đơn mẫu")
for column, metric in zip(st.columns(3), metrics):
    column.metric(metric, f"{subset[metric].sum():,}".replace(",", "."))

st.subheader("Lead theo ngày")
st.line_chart(subset, x="Ngày", y="Lead", color="Kênh", height=300)

st.subheader("Kết quả theo kênh")
st.table(subset.groupby("Kênh", as_index=False)[list(metrics)].sum())
