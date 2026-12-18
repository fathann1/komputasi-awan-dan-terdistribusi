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
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gde Andika Ananta Putra (aplikasi Flask):**
  Aplikasi Flask sudah memiliki endpoint utama dan endpoint /health untuk mengecek kondisi aplikasi. Saran saya, pastikan kedua endpoint tetap berjalan dengan baik setelah aplikasi dipindahkan ke platform PaaS.

* **Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (deploy ke platform):**
  Langkah deploy sudah dijelaskan dengan cukup jelas. Perpindahan dari Render ke PythonAnywhere juga sudah memiliki alasan yang sesuai dengan ketentuan tugas. Saran saya, dokumentasikan konfigurasi WSGI agar aplikasi lebih mudah dijalankan kembali.

* **Dyandra Alifyan Nugroho mengomentari bagian Gusti Rifan (tabel tanggung jawab PaaS vs IaaS):**
  Perbandingan tanggung jawab PaaS dan IaaS sudah membantu menjelaskan perbedaan pengelolaan server. Saran saya, pastikan bagian OS, runtime, dan web server dijelaskan secara terpisah agar perbedaannya lebih mudah dipahami.

* **Gusti Rifan mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (analisis library OS khusus):**
  Analisis sudah membahas ketergantungan library terhadap sistem operasi. Saran saya, tambahkan contoh library yang membutuhkan dependensi OS tertentu agar alasan pemeriksaan kompatibilitasnya lebih jelas.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | MMeminta ide aspek yang perlu dipertimbangkan saat memilih platform PaaS gratis untuk aplikasi Flask. | Menyarankan mempertimbangkan biaya, kebutuhan kartu kredit, dukungan Python, HTTPS, dan kemudahan deployment. | Kelompok membandingkan kriteria tersebut dengan ketentuan tugas sebelum menentukan platform. |
| 2026-12-16 | Claude | Meminta gambaran perbedaan tanggung jawab PaaS dan IaaS. | MMenyarankan membandingkan pengelolaan OS, runtime, web server, aplikasi, dan infrastruktur. | Kelompok menggunakan poin tersebut sebagai kerangka diskusi, kemudian menyusun tabel berdasarkan pemahaman sendiri. |
