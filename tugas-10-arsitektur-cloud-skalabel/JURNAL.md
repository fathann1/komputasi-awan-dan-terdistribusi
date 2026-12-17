# Jurnal Proses — Tugas 10

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **tatap muka**
- Poin diskusi:
  - Server tunggal TicketGo kehabisan koneksi dan CPU. Load balancer membagi beban ke beberapa instance identik.
  - Supaya horizontal dan vertical dapat dibandingkan, total CPU harus dibatasi dan beban harus memakai CPU, bukan hanya `sleep`.
- Pembagian tugas:
  - **Gusti Rifan** → aplikasi dan konfigurasi Nginx.
  - **Gde Andika Ananta Putra** → load test.
  - **Dyandra Alifyan Nugroho** → skenario scale-up, vertical, dan instance mati.
  - **Muhammad Rajwa Al Fathan Koessaputra** → analisis README.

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
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gusti Rifan (aplikasi dan konfigurasi Nginx):**
  Konfigurasi Nginx sudah cukup jelas karena menggunakan round-robin untuk membagi request ke beberapa instance. Saran saya, tambahkan penjelasan singkat tentang bagaimana Nginx menentukan instance yang menerima request agar alur pembagian bebannya lebih mudah dipahami.

* **Gusti Rifan mengomentari bagian Gde Andika Ananta Putra (load test):**
  Pengujian sudah cukup baik karena membandingkan jumlah instance dengan batas CPU yang sama. Saran saya, jelaskan juga mengapa pengujian dari dalam container menghasilkan angka yang lebih stabil dibandingkan pengujian langsung dari Windows.

* Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (skenario scale-up, vertical, dan instance mati):**
  Skenario pengujian sudah lengkap karena mencakup penambahan instance, peningkatan kapasitas, dan kondisi ketika salah satu instance mati. Saran saya, pertegas perbedaan dampak ketika satu instance mati pada horizontal scaling dibandingkan dengan vertical scaling.

* Dyandra Alifyan Nugroho mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (analisis README):**
  Hasil pengujian sudah memberikan gambaran bahwa horizontal scaling lebih mampu menangani gangguan pada salah satu instance. Saran saya, tambahkan perbandingan hasil setiap skenario agar kelebihan dan kekurangan masing-masing metode scaling lebih mudah terlihat.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide tentang cara membandingkan horizontal scaling dan vertical scaling pada aplikasi TicketGo. | Memberikan ide mengenai aspek yang dapat dibandingkan, seperti penggunaan CPU, jumlah instance, throughput, latensi, dan toleransi terhadap kegagalan. | Ide digunakan sebagai bahan diskusi. Skenario pengujian dan keputusan yang digunakan ditentukan sendiri oleh kelompok. |
| 2026-12-16 | Claude | Meminta gambaran hal-hal yang perlu diperhatikan saat menguji load balancer ketika salah satu instance mati. | Memberikan beberapa poin yang dapat diamati, seperti pembagian request, request gagal, respons Nginx, dan kemampuan instance lain menangani beban. | Poin tersebut digunakan sebagai panduan pengamatan. Pengujian dan pencatatan hasil dilakukan sendiri oleh kelompok. |
