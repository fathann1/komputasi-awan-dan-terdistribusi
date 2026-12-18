# Tugas 15 (Pekan 15) — Studi Kasus Akhir: Prototipe "Smart City"

**Materi terkait:** Integrasi Sistem Terdistribusi + Komputasi Awan (proyek akhir).

## Studi Kasus

Bangun prototipe sederhana sistem **Smart City**: banyak **sensor** (simulasi lampu jalan pintar, sensor kualitas udara, sensor parkir, dll.) mengirim data secara berkala, dan data tersebut harus **disimpan di penyimpanan mirip-cloud** agar bisa diakses dashboard kota nanti.

Ini proyek **integrasi**: kalian **wajib menggabungkan minimal satu konsep dari Bagian 1 (Tugas 1–7)** ke dalam infrastruktur ala-cloud (konsep dari Tugas 9–14), dalam satu repositori yang rapi.

## Arsitektur Default yang Disediakan

Skeleton di repo ini memakai kombinasi berikut (kalian **boleh menggantinya** dengan konsep lain dari Tugas 1-7, jelaskan alasannya di README jika berbeda dari default):

- **Message Queue (konsep Tugas 4)** — sensor mem-publish data ke RabbitMQ lokal (via Docker), bukan menulis langsung ke storage (supaya sensor tetap bisa "mengirim" walau storage sedang sibuk/restart — *asynchronous decoupling*).
- **MinIO (S3-compatible object storage, lokal via Docker)** sebagai simulasi **cloud storage** — MinIO adalah software open-source gratis yang menyediakan API yang sama seperti Amazon S3, tapi jalan 100% di laptop kalian, tanpa akun cloud apa pun.

```
[Sensor 1] --\
[Sensor 2] ---> [RabbitMQ (broker lokal)] --> [Processor] --> [MinIO (storage lokal, S3-compatible)]
[Sensor N] --/
```

### Konsep Alternatif yang Bisa Kalian Pilih (Ganti Message Queue)

Jika kelompok ingin mengintegrasikan konsep lain sebagai pengganti Message Queue, misalnya:
- **Bully Algorithm (Tugas 5)**: beberapa "gateway" sensor bersaing menjadi koordinator yang mengumpulkan data sebelum dikirim ke storage.
- **DHT/Chord (Tugas 6)**: memetakan `sensor_id` ke node gateway mana yang bertanggung jawab menampungnya.
- **Consistency (Tugas 7)**: dua region storage (mis. "Jakarta" dan "Bandung" MinIO) dengan strategi konsistensi tertentu.

Silakan pilih salah satu dan jelaskan kenapa di `README.md` — yang penting **ada satu konsep sistem terdistribusi yang benar-benar terlihat bekerja**, bukan cuma disebut di teks.

## Yang Disediakan di Skeleton

- `docker-compose.yml` — menjalankan RabbitMQ + MinIO lokal.
- `sensors/sensor_publisher.py` — skeleton simulasi beberapa sensor (thread berbeda) mengirim data periodik ke RabbitMQ.
- `processor/consumer_to_storage.py` — skeleton yang subscribe ke RabbitMQ dan menyimpan tiap data sensor sebagai object JSON ke bucket MinIO.

### Cara Menjalankan

```bash
docker compose up -d          # jalankan RabbitMQ + MinIO
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python3 processor/consumer_to_storage.py    # terminal 1
python3 sensors/sensor_publisher.py         # terminal 2
```

Dashboard MinIO (lihat object yang tersimpan): `http://localhost:9001` (login default `minioadmin`/`minioadmin`).
Dashboard RabbitMQ: `http://localhost:15672` (login default `guest`/`guest`).

## Tugas Kelompok

1. Lengkapi semua `# TODO` di skeleton (atau ganti dengan implementasi konsep alternatif pilihan kalian).
2. Jalankan sistem end-to-end, buktikan data sensor benar-benar tersimpan di MinIO (screenshot dashboard MinIO menunjukkan object baru muncul, atau list via `mc`/API).
3. Simulasikan **satu skenario gangguan** (mis. matikan `consumer_to_storage.py` sementara sensor tetap mengirim, lalu nyalakan lagi — buktikan data tidak hilang karena tertampung di antrean RabbitMQ) — ini adalah pembuktian nyata konsep *asynchronous decoupling* yang dipelajari sejak Tugas 4.
4. Tulis laporan akhir di `README.md`: arsitektur final (diagram Mermaid), konsep sistem terdistribusi yang diintegrasikan dan kenapa, serta refleksi menyeluruh — apa yang paling sulit sepanjang semester, dan bagaimana 15 tugas ini saling terhubung membentuk pemahaman utuh.

