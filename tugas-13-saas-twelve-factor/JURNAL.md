# Jurnal Proses — Tugas 13

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **tatap muka**
- Poin diskusi:
  - Aplikasi SaaS rusak saat dipindahkan karena bergantung pada kondisi laptop developer.
  - Audit dilakukan dengan membaca kode **dan** menjalankan `bad_app.py` di container bersih.
- Pembagian tugas:
  - **Gusti Rifan** → audit Factor I (Codebase).
  - **Gde Andika Ananta Putra** → audit Factor II (Dependencies).
  - **Dyandra Alifyan Nugroho** → audit Factor III (Config).
  - **Muhammad Rajwa Al Fathan Koessaputra** → perbaikan `fixed_app.py` dan pengujian.

## Proses audit
- Langsung terlihat: password di `DATABASE_URL`, `PAYMENT_API_KEY`, `LOG_PATH`, dan tidak adanya `requirements.txt`.
- Lebih mudah terlewat: URL payment gateway di dalam fungsi, dan `print(DATABASE_URL)` yang membocorkan password ke log.
- Temuan awal vs setelah diskusi ulang menurut kelompok: **[isi]**

## Proses perbaikan
- **Nilai bawaan atau berhenti?** Dipilih berhenti saat startup, supaya aplikasi tidak diam-diam memakai config yang salah.
- **Path log di environment variable atau stdout?** Dipilih stdout, sehingga tidak ada path yang perlu diatur.
- Kendala saat membuat `fixed_app.py`: **[isi kendala yang benar-benar ditemui]**

## Pengujian
Output lengkap ada di `bukti/01_sebelum_dan_sesudah.txt`.

| Uji di container bersih | Hasil |
|---|---|
| `bad_app.py` | `ModuleNotFoundError: No module named 'requests'` |
| `bad_app.py` + `requests` dipasang manual | `FileNotFoundError` pada path laptop developer |
| `fixed_app.py` tanpa config | `Config wajib belum di-set: DATABASE_URL`, exit code 1 |
| `fixed_app.py` dengan config | Berjalan, exit code 0 |
| Notifikasi ke gateway tiruan | Status 200 |

## Review Silang
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gusti Rifan (audit Factor I (Codebase)):**
  Kode sudah diperiksa dengan baik. Saran saya, pastikan semua URL atau informasi yang seharusnya menjadi konfigurasi eksternal tidak ditulis langsung di dalam fungsi agar aplikasi lebih mudah dipindahkan.

* **Gusti Rifan mengomentari bagian Gde Andika Ananta Putra (audit Factor II (Dependencies)):**
  Temuan terkait dependencies sudah jelas. Akan lebih baik jika versi library yang digunakan juga dicantumkan agar instalasi di lingkungan lain lebih konsisten.

* **Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (audit Factor III (Config)):**
  Bagian konfigurasi sudah cukup lengkap. Saran saya, pastikan informasi sensitif tidak ditampilkan melalui output terminal atau log aplikasi.

* **Dyandra Alifyan Nugroho mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (perbaikan fixed_app.py dan pengujian):**
  Pengujian sudah mencakup kondisi tanpa konfigurasi dan dengan konfigurasi. Saran saya, tambahkan penjelasan bahwa aplikasi sengaja berhenti dengan exit code 1 ketika konfigurasi wajib belum tersedia.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide aspek apa saja yang perlu diperiksa saat mengaudit aplikasi agar bisa dijalankan di container bersih. | Menyarankan pemeriksaan codebase, dependencies, konfigurasi, dan penggunaan environment variable. | Kelompok menggunakan ide tersebut sebagai panduan diskusi, kemudian melakukan audit dan perbaikan sendiri. |
| 2026-12-16 | Claude | Meminta ide skenario pengujian untuk membandingkan aplikasi sebelum dan sesudah diperbaiki. | Menyarankan pengujian dependencies yang belum terpasang, konfigurasi yang belum tersedia, dan aplikasi dengan konfigurasi lengkap. | Kelompok menentukan dan menjalankan skenario pengujian sendiri, lalu mencatat hasilnya pada bukti pengujian. |
