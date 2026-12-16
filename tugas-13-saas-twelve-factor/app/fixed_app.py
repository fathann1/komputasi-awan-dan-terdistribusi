"""
Tugas 13 - Versi perbaikan dari bad_app.py sesuai Twelve-Factor App.
Semua config dibaca dari environment variable, lihat .env.example.
"""

import logging
import os
import sys

import requests


def ambil_config(nama):
    """Berhenti saat startup jika config belum di-set, bukan gagal di tengah transaksi."""
    nilai = os.environ.get(nama)
    if not nilai:
        sys.exit(f"Config wajib belum di-set: {nama}")
    return nilai


DATABASE_URL = ambil_config("DATABASE_URL")
PAYMENT_API_KEY = ambil_config("PAYMENT_API_KEY")
PAYMENT_API_URL = ambil_config("PAYMENT_API_URL")

# Log ke stdout, platform yang menentukan ke mana log disimpan.
logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


def catat_log(pesan):
    logging.info(pesan)


if __name__ == "__main__":
    # DATABASE_URL tidak dicetak karena berisi password.
    catat_log("Config lengkap, aplikasi dimulai")