## Struktur Submission

```
tugas-15-studi-kasus-akhir/
├── README.md              # Laporan akhir + diagram arsitektur final
├── JURNAL.md
├── docker-compose.yml
├── requirements.txt
├── sensors/
│   └── sensor_publisher.py
├── processor/
│   └── consumer_to_storage.py
└── bukti/                  # Screenshot dashboard MinIO/RabbitMQ, log skenario gangguan
```

## Rubrik Penilaian (Tugas 15)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Sistem end-to-end berjalan | 30% | Data sensor benar-benar sampai dan tersimpan di storage |
| Integrasi konsep sistem terdistribusi (Tugas 1-7) | 25% | Konsep benar-benar terlihat bekerja (dibuktikan lewat skenario gangguan), bukan sekadar disebut |
| Kualitas arsitektur & laporan akhir | 25% | Diagram jelas, keputusan desain dijustifikasi |
| Refleksi & proses sepanjang semester | 10% | Menunjukkan pemahaman kumulatif, bukan cuma tugas ini saja |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history konsisten sepanjang pengerjaan |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI opsi konsep sistem terdistribusi mana yang cocok diintegrasikan untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di `sensor_publisher.py`/`consumer_to_storage.py` atau laporan akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena ini proyek akhir, video demo di `bukti/` wajib lebih lengkap dari tugas lain: tunjukkan sistem berjalan end-to-end, lalu jalankan skenario gangguan (mis. matikan salah satu komponen) secara langsung dalam rekaman yang sama — bukan potongan klip terpisah yang bisa disunting untuk menyembunyikan kegagalan.

---

## Laporan Akhir Kelompok 5

### 1. Arsitektur final
```mermaid
flowchart LR
    subgraph S["sensor_publisher.py (3 thread)"]
        A[sensor-lampu-01]
        B[sensor-udara-01]
        C[sensor-parkir-01]
    end
    subgraph D["Docker Compose"]
        Q[["RabbitMQ: queue data_sensor (durable)"]]
        M[("MinIO: bucket smart-city-data")]
    end
    A & B & C -- "publish, pesan persistent" --> Q
    Q -- "consume" --> P[consumer_to_storage.py]
    P -- "1. put_object (API S3)" --> M
    P -. "2. ack setelah tersimpan" .-> Q
    M -.-> K[Dashboard kota, rencana]
```

Setiap data disimpan sebagai satu object, misalnya `sensor-udara-01/20261216-230812-929358.json`. Nama sensor menjadi awalan supaya data satu sensor mudah diambil.


### 2. Konsep terdistribusi: Message Queue (Tugas 4)
**Mengapa message queue?** Sensor di lapangan tidak bisa menunggu. Kalau sensor menulis langsung ke storage, setiap kali storage mati data pada saat itu hilang. Dengan antrean, sensor cukup memastikan broker menerima pesan. Alternatif lain menjawab masalah berbeda: Bully memilih koordinator dan DHT membagi sensor ke gateway. Keduanya berguna saat gateway sudah banyak, sedangkan prototipe ini baru punya satu jalur.

| Keputusan | Alasan | Konsekuensi |
|---|---|---|
| **Ack setelah tersimpan**, bukan saat diterima | Jika processor mati di tengah proses, RabbitMQ mengirim ulang pesannya | Pesan bisa diproses dua kali (*at-least-once*) |
| **Nama object dari waktu baca sensor**, bukan waktu simpan | Pesan yang dikirim ulang menimpa object yang sama, sehingga tidak ada duplikat | Jam sensor harus cukup akurat |
| **Queue durable, pesan persistent, publisher confirm** | Antrean ditulis ke disk, dan sensor mendapat error jika broker tidak menerima | Sedikit lebih lambat, tidak terasa pada 3 sensor |
| **Kredensial MinIO dapat diganti lewat environment variable** | Pelajaran Tugas 13 dan 14. Nilai bawaan hanya untuk simulasi lokal | Di lingkungan nyata wajib diganti |

### 3. Bukti berjalan dan skenario gangguan
Log lengkap ada di `bukti/01_end_to_end_dan_gangguan.txt`, dan tabel di bawah berasal dari log itu. Screenshot diambil dari pengujian ulang terpisah dengan penyimpanan kosong:
- `bukti/01_end_to_end.png`: data sensor sampai ke MinIO.
- `bukti/02_skenario_gangguan.png`: processor mati, 22 pesan tertahan di antrean, lalu semuanya tersimpan (6 + 22 = 28 object).
- `bukti/03_rabbitmq_antrean_saat_processor_mati.png` dan `bukti/04_minio_dashboard.png`: dashboard RabbitMQ dan MinIO.

