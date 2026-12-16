# Tugas 7 (Pekan 7) — Konsistensi Data

**Materi terkait:** Data-Centric Consistency (Sequential, Eventual), Client-Centric Consistency.

## Studi Kasus

Data saldo *e-wallet* pelanggan FoodGo berbeda antara server wilayah **Jakarta** dan **Bandung** karena replikasi antar server berjalan lambat. Contoh kasus nyata: pelanggan top-up saldo lewat server Jakarta, lalu dalam hitungan detik memesan makanan lewat aplikasi yang tersambung ke server Bandung — saldo belum ter-update, transaksi ditolak padahal saldo sebenarnya cukup.

## Tugas Kelompok

### Bagian 1 — Analisis (wajib)

1. Tentukan: apakah kasus ini **membutuhkan Sequential Consistency** (semua replika melihat urutan operasi yang sama) atau **cukup Eventual Consistency** (replika akan konsisten "pada akhirnya", boleh sementara berbeda)? Berikan argumen berbasis dampak bisnis (mis. kasus saldo *e-wallet* jauh lebih sensitif dibanding kasus "jumlah like" di media sosial).
2. Jika kalian menyimpulkan Eventual Consistency saja **tidak cukup** untuk skenario ini, usulkan pendekatan **Client-Centric Consistency** yang relevan (mis. *Read-Your-Writes*: pelanggan yang baru top-up harus selalu melihat saldo terbarunya sendiri, walau replika lain belum sinkron).
3. Gambarkan **diagram alir urutan (sequence diagram)** yang menunjukkan operasi read/write antara pelanggan, server Jakarta, server Bandung, dan proses replikasi — untuk skenario **tanpa** jaminan konsistensi (bug terjadi) DAN skenario **dengan** solusi yang kalian usulkan (bug teratasi). Pakai Mermaid (`sequenceDiagram`) di `README.md` — lihat contoh cara pakai di Tugas 2.

### Bagian 2 — Simulasi (opsional, nilai tambah)

Skeleton `src/replica_simulation.py` mensimulasikan dua replika (Jakarta & Bandung) dengan delay replikasi buatan. Lengkapi TODO untuk:
1. Menunjukkan kondisi **inconsistent read** (replika Bandung masih menunjukkan saldo lama walau Jakarta sudah update).
2. Mengimplementasikan mekanisme **Read-Your-Writes** sederhana (mis. dengan version/timestamp per client) yang memperbaiki masalah tersebut.

```bash
python3 src/replica_simulation.py
```

## Struktur Submission

```
tugas-07-konsistensi-data/
├── README.md      # Analisis konsistensi + sequence diagram Mermaid
├── JURNAL.md
├── src/            # (opsional) simulasi replikasi
└── bukti/          # (jika mengerjakan simulasi) output program
```

## Rubrik Penilaian (Tugas 7)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan pemilihan model konsistensi | 30% | Argumen berbasis dampak bisnis nyata, bukan hafalan definisi |
| Kualitas sequence diagram | 30% | Menunjukkan jelas titik kegagalan & titik perbaikan |
| Usulan solusi client-centric | 25% | Solusi konkret dan dapat diimplementasikan (bukan wacana abstrak) |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history (+ bonus jika simulasi dikerjakan) |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum consistency model ke AI untuk brainstorming; **tidak boleh** meminta AI menuliskan analisis akhir/sequence diagram atau isi `# TODO` di `src/replica_simulation.py` yang tinggal ditempel. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Sebagai bukti pemahaman konsep (bukan hafalan jawaban skenario FoodGo saja), `README.md` wajib menyertakan **satu skenario tambahan** yang kalian buat sendiri (mis. kasus lain di aplikasi ojek online) dan menentukan model konsistensi yang tepat untuk skenario tambahan tersebut.

---

## Analisis Kelompok 5



### 3. Sequence diagram

