# Tugas 9 (Pekan 9) — Cloud Delivery & Deployment Model

**Materi terkait:** Karakteristik esensial cloud computing (NIST SP 800-145), Deployment Model (Public/Private/Hybrid/Community), Service Model (IaaS/PaaS/SaaS).

> Bagian 2 mata kuliah ini murni **analisis & desain di atas kertas** — tidak ada biaya cloud sama sekali, karena tugas berhenti di tahap rekomendasi, bukan implementasi nyata (implementasi baru mulai Tugas 11).

## Studi Kasus

Pemerintah ingin membangun **Sistem Data Kependudukan** (nama, NIK, alamat, data biometrik) yang:
- Sangat **rahasia** (data pribadi warga negara, diatur UU Perlindungan Data Pribadi).
- Diakses oleh **ribuan instansi** (dukcapil daerah, kepolisian, bank untuk verifikasi KYC) dengan pola akses yang **tidak rata** (lonjakan saat musim pemilu/pendaftaran sekolah).
- Butuh **skalabilitas** agar tidak downtime saat lonjakan akses, tapi **tidak boleh** datanya berada di infrastruktur yang tidak terkendali penuh oleh negara.

## Tugas Kelompok

1. **Rekomendasikan Deployment Model** (Public / Private / Hybrid / Community Cloud) yang paling tepat untuk sistem ini. Jelaskan alasannya berdasarkan **karakteristik NIST** (on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service) dikaitkan dengan kebutuhan kerahasiaan vs skalabilitas.
2. **Rekomendasikan Service Model** (IaaS / PaaS / SaaS) yang tepat untuk komponen-komponen berbeda dari sistem ini (boleh berbeda service model untuk komponen berbeda, mis. database inti vs portal publik untuk pengecekan status).
3. Jelaskan **minimal 2 risiko spesifik** dari pilihan kalian dan mitigasinya (mis. jika Hybrid Cloud dipilih: risiko sinkronisasi data antara private & public segment).
4. Bandingkan singkat dengan **satu alternatif yang kalian tolak** — kenapa alternatif itu kurang tepat (mis. kenapa Public Cloud murni ditolak, atau kenapa Private Cloud murni dianggap kurang skalabel).

## Struktur Submission

```
tugas-09-cloud-delivery-deployment/
├── README.md      # Analisis lengkap (isi dengan poin 1-4 di atas)
├── JURNAL.md
└── bukti/          # (opsional) diagram pendukung
```

## Rubrik Penilaian (Tugas 9)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Ketepatan rekomendasi deployment model | 30% | Argumen berbasis karakteristik NIST, bukan sekadar "private cloud lebih aman" tanpa detail |
| Ketepatan rekomendasi service model | 25% | Pemetaan komponen sistem ke IaaS/PaaS/SaaS masuk akal |
| Analisis risiko & mitigasi | 25% | Risiko spesifik ke konteks data kependudukan (bukan risiko generik) |
| Perbandingan dengan alternatif yang ditolak | 20% | Argumen penolakan jelas dan berdasar |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum karakteristik NIST/deployment model untuk brainstorming; **tidak boleh** meminta AI menuliskan rekomendasi/analisis akhir yang tinggal ditempel ke `README.md`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Jawaban yang terasa seperti "template" (bisa dipakai untuk sistem cloud apa saja tanpa menyebut spesifik kependudukan/data pribadi/regulasi) akan dinilai rendah pada komponen ketepatan rekomendasi.
- `README.md` wajib membahas minimal satu skenario tandingan yang kalian buat sendiri (mis. "bagaimana jika instansi daerah tidak punya infrastruktur private cloud sendiri?") beserta jawabannya.

---

## Analisis Kelompok 5

### 1. Deployment model: Hybrid Cloud
**Rekomendasi: Hybrid Cloud dengan batas yang tegas.** Semua data kependudukan (nama, NIK, alamat, biometrik) hanya berada di **private cloud milik negara**. Public cloud (region Indonesia) hanya dipakai untuk lapisan yang **tidak menyimpan data pribadi**: portal informasi, CDN, halaman antrean, dan penahan serangan DDoS.

```mermaid
flowchart LR
    W[Warga] --> P
    subgraph PUB["Public cloud (region Indonesia): tanpa data pribadi"]
        P[CDN + penahan DDoS + portal statis + antrean]
    end
    subgraph PRI["Private cloud negara: seluruh data pribadi"]
        G[API Gateway: autentikasi, kuota per instansi] --> V[Layanan verifikasi NIK]
        V --> D[(Database kependudukan)]
        V --> B[(Biometrik terenkripsi, kunci di HSM)]
        V --> L[(Log audit akses)]
    end
    P -- "TLS, payload terenkripsi untuk gateway" --> G
    I[Dukcapil daerah, kepolisian, bank] -- "jaringan privat / VPN" --> G
```

Versi gambar: `bukti/01_diagram_hybrid_cloud.png`.

Instansi tidak lewat public cloud sama sekali. Hanya lalu lintas warga yang melewatinya, dan isian NIK dienkripsi di browser dengan kunci publik gateway sehingga penyedia public cloud tidak dapat membacanya.

Alasan berdasarkan karakteristik NIST SP 800-145:

| Karakteristik NIST | Kebutuhan sistem kependudukan | Penempatan |
|---|---|---|
| On-demand self-service | Ribuan instansi butuh akses tanpa menunggu tiket manual, tetapi izin akses data NIK harus disetujui manusia | Instansi meminta kuota dan API key lewat portal mandiri. Persetujuan hak akses tetap oleh Ditjen Dukcapil |
| Broad network access | Diakses dukcapil daerah, kepolisian, bank, dan warga dari perangkat berbeda | Warga lewat internet (public), instansi lewat jaringan privat ke gateway |
| Resource pooling | Di public cloud, perangkat keras dipakai bersama penyewa lain dan lokasinya hanya diketahui secara umum. Ini bertentangan dengan syarat "terkendali penuh oleh negara" | Data memakai pool **khusus pemerintah**. Pool bersama hanya untuk konten tanpa data pribadi |
| Rapid elasticity | Lonjakan musim pemilu dan pendaftaran sekolah | Lonjakan pengunjung portal diserap public cloud. Private cloud elastis hanya sampai kapasitas fisiknya, sehingga dilindungi antrean dan kuota |
| Measured service | Bank yang melakukan KYC massal tidak boleh menghabiskan kapasitas polisi atau dukcapil | Pengukuran per instansi dipakai untuk kuota, penagihan, dan **deteksi akses tidak wajar** |

Dasar regulasi: data biometrik termasuk data pribadi yang bersifat **spesifik** (UU 27/2022 tentang Pelindungan Data Pribadi, Pasal 4), dan penyelenggara sistem elektronik lingkup publik wajib mengelola serta menyimpan datanya di wilayah Indonesia (PP 71/2019, Pasal 20). Region Indonesia milik penyedia asing memenuhi syarat *lokasi*, tetapi belum memenuhi syarat *kendali penuh* dari studi kasus. Karena itu data inti tetap di private cloud.

**Kesimpulan kerahasiaan vs skalabilitas:** kebutuhan ini bertabrakan hanya jika semua komponen diperlakukan sama. Kerahasiaan dibutuhkan pada **data**, sedangkan skalabilitas dibutuhkan pada **lapisan akses**. Karena keduanya berada di komponen yang berbeda, keduanya bisa dipenuhi sekaligus dengan memisahkannya. Hybrid dipilih karena hanya model ini yang memungkinkan pemisahan tersebut. Public murni mengorbankan kerahasiaan, Private murni mengorbankan skalabilitas, dan Community tidak cocok secara hukum (lihat bagian 4).

### 2. Service model per komponen

| Komponen | Model | Lokasi | Alasan |
|---|---|---|---|
| Database kependudukan dan biometrik | **IaaS** | Private | Negara harus mengendalikan OS, enkripsi, lokasi disk, dan HSM. Layanan database terkelola pihak ketiga membuat admin penyedia punya jalur ke data |
| API verifikasi NIK dan API Gateway | **PaaS** | Private (platform container milik pemerintah) | Tim aplikasi cukup mengirim container, sedangkan scaling dan patching diurus tim platform. Cocok karena layanan ini stateless dan bebannya naik turun |
| Portal publik, cek status permohonan | **PaaS** | Public, region Indonesia | Beban paling tidak terduga. Status diteruskan ke gateway dan tidak disimpan di portal |
| Helpdesk, pelatihan operator, email | **SaaS** | Public | Fungsi umum, tidak ada alasan membangun sendiri. Operator dilarang memasukkan NIK ke tiket, dan ini ditegakkan dengan filter pola 16 digit |

Dari sudut pandang **bank atau kepolisian**, layanan verifikasi NIK terasa seperti SaaS: mereka hanya memakai hasilnya. Respons API untuk KYC cukup **cocok / tidak cocok**, bukan mengirim seluruh data penduduk.

**Pembagian tanggung jawab (shared responsibility):**

| Komponen | Dikelola negara | Dikelola penyedia |
|---|---|---|
| Database dan biometrik (IaaS, private) | Seluruhnya: OS, database, enkripsi, kunci HSM, patching, backup | Tidak ada, perangkat keras milik negara |
| API verifikasi dan gateway (PaaS, private) | Kode aplikasi, konfigurasi, autentikasi, kuota | Tim platform pemerintah mengelola runtime dan scaling |
| Portal publik (PaaS, public) | Kode portal, aturan cache, pengaturan keamanan | Runtime, OS, dan infrastruktur |
| Helpdesk dan email (SaaS, public) | Pengaturan akun, hak akses, aturan isi tiket | Seluruh aplikasi dan infrastrukturnya |

Makin ke arah SaaS, makin sedikit yang dikendalikan negara. Karena itu SaaS hanya dipakai untuk fungsi yang tidak menyentuh data pribadi.

### 3. Risiko spesifik dan mitigasi

