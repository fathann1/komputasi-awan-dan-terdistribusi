# Jurnal Proses — Tugas 15

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Proyek akhir menggabungkan konsep sistem terdistribusi dengan penyimpanan ala cloud.
  - Yang harus dibuktikan bukan hanya data tersimpan, tetapi data tidak hilang saat ada komponen mati.
- Pembagian tugas:
  - **[nama]** → sensor publisher.
  - **[nama]** → processor dan penyimpanan MinIO.
  - **[nama]** → skenario gangguan.
  - **[nama]** → laporan akhir dan diagram.

## Pemilihan konsep integrasi
- Konsep yang dipilih: **Message Queue (Tugas 4)**.
- Alasan: sensor tidak bisa menunggu storage. Bully dan DHT berguna saat gateway sudah banyak, sedangkan prototipe ini baru punya satu jalur.
- **[tulis argumen lain yang muncul di kelompok]**

## Kendala end-to-end
- Image `minio/minio` sudah ditarik dari Docker Hub, dan di quay.io ditolak tanpa login. Diganti dengan build MinIO dari Chainguard.
- Nama object awalnya memakai waktu simpan. Jika RabbitMQ mengirim ulang pesan, akan muncul object ganda. Diganti menjadi waktu baca sensor.
- **[isi kendala yang benar-benar ditemui kelompok]**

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
- Bagian tersulit sepanjang semester: **[isi oleh kelompok]**
- Bagaimana 15 tugas saling terhubung (dari sudut pandang kelompok kami): draf ada di `README.md` bagian 6. **[sesuaikan dengan pengalaman kelompok]**

## Review Silang
* **[nama] mengomentari bagian [nama] (sensor publisher):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (processor dan penyimpanan MinIO):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (skenario gangguan):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (laporan akhir dan diagram):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 15 | Melengkapi `sensor_publisher.py` dan `consumer_to_storage.py`, mengganti image MinIO, menjalankan uji end-to-end dan skenario gangguan, serta menyusun draf laporan akhir | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 15 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal/browser ke `bukti/` | **[...]** |
