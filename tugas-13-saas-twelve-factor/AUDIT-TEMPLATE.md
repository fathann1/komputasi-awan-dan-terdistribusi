# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** Kelompok 5

Bukti eksekusi sebelum dan sesudah perbaikan ada di `bukti/01_sebelum_dan_sesudah.txt`.

## Factor I — Codebase

**Temuan:** Kode sudah dilacak di Git dalam satu repo, jadi syarat dasarnya terpenuhi. Masalahnya adalah kode ini **tidak bisa di-deploy ke lebih dari satu lingkungan tanpa diedit**. Alamat database dan path log (baris 15 dan 18) hanya benar untuk satu lingkungan. Untuk staging, developer harus mengubah kode, dan akhirnya muncul salinan seperti "versi laptop" dan "versi server" yang isinya berbeda. Ini melanggar prinsip *satu codebase, banyak deploy*.

Catatan untuk repo kami sendiri: satu repo berisi 15 tugas, yang secara ketat berarti 15 aplikasi dalam satu codebase. Untuk tugas kuliah ini wajar, tetapi pada produk SaaS setiap aplikasi sebaiknya punya repo sendiri, atau setidaknya batas build dan deploy yang jelas.

**Perbaikan:** `fixed_app.py` tidak memuat nilai yang khusus untuk satu lingkungan. File yang sama berjalan di laptop, staging, dan produksi, hanya environment variable-nya yang berbeda. Ini dibuktikan pada uji 4 dan 5: kode sama, `PAYMENT_API_URL` berbeda.

## Factor II — Dependencies

**Temuan:** `requests` diimpor (baris 12), tetapi tidak ada `requirements.txt`. Di laptop developer aplikasi jalan karena `requests` kebetulan sudah terpasang. Di container `python:3.12-slim` yang bersih, aplikasi langsung gagal:
```
ModuleNotFoundError: No module named 'requests'
```

**Perbaikan:** dibuat `app/requirements.txt` dengan versi terkunci, termasuk dependency turunan:
```
requests==2.34.2
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
urllib3==2.8.1
```
Dependency turunan ikut dikunci karena mengunci `requests` saja tidak cukup: `urllib3` versi baru bisa terpasang di server minggu depan dan menghasilkan perilaku berbeda dari yang diuji. Isolasinya memakai virtual environment atau container.

## Factor III — Config

**Temuan 1: kredensial dan endpoint hardcoded.**

| Baris | Isi | Masalah |
|---|---|---|
| 15 | `DATABASE_URL` lengkap dengan user `admin` dan password | Siapa pun yang dapat membaca repo mendapat akses admin database |
| 16 | `PAYMENT_API_KEY` berawalan `sk_live_` | Kunci **produksi**, bukan kunci uji |
| 24 | URL payment gateway | Tidak dapat diarahkan ke server uji tanpa mengubah kode |
| 37 | `print(DATABASE_URL)` | Password ikut tercetak ke log setiap kali aplikasi dijalankan |

Temuan baris 37 mudah terlewat karena tidak terlihat sebagai config. Memindahkan password ke environment variable saja **tidak cukup** jika nilainya tetap dicetak ke log.

**Perbaikan 1:** ketiga nilai dibaca dengan `os.environ`, dan `fixed_app.py` tidak mencetak `DATABASE_URL`. Jika ada yang belum di-set, aplikasi berhenti saat startup dengan pesan `Config wajib belum di-set: DATABASE_URL`. Kami sengaja **tidak** memberi nilai bawaan: aplikasi yang diam-diam memakai config salah lebih berbahaya daripada aplikasi yang menolak menyala. Daftar variabelnya didokumentasikan di `app/.env.example` tanpa nilai asli.

**Temuan 2: path lokal hardcoded.** `LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"` (baris 18) hanya ada di laptop satu orang. Di mesin lain:
```
FileNotFoundError: [Errno 2] No such file or directory: '/Users/developer-a/foodgo/logs/app.log'
```

**Perbaikan 2:** log ditulis ke **stdout**, bukan ke path yang dibaca dari environment variable. Dengan begitu tidak ada path yang perlu diatur sama sekali, dan platform (Docker, Render) yang mengumpulkan log. Ini sekaligus memenuhi Factor XI (Logs), dan lebih cocok untuk PaaS yang disknya tidak permanen.

## Kenapa config di environment variable lebih baik

| Skenario | Jika hardcoded | Jika environment variable |
|---|---|---|
| Repo menjadi publik atau laptop dicuri | Password database dan kunci pembayaran ikut bocor. Menghapusnya di commit baru tidak cukup karena masih ada di riwayat Git | Repo tidak memuat rahasia |
| Kunci pembayaran harus diganti (rotasi) | Ubah kode, review, deploy ulang | Ubah nilai di dashboard, lalu restart |
| Developer menguji di laptop | Memakai `sk_live_`, sehingga pelanggan sungguhan bisa tertagih oleh data uji | Laptop memakai kunci uji, hanya server produksi yang memegang kunci asli |
| Anggota tim baru atau magang | Otomatis mendapat akses admin produksi | Hanya mendapat kredensial lingkungan development |

Skenario pertama benar-benar dapat terdeteksi: pada Tugas 14, Gitleaks menemukan `PAYMENT_API_KEY` ini di riwayat commit repo kami.

**Batasannya:** environment variable bukan brankas. Nilainya masih bisa terbaca oleh proses lain milik user yang sama atau ikut tercetak di laporan error. Untuk produksi, nilainya sebaiknya berasal dari secret manager.

## Ringkasan Perubahan di `fixed_app.py`

| `bad_app.py` | `fixed_app.py` | Faktor |
|---|---|---|
| `DATABASE_URL`, `PAYMENT_API_KEY` ditulis di kode | Dibaca dari environment variable, berhenti jika kosong | III |
| URL payment gateway di dalam fungsi | `PAYMENT_API_URL` dari environment variable | I, III |
| `LOG_PATH` ke laptop developer | Log ke stdout | III (dan XI) |
| Password tercetak saat startup | Tidak dicetak | III |
| Tidak ada daftar dependency | `requirements.txt` terkunci | II |
| `requests.post` tanpa batas waktu | `timeout=10` | Di luar 3 faktor, supaya aplikasi tidak menggantung jika gateway tidak merespons |
