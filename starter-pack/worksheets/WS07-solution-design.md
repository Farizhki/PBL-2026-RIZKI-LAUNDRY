# **WORKBOOK: LEMBAR KERJA MAHASISWA (WS07)**

## **Simple Solution Design — IPO, Flowchart & Pseudocode**

### **INFORMASI UTAMA**

- **Mata Kuliah**: Konsep Sistem Informasi (KSI)
- **Kerangka Kerja**: Project-Based Learning (PBL) Level 1
- **Learning Moment**: _Fase 4: Design (Minggu 5–6)_
- **Sub-CPMK / SFIA**: S-03.1 (Intermediate) | SFIA ARCH L2, DESN L2
- **Keterkaitan Deliverable**: Sumber utama pembuatan **Deliverable D2 (System & Solution Design - TPL-02)**
- **Phase Lead**: **Mahasiswa D** (_Phase Lead 4 — Design_)

### **RUANG KERJA TIM (WORKSPACE)**

#### **1\. IDENTIFIKASI KELOMPOK & SOLUSI**

- **Nama Tim**: Kelompok Tulip / Kelas A
- **Nama UMKM Mitra**: Rizky Laundry.
- **Judul Solusi SI**: Sistem Pencatatan dan Pencarian Transaksi Rizky Laundry
- **Phase Lead 4 (Design)**: Farizhki (2600016027)

#### **2\. PEMETAAN ARSITEKTUR 4 LAPISAN SI (M05)**

Petakan solusi Anda ke dalam 4 lapisan arsitektur terintegrasi:

| **Lapisan Arsitektur**                           | **Komponen Solusi Tim**                                             | **Keterangan & Batasan**                                           |
| ------------------------------------------------ | ------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **1\. Process Layer** _(Alur Kerja To-Be)_       | Alur registrasi pesanan kasir, kalkulasi otomatis tagihan laundry, pencarian nota pelanggan, dan pembaruan status pembayaran/pengambilan. | Menggantikan pencatatan buku kertas manual menjadi alur digital terstruktur yang memangkas waktu pelayanan kasir saat peak hours.   |                           |
| **2\. Data Layer** _(Struktur Data Logis)_       | Entitas Data: Tabel Pelanggan, Tabel Layanan/Tarif, dan Tabel Transaksi Laundry | Entitas data: Berisi atribut wajib: ID Transaksi, Nama, No. Telp, Jenis Paket, Berat (Kg)/Pcs, Total Tagihan, Status Bayar, & Waktu Masuk..    |                           |
| **3\. Application Layer** _(Modul Program)_      | Modul Input Pesanan & Hitung Otomatis, Modul Pencarian Transaksi, Modul Update Status Pembayaran, dan Modul Rekapitulasi Periode. | Modul Utama: Antarmuka berbasis CLI Python sederhana untuk memvalidasi input, menghitung tagihan, mencari transaksi, mengubah status bayar, dan menampilkan rekapitulasi. |                           |
| **4\. Infrastructure Layer** _(Perangkat Fisik)_ | Hardware: Laptop/PC Kasir; Connectivity: Internet Seluler 4G (untuk notifikasi WhatsApp); OS: Windows. | Hardware: Menggunakan perangkat laptop kasir toko dengan penyimpanan data lokal (Local CSV).   |

#### **3\. SPESIFIKASI IPO (INPUT - PROCESSING - OUTPUT - STORAGE - CONTROL)**

##### **Fitur Fungsional Utama 1: Pencatatan Transaksi Pesanan & Kalkulasi Biaya Otomatis**

- **Input**: Nama pelanggan, nomor telepon, jenis paket layanan (express, komplit, cuci saja, setrika saja, atau satuan sprei/selimut), berat pakaian (kg) atau jumlah satuan (pcs), dan status pembayaran (lunas atau belum lunas).
- **Processing**: Memvalidasi data input, menjumlahkan berat dan jumlah satuan dengan tarif paket yang dipilih, menghitung total harga tagihan secara otomatis, dan mencatat waktu transaksi.
- **Output**: Menampilkan data transaksi yang telah dicatat, termasuk total biaya yang dihitung secara otomatis.
- **Storage**: Berkas data transaksi terstruktur (file CSV lokal).
- **Control (Error Handling)**: Validasi data wajib (nama pelanggan, nomor telepon dan jenis layanan harus sesuai dengan daftar yang telah ditentukan tidak boleh kosong, berat/jumlah harus berupa angka > 0); jika input tidak valid sistem akan menampilkan pesan eror dan transaksi tidak dapat disimpan.
##### **Fitur Fungsional Utama 2: Pencarian Data Transaksi & Pembaruan Status Pembayaran**

