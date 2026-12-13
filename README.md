# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

- Nama: ANDREAS KEVIN
- Email: KEVINANDREAS913@GMAIL.COM
- Id Dicoding: andreas_kevin_6396

## Business Understanding
Jaya Jaya Institut menghadapi banyak siswa yang dropout dan ingin mendeteksinya sedini mungkin agar bisa diberi bimbingan khusus.

### Permasalahan Bisnis
1. Berapa dropout rate saat ini?
2. Faktor apa yang berasosiasi dengan dropout?
3. Bagaimana mendeteksi mahasiswa berisiko?

### Cakupan Proyek
Data understanding, EDA, preprocessing, pemodelan dan evaluasi, business dashboard (Metabase), prototype Streamlit, dan rekomendasi.

### Persiapan
Sumber data: [Students' Performance](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance)

Setup environment (Python 3.12):
```
python -m venv .venv
.venv\Scripts\activate   
pip install -r requirements.txt
pip install notebook
jupyter notebook notebook.ipynb
```

**Menjalankan notebook:**
```
jupyter notebook andreaskevin.ipynb
```
Notebook menghasilkan `model.joblib`, `students_dashboard.csv`, dan `students.db`.
 
**Menjalankan prototype prediksi (app.py):**
```
streamlit run app.py
```
 
**Menjalankan Metabase:**
Perintah berikut berlaku di Windows PowerShell.
 
1. Unduh image dan jalankan container.
```
docker pull metabase/metabase:v0.46.4
docker run -d -p 3000:3000 `
  -v "${pwd}/students.db:/data/students.db" `
  --name metabase metabase/metabase:v0.46.4
```
2. Tunggu sampai siap, lalu tekan `Ctrl+C` untuk keluar dari log.
```
docker logs -f metabase
```
3. Hentikan, masukkan database dashboard (`metabase.db.mv.db`), lalu jalankan lagi.
```
docker stop -t 60 metabase
docker cp .\metabase.db.mv.db metabase:/metabase.db/metabase.db.mv.db
docker start metabase
docker logs -f metabase
```
4. Buka http://localhost:3000
5. Kredensial login:
```
Email: root@mail.com
Password: root123
```

## Business Dashboard
Dashboard memantau dropout rate, komposisi status, faktor utama, dan mahasiswa aktif berisiko. Sumber: `students.db` (tabel `students`), query kartu ada di `dashboard_queries.sql`.

## Penjelasan Kartu dan Insight

| Card | Judul  | Isi | Insight |
|---|---|---|---|
| 1 | Total mahasiswa, jumlah drpout, dan drpout rate | Dropout rate **32,1%** | **Temuan:** 1.421 dari 4.424 mahasiswa dropout. **Implikasi:** dropout perlu dipantau tiap semester. |
| 2 | Komposisi status mahasiswa | Graduate, Dropout, Enrolled | **Temuan:** Graduate 2.209 (49,9%), Dropout 1.421 (32,1%), Enrolled 794 (17,9%). **Interpretasi:** masih ada maasiswa aktif yang bisa dibantu. **Implikasi:** jalnkan deteksi dini pada mahasiswa Enrolled. |
| 3 | Dropout rate berdasarkan kelancaran biaya kuliah | Ya vs Tidak | **Temuan:** tidak lancar **86,6%** (n=528) vs lancar 24,7% (n=3.896). **Interpretasi:** keterlambatan biaya berhubungan kuat dengan dropout. **Implikasi:** tindak lantuti sejak awal dengan cicilan atau keringanan. |
| 4 | Dropout rate berdasarkan MK lulus semester 2 | 0, 1-2, 3-4, 5-6, 7+ MK | **Temuan:** 0 MK **83,6%** (n=870), 1-2 MK 64,7% (n=312), 3-4 MK 34,2% (n=699), 5-6 MK 10,8% (n=1.691), 7+ MK 8,2% (n=852). **Interpretasi:** makin banyak MK lulus, makin rendah dropout. **Implikasi:** beri peringatan dini bagi yang lulus <=2 MK. |
| 5 | Dropout rate berdasarkan program studi | 17 program | **Temuan:** tertiggi Biofuel Production Tech 66,7% (n=12), Equinculture **55,3%** (n=141), Inforatics Engineering 54,1% (n=170). Terendah Nursing **15,4%** (n=766). **Implikasi:** evaluasi kurikulum program dengan rate tinggi. |
| 6 | Dropout rate berdasarkan beasiswa | Ya vs Tidak | **Temuan:** tanpa beasiswa **38,7%** (n=3.325) vs penerima 12,2% (n=1.099). **Interpretasi:** penerima beasiswa lebih jarang dropouta. **Implikasi:** pertimbangkan bantuan bagi mahasiswa berisiko. |
| 7 | Dropout rate berdasarkan tunggakan | Penunggak vs bukan | **Temuan:** menunggak **62,0%** (n=503) vs tidak 28,3% (n=3.921). **Interpretasi:** kendala keangan berkaitan dengan dropout. **Implikasi:** sediakan konsultasi kuangan. |
| 8 | Dropout rate berdasarkan usia saat mendaftar | <=20, 21-25, 26-35, 36+ | **Temuan:** 26-35 th **57,6%** (n=653), 36+ th 53,1% (n=392), 21-25 th 35,6% (n=828), <=20 th 21,2% (n=2.551). **Interpretasi:** mahasiswa di atas 25 tahun lebih beisiko. **Implikasi:** tawarkan jadwal fleksibel dan pendampingan. |
| 9 | Dropout rate berdasarkan jenes kelamin | Laki-laki vs Perempuan | **Temuan:** laki-laki **45,1%** (n=1.556) vs perempuan 25,1% (n=2.868). **Interpretasi:** ada perbedaan yang cukup besar, penyebabnya belum diketahui. |
| 10 | Mahasiswa aktif berisiko per program | Jumlah dengan skor >= 0,5 | **Temuan:** 453 dari 794 mahasiswa Enrolled ditandai berisiko. Terbanyak Management **69**, Informatics Engineering 59, Veterinary Nursing 48. **Interpretasi:** jumlah orang dan berasl dari prediksi model. **Implikasi:** prioritaskan pendampngan dari skor tertinggi. |
## Menjalankan Sistem Machine Learning
```
streamlit run app.py
```
Link prototype: **[ISI LINK STREAMLIT CLOUD]**

## Conclusion
Dropout rate **32,1%** (1.421 dari 4.424 mahasiswa). Faktor yang berasosiasi (bukan bukti sebab-akibat):

| Faktor | Dropout rate |
|---|---|
| Lulus 0 MK di semester 2 vs 5-6 MK | 83,6% vs 10,8% |
| Biaya kuliah tidak lancar vs lancar | 86,6% vs 24,7% |
| Menunggak vs tidak | 62,0% vs 28,3% |
| Usia 26-35 vs <=20 tahun | 57,6% vs 21,2% |
| Laki-laki vs perempuan | 45,1% vs 25,1% |
| Tanpa beasiswa vs penerima | 38,7% vs 12,2% |

Program dengan rate tertinggi (sampel memadai): Equinculture 55,3%, Informatics Engineering 54,1%, Management (malam) 50,7%. Biofuel 66,7% hanya 12 mahasiswa.

**Model:** Logistic Regression. F1 cross-validation 0,877. Data uji: recall dropout 0,92, precision 0,86, F1 0,89, ROC-AUC 0,975. Dari 794 mahasiswa Enrolled, **453 ditandai berisiko**. Angka ini besar, sehingga tindak lanjut sebaiknya diurutkan dari skor tertinggi.

## Rekomendasi Action Items
1. Peringatan dini tiap akhir semester untuk mahasiswa yang lulus <=2 MK: bimbingan akademik, remedial, dan evaluasi beban studi.
2. Tindak lanjuti keterlambatan biaya sejak awal dengan skema cicilan atau keringanan.
3. Perluas beasiswa/bantuan bagi mahasiswa berisiko yang terkendala ekonomi.
4. Sediakan jadwal fleksibel dan pendampingan bagi mahasiswa usia di atas 25 tahun.
5. Evaluasi kurikulum program dengan dropout rate tertinggi.
6. Pantau dashboard tiap semester dan prioritaskan mahasiswa Enrolled dengan skor tertinggi.
