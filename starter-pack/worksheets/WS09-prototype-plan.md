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

Catatan teknis: mengikuti template PBL Level 1, seluruh fitur ditulis sebagai fungsi di `main.py`. `datastore.py` dan `ui.py` disediakan dosen dan tidak diubah.

Petunjuk: Pecah spesifikasi D2 (*IPO & Flowchart*) menjadi 3–5 modul program CLI terisolasi dan alokasikan penanggung jawab (*PIC*) individu secara adil.

| Kode Modul | Nama Modul Program CLI | Deskripsi Fungsi & Fitur Utama | Penanggung Jawab (PIC Individu) | Target Estimasi Waktu (Jam) |
| :---: | :--- | :--- | :--- | :---: |
| **MOD-01** | **Menu Utama (`susun_menu()` di `main.py`)** | Menyusun menu konsol (1. Catat Transaksi Baru, 2. Cari & Update Status, 3. Rekapitulasi, 0. Keluar). Perulangan navigasi memakai `ui.jalankan_menu()`. | M. Faris Ilham / 2600016014 | 10 Jam |
| **MOD-02** | **Transaksi & Kalkulasi (`catat_transaksi()`)** | Input nama & no. HP pelanggan, pilih paket (Express/Komplit/Cuci Saja/Setrika Saja), input berat (kg) & jumlah sprei/selimut (kecil, sedang/besar), hitung total otomatis, cek pembayaran/DP/kembalian, & cetak nota. | Farizhki / 2600016027 | 10 Jam |
| **MOD-03** | **Tabel & Penyimpanan Data (`Nota`)** | Mendaftarkan tabel `Nota` dengan `ds.siapkan_tabel()` (id, Tanggal, Nama_Pelanggan, Nomor_Telepon, Jenis_Paket_Layanan, Berat_Pakaian, Sprei_Kecil, Sprei_Besar, Total_Biaya, Dibayar, Status_Pembayaran), menyiapkan data contoh, dan menguji penyimpanan ke `data/Nota.csv`. | M. Zacky Alfattah / 2600016015 | 10 Jam |
| **MOD-04** | **Pencarian & Update Status (`cari_transaksi()`)** | Mencari transaksi berdasarkan nama atau no. HP, menampilkan detail, memvalidasi nominal pembayaran sisa tagihan, & mengubah status menjadi `Lunas`. | Deva Nayla Maisya / 2600016039 | 8 Jam |
| **MOD-05** | **Rekapitulasi Periode (`rekapitulasi()`)** | Memfilter data tabel `Nota` per bulan (`YYYY-MM`) atau per minggu (4 minggu: tanggal 1–7, 8–14, 15–21, 22–akhir bulan), lalu menghitung jumlah transaksi, total pendapatan, serta total lunas & belum lunas. | Mutia Fatmawati / 2600016049 | 8 Jam |

---

### **3. JADWAL SPRINT & MILESTONE PENGERJAAN**

| Tahapan Sprint | Target Deliverable / Fitur | Tanggal Target Selesai | Kriteria Selesai (*Definition of Done*) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 (M9)** | Menu Utama (`MOD-01`) & Tabel `Nota` (`MOD-03`) | 25/12/2026 | Menu 1–3 dan 0 terbuka, serta `data/Nota.csv` terbuat/terbaca tanpa eror. |
| **Sprint 2 (M10)** | Fitur Catat Transaksi & Kalkulasi Otomatis (`MOD-02`) | 25/12/2026 | Input transaksi berjalan, kalkulasi tarif akurat 100%, nota tampil, dan data tersimpan ke `data/Nota.csv`. |
| **Sprint 3 (M11)** | Fitur Pencarian/Update Status (`MOD-04`), Error Handling, & Critique II | 01/01/2027 | Pencarian nama/no. HP dan pelunasan berjalan, bebas crash saat input salah, lulus uji sejawat. |
| **Sprint 4 (M12)** | Fitur Rekapitulasi (`MOD-05`), Validasi UAT Mitra, & D3 Final | 02/01/2027 | Rekap bulanan/mingguan tampil akurat, UAT disetujui pemilik Rizky Laundry, dan D3 selesai. |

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
