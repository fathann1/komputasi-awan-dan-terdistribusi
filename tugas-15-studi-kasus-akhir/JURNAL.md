# Jurnal Proses — Tugas 15

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: tatap muka
- Poin diskusi:
  - Proyek akhir menggabungkan konsep sistem terdistribusi dengan penyimpanan ala cloud.
  - Yang harus dibuktikan bukan hanya data tersimpan, tetapi data tidak hilang saat ada komponen mati.
- Pembagian tugas:
  - **Gusti Rifan** → sensor publisher.
  - **Gde Andika Ananta Putra** → processor dan penyimpanan MinIO.
  - **Dyandra Alifyan Nugroho** → skenario gangguan.
  - **Muhammad Rajwa Al Fathan Koessaputra** → laporan akhir dan diagram.

## Pemilihan konsep integrasi
- Konsep yang dipilih: **Message Queue (Tugas 4)**.
- Alasan: sensor tidak bisa menunggu storage. Bully dan DHT berguna saat gateway sudah banyak, sedangkan prototipe ini baru punya satu jalur.

## Kendala end-to-end
- Image `minio/minio` sudah ditarik dari Docker Hub, dan di quay.io ditolak tanpa login. Diganti dengan build MinIO dari Chainguard.
- Nama object awalnya memakai waktu simpan. Jika RabbitMQ mengirim ulang pesan, akan muncul object ganda. Diganti menjadi waktu baca sensor.

## Skenario gangguan
Output lengkap ada di `bukti/01_end_to_end_dan_gangguan.txt`.

| Kejadian | Terkirim | Object di MinIO | Antrean |
|---|---|---|---|
| Processor dimatikan paksa, 25 detik kemudian | 43 | 20 | 25 |
| Processor dinyalakan lagi | 50 | 51 | 0 |
| MinIO dimatikan 20 detik | 71 | - | 17 belum di-ack |
| Semua hidup lagi, sensor dihentikan | 82 | 82 | 0 |

- Hasil pengamatan: 82 pesan terkirim dan 82 tersimpan. Selisih kecil di baris tengah terjadi karena angka diambil saat sensor masih mengirim.
- Saat MinIO mati, processor tidak berhenti, tetapi menggantung mencoba menyimpan ulang. Processor dinyalakan ulang setelah MinIO hidup.
- Video demo end-to-end beserta skenario gangguan dalam satu rekaman: **[rekam dan tambahkan ke `bukti/`]**

## Refleksi Akhir Semester
- Bagian tersulit sepanjang semester: Bagian tersulit adalah menghubungkan konsep yang dipelajari dengan implementasi langsung. Kami harus memahami cara kerja setiap komponen, memastikan komunikasi antarservice berjalan, dan menguji apakah sistem tetap bisa bekerja ketika salah satu komponen mengalami gangguan. Proses debugging juga cukup menantang karena kesalahan pada satu komponen bisa memengaruhi keseluruhan sistem.

- Bagaimana 15 tugas saling terhubung (dari sudut pandang kelompok kami): Menurut kelompok kami, tugas-tugas selama satu semester saling berhubungan dan membentuk pemahaman tentang sistem terdistribusi secara bertahap. Kami mulai dari konsep dasar komunikasi, koordinasi, konsistensi, dan penyimpanan data, kemudian mempelajari cloud computing, container, deployment, serta keamanan aplikasi. Pada Tugas 15, konsep-konsep tersebut digabungkan menjadi satu proyek yang menggunakan Message Queue untuk komunikasi, processor untuk mengolah data, dan MinIO untuk penyimpanan. Melalui pengujian gangguan, kami juga memahami pentingnya menjaga agar data tidak hilang ketika salah satu komponen mengalami masalah.

## Review Silang
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gusti Rifan (sensor publisher):**
  Sensor publisher sudah menjalankan tugas mengirimkan data secara berkala. Saran saya, pastikan setiap pesan memiliki identitas atau timestamp yang konsisten agar data lebih mudah dilacak dan tidak menimbulkan object ganda ketika pesan dikirim ulang.

* **Gusti Rifan mengomentari bagian Gde Andika Ananta Putra (processor dan penyimpanan MinIO):**
  Proses penerimaan pesan dan penyimpanan ke MinIO sudah terintegrasi. Saran saya, pastikan pesan baru di-ack setelah penyimpanan berhasil agar pesan tidak hilang ketika storage mengalami gangguan.

* **Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (skenario gangguan):**
  Skenario gangguan sudah menunjukkan bahwa antrean dapat menampung pesan ketika processor atau MinIO bermasalah. Saran saya, dokumentasikan kondisi sebelum dan sesudah komponen dinyalakan kembali agar proses pemulihan lebih mudah dipahami.

* **Dyandra Alifyan Nugroho mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (laporan akhir dan diagram):**
  Laporan dan diagram membantu menjelaskan hubungan antar komponen. Saran saya, pastikan diagram juga menunjukkan alur acknowledgment dan proses pengiriman ulang pesan agar mekanisme pemulihan data lebih jelas.
  
## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide arsitektur sederhana untuk menghubungkan sensor, message queue, processor, dan object storage. | Menyarankan pemisahan proses pengiriman data, penerimaan pesan, dan penyimpanan agar sensor tidak perlu menunggu storage. | Kelompok menggunakan ide tersebut sebagai bahan diskusi untuk menentukan alur sistem sendiri. |
| 2026-12-16 | Claude | Meminta ide skenario pengujian untuk mengetahui apakah data tetap aman ketika salah satu komponen mati. | Menyarankan pengujian ketika processor atau storage dihentikan, kemudian memeriksa antrean dan jumlah object setelah komponen kembali aktif. | Kelompok menentukan dan menjalankan skenario gangguan sendiri, lalu mencatat hasil pengujian. |
