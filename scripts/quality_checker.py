import pandas as pd
import os

# Path file relatif
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")

RAW_FILE = os.path.join(DATA_DIR, "raw_orders.csv")
CLEAN_FILE = os.path.join(DATA_DIR, "clean_orders.csv")
REPORT_FILE = os.path.join(DATA_DIR, "quality_report.txt")


def compute_metrics(df):
    return {
        "total_rows": len(df),
        "missing_values_per_column": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "valid_quantity_ratio": round((df['jumlah_barang'] > 0).mean(), 2),
        "date_valid_ratio": round(df['tanggal_pesanan'].notnull().mean(), 2),
        "unique_customers": df['customer_name'].nunique(),
        "unique_products": df['product_id'].nunique(),
    }


# Baca data mentah dan data bersih
raw_df = pd.read_csv(RAW_FILE)
clean_df = pd.read_csv(CLEAN_FILE)

# Hitung metrik
raw_metrics = compute_metrics(raw_df)
clean_metrics = compute_metrics(clean_df)

# Simpan laporan
with open(REPORT_FILE, "w", encoding="utf-8") as f:
    f.write("📊 Data Quality Report\n")
    f.write("======================\n\n")
    f.write("🔴 Before Cleaning\n")
    f.write("-----------------\n")
    for key, value in raw_metrics.items():
        f.write(f"{key}: {value}\n")
    f.write("\n")

    f.write("🟢 After Cleaning\n")
    f.write("----------------\n")
    for key, value in clean_metrics.items():
        f.write(f"{key}: {value}\n")

print(f"📄 Laporan kualitas data dibuat di: {REPORT_FILE}")
