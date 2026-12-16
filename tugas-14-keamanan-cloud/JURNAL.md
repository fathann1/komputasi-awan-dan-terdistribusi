# Jurnal Proses — Tugas 14

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Access key bocor lewat repo publik, dan bot menemukannya dalam hitungan menit.
  - Riwayat commit ikut dipindai, karena menghapus kunci di commit baru tidak menghilangkannya dari riwayat.
- Pembagian tugas:
  - **[nama]** → scan Gitleaks.
  - **[nama]** → GitHub Secrets dan workflow.
  - **[nama]** → analisis Shared Responsibility Model.
  - **[nama]** → analisis `.gitignore` dan least privilege.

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
- Kendala setup: **[isi setelah workflow dijalankan]**

## Review Silang
* **[nama] mengomentari bagian [nama] (scan Gitleaks):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (GitHub Secrets dan workflow):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (analisis Shared Responsibility Model):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (analisis `.gitignore` dan least privilege):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 14 | Menjalankan scan Gitleaks, melengkapi workflow GitHub Actions, menguji `.gitignore`, serta menyusun draf analisis Shared Responsibility Model dan least privilege | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 14 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal ke `bukti/` | **[...]** |
