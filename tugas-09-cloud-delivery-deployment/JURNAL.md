# Jurnal Proses — Tugas 9

## [diskusi 1] — Memahami kasus dan pembagian tugas
- Peserta: **[konfirmasi yang hadir:]** Gusti Rifan, Gde Andika Ananta Putra, Dyandra Alifyan Nugroho, Muhammad Rajwa Al Fathan Koessaputra.
- Media: **[tatap muka]**
- Poin diskusi:
  - Masalah utama: data kependudukan harus terkendali penuh oleh negara, tetapi beban aksesnya melonjak pada musim tertentu.
  - Yang melonjak tajam adalah pengunjung portal, bukan data intinya. Karena itu dua bagian ini bisa ditempatkan terpisah.
  - Biometrik diperlakukan paling ketat karena tidak bisa diganti jika bocor.
- Pembagian tugas:
  - **Gde Andika Ananta Putra** → rekomendasi deployment model dan karakteristik NIST.
  - **Dyandra Alifyan Nugroho** → service model per komponen.
  - **Muhammad Rajwa Al Fathan Koessaputra** → risiko dan mitigasi.
  - **Gusti Rifan** → alternatif yang ditolak dan skenario tandingan.

## Diskusi deployment model
- Opsi yang dipertimbangkan:
  - **Public:** elastis, tetapi kendali fisik tetap pada penyedia. Ditolak.
  - **Private murni:** aman, tetapi kapasitas harus dibeli untuk puncak musiman dan portal yang diserang langsung mengenai infrastruktur inti.
  - **Community:** mendekati, tetapi bank swasta juga pengguna dan kewajiban hukumnya berbeda.
  - **Hybrid:** data di private, lapisan tanpa data pribadi di public.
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
* **Muhammad Rajwa Al Fathan Koessaputra mengomentari bagian Gusti Rifan (alternatif yang ditolak dan skenario tandingan):**
  Penjelasan alternatif yang ditolak sudah cukup jelas karena setiap model deployment dibandingkan berdasarkan kelebihan dan kekurangannya. Saran saya, alasan Community Cloud ditolak bisa diperjelas lagi, terutama karena pengguna sistem memiliki kebutuhan dan aturan yang berbeda.

* **Gusti Rifan mengomentari bagian Gde Andika Ananta Putra (rekomendasi deployment model dan karakteristik NIST):**
  Pemilihan Hybrid Cloud sudah cocok dengan kasus karena data utama tetap disimpan di private cloud, sedangkan public cloud digunakan untuk menangani lonjakan pengunjung. Saran saya, tambahkan penjelasan singkat tentang bagaimana Hybrid Cloud membantu memenuhi kebutuhan elastisitas saat akses meningkat.
  
* **Gde Andika Ananta Putra mengomentari bagian Dyandra Alifyan Nugroho (service model per komponen):**
  Pembagian IaaS, PaaS, dan SaaS sudah sesuai dengan fungsi masing-masing komponen. Saran saya, alasan pemilihan IaaS untuk database dan biometrik bisa dibuat lebih jelas karena bagian tersebut membutuhkan kendali keamanan yang lebih besar.

* **Dyandra Alifyan Nugroho mengomentari bagian Muhammad Rajwa Al Fathan Koessaputra (risiko dan mitigasi):**
Risiko yang dibahas sudah sesuai dengan masalah keamanan data dan lonjakan akses pada sistem kependudukan. Saran saya, tambahkan penjelasan tentang pemisahan data pribadi dari public cloud agar data sensitif tidak ikut terekspos ketika portal mengalami lonjakan pengunjung.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 2026-12-16 | Claude | Meminta ide awal untuk menentukan deployment model yang cocok untuk sistem kependudukan dengan data sensitif dan lonjakan pengunjung. | Memberikan beberapa alternatif deployment model seperti Public, Private, Community, dan Hybrid Cloud beserta hal-hal yang perlu dipertimbangkan. | Ide tersebut digunakan sebagai bahan diskusi kelompok. Keputusan akhir dan alasan pemilihan Hybrid Cloud ditentukan sendiri berdasarkan hasil diskusi. |
| 2026-12-16 | Claude | Meminta gambaran poin-poin yang perlu diperhatikan saat membahas service model, risiko keamanan, dan mitigasi pada sistem kependudukan. | Memberikan kerangka topik yang dapat dibahas, seperti pemilihan IaaS, PaaS, SaaS, perlindungan data pribadi, dan pengelolaan lonjakan akses. | Kerangka tersebut dijadikan panduan pembahasan. Penjelasan, analisis, dan kesimpulan ditulis sendiri oleh anggota kelompok. |
