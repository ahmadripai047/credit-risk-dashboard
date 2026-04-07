# Credit Risk Analysis Dashboard
👉 [Klik di sini untuk melihat Dashboard] (https://credit-risk-dashboard-proyek.streamlit.app/)

## Deskripsi Proyek
Proyek analisis data ini bertujuan untuk mengeksplorasi dataset **Credit Risk** guna memahami faktor-faktor yang mempengaruhi risiko gagal bayar (default) peminjam. Dashboard interaktif dibangun menggunakan **Streamlit**.

---

## Pertanyaan Bisnis
1. Faktor apa saja yang paling mempengaruhi seseorang gagal bayar (default)?
2. Bagaimana profil demografis dan finansial peminjam berisiko tinggi?
3. Bagaimana distribusi suku bunga pinjaman berdasarkan loan grade?

---

## Struktur Direktori
```
credit-risk-dashboard/
├── dashboard_credit_risk.py
├── credit_risk_dataset.csv
├── Credit_Risk_Analysis.ipynb
├── requirements.txt
└── README.md
```

---

## Deskripsi Dataset
| Kolom | Deskripsi |
|-------|-----------|
| person_age | Usia peminjam |
| person_income | Pendapatan tahunan |
| person_home_ownership | Status kepemilikan rumah |
| person_emp_length | Lama bekerja (tahun) |
| loan_intent | Tujuan pinjaman |
| loan_grade | Grade pinjaman (A-G) |
| loan_amnt | Jumlah pinjaman |
| loan_int_rate | Suku bunga pinjaman |
| loan_status | Status pinjaman (0=Non-Default, 1=Default) |
| loan_percent_income | Rasio pinjaman terhadap pendapatan |
| cb_person_default_on_file | Riwayat default sebelumnya |
| cb_person_cred_hist_length | Panjang riwayat kredit |

---

## Library yang Digunakan
- **pandas** — manipulasi dan analisis data
- **numpy** — komputasi numerik
- **matplotlib** — visualisasi data
- **seaborn** — visualisasi statistik
- **streamlit** — membuat dashboard interaktif

---

## Cara Menjalankan Dashboard

### 1. Clone Repository
```bash
git clone https://github.com/ahmadripai047/credit-risk-dashboard.git
cd credit-risk-dashboard
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Jalankan Dashboard
```bash
streamlit run dashboard_credit_risk.py
```

### 4. Buka Browser
Akses dashboard di: `http://localhost:8501`

---

## Hasil Analisis

### Pertanyaan 1: Faktor yang Mempengaruhi Default
Loan Grade adalah faktor paling signifikan terhadap risiko default. Grade G memiliki default rate tertinggi sebesar **98.4%**, sementara grade A hanya **10%**. Dari sisi tujuan pinjaman, **Debt Consolidation** memiliki default rate tertinggi (28.6%).

### Pertanyaan 2: Profil Demografis
Peminjam dengan status **RENT** dan **OTHER** memiliki default rate >30%, sedangkan peminjam yang sudah memiliki rumah sendiri (**OWN**) hanya 7.5%. Pendapatan rendah dan proporsi pinjaman tinggi menjadi indikator utama risiko default.

### Pertanyaan 3: Distribusi Suku Bunga
Terdapat hubungan linear yang jelas antara loan grade dan suku bunga. Grade A rata-rata mendapat bunga ~8%, sementara Grade G bisa mencapai >20%, konsisten dengan prinsip **risk-based pricing**.

---

*Copyright © 2026 - Credit Risk Analysis*
