import io
from math import dist 
import pandas as pd
import streamlit as st

import matplotlib.pyplot as plt
from PIL import Image

# Tiêu đề ứng dụng 
st.title("Ứng dụng phân tích điểm số học sinh")

# Upload file EXCEL
uploaded_file = st.file_uploader("Chọn file Excel (có cột điểm số)", type=["xlsx"])


# Xử lý dữ diệu
# Hàm tính trung bình 
def calculate_average(scores):
    return sum(scores) / len(scores) if scores else 0

# Hàm phân loại điểm số
def percentage_distribution(scores):
    distribution = {
        '0-59': 0,
        '60-69': 0,
        '70-79': 0,
        '80-89': 0,
        '90-100': 0
    }
    for score in scores:
        if score <= 59:
            distribution['0-59'] += 1
        elif score <= 69:
            distribution['60-69'] += 1
        elif score <= 79:
            distribution['70-79'] += 1
        elif score <= 89:
            distribution['80-89'] += 1
        else:
            distribution['90-100'] += 1
    return distribution

# Đoc file Excel và hiển thị dữ liệu
# Đọc file 
df = pd.read_excel(uploaded_file)

#Xử lý dữ liệu
scores = df["Điểm số"].dropna().astype(float).tolist()

# Hiển thị dữ liệu
st.markdown(f"**Tổng số học sinh:** {len(scores)}")
st.markdown(f"**Điểm trung bình:** {round(calculate_average(scores), 2)}")

# Vẽ biểu đồ
labels = list(percentage_distribution(scores).keys())
values = list(percentage_distribution(scores).values())

# Vẽ biểu đồ tròn
fig, ax = plt.subplots()
ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
ax.axis("equal")  # Đảm bảo biểu đồ tròn
st.pyplot(fig)

# Hiển thị biểu đồ
st.markdown("### Biểu đồ phân phối điểm số học sinh")


