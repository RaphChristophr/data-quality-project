import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)

file_path = os.path.join(DATA_DIR, "raw_orders.csv")

# Seed biar hasil random konsisten
random.seed(42)
np.random.seed(42)

# Simulasi data dummy
num_rows = 200
order_ids = list(range(1, num_rows + 1))
names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hank"]
domains = ["yahoo.com", "gmail.com", "outlook.co.id"]

data = []
for oid in order_ids:
    name = random.choice(names)
    
    # Kadang email hilang
    if random.random() < 0.1:
        email = ""
    else:
        email = f"{name.lower()}@{random.choice(domains)}"
        # Kadang email invalid
        if random.random() < 0.05:
            email = email.replace("@", "")
    
    # Tanggal pesanan dengan format acak
    base_date = datetime(2025, 1, 1)
    date = base_date + timedelta(days=random.randint(0, 200))
    if random.random() < 0.3:
        tanggal_pesanan = date.strftime("%d-%m-%Y")  # DD-MM-YYYY
    elif random.random() < 0.6:
        tanggal_pesanan = date.strftime("%Y/%m/%d")  # YYYY/MM/DD
    else:
        tanggal_pesanan = date.strftime("%Y-%m-%d")  # YYYY-MM-DD
    
    # product_id kadang kosong
    product_id = random.randint(100, 110) if random.random() > 0.05 else ""
    
    # jumlah barang dengan error (negatif atau nol)
    jumlah_barang = random.randint(-2, 5)
    
    # harga random
    harga = random.choice([20000, 30000, 50000, 75000, 100000, 120000])
    
    data.append([oid, name, email, tanggal_pesanan, product_id, jumlah_barang, harga])

# Buat dataframe
df = pd.DataFrame(data, columns=["order_id", "customer_name", "email", "tanggal_pesanan", "product_id", "jumlah_barang", "harga"])

# Tambahkan duplikat (sekitar 5% data)
duplicates = df.sample(frac=0.05, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Simpan ke CSV di folder skrip
df.to_csv(file_path, index=False)

print(f"Dataset dummy disimpan di: {file_path}")