| Waktu | Kejadian | Terkirim | Object di MinIO | Antrean |
|---|---|---|---|---|
| 23:08:09 | Normal | 18 | 19* | 0 |
| 23:08:13 | Processor dimatikan paksa (`kill -9`) | 21 | 20* | 3 |
| 23:08:40 | Processor masih mati | 43 | 20 | **25** |
| 23:08:48 | Processor dinyalakan lagi | 50 | 51* | 0 |
| 23:09:13 | MinIO dimatikan 20 detik | 71 | - | **17** menunggu ack |
| 23:09:30 | MinIO dan processor hidup lagi, sensor dihentikan | **82** | **82** | 0 |

\* Angka diambil berurutan sementara sensor tetap mengirim, sehingga bisa selisih beberapa pesan. Baris terakhir diambil setelah sensor berhenti.

**Hasil akhir: 82 terkirim, 82 tersimpan, tidak ada yang hilang dan tidak ada duplikat**, walaupun dua komponen sempat mati. Sensor tidak pernah berhenti mengirim dan tidak perlu tahu ada gangguan.

Saat MinIO mati, processor tidak berhenti tetapi menggantung mencoba menyimpan ulang, dan 17 pesan tertahan tanpa ack. Setelah MinIO hidup, processor kami matikan dan nyalakan ulang, lalu RabbitMQ mengirim kembali semua pesan itu. Inilah manfaat ack diletakkan paling akhir.

### 4. Kaitan dengan konsep cloud

| Prototipe | Padanan di cloud | Tugas terkait |
|---|---|---|
| RabbitMQ | Amazon MQ atau SQS (layanan terkelola) | 4, 12 |
| MinIO | Amazon S3, API-nya sama | 9, 11 |
| `consumer_to_storage.py` | Beberapa worker yang ditambah otomatis berdasarkan panjang antrean | 10 |
| Kredensial dari environment variable | Secrets Manager, izin hanya tulis ke satu bucket | 13, 14 |

Processor dapat di-*scale* horizontal tanpa mengubah kode: jika dijalankan beberapa kali, RabbitMQ membagi pesan di antara mereka.

### 5. Keterbatasan
- **RabbitMQ menjadi single point of failure.** Jika broker mati, sensor gagal mengirim dan berhenti. Di produksi dibutuhkan cluster broker dan buffer lokal di sensor.
- Data antrean tidak memakai volume, sehingga `docker compose down` menghapus pesan yang belum diproses (`stop`/`start` aman).
- Satu object per pembacaan boros untuk ribuan sensor. Sebaiknya digabung per beberapa menit.
- **Image MinIO diganti.** Image `minio/minio` di skeleton sudah ditarik dari Docker Hub (September 2026) sehingga `docker compose up` gagal. Kami memakai build MinIO dari Chainguard, dengan API S3 dan dashboard di port yang sama.

### 6. Refleksi: bagaimana 15 tugas saling terhubung
Semester ini bergerak dari *mengapa sistem terdistribusi sulit* ke *bagaimana menjalankannya di cloud*:

- **Tugas 1–3** menunjukkan masalahnya (jaringan tidak selalu andal) dan blok dasarnya: arsitektur yang terpisah, thread, dan container. Semua itu ada di sini: tiga thread sensor dan layanan dalam container.
- **Tugas 4–7** memberi alat untuk menghadapi kegagalan. Prototipe ini memakai antrean (4) dan menerima *eventual consistency* (7): dashboard boleh terlambat beberapa detik, asalkan datanya akhirnya lengkap.
- **Tugas 9–12** menjawab di mana sistem dijalankan dan siapa yang mengurusnya, serta menunjukkan bahwa menambah instance lebih tangguh daripada memperbesar satu server (10).
- **Tugas 13–14** memastikan sistem dapat dipindahkan dan tidak membocorkan rahasia.

Benang merahnya adalah **kegagalan harus dianggap normal**. Nginx mengalihkan request saat satu instance mati (Tugas 10), backup diuji sebelum dianggap sah (Tugas 11), dan di sini ack baru dikirim setelah data tersimpan.

**Bagian tersulit sepanjang semester menurut kami:** **[isi oleh kelompok, berdasarkan pengalaman sendiri]**

### Cara menjalankan
```bash
docker compose up -d
pip install -r requirements.txt
python processor/consumer_to_storage.py    # terminal 1
python sensors/sensor_publisher.py         # terminal 2
```
MinIO: `http://localhost:9001` (minioadmin/minioadmin). RabbitMQ: `http://localhost:15672` (guest/guest).
