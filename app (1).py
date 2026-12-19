# ============================================================
# MỤC 4. TẠO WEB APP BẰNG STREAMLIT
# Ứng dụng quản lý điểm sinh viên
# ============================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình trang
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="wide"
)

# 2. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng xem điểm tổng kết, xếp loại và thống kê kết quả học tập.")

# 3. Tạo dữ liệu 10 sinh viên
# Bạn có thể thay tên, MSSV và điểm bằng dữ liệu của lớp mình.
data = {
    "MSSV": [
        "SV001", "SV002", "SV003", "SV004", "SV005",
        "SV006", "SV007", "SV008", "SV009", "SV010"
    ],
    "Ho_ten": [
        "Nguyễn An", "Trần Bình", "Lê Chi", "Phạm Dũng", "Hoàng Hà",
        "Vũ Lan", "Đặng Minh", "Bùi Nam", "Đỗ Phúc", "Ngô Trang"
    ],
    "Chuyen_can": [9.0, 8.0, 7.5, 9.5, 8.5, 7.0, 8.0, 6.5, 9.0, 9.5],
    "Giua_ky":    [8.5, 7.5, 6.5, 8.0, 7.0, 6.5, 8.5, 7.0, 8.0, 9.0],
    "Cuoi_ky":    [9.0, 8.0, 6.0, 9.0, 7.5, 6.0, 8.0, 7.5, 8.5, 9.5]
}

df = pd.DataFrame(data)

# 4. Tính điểm tổng kết theo công thức đề bài
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 5. Xếp loại theo điểm tổng kết
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. Hiển thị bảng điểm
st.subheader("📋 Bảng điểm của 10 sinh viên")
bang_diem = df[
    ["MSSV", "Ho_ten", "Chuyen_can", "Giua_ky",
     "Cuoi_ky", "Tong_ket", "Xep_loai"]
].rename(columns={
    "MSSV": "MSSV",
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True, hide_index=True)

# 7. Tính và hiển thị thống kê lớp
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

st.subheader("📊 Thống kê kết quả lớp")
cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
cot2.metric("Số sinh viên đạt (≥ 5)", f"{so_sv_dat}/10")
cot3.metric(
    "Điểm cao nhất",
    f"{sv_cao_nhat['Tong_ket']:.2f}",
    label_visibility="visible"
)
cot3.caption(f"Sinh viên: {sv_cao_nhat['Ho_ten']}")
cot4.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}")
cot4.caption(f"Sinh viên: {sv_thap_nhat['Ho_ten']}")

# 8. Selectbox chọn sinh viên và xem điểm chi tiết
st.subheader("🔎 Tra cứu điểm theo sinh viên")
danh_sach_sv = df["Ho_ten"].tolist()
sv_duoc_chon = st.selectbox("Chọn một sinh viên:", danh_sach_sv)

thong_tin_sv = df[df["Ho_ten"] == sv_duoc_chon].iloc[0]

st.write(f"**MSSV:** {thong_tin_sv['MSSV']}")
st.write(f"**Họ tên:** {thong_tin_sv['Ho_ten']}")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{thong_tin_sv['Chuyen_can']:.2f}")
c2.metric("Giữa kỳ", f"{thong_tin_sv['Giua_ky']:.2f}")
c3.metric("Cuối kỳ", f"{thong_tin_sv['Cuoi_ky']:.2f}")
c4.metric("Tổng kết", f"{thong_tin_sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", thong_tin_sv["Xep_loai"])

# 9. Vẽ biểu đồ cột điểm tổng kết
st.subheader("📈 Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
st.pyplot(fig)

# 10. Thông tin người tạo ứng dụng ở cuối trang
st.markdown("---")
st.caption("Người tạo ứng dụng: [Điền họ tên của bạn] | MSSV: [Điền MSSV của bạn]")
