import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

raw_file = os.path.join(DATA_DIR, "raw_orders.csv")
CLEAN_FILE = os.path.join(DATA_DIR, "clean_orders.csv")

df = pd.read_csv(raw_file)

# 1. Isi nilai kosong di kolom email
df['email'] = df['email'].fillna("unknown@example.com")
df.loc[df['email'] == "", 'email'] = "unknown@example.com"

# 2. Perbaiki email invalid (tanpa '@')
df.loc[~df['email'].str.contains("@", na=False), 'email'] = "unknown@example.com"

# 3. Seragamkan format tanggal
df['tanggal_pesanan'] = pd.to_datetime(df['tanggal_pesanan'], errors='coerce')

# 4. Hapus duplikat
df = df.drop_duplicates()

# 5. Hapus data jumlah_barang yang <= 0
df = df[df['jumlah_barang'] > 0]

# 6. Hapus baris dengan product_id kosong
df = df.dropna(subset=['product_id'])
df = df[df['product_id'] != ""]

# 7. Pastikan product_id integer
df['product_id'] = df['product_id'].astype(int)

# Simpan data bersih
df.to_csv(CLEAN_FILE, index=False)

print(f"✅ Data cleaning selesai! Hasil disimpan di: {CLEAN_FILE}")
