# **WORKBOOK: LEMBAR KERJA MAHASISWA (WS08)**

## **Peer Critique I & Design Revision / Decision Log**

---

### **INFORMASI UTAMA**

* **Mata Kuliah**: Konsep Sistem Informasi (KSI)
* **Kerangka Kerja**: Project-Based Learning (PBL) Level 1
* **Learning Moment**: Fase 4: Design (Minggu 6–7)
* **Sub-CPMK / SFIA**: S-03.1 (Intermediate) | SFIA CSMG L2 (Communication & Peer Assessment)
* **Keterkaitan Deliverable**: Sumber utama penyusunan Decision Log (TPL-08) dan Deliverable D2 Final (TPL-02)
* **Phase Lead**: Farizhki (Phase Lead 4 — Design)

---

### **RUANG KERJA TIM (WORKSPACE)**

#### **1. IDENTIFIKASI KELOMPOK & REVIEWER**

* **Nama Tim Penyaji**: Kelompok Tulip (Rizky Laundry)
* **Nama Tim Penguji (Reviewer)**: Syncore Team
* **Tanggal Sesi Critique I**: 12 Desember 2026

#### **2. MATRIKS EVALUASI SAKSI CRITIQUE I (PENGUJI SEJAWAT)**

Petunjuk untuk Tim Penguji: Berikan skor (1-5) dan catatan konstruktif berdasarkan protokol Be Kind, Be Specific, Be Helpful.

| Aspek Evaluasi | Skor (1-5) | Catatan Kritis Penilai (Be Specific & Be Helpful) |
| --- | :---: | --- |
| 1. Kejelasan Problem Framing & Boundaries | 5 | Batasan masalah jelas, fokus pada pencatatan transaksi laundry, kalkulasi biaya otomatis, dan pencarian status pembayaran. |
| 2. Konsistensi Arsitektur 4 Lapisan SI | 5 | Pemetaan 4 lapisan SI sudah runtut dan sesuai alur operasional kasir laundry. |
| 3. Kelengkapan IPO & Error Handling | 4 | Spesifikasi IPO sudah lengkap, namun perlu perhatian pada kasus pencarian jika ada lebih dari satu transaksi dengan nama pelanggan yang sama. |
| 4. Kebenaran Logika Flowchart & Pseudocode | 4 | Alur logika pencatatan dan pencarian transaksi mudah dipahami, meski penanganan hasil pencarian ganda belum dirinci. |
| 5. Kelayakan Operasional untuk Mitra | 5 | Solusi praktis dan mempercepat pencarian data pelanggan (< 10 detik). |

#### **3. REKAPITULASI CATATAN UMPAN BALIK CRITIQUE I**

Petunjuk untuk Tim Penyaji: Catat seluruh masukan sticky notes dari tim penilai dan dosen pembimbing.

```text
[ KELOMPOK ISU CRITIQUE I ]
1. Masukan Arsitektur & Infrastruktur:
   - Tidak ada catatan tambahan.
2. Masukan Logika Flowchart & Error Handling:
   - Pada fitur pencarian transaksi berdasarkan nama pelanggan (Proses_Menu_2), belum ada mekanisme untuk memilih nota yang tepat jika terdapat pelanggan dengan nama sama atau satu pelanggan memiliki lebih dari satu pesanan aktif.
3. Masukan Kelayakan Operasional Mitra:
   - Tidak ada catatan tambahan.
```

#### **4. MATRIKS DECISION LOG REVISI DESAIN (SINKRON DENGAN TPL-08)**

Saring umpan balik di atas menggunakan 3 Dimensi Kelayakan O'Brien (Operasional, Teknis, Ekonomi):

| ID Masukan | Catatan Umpan Balik Diterima | Status (Diterima / Ditolak) | Alasan Pertimbangan Kelayakan (O'Brien) | Rencana Tindak Lanjut Revisi |
| :---: | :--- | :---: | :--- | :--- |
| **CR-01** | Pada fitur pencarian transaksi berdasarkan nama pelanggan (`Proses_Menu_2`), tambahkan mekanisme untuk memilih nota yang tepat jika terdapat nama sama atau beberapa pesanan aktif. | **DITERIMA** | **Teknis & Operasional**: Layak diterapkan karena kasus nama pelanggan yang sama maupun pesanan ganda kerap terjadi dalam operasional laundry. Secara teknis, fitur ini dapat diimplementasikan secara langsung dengan memanfaatkan ID transaksi unik otomatis dan tampilan tabel daftar hasil, serta tidak menambah biaya maupun waktu pengerjaan secara signifikan. | Memperbarui alur pencarian transaksi pada rancangan sistem serta menerapkan tampilan tabel hasil pencarian, pemilihan ID transaksi, dan validasinya pada fitur pencarian.

---

### **CHECKLIST REFLEKSI & PENGESAHAN WS08**

* [x] Seluruh masukan Critique I telah tercatat dengan rapi.
* [x] Keputusan DITERIMA/DITOLAK didasarkan pada analisis kelayakan terukur.
* [x] Berkas TPL-08 (Decision Log) telah diperbarui berdasarkan hasil WS08.
* [x] Diagram flowchart dan pseudocode pada D2 (TPL-02) telah direvisi.
* [x] Tim penilai memberikan rating profesional pada TPL-09 (Meeting & Assessment Log).


- Tanggal Pengesahan: 13 Desember 2026
- Tanda Tangan Phase Lead 4 (Design): Farizhki [Tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20Farizkhi.jpeg)
- mTanda Tangan Dosen Pembimbing / Coach: Muhammad Ibnu Zappriliannur Syadin [Tanda tangan](https://github.com/Farizhki/PBL-2026-RIZKI-LAUNDRY/blob/main/starter-pack/assets/tanda_tangan/Tanda%20tangan%20mentor.jpeg)
