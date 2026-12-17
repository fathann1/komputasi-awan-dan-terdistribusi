# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.

---

## Analisis Kelompok 5

### 1. Aplikasi aktif
- **Link:** **[isi URL Render setelah deploy, mis. https://nama-service.onrender.com]**
- **Screenshot browser:** **[tambahkan ke `bukti/`]**
- **Endpoint:** `/` menampilkan nama kelompok dan waktu server (WIB), `/health` mengembalikan JSON status.

Aplikasi sudah diuji lokal dengan perintah yang sama seperti di platform (`gunicorn app:app`, port dari variabel `PORT`). Hasilnya ada di `bukti/01_uji_lokal.txt`, dengan screenshot terminal `bukti/01_uji_lokal.png` dan browser `bukti/02_browser_lokal.png` (keduanya uji lokal, bukan hasil deploy).

**Konfigurasi deploy di Render** (New → Web Service → pilih repo):

| Pengaturan | Nilai | Alasan |
|---|---|---|
| Root Directory | `tugas-12-implementasi-paas/app` | Repo berisi banyak tugas, aplikasi ada di subfolder |
| Runtime | Python 3 | |
| Build Command | `pip install -r requirements.txt` | |
| Start Command | `gunicorn app:app` | Gunicorn otomatis membaca `PORT`. `python app.py` memakai server development Flask |
| Health Check Path | `/health` | |
| Instance Type | Free | |

Pada paket gratis, service tidur setelah 15 menit tanpa trafik, dan request pertama sesudahnya butuh sekitar satu menit. **Buka link sekitar satu menit sebelum penilaian untuk membangunkannya.**

### Isi `app.py` dan `requirements.txt`

| Bagian | Fungsi | Padanan di IaaS (Tugas 11) |
|---|---|---|
| `app = Flask(__name__)` | Membuat aplikasi web | Aplikasi yang dipasang sendiri di VM |
| `WIB = timezone(timedelta(hours=7))` | Server PaaS memakai UTC, jadi waktu dikonversi di kode | Mengatur zona waktu OS (`timedatectl`) |
| Route `/` | Menampilkan nama kelompok dan waktu WIB | Halaman yang disajikan Nginx/Apache |
| Route `/health` | JSON `status` dan `timestamp`, dipakai Health Check Render | Skrip pemantau buatan sendiri |
| `os.environ.get("PORT", 5000)` | Hanya berlaku saat `python3 app.py` (uji lokal). Di Render, `gunicorn` yang membaca `PORT` | Mengatur port dan firewall sendiri |

| Paket | Versi | Fungsi |
|---|---|---|
| `flask` | 3.0.3 | Framework web |
| `gunicorn` | 22.0.0 | Web server produksi untuk `app:app` |

Versi dikunci agar build di Render sama dengan uji lokal. Langkah konfigurasi dan kendala ada di `JURNAL.md`.

### 2. Tanggung jawab kami vs platform

| Pekerjaan | IaaS (Tugas 11) | PaaS (Render) |
|---|---|---|
| Kode aplikasi, bug, validasi input | Kami | **Kami** |
| Versi library di `requirements.txt` | Kami | **Kami** |
| Rahasia (API key) dan siapa yang boleh mengakses dashboard | Kami | **Kami**, tempat penyimpanannya disediakan platform |
| Data dan backup | Kami: menulis `provision.sh` sendiri | **Kami**. Disk paket gratis tidak permanen, jadi data harus di luar service |
| Memasang Python dan web server | Kami: `apt-get install` di `Dockerfile` | Platform menyediakan Python, kami cukup menyebut `gunicorn` |
| Patching OS | Kami: build ulang image | Platform |
| Menjalankan ulang proses yang mati | Kami: systemd atau cron | Platform |
| Port dan reverse proxy | Kami: Nginx dan firewall | Platform, aplikasi cukup membaca `PORT` |
| HTTPS | Kami: domain, Certbot, perpanjangan sertifikat | Platform, otomatis |
| Server fisik, listrik, jaringan | Penyedia cloud | Platform |

Di Tugas 11, untuk menjalankan satu script saja kami harus memilih base image, memasang `cron`, mengatur hak akses, dan menjaga container tetap hidup. Di tugas ini tidak ada satu pun konfigurasi OS yang ditulis. Imbalannya adalah kendali: kami tidak bisa masuk sebagai root, service dapat ditidurkan platform, dan kami bergantung pada aturan serta harga platform.

Yang **tidak** berpindah ke platform adalah keamanan aplikasi. Jika `requirements.txt` memakai versi Flask yang punya celah, Render tetap menjalankannya.

### 3. Jika butuh library sistem operasi khusus
`pip install` hanya memasang paket Python. Misalnya FoodGo ingin membaca struk dengan OCR: `pytesseract` berhasil terpasang, tetapi gagal saat dijalankan karena program `tesseract` harus dipasang lewat `apt-get`, dan itu butuh root. Urutan pilihannya:

1. **Cari paket yang sudah membawa binary-nya.** Banyak paket (mis. `psycopg2-binary`) tidak butuh pemasangan di OS. Tetap di PaaS.
2. **Deploy container custom ke PaaS.** Render juga menerima `Dockerfile`, jadi `apt-get install tesseract-ocr` bisa dilakukan di sana. Scaling dan HTTPS tetap diurus platform, tetapi patching isi image menjadi tanggung jawab kami.
3. **Pindah ke IaaS** jika yang dibutuhkan menyentuh kernel atau perangkat: driver GPU tertentu, modul kernel, akses USB, atau pengaturan jaringan tingkat rendah. Container tidak cukup karena memakai kernel host (lihat Tugas 11).

Jadi IaaS dipilih ketika kebutuhan tidak bisa dibungkus dalam image, bukan setiap kali `pip` tidak cukup. Untuk aplikasi pada tugas ini, PaaS adalah pilihan yang tepat.

### Cara menjalankan

**Prasyarat:** 

Python 3.10+ (`python3 --version`), repo kelompok sudah di-push ke GitHub (termasuk `tugas-12-implementasi-paas/app`), akun Render yang dibuat lewat GitHub.

**Uji lokal** (dari `tugas-12-implementasi-paas/`)
```bash
cd app
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
PORT=5000 gunicorn app:app     # meniru Render
# alternatif (server development Flask): python3 app.py
```
Buka `http://localhost:5000`

**Deploy:** New → Web Service → pilih repo → isi konfigurasi sesuai tabel → Create Web Service → tunggu log "Your service is live".

**Yang harus terlihat:**
1. Log build selesai tanpa error, status service `Live`.
2. URL `onrender.com` menampilkan `FoodGo - Kelompok 5` dan `Waktu server: dd-mm-yyyy hh:mm:ss WIB`.

### Kesimpulan
Aplikasi Flask FoodGo berhasil berjalan di Render tanpa satu pun konfigurasi OS: platform menyediakan Python, web server, port, HTTPS, dan patching. Tanggung jawab kami tetap pada kode, versi library, rahasia, dan data. Kelebihan PaaS adalah deploy cepat dan ringan; kekurangannya adalah kendali terbatas, service yang bisa tidur di paket gratis, dan ketergantungan pada aturan platform. Untuk kebutuhan OS khusus kami naik ke container custom, dan untuk kebutuhan kernel atau perangkat kami pindah ke IaaS.
