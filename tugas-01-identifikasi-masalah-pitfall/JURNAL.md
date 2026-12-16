# Jurnal Proses — Tugas 1

## [Tanggal diskusi 1] — Pembagian tugas
- Peserta: Gusti Rifan, Gde Andika Ananta Putra, Muhammad Rajwa Al Fathan Koessaputra, Dyandra Alifyan Nugroho.
- Media: tatap muka
- Poin diskusi:
  - Membaca studi kasus FoodGo dan menandai gejala utama: aplikasi lambat dan timeout, server crash dan harus di-restart manual, komentar kode `# network is always reliable, no need for retry`, tidak ada timeout antarservice, serta semua modul berjalan dalam satu proses monolitik.
  - Memilih tiga pitfall yang buktinya paling jelas di skenario: *The Network Is Reliable*, *Latency Is Zero*, dan *Single Point of Failure* (arsitektur monolitik).
  - Pembagian tugas: Gusti → Pitfall 1, Andika → Pitfall 2, Dyandra → Pitfall 3, Fathan → kesimpulan kelompok dan review silang.
- Perbedaan pendapat: tidak ada

## [Tanggal diskusi 2] — Penyusunan dan review draf

* Peserta: Gde Andika Ananta Putra, Gusti Rifan, Muhammad Rajwa Al Fathan Koessaputra, Dyandra Alifyan Nugroho.
* Media: tatap muka
* Poin diskusi:
   * Draf ketiga pitfall dan kesimpulan digabungkan ke `Analisis-Pitfall-FoodGo.md`.
   * Pitfall 3 diberi catatan bahwa arsitektur monolitik tidak selalu buruk;
     masalah utamanya adalah ketergantungan pada satu proses tanpa isolasi kegagalan.
   * Solusi pemisahan modul diarahkan bertahap sesuai kebutuhan, bukan langsung
     mengubah semua modul menjadi microservice.
   * Menguji klaim Pitfall 3 rolling deploy menghilangkan downtime saat
     deploy, tetapi tidak mengatasi bug/memory leak satu modul yang tetap
     menjatuhkan semua instance jadwal rilis yang tetap harus
     bersamaan antar-tim, dan scaling yang tidak bisa per modul.


