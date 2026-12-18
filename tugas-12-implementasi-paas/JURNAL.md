# Jurnal Proses — Tugas 12

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **tatap muka**
- Poin diskusi:
  - Pengembang FoodGo ingin fokus ke kode tanpa mengurus OS dan web server.
  - Platform harus gratis tanpa kartu kredit.
- Pembagian tugas:
  - **Gde Andika Ananta Putra** → aplikasi Flask.
  - **Dyandra Alifyan Nugroho** → deploy ke platform.
  - **Gusti Rifan** → tabel tanggung jawab PaaS vs IaaS.
  - **Muhammad Rajwa Al Fathan Koessaputra** → analisis library OS khusus.

## Platform PaaS dipilih
- Nama platform & alasan: **PythonAnywhere**. Awalnya kami memilih Render, tetapi Render meminta kartu kredit saat deploy (lihat Kendala). PythonAnywhere tidak meminta kartu kredit, HTTPS otomatis, dan kode tetap diambil dari GitHub dengan `git clone`.

## Uji lokal
- Dijalankan dengan `gunicorn app:app` dan `PORT=10000`, meniru cara platform menjalankannya. `/` dan `/health` mengembalikan 200 (`bukti/01_uji_lokal.txt`).
- Waktu ditampilkan dalam WIB secara eksplisit karena jam server PaaS umumnya UTC.

## Langkah konfigurasi di dashboard
| Langkah | Nilai | Screenshot |
|---|---|---|
| Bash console: clone repo dan pasang dependensi | `git clone ...` lalu `pip3.12 install --user -r requirements.txt` | `bukti/03_pythonanywhere_git_clone.png` |
| Web → Add a new web app | Manual configuration, Python 3.12 | `bukti/05_pythonanywhere_dashboard_web.png` |
| File WSGI | `/var/www/ntha_pythonanywhere_com_wsgi.py` mengimpor `app` dari folder hasil clone | `bukti/04_pythonanywhere_wsgi.png` |
| Source code dan versi Python | `.../tugas-12-implementasi-paas/app`, 3.12 | `bukti/06_pythonanywhere_konfigurasi_kode.png` |
| Reload, lalu buka aplikasi | `/` dan `/health` | `bukti/07_aplikasi_live.png`, `bukti/08_health_live.png` |

## Kendala saat deploy
- **Render meminta kartu kredit.** Semua pengaturan sudah diisi dengan paket Free ($0/bulan), tetapi saat tombol Deploy diklik muncul dialog "Add Card" untuk verifikasi $1. README tugas melarang platform yang meminta kartu, jadi kami pindah ke PythonAnywhere.
- **Wizard "Flask" di PythonAnywhere membuat file aplikasi baru.** Kami sudah punya `app.py` dari repo, jadi memilih Manual configuration dan menulis file WSGI sendiri.
- **Tidak ada deploy otomatis dari GitHub.** Pembaruan dilakukan dengan `git pull` di Bash console lalu Reload.
- **Situs gratis harus diperpanjang sebulan sekali** dengan tombol "Run until 1 month from today" di tab Web.

## Link aplikasi aktif
- https://ntha.pythonanywhere.com (aktif sampai 18 Januari 2027 jika tidak diperpanjang)

## Review Silang
* **[nama] mengomentari bagian [nama] (aplikasi Flask):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (deploy ke platform):**
  **[isi komentar]**

* **[nama] mengomentari bagian Gusti Rifan (tabel tanggung jawab PaaS vs IaaS):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (analisis library OS khusus):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 12 | Melengkapi `app.py`, menguji lokal dengan Gunicorn, menyusun panduan konfigurasi Render, serta draf analisis PaaS vs IaaS | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 12 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal/browser ke `bukti/` | **[...]** |
| 2026-12-18 | Claude Code | Meminta dibuatkan semua bukti deploy Tugas 12 | Mencoba Render (berhenti karena meminta kartu kredit), lalu deploy ke PythonAnywhere setelah kami login, mengambil screenshot, dan memperbarui README serta JURNAL | **[...]** |
