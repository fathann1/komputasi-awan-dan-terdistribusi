# Jurnal Proses — Tugas 12

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Pengembang FoodGo ingin fokus ke kode tanpa mengurus OS dan web server.
  - Platform harus gratis tanpa kartu kredit.
- Pembagian tugas:
  - **[nama]** → aplikasi Flask.
  - **[nama]** → deploy ke platform.
  - **[nama]** → tabel tanggung jawab PaaS vs IaaS.
  - **[nama]** → analisis library OS khusus.

## Platform PaaS dipilih
- Nama platform & alasan: **Render**. Tidak meminta kartu kredit, terhubung langsung ke GitHub, HTTPS otomatis, dan menerima `Dockerfile` jika suatu saat butuh library OS. **[ubah jika kelompok memakai platform lain]**

## Uji lokal
- Dijalankan dengan `gunicorn app:app` dan `PORT=10000`, meniru cara platform menjalankannya. `/` dan `/health` mengembalikan 200 (`bukti/01_uji_lokal.txt`).
- Waktu ditampilkan dalam WIB secara eksplisit karena jam server PaaS umumnya UTC.

## Langkah konfigurasi di dashboard
| Langkah | Nilai | Screenshot |
|---|---|---|
| New → Web Service, pilih repo | branch `main` | **[tambahkan]** |
| Root Directory | `tugas-12-implementasi-paas/app` | **[tambahkan]** |
| Build Command | `pip install -r requirements.txt` | **[tambahkan]** |
| Start Command | `gunicorn app:app` | **[tambahkan]** |
| Health Check Path dan Instance Type | `/health`, Free | **[tambahkan]** |
| Log build sampai status Live | | **[tambahkan]** |

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: **[isi setelah deploy]**

## Link aplikasi aktif
- **[isi URL setelah deploy]**

## Review Silang
* **[nama] mengomentari bagian [nama] (aplikasi Flask):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (deploy ke platform):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (tabel tanggung jawab PaaS vs IaaS):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (analisis library OS khusus):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 12 | Melengkapi `app.py`, menguji lokal dengan Gunicorn, menyusun panduan konfigurasi Render, serta draf analisis PaaS vs IaaS | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 12 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal/browser ke `bukti/` | **[...]** |
