# Jurnal Proses — Tugas 11

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **tatap muka**
- Poin diskusi:
  - Perusahaan butuh server Linux kustom berbiaya minimal untuk script otomasi.
  - Container dipakai sebagai simulasi VM, dan batas simulasi itu harus dijelaskan.
- Pembagian tugas:
  - **Gde Andika Ananta Putra** → Dockerfile.
  - **Dyandra Alifyan Nugroho** → provision.sh.
  - **Muhammad Rajwa Al Fathan Koessaputra** → pengujian dan eksperimen hapus baris.
  - **Gusti Rifan** → analisis IaaS, container vs VM, dan biaya.

## Pemilihan skenario otomasi
- Skenario dipilih: **backup otomatis terjadwal dengan cron**.
- Alasan: hasilnya mudah dibuktikan (file baru muncul), dan kegagalannya paling merugikan jika tidak terdeteksi.

## Fungsi tiap bagian `provision.sh`
| Bagian | Fungsi |
|---|---|
| `set -euo pipefail` | Menghentikan script jika ada perintah gagal atau variabel kosong |
| `log()` | Menulis pesan ke layar dan ke `provision.log` |
| `tar` ke `.tmp`, lalu `tar -t` | Membuat arsip dan memastikan arsip bisa dibaca |
| `mv .tmp` | Memberi nama akhir hanya jika arsip sah |
| `ls -1t ... tail ... rm` | Menyisakan 3 backup terbaru |
| `if [ "${1:-}" = "backup" ]` | Membedakan panggilan dari cron dan saat container menyala |
| `/etc/cron.d/backup` dan `cron` | Memasang jadwal dan menyalakan layanan cron |
| `exec tail -F` | Menjaga container tetap hidup dan menampilkan log |

## Eksperimen: satu bagian dihapus
Output lengkap ada di `bukti/04_eksperimen_hapus_baris.txt`.

| Yang dihapus | Hasil |
|---|---|
| Baris `cron` | Log tetap menulis "Cron aktif", tetapi setelah 3 menit hanya ada 1 backup. Gagal **diam-diam** karena container tidak punya systemd yang menyalakan cron |
| Blok penghapusan backup lama | 5 kali backup menghasilkan 5 file (script asli: 3). Disk lama-lama penuh |
| Baris `exec tail ...` | Container langsung berhenti (`Exited (0)`), backup terjadwal tidak pernah jalan |

## Bukti otomasi berjalan
- Backup muncul tiap menit (14:57:01, 14:58:01, 14:59:01, 15:00:01 UTC) dan yang lama terhapus.
- File yang sengaja dirusak berhasil dipulihkan dari backup.
- Saat folder sumber hilang, backup gagal dengan exit code 1 dan backup lama tetap utuh.

## Kendala saat build/run
- Git di Windows mengubah akhir baris menjadi CRLF, yang membuat script bash gagal di container. Dicegah dengan `.gitattributes` (`*.sh text eol=lf`).
- **Tidak ada**

## Review Silang
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gusti Rifan (Dockerfile):**
  Dockerfile sudah cukup jelas karena menyiapkan lingkungan Linux yang dibutuhkan untuk menjalankan script otomasi. Saran saya, tambahkan penjelasan singkat tentang fungsi package yang dipasang agar alasan pemilihannya lebih mudah dipahami.

* **Gusti Rifan mengomentari bagian Gde Andika Ananta Putra (provision.sh):**
  Isi script sudah cukup lengkap karena mencakup proses backup, pencatatan log, dan penghapusan backup lama. Saran saya, jelaskan juga alasan penggunaan file sementara sebelum arsip diberi nama akhir agar proses backup lebih aman jika terjadi kegagalan.

* **Gde Andika Ananta Putra mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (pengujian dan eksperimen hapus baris):**
  Pengujian sudah menunjukkan fungsi setiap bagian script dan dampaknya jika ada bagian yang dihapus. Saran saya, perjelas perbedaan antara kegagalan yang langsung terlihat dan kegagalan diam-diam, terutama pada eksperimen penghapusan baris cron.

* **Dyandra Alifyan Nugroho mengomentari bagian Gusti Rifan (analisis IaaS, container vs VM, dan biaya):**
  Pembahasan sudah sesuai dengan tujuan tugas karena membandingkan penggunaan container dan VM dari sisi kebutuhan serta biaya. Saran saya, pertegas bahwa container hanya digunakan sebagai simulasi lingkungan server, bukan pengganti VM secara keseluruhan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide skenario otomasi sederhana yang cocok diterapkan pada server Linux kustom. | Memberikan beberapa pilihan skenario otomasi, seperti backup terjadwal, pembersihan file sementara, dan pencatatan log. | Ide tersebut dijadikan bahan diskusi kelompok. Kelompok memilih backup otomatis menggunakan cron berdasarkan kebutuhan dan kemudahan pembuktiannya. |
| 2026-12-16 | Claude | Meminta gambaran poin-poin yang perlu diperhatikan dalam membandingkan container dan VM untuk kebutuhan server otomasi. | Memberikan beberapa aspek perbandingan, seperti penggunaan resource, isolasi, biaya, dan kebutuhan pengelolaan sistem. | Poin tersebut digunakan sebagai panduan diskusi. Penjelasan dan kesimpulan dibuat sendiri berdasarkan hasil pembahasan kelompok. |
