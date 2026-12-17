# Jurnal Proses — Tugas 11

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Perusahaan butuh server Linux kustom berbiaya minimal untuk script otomasi.
  - Container dipakai sebagai simulasi VM, dan batas simulasi itu harus dijelaskan.
- Pembagian tugas:
  - **[nama]** → Dockerfile.
  - **[nama]** → provision.sh.
  - **[nama]** → pengujian dan eksperimen hapus baris.
  - **Gusti Rifan** → analisis IaaS, container vs VM, dan biaya.

## Pemilihan skenario otomasi
- Skenario dipilih: **backup otomatis terjadwal dengan cron**.
- Alasan: hasilnya mudah dibuktikan (file baru muncul), dan kegagalannya paling merugikan jika tidak terdeteksi.
- **[tulis alasan lain dari kelompok]**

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
- **[isi kendala yang benar-benar ditemui kelompok]**

## Review Silang
* **[nama] mengomentari bagian [nama] (Dockerfile):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (provision.sh):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (pengujian dan eksperimen hapus baris):**
  **[isi komentar]**

* **[nama] mengomentari bagian Gusti Rifan (analisis IaaS, container vs VM, dan biaya):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 11 | Menulis `Dockerfile` dan `provision.sh`, menjalankan uji backup, restore, kegagalan, dan eksperimen hapus baris, serta menyusun draf analisis dan estimasi biaya | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 11 seperti di Tugas 7 | Menjalankan ulang pengujian dan mengambil screenshot jendela terminal ke `bukti/` | **[...]** |
