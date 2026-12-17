# Jurnal Proses — Tugas 9

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka / online]**
- Poin diskusi (draf, **[sesuaikan dengan diskusi sebenarnya]**):
  - Masalah utama: data kependudukan harus terkendali penuh oleh negara, tetapi beban aksesnya melonjak pada musim tertentu.
  - Yang melonjak tajam adalah pengunjung portal, bukan data intinya. Karena itu dua bagian ini bisa ditempatkan terpisah.
  - Biometrik diperlakukan paling ketat karena tidak bisa diganti jika bocor.
- Pembagian tugas:
  - **[nama]** → rekomendasi deployment model dan karakteristik NIST.
  - **[nama]** → service model per komponen.
  - **[nama]** → risiko dan mitigasi.
  - **Gusti Rifan** → alternatif yang ditolak dan skenario tandingan.

## Diskusi deployment model
- Opsi yang dipertimbangkan:
  - **Public:** elastis, tetapi kendali fisik tetap pada penyedia. Ditolak.
  - **Private murni:** aman, tetapi kapasitas harus dibeli untuk puncak musiman dan portal yang diserang langsung mengenai infrastruktur inti.
  - **Community:** mendekati, tetapi bank swasta juga pengguna dan kewajiban hukumnya berbeda.
  - **Hybrid:** data di private, lapisan tanpa data pribadi di public.
  - **[tulis argumen atau perdebatan lain yang muncul di kelompok]**
- Kesimpulan akhir dan alasan: **Hybrid Cloud, dengan aturan bahwa public cloud tidak pernah menyimpan data pribadi.** Elastisitas hanya dibutuhkan di lapisan yang datanya tidak rahasia.

## Diskusi service model per komponen
| Komponen | Pilihan | Alasan singkat |
|---|---|---|
| Database dan biometrik | IaaS (private) | Kendali penuh atas OS, enkripsi, dan disk |
| API verifikasi NIK | PaaS (private) | Stateless, beban naik turun |
| Portal publik | PaaS (public) | Beban paling tidak terduga, tanpa data pribadi |
| Helpdesk dan email | SaaS | Fungsi umum |

## Catatan yang perlu dicek kelompok
- Rujukan UU 27/2022 Pasal 4 dan PP 71/2019 Pasal 20 berasal dari ringkasan dan artikel, belum dibaca dari naskah resminya. **[cek di JDIH sebelum dikumpulkan]**
- Kendala: **[isi kendala yang benar-benar ditemui]**

## Review Silang
* **[nama] mengomentari bagian [nama] (rekomendasi deployment model dan karakteristik NIST):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (service model per komponen):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (risiko dan mitigasi):**
  **[isi komentar]**

* **[nama] mengomentari bagian [nama] (alternatif yang ditolak dan skenario tandingan):**
  **[isi komentar]**

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude Code | Meminta bantuan mengerjakan Tugas 9 | Menyusun draf analisis: rekomendasi Hybrid Cloud, pemetaan service model, risiko dan mitigasi, alternatif yang ditolak, skenario tandingan, diagram, dan kerangka jurnal | **[...]** |
| 2026-12-16 | Claude Code | Meminta dibuatkan bukti PNG Tugas 9 seperti di Tugas 7 | Merender diagram Mermaid di `README.md` menjadi PNG | **[...]** |