**Tanpa jaminan konsistensi (bug terjadi):**
```mermaid
sequenceDiagram
    actor P as Pelanggan
    participant J as Server Jakarta
    participant B as Server Bandung
    Note over J,B: Saldo awal Rp20.000 (versi 1) di kedua replika
    P->>J: Top-up Rp50.000
    J->>J: Saldo = Rp70.000 (versi 2)
    J-->>P: Top-up berhasil
    J-)B: Replikasi saldo versi 2 (asinkron, delay ±2 s)
    Note over P: 0,5 s kemudian, aplikasi tersambung ke Bandung
    P->>B: Pesan makanan Rp45.000
    B->>B: Baca saldo lokal = Rp20.000 (versi 1)
    rect rgb(255, 220, 220)
    Note over B: TITIK KEGAGALAN: data basi, Rp20.000 < Rp45.000
    B-->>P: Pesanan DITOLAK, saldo tidak cukup
    end
    Note over J,B: t = 2 s: replikasi tiba, Bandung = Rp70.000 (terlambat)
```

**Dengan Read-Your-Writes (bug teratasi):**
```mermaid
sequenceDiagram
    actor P as Pelanggan (aplikasi)
    participant J as Server Jakarta (home region)
    participant B as Server Bandung
    Note over J,B: Saldo awal Rp20.000 (versi 1) di kedua replika
    P->>J: Top-up Rp50.000
    J->>J: Saldo = Rp70.000 (versi 2)
    J-->>P: Top-up berhasil + token versi_terakhir = 2
    J-)B: Replikasi saldo versi 2 (asinkron, delay ±2 s)
    Note over P: Aplikasi menyimpan token = 2
    P->>B: Pesan makanan Rp45.000 + token = 2
    B->>B: Versi lokal 1 < token 2, data basi
    rect rgb(220, 255, 220)
    Note over B: TITIK PERBAIKAN: jangan pakai data basi
    alt Replikasi tiba dalam batas waktu
        J-)B: Replikasi versi 2 tiba
        B->>B: Saldo = Rp70.000 (versi 2)
    else Batas waktu terlewati
        B->>J: Baca saldo (min. versi 2)
        J-->>B: Rp70.000 (versi 2)
    end
    end
    B->>J: Potong saldo Rp45.000 (tulisan selalu ke home region)
    J->>J: Saldo = Rp25.000 (versi 3)
    J-->>B: OK
    B-->>P: Pesanan DITERIMA + token = 3
```

### 4. Skenario tambahan: posisi kurir di peta aplikasi ojek online
**Kasus:** di aplikasi ojek online, pelanggan melihat ikon kurir bergerak di peta. Posisi dikirim kurir setiap 3 detik ke server wilayah terdekat lalu direplikasi ke wilayah lain. Pelanggan bisa tersambung ke replika mana saja.

**Model yang tepat: Eventual Consistency + Monotonic Reads.**
- **Kenapa eventual cukup:** posisi yang terlambat 2–3 detik hanya membuat ikon tertinggal beberapa puluh meter. Tidak ada uang yang dipotong dan tidak ada keputusan yang tidak bisa dibatalkan, karena posisi berikutnya akan memperbaiki tampilan. Memaksa sequential consistency justru membuat peta tersendat, dan setiap update posisi dari ribuan kurir harus menunggu semua replika, sehingga sangat mahal.
- **Kenapa perlu Monotonic Reads:** jika request pertama pelanggan dilayani replika yang sudah baru (kurir di depan gang) lalu request berikutnya dilayani replika yang lebih lambat (kurir masih di perempatan), ikon terlihat **mundur**. Pelanggan bisa mengira kurir berbalik arah. Solusinya mirip RYW: aplikasi menyimpan timestamp posisi terakhir yang sudah ditampilkan, dan posisi yang lebih lama dari itu diabaikan.
- **Read-Your-Writes tidak relevan** di sini, karena pelanggan tidak menulis posisi kurir. Yang menulis adalah kurir, dan yang dijaga adalah urutan baca pelanggan.

Perbandingan ini menunjukkan bahwa model konsistensi dipilih berdasarkan **siapa yang menulis, siapa yang membaca, dan seberapa mahal kesalahan sementara**, bukan "selalu pakai yang paling kuat".

### Cara menjalankan simulasi
```bash
python src/replica_simulation.py
```
