# Jurnal Proses — Tugas 10

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Server tunggal TicketGo kehabisan koneksi dan CPU. Load balancer membagi beban ke beberapa instance identik.
  - Supaya horizontal dan vertical dapat dibandingkan, total CPU harus dibatasi dan beban harus memakai CPU, bukan hanya `sleep`.
- Pembagian tugas:
  - **Gusti Rifan** → aplikasi dan konfigurasi Nginx.
  - **[nama]** → load test.
  - **[nama]** → skenario scale-up, vertical, dan instance mati.
  - **[nama]** → analisis README.

## Setup Nginx & multi-instance
- `upstream app_backend` tanpa directive tambahan, sehingga memakai round-robin.
- Setiap instance dibatasi 0,5 CPU dan 256 MB.
- Kendala teknis yang muncul:
  - Load test dari Windows memberi hasil hampir sama (154 request/detik) untuk 3 instance maupun 2 instance, padahal seharusnya berbeda. Setelah load test dijalankan dari container di dalam VM Docker, hasilnya lebih stabil (sekitar 260 vs 167), sehingga semua pengukuran memakai cara ini.
- Kendala yang ditemui kelompok: pada leptop kami ada yang RAM atau CPU tidak cukup untuk menjalankan 4 instance, sehingga hasil berbeda di laptop anggota lain

## Hasil Load Test
Output lengkap ada di folder `bukti/`.

| Skenario | Distribusi (300 request) | Request sukses/detik* | Latensi rata-rata* | Gagal* |
|---|---|---|---|---|
| Horizontal, 3 instance | 100 / 100 / 100 | 267 | 896 ms | 2,0% |
| Scale-up, 4 instance | 75 / 75 / 75 / 75 | 321 | 763 ms | 1,0% |
| Vertical, 1 instance 2 CPU | 300 | 171 | 1.288 ms | 4,1% |

\* Rata-rata 3 kali uji dengan 3.000 request, 300 konkuren.

- Instance vertical hanya memakai 85% CPU dari jatah 200% karena satu proses Python dibatasi GIL.

## Skenario satu instance dimatikan saat load test
`docker compose kill app2` dijalankan 3 detik setelah load test dimulai (3.000 request, 100 konkuren).

| Instance | Request tertangani |
|---|---|
| app1 | 1.394 |
| app2 (mati) | 191 |
| app3 | 1.389 |
| Gagal | 26 (0,9%), semuanya timeout |

- Nginx mencatat 23 error ke app2 (`upstream prematurely closed connection`, dst.), lalu mengirim ulang request tersebut ke instance lain. Klien tidak menerima error 502.
- app2 tidak hidup kembali dengan sendirinya. Nginx hanya menghindarinya.
- Pembanding: pada skenario vertical, mematikan satu-satunya instance membuat 2.641 dari 3.000 request gagal (88%).

## Review Silang
* **[nama] mengomentari bagian Gusti Rifan (aplikasi dan konfigurasi Nginx):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (load test):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (skenario scale-up, vertical, dan instance mati):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (analisis README):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 10 | Melengkapi `app.py`, `nginx.conf`, `docker-compose.yml`, dan `load_test.py`, menjalankan semua skenario uji, serta menyusun draf analisis dan jurnal | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 10 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal ke `bukti/` | **[...]** |
