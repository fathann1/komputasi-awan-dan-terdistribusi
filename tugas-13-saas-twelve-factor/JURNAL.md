# Jurnal Proses — Tugas 13

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Aplikasi SaaS rusak saat dipindahkan karena bergantung pada kondisi laptop developer.
  - Audit dilakukan dengan membaca kode **dan** menjalankan `bad_app.py` di container bersih.
- Pembagian tugas:
  - **Gusti Rifan** → audit Factor I (Codebase).
  - **[nama]** → audit Factor II (Dependencies).
  - **[nama]** → audit Factor III (Config).
  - **[nama]** → perbaikan `fixed_app.py` dan pengujian.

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
* **[nama] mengomentari bagian Gusti Rifan (audit Factor I (Codebase)):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (audit Factor II (Dependencies)):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (audit Factor III (Config)):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (perbaikan `fixed_app.py` dan pengujian):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 13 | Mengaudit `bad_app.py`, menulis `fixed_app.py`, `requirements.txt`, dan `.env.example`, menguji keduanya di container, serta menyusun draf laporan audit | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 13 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal ke `bukti/` | **[...]** |
