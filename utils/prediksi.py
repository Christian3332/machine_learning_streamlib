import json
import time
import urllib.request

import numpy as np
import streamlit as st
import keras

from utils.config import FILE_MODEL, FILE_KELAS, URL_MODEL, NAMA_MODEL, TINGGI, LEBAR
from utils.preprocess import proses_gambar, ke_batch
from utils.gradcam import hitung_heatmap, buat_overlay


# unduh model dari GitHub Release kalau belum ada di folder model/ (cukup sekali)
# kalau gagal, error tidak ikut di-cache, jadi buka halaman berikutnya akan mencoba lagi
@st.cache_resource(show_spinner="Mengunduh model (sekitar 110 MB), tunggu sebentar...")
def _unduh_model():
    sementara = FILE_MODEL.with_suffix(".unduh")
    try:
        FILE_MODEL.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URL_MODEL, sementara)
        sementara.replace(FILE_MODEL)
    finally:
        sementara.unlink(missing_ok=True)
    return True


def unduh_model():
    if FILE_MODEL.exists():
        return True
    if not URL_MODEL:
        return False
    try:
        return _unduh_model()
    except Exception as e:
        print(f"Gagal mengunduh model dari {URL_MODEL}: {e}")
        return False


def model_tersedia():
    return FILE_KELAS.exists() and (FILE_MODEL.exists() or unduh_model())


# model cukup dimuat sekali, setelah itu disimpan di cache Streamlit
# prediksi pertama biasanya lambat, jadi dipanaskan dulu pakai gambar kosong
@st.cache_resource(show_spinner="Memuat model ConvNeXtTiny...")
def muat_model():
    model = keras.models.load_model(FILE_MODEL, compile=False)
    kelas = json.loads(FILE_KELAS.read_text())
    if model.output_shape[-1] != len(kelas):
        raise ValueError("Jumlah kelas di model tidak sama dengan kelas.json, cek lagi file di folder model/")
    model.predict(np.zeros((1, TINGGI, LEBAR, 3), dtype="float32"), verbose=0)
    return model, kelas


def identifikasi(img):
    model, kelas = muat_model()

    # preprocessing + prediksi, waktunya dihitung
    mulai = time.perf_counter()
    crop, masukan, posisi = proses_gambar(img)
    x = ke_batch(masukan)
    prob = model.predict(x, verbose=0)[0]
    waktu = time.perf_counter() - mulai

    # ambil 3 teratas, penulis = NIM dengan confidence tertinggi
    urutan = np.argsort(prob)[::-1][:3]
    top = [{"penulis": kelas[i], "confidence": float(prob[i])} for i in urutan]

    # Grad-CAM untuk kelas dengan confidence tertinggi
    cam = hitung_heatmap(model, x, int(urutan[0]))
    overlay = buat_overlay(cam, crop, posisi)

    hasil = {
        "status": "dikenali",
        "penulis": top[0]["penulis"],
        "confidence": top[0]["confidence"],
        "top": top,
        "waktu_prediksi": waktu,
        "model": NAMA_MODEL,
    }
    return hasil, crop, overlay
