# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.
2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.
3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).

---

## Analisis Kelompok 5

### Pengaturan percobaan
- Setiap request menunggu 50 ms (simulasi query database) dan memakai sekitar 3,4 ms CPU. Beban CPU ditambahkan karena dengan `sleep` saja server tidak pernah jenuh, sehingga kedua jenis scaling tidak dapat dibedakan.
- Instance kecil: 0,5 CPU dan 256 MB. Instance besar: 2 CPU dan 1 GB, setara total 4 instance kecil.
- Load test dijalankan dari container di dalam VM Docker, karena saat dijalankan langsung dari Windows klien lebih lambat dan menambah timeout. Timeout klien 5 detik.
- Beban ringan 300 request (30 konkuren). Beban berat 3.000 request (300 konkuren), diulang 3 kali.

**Konfigurasi tiap skenario:**

| Skenario | Instance | CPU per instance | Memori per instance | Total CPU | Load balancer |
|---|---|---|---|---|---|
| Horizontal 3 instance | app1-app3 | 0,5 | 256 MB | 1,5 | Nginx (round-robin) |
| Horizontal 4 instance | app1-app4 | 0,5 | 256 MB | 2 | Nginx (round-robin) |
| Vertical | 1 | 2 | 1 GB | 2 | Tanpa Nginx |

Tiap uji beban berat diulang 3 kali dan tabel bagian 2 memakai rata-ratanya, supaya satu hasil yang kebetulan buruk tidak menentukan kesimpulan.

### 1. Bukti distribusi beban

| Skenario | app1 | app2 | app3 | app4 | Gagal |
|---|---|---|---|---|---|
| 3 instance, 300 request | 100 | 100 | 100 | - | 0 |
| 4 instance, 300 request | 75 | 75 | 75 | 75 | 0 |
| 3 instance, 3.000 request (uji ke-1) | 984 | 970 | 977 | - | 69 |
| 4 instance, 3.000 request (uji ke-1) | 746 | 747 | 738 | 733 | 36 |

Pembagian rata karena Nginx memakai round-robin secara bawaan. Pada beban berat angkanya sedikit berbeda karena request yang timeout tidak tercatat di instance mana pun. Bukti: `bukti/01_horizontal_3_instance.txt` dan `bukti/03_horizontal_4_instance.txt`.

Screenshot terminal ada di `bukti/01` sampai `bukti/04` (`.png`). Screenshot diambil dari pengujian ulang satu kali, jadi angkanya berbeda dari tabel (yang berasal dari file `.txt`), tetapi urutan hasilnya sama: 4 instance tercepat, lalu 3 instance, lalu vertical.

**Bukti LB dan multi-instance berjalan:** `docker compose ps` menunjukkan seluruh container (`nginx`, `app1`-`app4`) berstatus *Up*, disimpan di `bukti/05_docker_compose_ps.png`. Nginx adalah satu-satunya yang membuka port 8080, sedangkan instance aplikasi hanya dapat dijangkau lewat jaringan internal Docker, sehingga semua request pasti melewati load balancer.

### 2. Horizontal vs Vertical
Rata-rata dari 3 kali uji, 3.000 request dengan 300 konkuren:

| Skenario | Total CPU | Request sukses/detik | Latensi rata-rata | p95 | Gagal |
|---|---|---|---|---|---|
| Horizontal, 3 instance | 1,5 | 267 | 896 ms | 3,2 s | 2,0% |
| Horizontal, 4 instance | 2 | **321** | **763 ms** | **2,9 s** | **1,0%** |
| Vertical, 1 instance | 2 | 171 | 1.288 ms | 4,0 s | 4,1% |

**Horizontal lebih tangguh untuk kasus TicketGo.** Tiga instance dengan total 1,5 CPU mengalahkan satu instance dengan 2 CPU. Penyebabnya:
1. **CPU tambahan tidak terpakai.** Saat beban penuh, instance besar hanya memakai 85% dari jatah 200%, sedangkan setiap instance kecil mentok di sekitar 50% (batasnya). Server ini satu proses Python, dan GIL hanya mengizinkan satu thread menjalankan kode Python pada satu waktu. Vertical scaling hanya berguna jika aplikasinya mampu memakai semua core.
2. **Antrean koneksi hanya satu.** Sebagian besar kegagalan pada instance tunggal adalah `<urlopen error timed out>`, artinya koneksi tidak sempat diterima. Error ini tidak muncul pada skenario horizontal karena koneksi ditampung Nginx terlebih dahulu. Ini mirip dengan server TicketGo yang kehabisan koneksi.
3. **Single point of failure.** Satu instance dimatikan 3 detik setelah uji dimulai (3.000 request, 100 konkuren):

   | Skenario | Gagal | Yang terjadi |
   |---|---|---|
   | Horizontal, app2 mati | 26 (0,9%) | Nginx mengalihkan request ke app1 dan app3 |
   | Vertical, instance tunggal mati | 2.641 (88%) | Semua request berikutnya ditolak (`Connection refused`) |

**Batas kesimpulan ini:** instance besar diuji tanpa Nginx, jadi selisihnya gabungan dari efek jumlah instance dan efek Nginx. Jika aplikasi dijalankan dengan beberapa proses (mis. Gunicorn 4 worker), selisih throughput akan mengecil, tetapi masalah single point of failure tetap ada. Vertical scaling tetap masuk akal untuk komponen yang sulit dipecah, misalnya database stok tiket.

