# 🧹 Data Quality Project - E-Commerce Orders

## 🎯 Deskripsi

Proyek ini mensimulasikan proses **pengecekan kualitas data pada sistem e-commerce**.  
Dataset dummy berisi data pesanan pelanggan dengan berbagai error umum yang sering ditemui, seperti:

- Nilai hilang (missing values).
- Email tidak valid.
- Format tanggal tidak konsisten.
- Nilai duplikat.
- Jumlah barang tidak valid (≤ 0).
- `product_id` kosong.

Pipeline ini terdiri dari dua tahap:

1. **Data Cleaning** → membersihkan dataset dari error.
2. **Data Quality Checking** → menghasilkan laporan kualitas data.

---

## 🚀 Teknologi yang Digunakan

- **Python 3.10+**
- **Pandas**
- **NumPy**
- **Docker** (opsional, untuk containerization)

---

## 📂 Struktur Folder

```plaintext
data-quality-project/
│── scripts/
│   ├── generate_dataset.py   # membuat dataset dummy
│   ├── data_cleaner.py       # pembersihan data
│   ├── quality_checker.py    # pengecekan kualitas data
│   ├── raw_orders.csv        # dataset mentah (dibuat otomatis)
│   ├── clean_orders.csv      # hasil cleaning
│   ├── quality_report.txt    # laporan kualitas data
│
│── requirements.txt          # library python
│── docker/
│   ├── Dockerfile            # konfigurasi docker
│── README.md                 # dokumentasi
```

⚙️ Cara Menjalankan

1. Generate Dataset Dummy

Jalankan perintah berikut untuk membuat dataset raw_orders.csv dengan 200+ baris data kotor:

```bash
cd scripts
python generate_dataset.py
```

2. Cleaning Data

```bash
Membersihkan dataset:

python data_cleaner.py
```

Output → clean_orders.csv

3. Quality Checking

```bash
Mengecek kualitas data yang sudah dibersihkan:

python quality_checker.py
```

Output → quality_report.txt

🐳 Menjalankan dengan Docker

Jika ingin menjalankan project ini dalam container:

```bash
# build image

docker build -t data-quality-project ./docker

# run container

docker run data-quality-project
```

Output dalam container:
