# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Kenapa Docker, Bukan AWS/Azure Free Tier?

Materi IaaS biasanya diajarkan dengan provisioning VM sungguhan di AWS EC2/Azure Free Tier. Di kelas ini, kita **sengaja mengganti dengan Docker container** sebagai simulasi VM, supaya:
- Tidak ada risiko tidak sengaja kena biaya (VM cloud tetap bisa menagih walau "free tier" jika lupa dimatikan, kena data transfer, dsb).
- Tidak perlu kartu kredit/verifikasi identitas untuk daftar akun cloud.
- Semua bisa dikerjakan offline di laptop, kapan saja, tanpa kuota internet besar.

**Konsekuensi yang harus kalian sadari dan analisis** (bagian penting dari penilaian tugas ini): container Docker **bukan virtualisasi penuh** seperti VM sungguhan — container berbagi kernel dengan host, sedangkan VM (baik on-premise via VirtualBox maupun di cloud) punya kernel sendiri yang terisolasi penuh lewat hypervisor. Ini akan kalian bahas di bagian analisis.

## Tugas Kelompok

1. Buat `Dockerfile` yang mensimulasikan "VM Linux kustom" — mulai dari base image OS penuh (bukan `-slim`/`-alpine`), lalu install tools yang dibutuhkan skrip otomasi kalian (mis. `cron`, `rsync`, `curl`).
2. Tulis `provision.sh` — script Bash otomasi **perusahaan** yang benar-benar berguna, pilih salah satu skenario (atau buat versi kalian sendiri, jelaskan di README):
   - **Backup otomatis**: mem-backup sebuah folder ke folder lain terjadwal (pakai `cron`).
   - **Log rotation & cleanup**: menghapus/mengompres log lebih dari N hari.
   - **Health check**: mengecek periodik apakah sebuah service (mis. port tertentu) masih hidup, dan mencatat ke file log jika mati.
3. `Dockerfile` harus meng-copy `provision.sh` ke dalam image dan menjalankannya sebagai bagian dari startup container (simulasi: begitu "VM" menyala, otomasi langsung aktif — seperti *user data script* di EC2).
4. Buktikan otomasi benar-benar berjalan di dalam container (mis. tunjukkan file backup baru muncul, atau log rotation terjadi, atau health check mendeteksi service mati) — screenshot/log di `bukti/`.

## Cara Menjalankan

```bash
docker build -t foodgo-custom-vm .
docker run --rm -it foodgo-custom-vm
```

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).

---

## Analisis Kelompok 5

### Skenario: backup otomatis terjadwal
Saat container menyala, `provision.sh` menyiapkan folder, memasang jadwal `cron`, dan langsung membuat satu backup. Setelah itu cron memanggil `provision.sh backup` setiap menit (dipercepat agar mudah diamati; untuk produksi cukup `0 2 * * *`). Setiap backup diuji dapat dibaca sebelum dianggap sah, dan hanya 3 backup terbaru yang disimpan.

| Pembuktian | Hasil | File |
|---|---|---|
| Image ter-build dari `ubuntu:22.04` | Berhasil, 119 MB | `bukti/01_docker_build.txt` |
| Cron berjalan sendiri | Backup muncul tiap menit pada detik ke-01, yang lama terhapus, tersisa 3 file | `bukti/02_backup_terjadwal.txt` |
| Backup dapat dipulihkan | File yang sengaja dirusak kembali seperti semula | `bukti/03_restore_dan_gagal.txt` |
| Folder sumber hilang | Tercatat `GAGAL`, exit code 1, backup lama tetap utuh | `bukti/03_restore_dan_gagal.txt` |

```bash
docker build -t foodgo-custom-vm .
docker run --rm --init --name vm foodgo-custom-vm
docker exec vm ls -l /data/backup     # dari terminal lain
```

Setiap file `.txt` di `bukti/` punya screenshot terminal dengan nama yang sama (`.png`), diambil dari pengujian ulang.

### 1. Mengapa ini IaaS

| Lapisan | IaaS (tugas ini) | PaaS (Tugas 12) | SaaS |
|---|---|---|---|
| Aplikasi dan script | **Kami**: `provision.sh` | Kami | Penyedia |
| Runtime dan tool | **Kami**: memasang `cron` lewat `apt-get` | Penyedia | Penyedia |
| Sistem operasi | **Kami**: memilih Ubuntu 22.04, patching, isi `/etc/cron.d` | Penyedia | Penyedia |
| Virtualisasi, server, jaringan, listrik | Penyedia (di simulasi: Docker dan laptop) | Penyedia | Penyedia |

Script ini membutuhkan akses root untuk memasang paket dan menulis ke `/etc/cron.d`. Di PaaS akses itu umumnya tidak tersedia, sedangkan di SaaS kita hanya memakai aplikasi jadi. Konsekuensinya, kalau Ubuntu 22.04 punya celah keamanan, **kami** yang harus memperbarui image, bukan penyedia.

### 2. Docker container vs VM sungguhan
Kami memeriksa kernel dari dalam dua container berbeda:

