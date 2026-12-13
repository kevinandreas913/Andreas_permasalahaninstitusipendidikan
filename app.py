import json
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Deteksi Dini Dropout", page_icon="🎓")

@st.cache_resource
def load():
    with open("model/metadata.json") as f:
        meta = json.load(f)
    return joblib.load("model/model.joblib"), meta

model, meta = load()
courses = {int(k): v for k, v in meta["courses"].items()}
yn = {0: "Tidak", 1: "Ya"}

st.title("🎓 Deteksi Dini Dropout – Jaya Jaya Institut")
st.caption("Prototype. Gunakan setelah nilai semester 2 tersedia. Skor adalah alat bantu, bukan keputusan.")

a, b = st.columns(2)
x = {
    "Course": a.selectbox("Program studi", list(courses), format_func=courses.get),
    "Application_mode": b.selectbox("Kode jalur pendaftaran", meta["application_modes"]),
    "Age_at_enrollment": a.number_input("Usia saat mendaftar", 17, 70, 20),
    "Gender": b.selectbox("Jenis kelamin", [0, 1], format_func={0: "Perempuan", 1: "Laki-laki"}.get),
    "Admission_grade": a.number_input("Nilai masuk (0-200)", 0.0, 200.0, 127.0),
    "Tuition_fees_up_to_date": b.selectbox("Biaya kuliah lancar", [1, 0], format_func=yn.get),
    "Debtor": a.selectbox("Memiliki tunggakan", [0, 1], format_func=yn.get),
    "Scholarship_holder": b.selectbox("Penerima beasiswa", [0, 1], format_func=yn.get),
}
for sem, col in zip(("1st", "2nd"), st.columns(2)):
    p = f"Curricular_units_{sem}_sem_"
    col.subheader(f"Semester {sem[0]}")
    x[p + "enrolled"] = col.number_input("MK diambil", 0, 30, 6, key=p + "e")
    if sem == "2nd":
        x[p + "evaluations"] = col.number_input("Jumlah evaluasi", 0, 50, 8)
    x[p + "approved"] = col.number_input("MK lulus", 0, 30, 5, key=p + "a")
    x[p + "grade"] = col.number_input("Rata-rata nilai (0-20)", 0.0, 20.0, 12.0, key=p + "g")

if st.button("Prediksi", type="primary"):
    if any(x[f"Curricular_units_{s}_sem_approved"] > x[f"Curricular_units_{s}_sem_enrolled"] for s in ("1st", "2nd")):
        st.warning("MK lulus melebihi MK diambil. Periksa kembali (abaikan jika ada MK konversi).")
    prob = model.predict_proba(pd.DataFrame([x])[meta["features"]])[0, 1]
    st.metric("Skor risiko dropout", f"{prob:.1%}")
    if prob >= 0.5:
        st.error("Berisiko dropout: jadwalkan bimbingan akademik dan cek status pembayaran.")
    else:
        st.success("Risiko rendah: lanjutkan pemantauan rutin.")
