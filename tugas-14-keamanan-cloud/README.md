# Tugas 14 (Pekan 14) — Keamanan Cloud

**Materi terkait:** Shared Responsibility Model, Identity & Access Management (IAM).

## Studi Kasus

Terjadi kebocoran data karena *access key* cloud (kredensial API) **ter-commit ke repositori GitHub publik**. Ini salah satu insiden keamanan cloud paling umum — bot pemindai otomatis di internet menemukan kredensial semacam ini **dalam hitungan menit** setelah ter-push ke repo publik.

## Tugas Kelompok

### Bagian 1 — Scan Repositori Sendiri (Wajib, Gratis, Cukup Laptop)

Gunakan **[Gitleaks](https://github.com/gitleaks/gitleaks)** (tool open-source gratis, jalan sepenuhnya lokal, tidak mengirim data kalian ke server manapun) untuk memindai **seluruh riwayat commit** repo fork kalian, mencari kredensial yang mungkin pernah ter-commit (termasuk dari tugas-tugas sebelumnya).

Instalasi (pilih sesuai OS, semua gratis):
```bash
# Mac (Homebrew)
brew install gitleaks

# Linux/Windows: download binary dari https://github.com/gitleaks/gitleaks/releases
```

Jalankan dari root repo kalian:
```bash
gitleaks detect --source . --verbose --report-path tugas-14-keamanan-cloud/bukti/gitleaks-report.json
```

- Jika ditemukan kredensial (termasuk yang sengaja dibuat contoh di Tugas 13 `bad_app.py` — itu memang ditaruh di sana **sebagai bahan latihan**, bukan kredensial asli), dokumentasikan temuannya.
- Simpan laporan (`gitleaks-report.json`) di folder `bukti/`.

### Bagian 2 — Praktik GitHub Secrets

1. Buat **GitHub Secret** di repo fork kalian (Settings → Secrets and variables → Actions), misalnya secret bernama `DUMMY_API_KEY` berisi nilai contoh (bukan kredensial asli).
2. Lengkapi `# TODO` di [`../.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) — workflow GitHub Actions sederhana yang **memakai** secret tersebut sebagai environment variable saat berjalan, TANPA pernah menampilkan nilainya di log. **Catatan penting:** GitHub Actions hanya mengenali workflow yang berada di `.github/workflows/` pada **root repositori**, bukan di dalam folder tugas — karena itu file workflow-nya ditaruh di root, cukup dibatasi (`paths:`) agar hanya terpicu saat folder `tugas-14-keamanan-cloud/` berubah.
3. Jalankan workflow (push ke repo, atau trigger manual di tab Actions), tunjukkan di log bahwa secret tidak pernah tercetak dalam bentuk plain text (GitHub otomatis mask nilai secret di log — buktikan ini).
4. Screenshot halaman Settings → Secrets (tanpa membuka nilai secret-nya, cukup nama secretnya) dan log run workflow, simpan di `bukti/`.

### Bagian 3 — Analisis Shared Responsibility Model

Tulis di `README.md`:
1. Dalam kebocoran *access key* di skenario ini, bagian mana yang jadi **tanggung jawab penyedia cloud** dan bagian mana yang jadi **tanggung jawab pengguna** (developer)? Gunakan kerangka *Shared Responsibility Model*.
2. Kaitkan dengan `.gitignore` — jelaskan kenapa file `.env` (berisi config asli, ingat Tugas 13) **tidak boleh** ikut ter-commit, dan bagaimana `.gitignore` mencegah ini (lihat contoh di `.gitignore` folder ini).
3. Jelaskan konsep **least privilege** dalam IAM — kenapa access key sebaiknya dibatasi izinnya (mis. hanya bisa baca, tidak bisa hapus) dibanding memberi akses penuh (admin/root) ke semua service.

## Struktur Submission

```
tugas-14-keamanan-cloud/
├── README.md                          # Analisis Shared Responsibility Model + Least Privilege
├── JURNAL.md
├── .gitignore                          # Sudah disediakan sebagai contoh
├── .env.example                        # Template config (nilai asli TIDAK PERNAH di-commit)
└── bukti/
    ├── gitleaks-report.json
    └── (screenshot GitHub Secrets settings, log workflow run)

# Catatan: file workflow-nya ada di root repo, BUKAN di folder ini:
# .github/workflows/tugas-14-ci-example.yml   # Lengkapi TODO di sini
```

## Rubrik Penilaian (Tugas 14)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Hasil scan Gitleaks & dokumentasinya | 25% | Laporan lengkap, temuan (jika ada) dijelaskan |
| Implementasi GitHub Secrets & workflow | 30% | Secret dipakai benar, tidak pernah tercetak plain text di log |
| Analisis Shared Responsibility Model | 30% | Pemetaan tanggung jawab spesifik ke skenario kebocoran, bukan definisi umum |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum Shared Responsibility Model/IAM untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di workflow atau analisis akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menjelaskan mengapa GitHub bisa otomatis mem-mask nilai secret di log Actions (apa mekanismenya, dan apa keterbatasannya — mis. tetap bisa bocor jika secret di-decode/encode ulang dalam log).

---

## Analisis Kelompok 5

### Bagian 1. Hasil scan Gitleaks
Seluruh riwayat commit dipindai dengan Gitleaks 8.30.1 (7 commit terpindai, merge commit tidak dihitung). Ditemukan **1 kebocoran**:

| Rule | File | Commit | Penilaian |
|---|---|---|---|
| `stripe-access-token` | `tugas-13-saas-twelve-factor/app/bad_app.py` baris 16 | `5bdf092` | Kunci contoh dari dosen untuk bahan latihan, bukan kredensial asli. Dibiarkan karena `bad_app.py` tidak boleh diubah |

Screenshot: `bukti/01_gitleaks.png`, dari scan ulang setelah riwayat bertambah menjadi 10 commit. Temuannya tetap satu.

Dua hal yang kami pelajari:
1. **"Tidak ditemukan" tidak sama dengan "aman".** Di baris 15 file yang sama ada password database (`DATABASE_URL`), dan Gitleaks **tidak** melaporkannya. Aturan bawaannya mengenali pola khas seperti awalan `sk_live_`, sedangkan password dalam URL koneksi tidak punya pola sejelas itu. Scanner melengkapi code review, bukan menggantikannya.
2. **Laporan scan juga bisa membocorkan rahasia.** Laporan tanpa opsi tambahan memuat kunci secara utuh. Kami memakai `--redact` sehingga laporan yang di-commit hanya berisi `REDACTED`.

Seandainya kunci itu asli, urutan tindakannya: (1) **cabut kunci di penyedia** saat itu juga, (2) periksa log pemakaian, (3) buat kunci baru dan simpan di secret manager, (4) baru bersihkan riwayat Git. Membersihkan riwayat lebih dulu tidak menolong, karena bot sudah menyalin kunci dalam hitungan menit dan fork tetap menyimpannya.

**Perintah yang dipakai:**
```bash
# dari root repo
gitleaks detect --source . --verbose --redact \
  --report-path tugas-14-keamanan-cloud/bukti/gitleaks-report.json
```
- `detect` memindai seluruh riwayat commit, bukan hanya file saat ini.
- `--redact` menyamarkan nilai rahasia di output dan laporan.
- `--report-path` menyimpan laporan JSON untuk dilampirkan sebagai bukti.

Kode keluar `1` berarti ada temuan, `0` berarti bersih. Karena temuan kami disengaja, kode keluar `1` di sini wajar.

### Bagian 2. GitHub Secrets
Workflow ada di [`tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml). Secret dipakai untuk menandatangani request dengan HMAC, seperti yang dilakukan banyak API pembayaran. Workflow gagal dengan pesan jelas jika secret belum dibuat, dan tokennya dibatasi `contents: read`.

**Alur workflow** (`.github/workflows/tugas-14-ci-example.yml`):

| Bagian | Fungsi |
|---|---|
| `on` dengan `paths:` | Hanya terpicu saat folder `tugas-14-keamanan-cloud/` berubah, plus `workflow_dispatch` untuk trigger manual |
| `permissions: contents: read` | Token workflow hanya boleh membaca kode (least privilege) |
| `env: DUMMY_API_KEY: ${{ secrets.DUMMY_API_KEY }}` | Secret masuk sebagai environment variable, tidak ditulis di kode |
| Langkah pengecekan | Gagal dengan pesan jelas jika secret belum dibuat |
| Langkah HMAC | Memakai secret untuk menandatangani request tanpa mencetaknya |
| Langkah "Bukti masking otomatis" | Sengaja mencetak secret dummy, log menampilkan `***` |

**Cara menjalankan:** buka tab Actions, pilih workflow, klik *Run workflow*, atau push perubahan ke folder `tugas-14-keamanan-cloud/`. Buka log langkah masking dan pastikan nilai tampil `***`.

- **Link run Actions:** 
- **Screenshot halaman Secrets dan log run (nilai tampil `***`):** 

**Mengapa GitHub bisa menyembunyikan nilai secret?** Runner mengetahui nilai semua secret yang dipakai job. Sebelum log dikirim, setiap teks yang **sama persis** dengan nilai itu diganti `***`. Langkah "Bukti masking otomatis" sengaja mencetak secret untuk menunjukkan hal ini, dan hanya dilakukan karena nilainya dummy.

**Keterbatasannya:** karena berupa pencocokan teks, secret yang **diubah bentuknya** dapat lolos, misalnya di-base64, dibalik, dipotong, atau dicetak satu karakter per baris. Nilai terstruktur seperti JSON juga berisiko karena yang dikenali adalah keseluruhannya, bukan tiap field di dalamnya. Masking juga tidak berlaku untuk artifact atau data yang dikirim ke server lain. Jadi masking adalah jaring pengaman, bukan izin untuk mencetak secret.

### Bagian 3. Shared Responsibility Model

**1. Siapa bertanggung jawab pada kebocoran access key ini?**

| Aspek | Penyedia cloud | Pengguna (FoodGo) |
|---|---|---|
| Keamanan sistem autentikasi | Menjamin kunci tidak bisa ditebak dan kunci yang dicabut segera tidak berlaku | - |
| **Menyimpan access key** | Menyediakan alat: secret manager, kredensial sementara | **Tidak menaruhnya di kode. Di sinilah kegagalannya terjadi** |
| Izin yang melekat pada kunci | Menyediakan dan menegakkan IAM | Menentukan izin sekecil mungkin. Kunci admin membuat satu kebocoran menjadi bencana |
| Deteksi | Menyediakan log akses dan alarm | Mengaktifkan dan **membacanya** |
| Penanganan | Membantu, kadang membatasi kunci yang ditemukan di repo publik | Mencabut kunci, menilai data yang terakses, memberi tahu pelanggan |
| Server fisik, hypervisor, jaringan | Sepenuhnya | - |

Kesimpulannya, **kebocoran ini tanggung jawab pengguna**. Dari sisi penyedia, sistem bekerja sebagaimana mestinya: kunci yang sah dipakai dan diterima. Penyedia tidak dapat membedakan pemilik dan pencuri yang memegang kunci yang sama. Pembagiannya sering diringkas sebagai penyedia menjaga keamanan *dari* cloud, pengguna menjaga keamanan *di dalam* cloud.

Batas ini bergeser menurut service model (Tugas 11 dan 12): pada IaaS, patching OS milik kami, sedangkan pada PaaS milik platform. Yang **tidak pernah berpindah** adalah pengelolaan kredensial, hak akses, dan data.

**2. Mengapa `.env` tidak boleh ter-commit?**
`.env` berisi config asli yang di Tugas 13 dipindahkan dari kode. Jika `.env` ikut ter-commit, perbaikan itu sia-sia: rahasia hanya berpindah file. `.gitignore` di folder ini mencegahnya, dan kami mengujinya (`bukti/02_uji_gitignore.txt` dan `.png`):
```
$ git add tugas-14-keamanan-cloud/.env
The following paths are ignored by one of your .gitignore files:
tugas-14-keamanan-cloud/.env
```
Yang di-commit adalah `.env.example`, yang hanya berisi nama variabel. Batasannya: `.gitignore` **tidak berlaku untuk file yang sudah terlanjur dilacak** (harus `git rm --cached .env`, dan kuncinya tetap harus dicabut), dan bisa dilewati dengan `git add -f`. Karena itu scan otomatis tetap dibutuhkan.

**3. Least privilege**
Setiap kredensial hanya diberi izin yang benar-benar dibutuhkan. Ukurannya sederhana: *jika kunci ini bocor malam ini, apa yang bisa dilakukan pencurinya?*

| Pemakai kunci FoodGo | Izin yang dibutuhkan | Jika bocor | Jika memakai kunci admin |
|---|---|---|---|
| Dashboard laporan | Baca bucket `laporan` | Laporan terbaca | Semua data terhapus, server tambang kripto dinyalakan, tagihan membengkak |
| Script backup (Tugas 11) | Tulis ke bucket `backup`, tanpa hapus | Muncul file sampah, backup lama aman | Backup dihapus sebelum penyerang meminta tebusan |
| Workflow CI di repo ini | `contents: read` | Kode terbaca (repo memang publik) | Kode dapat disisipi lalu ter-deploy |

Least privilege tidak mencegah kebocoran, tetapi membatasi **dampaknya**. Praktik pendukungnya: satu kunci per aplikasi supaya dapat dicabut tanpa mematikan yang lain, akun root tidak memiliki access key, dan kredensial sementara (IAM Role) menggantikan kunci permanen jika memungkinkan.

### Kesimpulan
Insiden kebocoran access key hampir selalu berasal dari cara kunci disimpan, bukan dari kelemahan penyedia cloud. Pencegahannya berlapis: kunci tidak ditaruh di kode (`.env` di-ignore dan secret disimpan di GitHub Secrets), scan otomatis seperti Gitleaks sebagai jaring pengaman, masking log sebagai lapisan terakhir, dan least privilege agar kebocoran yang tetap terjadi berdampak kecil. Jika kunci asli bocor, urutan tindakannya adalah cabut kunci, periksa log, buat kunci baru, lalu bersihkan riwayat Git.