| Container | OS | `uname -r` |
|---|---|---|
| `foodgo-custom-vm` | Ubuntu 22.04 | `6.18.58.1-microsoft-standard-WSL2` |
| `alpine` | Alpine | `6.18.58.1-microsoft-standard-WSL2` |

Distribusinya berbeda, tetapi **kernelnya sama persis**: kernel WSL2 milik Docker Desktop. Jadi yang "Ubuntu" hanya file dan programnya. Pada dua VM sungguhan, masing-masing punya kernel sendiri.

| Aspek | Container | VM |
|---|---|---|
| Isolasi | Namespace dan cgroup, kernel bersama. Celah kernel dapat berdampak ke semua container | Hypervisor, kernel terpisah |
| Overhead | Kecil: tidak ada boot OS, image kami 119 MB | Lebih besar: boot OS penuh, RAM dan disk untuk tiap kernel |
| Init dan service | Proses utama tunggal. Cron harus dinyalakan sendiri oleh script | systemd menyalakan cron secara otomatis |
| Penyimpanan | Hilang saat container dihapus, kecuali memakai volume | Disk tetap ada setelah reboot |
| Cocok untuk | Microservice, CI, aplikasi stateless yang sering di-deploy | Kernel atau OS khusus, isolasi kuat antar-penyewa, aplikasi lama |

**Simulasi ini tidak cukup jika** perusahaan membutuhkan:
- modul atau versi kernel khusus (mis. driver perangkat, modul VPN), karena container tidak bisa mengganti kernel;
- OS berbeda dari kernel host, mis. Windows Server di host Linux;
- pengalaman IaaS yang lengkap: security group, IP publik, kunci SSH, snapshot disk, dan instance yang benar-benar ditagih per jam.

**Simulasi vs IaaS asli:**

| Aspek | Simulasi Docker (tugas ini) | IaaS asli (EC2) |
|---|---|---|
| Kernel | Dipakai bersama host (WSL2) | Milik instance sendiri |
| Boot dan init | Tanpa boot OS, script jadi proses utama | Boot penuh, systemd menyalakan cron |
| Akses | `docker exec` | SSH dengan key pair |
| Jaringan | Bridge Docker, tanpa IP publik | VPC, security group, IP publik opsional |
| Penyimpanan | Hilang saat container dihapus (kecuali volume) | Disk EBS tetap ada, bisa di-snapshot |
| Biaya | Nol | Ditagih per jam instance, disk, dan IPv4 |
| Cara memulai otomasi | `ENTRYPOINT` | data kita |

**Keterbatasan backup kami:** hasil backup berada di disk yang sama dengan data asli. Kalau "VM" hilang, keduanya ikut hilang. Di produksi, arsip harus dikirim ke tempat lain, mis. object storage seperti S3.

### 3. Estimasi biaya di AWS EC2
Beban script sangat ringan (menit-an, file kecil), sehingga instance terkecil sudah cukup: **t2.micro** (1 vCPU, 1 GB RAM), Ubuntu 22.04, disk 8 GB.

| Komponen (us-east-1, on-demand, 730 jam) | Tarif | Per bulan |
|---|---|---|
| t2.micro Linux | $0,0116/jam | $8,47 |
| Disk EBS gp3 8 GB | $0,08/GB | $0,64 |
| IPv4 publik | $0,005/jam | $3,65 |
| **Total** | | **± $12,76** |

Angka ini perkiraan; region Jakarta biasanya lebih mahal dan tarif perlu dicek ulang di AWS Pricing Calculator. Catatan penting:
- Free tier lama (750 jam/bulan selama 12 bulan) hanya untuk akun yang dibuat **sebelum 15 Juli 2025**. Akun baru mendapat kredit $100, ditambah hingga $100 dari aktivitas awal, dan paket gratisnya berakhir setelah 6 bulan atau saat kredit habis.
- IPv4 publik dapat dihilangkan karena script ini tidak menerima koneksi dari luar, sehingga biayanya turun menjadi sekitar $9.
- Untuk tugas yang hanya berjalan beberapa detik per hari, VM yang menyala 24 jam sebenarnya boros. Fungsi serverless terjadwal (mis. EventBridge + Lambda) bisa lebih murah, dengan syarat tidak butuh akses OS.

### Kesimpulan
Container berbasis Ubuntu 22.04 dengan `provision.sh` berhasil mensimulasikan "VM" yang otomasinya aktif sendiri saat menyala: backup terjadwal, rotasi 3 file, verifikasi arsip, dan pencatatan kegagalan. Skenario ini IaaS karena OS, tool, dan script sepenuhnya tanggung jawab kami. Simulasi Docker cukup untuk belajar otomasi, tetapi tidak merepresentasikan kernel terpisah, boot OS, jaringan, dan penagihan IaaS asli. Jika dipindah ke EC2, biayanya sekitar $9 sampai $13 per bulan dan backup harus dikirim keluar dari instance agar tahan terhadap hilangnya VM.