| Risiko | Dampak pada data kependudukan | Mitigasi |
|---|---|---|
| **Data pribadi bocor ke segmen publik** lewat log, cache CDN, atau URL seperti `/status?nik=...` | NIK tersimpan di infrastruktur yang tidak dikendalikan negara dan sulit ditarik kembali | NIK hanya dikirim di body yang terenkripsi untuk gateway, cache dimatikan untuk halaman status, portal tidak diberi akses database, dan log dipindai untuk pola 16 digit |
| **Status basi di portal** karena sinkronisasi private → public terlambat | Warga yang KTP-nya sudah diblokir atau sudah pindah domisili masih terlihat berstatus lama, lalu dipakai untuk verifikasi | Public tidak menyimpan salinan. Verifikasi resmi selalu dibaca dari private. Yang boleh basi hanya konten informasi (lihat Tugas 7) |
| **Kredensial satu instansi bocor** lalu dipakai menyedot data massal | Satu akun dukcapil daerah dapat menjadi pintu ke data seluruh penduduk. Biometrik yang bocor **tidak bisa diganti** seperti kata sandi | mTLS dan MFA per instansi, akses dibatasi per wilayah dan tujuan, kuota harian, alarm jika query melonjak, dan biometrik hanya dicocokkan di dalam private cloud (tidak pernah dikirim keluar) |
| **Private cloud lumpuh** (ransomware atau bencana di satu pusat data) | Seluruh layanan yang bergantung pada NIK ikut berhenti | Dua pusat data milik negara di zona gempa berbeda, backup offline yang tidak bisa diubah, dan uji pemulihan berkala |

| **Sambungan public → private jadi titik serangan tunggal** (gateway diserang DDoS atau dieksploitasi lewat portal) | Jika gateway jatuh, seluruh layanan verifikasi berhenti. Jika ditembus, penyerang masuk ke private cloud | Gateway di belakang penahan DDoS dan WAF, hanya menerima lalu lintas dari alamat dan format yang dikenal, *rate limiting* per sumber, dan segmentasi jaringan sehingga portal tidak punya jalur ke database |
| **Ketergantungan pada penyedia public cloud** (*vendor lock-in*, layanan dihentikan, atau terkena sanksi) | Portal, CDN, dan antrean berhenti, sehingga warga tidak bisa mengakses layanan walau data inti aman | Portal dibuat dengan container standar tanpa fitur khusus satu penyedia, ada rencana keluar (*exit plan*), dan halaman statis cadangan di private cloud |

### 4. Alternatif yang ditolak: Public Cloud murni
Public cloud paling unggul dalam elastisitas, dan secara teknis mampu menahan lonjakan pemilu. Kami tetap menolaknya karena:
1. **Kendali.** Kunci enkripsi bisa dipegang sendiri, tetapi hypervisor, perangkat keras, dan administrator fisik tetap milik penyedia. Penyedia asing juga dapat terikat hukum negara asalnya.
2. **Dampak tidak dapat dibatalkan.** Kebocoran sidik jari dan wajah berlaku seumur hidup, sehingga penghematan biaya tidak sebanding.
3. **Elastisitasnya tidak dibutuhkan di semua lapisan.** Yang melonjak tajam adalah pengunjung portal. Verifikasi NIK dari instansi dapat diukur dan diatur dengan kuota.

**Private cloud murni** juga dipertimbangkan. Model ini aman, tetapi kapasitas harus dibeli untuk puncak lima tahunan dan menganggur di luar musim itu, dan serangan DDoS ke portal langsung mengenai infrastruktur inti. **Community cloud** (dipakai bersama antar-instansi) mendekati kebutuhan bagian privat, tetapi bank swasta juga pengguna sistem ini sehingga tidak semua pihak punya kewajiban hukum yang sama. Instansi lain kami perlakukan sebagai *konsumen API*, bukan pemilik bersama infrastruktur.

### 5. Skenario tandingan
**"Bagaimana jika instansi daerah tidak punya private cloud sendiri?"**
Mereka memang tidak perlu. Private cloud dikelola terpusat, sedangkan daerah hanya memerlukan perangkat perekam dan koneksi VPN. Masalah sebenarnya adalah **koneksi putus**: kantor dukcapil di daerah terpencil tidak boleh berhenti merekam. Solusinya, hasil perekaman disimpan sementara dalam antrean terenkripsi di perangkat lokal, dikirim saat jaringan kembali, lalu dihapus setelah pusat mengonfirmasi penerimaan. Konsekuensinya, NIK baru belum bisa diverifikasi bank sampai sinkronisasi selesai. Kami menerima penundaan itu karena lebih aman daripada memberi daerah salinan database.

**"Bagaimana jika lonjakan verifikasi melebihi kapasitas private cloud?"**
Beban **tidak** dialihkan ke public cloud karena itu berarti memindahkan data. Sistem memprioritaskan berdasarkan jenis instansi: kepolisian dan dukcapil didahulukan, sedangkan KYC bank yang tidak mendesak masuk antrean asinkron.

### Referensi
- NIST SP 800-145, *The NIST Definition of Cloud Computing*.
- UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi.
- PP No. 71 Tahun 2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik.