**Skala sebenarnya:** 1 juta pengguna per menit berarti sekitar 16.700 request/detik jika setiap orang mengirim satu request. Dengan sekitar 80 request/detik per instance kecil, dibutuhkan **lebih dari 200 instance**. Dalam praktik, jumlah itu perlu ditekan dengan CDN untuk halaman statis dan *waiting room* agar lonjakan masuk bertahap.

**Pengaruh terhadap pengguna TicketGo:** pada beban berat, p95 vertical (4,0 s) sudah mendekati timeout klien 5 detik, artinya sebagian pembeli menunggu sangat lama atau gagal sama sekali. Pada konser berskala besar, tiket habis dalam hitungan menit, sehingga pengguna yang gagal masuk di menit pertama praktis kehilangan kesempatan membeli. Kegagalan di awal penjualan lebih merugikan daripada rata-rata yang tampak di tabel.

**Kapan vertical scaling tetap dipilih:** komponen yang menjaga konsistensi, seperti database stok tiket, sulit dipecah ke banyak instance karena dua instance tidak boleh menjual kursi yang sama. Pada komponen ini vertical scaling (atau replika baca dengan satu penulis utama) lebih masuk akal. Kombinasi yang realistis untuk TicketGo adalah lapisan aplikasi horizontal dan database vertical.

### 3. Keterbatasan dibanding auto-scaling
Scale-up dari 3 ke 4 instance kami lakukan manual: mengubah dua file, lalu restart sehingga layanan sempat berhenti. Dengan lonjakan 1 menit, proses ini pasti terlambat. Di AWS, Auto Scaling Group melakukannya tanpa campur tangan manusia. Komponen yang dibutuhkan agar simulasi ini otomatis:

| Komponen | Fungsi | Contoh | Kondisi di simulasi |
|---|---|---|---|
| Metric collector | Mengukur CPU, request/detik, latensi | Prometheus, CloudWatch | Dilihat manual lewat `docker stats` |
| Auto-scaler | Memutuskan kapan menambah/mengurangi, dengan batas minimum, maksimum, dan cooldown | ASG policy, Kubernetes HPA | Manusia |
| Orchestrator | Menyalakan instance dari image yang sama | ASG launch template, Kubernetes | `docker compose up` |
| Service discovery | Mendaftarkan instance baru ke load balancer tanpa restart | Target group ALB, Kubernetes Service | Alamat ditulis tetap di `nginx.conf` |
| Health check | Mengeluarkan instance sakit dan **menggantinya** | Health check ALB + ASG | Nginx hanya pasif: menghindari app2, tetapi tidak menghidupkannya kembali |

**Contoh aturan auto-scaling untuk TicketGo (usulan, tidak diimplementasikan):**

| Pengaturan | Nilai | Alasan |
|---|---|---|
| Jumlah minimum instance | 3 | Tetap tersedia walau satu instance mati |
| Jumlah maksimum instance | 250 | Batas biaya, di atas kebutuhan hitungan kasar bagian 2 |
| Pemicu scale-out | CPU rata-rata > 60% atau latensi p95 > 1 s | Menambah sebelum instance jenuh |
| Pemicu scale-in | CPU rata-rata < 30% selama 10 menit | Mencegah instance naik-turun terus (*flapping*) |
| Cooldown | 2-5 menit | Memberi waktu instance baru siap menerima beban |

Perbedaan lain: semua instance di sini berbagi satu laptop, jadi tidak ada ketahanan terhadap matinya mesin fisik atau zona. Auto-scaling sungguhan pun butuh puluhan detik sampai menit untuk menyalakan instance. Karena waktu buka penjualan tiket **sudah diketahui**, TicketGo sebaiknya memakai *scheduled scaling* sebelum penjualan dibuka, dan auto-scaling reaktif sebagai cadangan.

### Cara menjalankan
```bash
docker compose up --build -d
python load_test.py            # 300 request, 30 konkuren
python load_test.py 3000 300   # total request, konkurensi

# tanpa pengaruh klien Windows/Mac (dari dalam VM Docker; PowerShell/Linux/Mac)
docker run --rm --network host -v "${PWD}:/w:ro" python:3.12-slim python /w/load_test.py 3000 300

# vertical scaling
docker compose down
docker build -t ticketgo-app ./app
docker run --rm --cpus=2 --memory=1g -e INSTANCE_ID=vertical -p 8080:8000 ticketgo-app
```
Repo berisi kondisi akhir (4 instance). Untuk mengulang uji 3 instance, hapus `app4` dari `docker-compose.yml` dan `nginx/nginx.conf`.

### Kesimpulan
Load balancer di depan beberapa instance identik terbukti membagi beban merata dan membuat sistem tetap berjalan saat satu instance mati. Untuk lonjakan seperti TicketGo, horizontal scaling lebih tangguh daripada vertical scaling pada aplikasi satu proses seperti ini, baik dari throughput, latensi, maupun ketahanan. Namun menambah instance secara manual tidak cukup untuk lonjakan satu menit. Solusi nyata membutuhkan auto-scaling berbasis metrik, *scheduled scaling* sebelum penjualan dibuka, serta CDN dan *waiting room* untuk menahan beban di lapisan depan.
