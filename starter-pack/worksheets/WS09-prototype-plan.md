# **LEMBAR KERJA MAHASISWA: WS09**
## **PROTOTYPE DEVELOPMENT PLAN & MODULE DECOMPOSITION**

* **Mata Kuliah**: Konsep Sistem Informasi (KSI)  
* **Kerangka Kerja**: Project-Based Learning (PBL) Level 1 — Fase 5 (Build)  
* **Fase Learning Spine**: **Fase 5 — Build: Simple CLI Prototype**  
* **Peran Phase Lead**: **Mahasiswa A (Phase Lead 5 — Build)**  
* **Keterkaitan Artefak**: Rencana Pengembangan untuk **Deliverable D3 (Tested Prototype - TPL-03)**  

---

### **1. IDENTITAS KELOMPOK & DOKUMEN RUJUKAN**
* **Nama Kelompok / Kelas**: Kelompok Tulip / Kelas A
* **Objek UMKM Mitra**: Rizky Laundry
* **Phase Lead 5 (Build)**: M. Faris Ilham (NIM: 2600016014)
* **Dokumen Rujukan D2**: Deliverable D2 (System & Solution Design) tanggal: 10/11/2026

---

### **2. TABEL DEKOMPOSISI MODUL & PEMBAGIAN OWNERSHIP FITUR**

Petunjuk: Pecah spesifikasi D2 (*IPO & Flowchart*) menjadi 3–5 modul program CLI terisolasi dan alokasikan penanggung jawab (*PIC*) individu secara adil.

| Kode Modul | Nama Modul Program CLI | Deskripsi Fungsi & Fitur Utama | Penanggung Jawab (PIC Individu) | Target Estimasi Waktu (Jam) |
| :---: | :--- | :--- | :--- | :---: |
| **MOD-01** | **Main Menu & Navigation (`main.py`)** | Menampilkan menu utama konsol (1. Catat Transaksi Baru, 2. Cari & Update Status, 3. Rekapitulasi, 4. Keluar), mengelola perulangan navigasi. | M. Faris Ilham / 2600016014 | 10 Jam |
| **MOD-02** | **Transaksi & Kalkulasi (`transaksi_module.py`)** | Input nama & no. HP pelanggan, pilih paket layanan (Express/Komplit/Cuci Saja/Setrika Saja), input selimut/sprei & berat (kg), hitung total otomatis, cek pembayaran/kembalian, & cetak nota. | Farizhki / 2600016027 | 10 Jam |
| **MOD-03** | **Penyimpanan CSV (`storage_module.py`)** | Inisialisasi `transaksi.csv` baca & simpan data transaksi (`csv.DictReader` / `csv.DictWriter`), dan pembaruan baris status pembayaran di CSV. | M. Zacky Alfattah / 2600016015 | 10 Jam |
| **MOD-04** | **Pencarian & Update Status (`pencarian_module.py`)** | Mencari transaksi berdasarkan nama atau nomor HP pelanggan, menampilkan detail transaksi, memvalidasi nominal pembayaran, & mengubah status menjadi `Lunas`atau `belum lunas`. | Deva Nayla Maisya / 2600016039 | 8 Jam |
| **MOD-05** | **Rekapitulasi Periode (`rekap_module.py`)** | Membaca `transaksi.csv`, memfilter transaksi berdasarkan bulan (`YYYY-MM`) atau minggu terpilih, serta menghitung total transaksi & total pendapatan. | Mutia Fatmawati / 2600016049 | 8 Jam |

---

### **3. JADWAL SPRINT & MILESTONE PENGERJAAN**

| Tahapan Sprint | Target Deliverable / Fitur | Tanggal Target Selesai | Kriteria Selesai (*Definition of Done*) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 (M9)** | Skeleton Modul Main (`MOD-01`) & Inisialisasi CSV (`MOD-03`) | 25/12/2026 | Menu CLI 1–4 terbuka dan file `transaksi.csv` terbuat/terbaca tanpa eror. |
| **Sprint 2 (M10)** | Modul Catat Transaksi & Kalkulasi Otomatis (`MOD-02`) | 25/12/2026 | Input transaksi berjalan, kalkulasi tarif akurat 100%, nota tampil, dan data tersimpan ke `transaksi.csv`. |
| **Sprint 3 (M11)** | Modul Pencarian/Update Status (`MOD-04`), Error Handling, & Critique II | 01/01/2027 | Pencarian nama/no. HP dan pelunasan berjalan, bebas crash saat input salah, lulus uji sejawat. |
| **Sprint 4 (M12)** | Modul Rekapitulasi (`MOD-05`), Validasi UAT Mitra, & D3 Final | 02/01/2027 | Rekap bulanan/mingguan tampil akurat, UAT disetujui pemilik Rizky Laundry, dan D3 selesai. |

---

### **4. LEMBAR PENGESAHAN WS09**

| Peran | Nama Mahasiswa | NIM | Tanda Tangan | Tanggal |
| :--- | :--- | :---: | :---: | :---: |
| **Phase Lead 5 (Build)** | M. Faris Ilham | 2600016014 | [Lihat tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Faris.jpeg) | ___________ |
| **Anggota Tim 1** | Farizhki | 2600016027 | [Lihat tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Farizkhi.jpeg) | ___________ |
| **Anggota Tim 2** | M. Zacky Alfattah | 2600016015 | [Lihat tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Fattah.jpeg) | ___________ |
| **Anggota Tim 3** | Deva Nayla Maisya | 2600016039 | [Lihat Tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Nayla.jpeg) | ___________ |
| **Anggota Tim 4** | Mutia Fatmawati | 2600016049 | [Lihat tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Mutia.jpeg) | ___________ |

* **Dosen Pengampu / Coach**: ________________________ | **Status Checkpoint WS09**: [  ] Disetujui  [  ] Revisi Minor
