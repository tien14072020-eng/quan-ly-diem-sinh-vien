import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(
  page_title="Quản lý điểm sinh viên",
  page_icon="📚",
  layout="wide"
)
data = {
  "STT": list(range(1, 11)),
  "Họ và tên": [
    "Nguyễn Thị Mỹ Tiên",
    "Nguyễn Hùng Tú Thy",
    "Lê Minh Phương Trinh",
    "Lê Huỳnh Khánh Linh",
    "Nguyễn Thị Ngọc Hân",
    "Trần Quỳnh Thơ",
    "Trương Ngọc Như Ý",
    "Nguyễn Thị Mỹ Liên",
    "Văng Thị Bích Vân",
    "Ngô Thị Anh Thư"
  ],
  "Chuyên cần": [9, 8, 7, 10, 6, 7, 9, 8, 6, 9],
  "Giữa kỳ": [8, 10, 7, 9, 9, 6, 8, 7, 10, 9],
  "Cuối kỳ": [10, 7, 9, 6, 8, 8, 9, 10, 7, 6]
}
df = pd.DataFrame(data)
df["Tổng kết"] = (
  0.2 * df["Chuyên cần"]
  +0.3 * df["Giữa kỳ"]
  +0.5 * df["Cuối kỳ"]
)
def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  elif diem >=7.0:
    return "Khá"
  elif diem >=5.0:
    return "Trung bình"
  else:
    return "Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng quản lý điểm và xếp loại sinh viên")
st. subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)
st.subheader("Thống kê kết quả học tập")
col1, col2, col3 = st.columns(3)
with col1:
  st.metric("Điểm trung bình lớp", round(df["Tổng kết"].mean(), 2))
with col2:
  cao_nhat = df.loc[df["Tổng kết"].idxmax()]
  thap_nhat = df.loc[df["Tổng kết"].idxmin()]
  st.metric("Điểm cao nhất", cao_nhat["Tổng kết"])
  st.metric("Điểm thấp nhất", thap_nhat["Tổng kết"])
st.write("**Sinh viên có điểm cao nhất:**", cao_nhat["Họ và tên"])
st.write("**Sinh viên có điểm thấp nhất:**", thap_nhat["Họ và tên"])
st.write("**Số sinh viên đạt:**", (df["Tổng kết"] >=5).sum())
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox(
  "Chọn sinh viên:",
  df["Họ và tên"]
)
sv = df[df["Họ và tên"] == ten_sv].iloc[0]
st.write("### Thông tin sinh viên:", ten_sv)
c1, c2, c3 = st.columns(3)
c1.metric("Chuyên cần", sv["Chuyên cần"])
c2.metric("Giữa kỳ", sv["Giữa kỳ"])
c3.metric("Cuối kỳ", sv["Cuối kỳ"])
st.metric("Điểm tổng kết", round(sv["Tổng kết"], 2))
st.write("**Xếp loại:**", sv["Xếp loại"])
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax= plt.subplots(figsize=(10, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0,10)
plt.tight_layout()
st.pyplot(fig)
st.markdown("---")
st.caption("Người tạo ứng dụng: Nguyễn Thị Mỹ Tiên_MSSV: 082308002777")
