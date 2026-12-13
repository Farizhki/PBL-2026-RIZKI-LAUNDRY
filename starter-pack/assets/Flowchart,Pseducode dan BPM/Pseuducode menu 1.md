PROSEDUR CatatTransaksiBaru:

    // --- Langkah 1: Input nama & nomor HP pelanggan ---
    ULANGI:
        Minta input nama pelanggan dan nomor HP
        JIKA nama kosong ATAU nomor HP kosong MAKA
            Tampilkan "Data belum lengkap, transaksi tidak dapat disimpan"
            (kembali meminta input nama dan nomor HP)
    SAMPAI nama dan nomor HP tidak kosong

    // --- Langkah 2: Pilih paket ---
    ULANGI:
        Tampilkan nama pelanggan dan daftar paket
        Minta pengguna memilih jenis paket
        JIKA pilihan paket tidak valid MAKA
            Tampilkan "Paket tidak valid"
            (kembali menampilkan daftar paket)
    SAMPAI pilihan paket valid

    // --- Langkah 3: Cek selimut ---
    Tanya "Ada selimut? (y/n)"

    JIKA jawaban = YA MAKA
        Minta input jumlah selimut kecil dan besar
        Minta input jumlah selimut
        Minta input berat pakaian (kg)
    JIKA TIDAK
        Minta input berat pakaian (kg)

    // --- Langkah 4: Hitung tagihan ---
    Hitung otomatis biaya paket dan biaya berat
    Hitung total tagihan
    Tampilkan total tagihan

    // --- Langkah 5: Pembayaran ---
    Minta input nominal pembayaran

    JIKA dibayar >= total tagihan MAKA
        status = "Lunas"
        kembalian = dibayar - total tagihan
        (jika dibayar pas, kembalian = 0)
    JIKA TIDAK
        status = "Belum lunas"

    // --- Langkah 6: Simpan dan cetak ---
    Simpan data ke transaksi
    Cetak nota
    Kembali ke menu utama