from pathlib import Path

# lokasi folder di dalam project
FOLDER_UTAMA = Path(__file__).resolve().parent.parent
FOLDER_MODEL = FOLDER_UTAMA / "model"
FOLDER_RIWAYAT = FOLDER_UTAMA / "riwayat"
FOLDER_GAMBAR_RIWAYAT = FOLDER_RIWAYAT / "gambar"
FILE_RIWAYAT = FOLDER_RIWAYAT / "riwayat.json"

# file hasil training dari Colab, taruh semuanya di folder model/
FILE_MODEL = FOLDER_MODEL / "penulis_convnexttiny.keras"
FILE_KELAS = FOLDER_MODEL / "kelas.json"

# file .keras terlalu besar untuk GitHub (> 100 MB), jadi disimpan di GitHub Release.
# Kalau FILE_MODEL belum ada (misalnya di Streamlit Cloud), model diunduh dari link ini.
URL_MODEL = "https://github.com/Christian3332/machine_learning_streamlib/releases/download/v1.0/penulis_convnexttiny.keras"
FILE_METRIK = FOLDER_MODEL / "metrics.json"
FILE_SPLIT = FOLDER_MODEL / "ringkasan_split.json"
FILE_PERBANDINGAN = FOLDER_MODEL / "tabel_perbandingan.csv"
GRAFIK_TRAINING = FOLDER_MODEL / "grafik_training.png"
CONFUSION_MATRIX = FOLDER_MODEL / "confusion_matrix.png"

# harus sama dengan pengaturan di notebook training
NAMA_MODEL = "ConvNeXtTiny"
TINGGI = 224
LEBAR = 672

FORMAT_DIIZINKAN = {"JPEG", "PNG", "MPO"}
EKSTENSI_GAMBAR = ["jpg", "jpeg", "png"]
