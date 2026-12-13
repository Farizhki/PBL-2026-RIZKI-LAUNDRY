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
| **3\. Application Layer** _(Modul Program)_      | Modul Input Pesanan & Hitung Otomatis, Modul Pencarian Transaksi, dan Modul Update Status Pembayaran. | Modul Utama: Antarmuka berbasis Python/Spreadsheet GUI sederhana untuk memvalidasi input, menghitung tagihan, dan mengubah status bayar.Login, Input Transaksi, Hitung Total/Diskon, & Rekap. |                           |
| **4\. Infrastructure Layer** _(Perangkat Fisik)_ | Hardware: Laptop/PC Kasir / Tablet Android; Connectivity: Internet Wi-Fi/4G; OS: Windows/Android. | Hardware: Menggunakan perangkat laptop/tablet kasir toko yang terhubung ke koneksi internet lokal untuk sinkronisasi lembar data.   |

#### **3\. SPESIFIKASI IPO (INPUT - PROCESSING - OUTPUT - STORAGE - CONTROL)**

##### **Fitur Fungsional Utama 1: Pencatatan Transaksi Pesanan & Kalkulasi Biaya Otomatis**

- **Input**: Nama pelanggan, nomor telepon, jenis paket layanan (express, komplit, cuci saja, setrika saja, atau satuan sprei/selimut), berat pakaian (kg) atau jumlah satuan (pcs), dan status pembayaran (lunas atau belum lunas).
- **Processing**: Memvalidasi data input, mengalikan berat atau jumlah satuan dengan tarif paket yang dipilih, menghitung total harga tagihan secara otomatis, dan mencatat waktu transaksi.
- **Output**: Tampilan rincian tagihan transaksi pesanan di layar konsol dan pesan konfirmasi bahwa data transaksi berhasil disimpan.
- **Storage**: Berkas data transaksi terstruktur (file JSON lokal).
- **Control (Error Handling)**: Validasi data wajib (nama tidak boleh kosong, berat/jumlah harus berupa angka > 0); jika input tidak valid sistem akan menampilkan input tidak valid, Transaksi tidak dapat disimpan.
##### **Fitur Fungsional Utama 2: Pencarian Data Transaksi & Pembaruan Status Pembayaran**

- **Input**: Kata kunci pencarian (Nama pelanggan atau Nomor telepon).
- **Processing**: Menelusuri berkas data transaksi berdasarkan nama atau nomor telepon yang cocok, menampilkan informasi transaksi yang ditemukan, dan memperbarui kolom status pembayaran.
- **Output**: Tampilan rincian transaksi pesanan pelanggan (nama, tanggal, paket, berat, total harga, status pembayaran) dan pesan konfirmasi pembaruan status berhasil.
- **Storage**: Memperbarui status pembayaran pada baris data transaksi terkait di berkas data (file JSON lokal).
- **Control (Error Handling)**: Jika nama atau nomor telepon tidak ditemukan di data, sistem menampilkan pesan bahwa data tidak ditemukan tanpa menyebabkan program terhenti (crash).

#### **4\. DIAGRAM ALIR (FLOWCHART) LOGIKA PROGRAM**

[[Flowchart](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Flowchart.drawio.png)]
[[Pseuducode](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/8d3b36ef5b20ccf7e68ceef11c4f42ce40fd27ad/starter-pack/assets/Flowchart%2CPseducode%20dan%20BPM/Pseuducode.md)]



#### **5\. PSEUDOCODE TERSTRUKTUR (INDEPENDEN TEKNOLOGI)**

Tuliskan kode semu terstruktur (_pseudocode_) untuk modul logika utama solusi Anda:

ALGORITMA KasirLaundry

```text
PROGRAM KasirLaundry
START
  REPEAT
    Tampilkan menu (1. Input Transaksi, 2. Cari & Update Status, 3. Rekapitulasi, 0. Keluar)
    INPUT pilihan
    IF pilihan == 1 THEN CALL Proses_Menu_1
    ELSE IF pilihan == 2 THEN CALL Proses_Menu_2
    ELSE IF pilihan == 3 THEN CALL Proses_Menu_3
  UNTIL pilihan == 0
END

PROCEDURE Proses_Menu_1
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
  Simpan data ke file JSON transaksi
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