- **Input**: Kata kunci pencarian (Nama pelanggan atau Nomor telepon).
- **Processing**: Menelusuri berkas data transaksi berdasarkan nama atau nomor telepon yang cocok, menampilkan informasi transaksi yang ditemukan, dan memperbarui kolom status pembayaran.
- **Output**: Tampilan rincian transaksi pesanan pelanggan (nama, tanggal, paket, berat, total harga, status pembayaran) dan pesan konfirmasi pembaruan status berhasil.
- **Storage**: Memperbarui status pembayaran pada baris data transaksi terkait di berkas data (file CSV lokal).
- **Control (Error Handling)**: Jika nama atau nomor telepon tidak ditemukan di data, sistem menampilkan pesan bahwa data tidak ditemukan tanpa menyebabkan program terhenti (crash).

##### **Fitur Fungsional Utama 3: Rekapitulasi Transaksi (Bulanan / Mingguan)**

- **Input**: Pilihan jenis rekapitulasi (1. Bulanan / 2. Mingguan), bulan (`YYYY-MM`), dan minggu yang dipilih (jika mingguan).
- **Processing**: Memfilter data transaksi dari file CSV berdasarkan bulan atau minggu yang dipilih, lalu menghitung total transaksi dan total pendapatan.
- **Output**: Tampilan ringkasan rekapitulasi transaksi periode yang dipilih di layar konsol, atau pesan jika tidak ada transaksi pada periode tersebut.
- **Storage**: Membaca berkas data transaksi terstruktur (file CSV lokal).
- **Control (Error Handling)**: Jika tidak ada transaksi pada bulan atau minggu yang dipilih, sistem menampilkan pesan informasi dan kembali ke pilihan jenis rekap tanpa crash.

#### **4\. DIAGRAM ALIR (FLOWCHART) LOGIKA PROGRAM**

[[Flowchart](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Flowchart.png)]
[[Pseuducode Menu Utama](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Pseuducode%20menu%20utama.md)]
[[Pseuducode Menu 1](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Pseuducode%20menu%201.md)]
[[Pseuducode Menu 2](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Pseuducode%20menu%202.md)]
[[Pseuducode Menu 3](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Pseuducode%20menu%203.md)]



#### **5\. PSEUDOCODE TERSTRUKTUR (INDEPENDEN TEKNOLOGI)**

Tuliskan kode semu terstruktur (_pseudocode_) untuk modul logika utama solusi Anda:

ALGORITMA KasirLaundry

```text
PROGRAM KasirLaundry
START
  REPEAT
    Tampilkan menu (1. Catat Transaksi Baru, 2. Cari Transaksi & Update Status, 3. Rekapitulasi, 4. Keluar)
    INPUT pilihan
    IF pilihan == 1 THEN CALL CatatTransaksiBaru
    ELSE IF pilihan == 2 THEN CALL CariTransaksi
    ELSE IF pilihan == 3 THEN CALL Rekapitulasi
  UNTIL pilihan == 4
END

PROCEDURE CatatTransaksiBaru
  INPUT nama, no_hp
  IF nama == "" OR no_hp == "" THEN
    PRINT "Data belum lengkap, transaksi tidak dapat disimpan"
    RETURN
  ENDIF
  Tampilkan & pilih paket (Express / Komplit / Cuci Saja / Setrika Saja)
  IF pilihan paket tidak valid THEN
    PRINT "Paket tidak valid, transaksi dibatalkan"
    RETURN
  ENDIF
  IF ada selimut/sprei (y/n) THEN
    INPUT jumlah kecil & besar
  ENDIF
  INPUT berat pakaian (kg)
  Hitung otomatis biaya paket + biaya satuan -> total_tagihan
  PRINT total_tagihan
  INPUT pembayaran
  IF pembayaran >= total_tagihan THEN
    status = "Lunas"
  ELSE
    status = "Belum Lunas"
  ENDIF
  Simpan data ke file CSV transaksi
  PRINT nota
END PROCEDURE
```



### **CHECKLIST REFLEKSI & PENGESAHAN WS07**

- Arsitektur 4 lapisan SI telah terdefinisi konsisten.
- Tabel IPO mencakup kriteria _Storage_ dan _Control_ (penanganan eror).
- Flowchart menggambarkan logika percabangan (_IF-ELSE_) dan perulangan (_Loops_) tanpa _infinite loop_.
- Pseudocode terstruktur dengan rapi dan independen terhadap bahasa pemrograman.
- Form **TPL-07 (AI Usage Disclosure & Verification Note)** telah dilampirkan.

**Tanggal Pengesahan**: ________________  
**Tanda Tangan Phase Lead 4 (Design)**: ________________  
**Tanda Tangan Dosen Pembimbing / Coach**: ________________
