# Jurnal Proses — Tugas 14

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **tatap muka**
- Poin diskusi:
  - Access key bocor lewat repo publik, dan bot menemukannya dalam hitungan menit.
  - Riwayat commit ikut dipindai, karena menghapus kunci di commit baru tidak menghilangkannya dari riwayat.
- Pembagian tugas:
  - **Gde Andika Ananta Putra** → scan Gitleaks.
  - **Dyandra Alifyan Nugroho** → GitHub Secrets dan workflow.
  - **Gusti Rifan** → analisis Shared Responsibility Model.
  - **Muhammad Rajwa Al Fathan Koessaputra** → analisis `.gitignore` dan least privilege.

## Hasil scan Gitleaks
- 1 temuan: `stripe-access-token` di `bad_app.py` baris 16, commit `5bdf092`. Itu kunci contoh untuk latihan Tugas 13, sehingga dibiarkan.
- Password di `DATABASE_URL` (baris 15) tidak terdeteksi, jadi hasil scan tetap harus diperiksa manual.
- Laporan pertama memuat kunci secara utuh. Scan diulang dengan `--redact` sebelum laporan disimpan ke `bukti/`.

## Uji `.gitignore`
- File `.env` percobaan ditolak oleh `git add` (`bukti/02_uji_gitignore.txt`).

## GitHub Secrets/Actions
- Isi script workflow diuji di laptop: dengan secret, signature 32 byte terbentuk. Tanpa secret, script berhenti dengan pesan error.
- Langkah yang dilakukan di GitHub:
  1. Settings → Secrets and variables → Actions → New repository secret, nama `DUMMY_API_KEY`, nilai contoh. **[screenshot]**
  2. Tab Actions → CI Example → Run workflow. **[screenshot log, nilai tampil `***`]**

## Review Silang
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gde Andika Ananta Putra (scan Gitleaks):**
  Hasil scan sudah menunjukkan lokasi temuan dan commit tempat access key ditemukan. Saran saya, pemeriksaan manual tetap dilakukan karena tidak semua informasi sensitif terdeteksi oleh Gitleaks.

* **Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (GitHub Secrets dan workflow):**
  Penggunaan GitHub Secrets sudah tepat untuk menyimpan nilai rahasia agar tidak ditulis langsung di dalam kode. Saran saya, pastikan workflow juga menangani kondisi ketika secret belum diatur dengan pesan error yang jelas.

* **Dyandra Alifyan Nugroho mengomentari bagian Gusti Rifan (analisis Shared Responsibility Model):**
  Pembahasan Shared Responsibility Model sudah relevan dengan kasus kebocoran access key. Saran saya, jelaskan perbedaan tanggung jawab pengguna dan penyedia layanan cloud dalam menjaga keamanan credential.

* **Gusti Rifan mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (analisis .gitignore dan least privilege):**
  Pengujian .gitignore sudah memberikan bukti bahwa file .env tidak ikut ditambahkan ke repository. Saran saya, hubungkan least privilege dengan pembatasan izin access key agar dampak kebocoran dapat diminimalkan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide hal-hal yang perlu diperiksa ketika melakukan audit kebocoran credential pada repository GitHub. | Menyarankan pemeriksaan file saat ini, riwayat commit, penggunaan secret, dan kemungkinan credential yang tidak terdeteksi oleh scanner. | Kelompok menggunakan ide tersebut sebagai bahan diskusi dan menentukan langkah pemeriksaan sendiri. |
| 2026-12-16 | Claude | Meminta gambaran cara mencegah kebocoran credential dan membatasi dampaknya. | Menyarankan penggunaan .gitignore, GitHub Secrets, serta prinsip least privilege. | Kelompok menjadikan saran tersebut sebagai kerangka diskusi sebelum melakukan pengujian sendiri. |
