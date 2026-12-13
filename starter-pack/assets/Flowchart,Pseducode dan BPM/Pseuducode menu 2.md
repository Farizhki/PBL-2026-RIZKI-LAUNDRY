PROSEDUR CariTransaksi:

    ULANGI:
        Minta input nama atau nomor HP pelanggan
        Cari transaksi yang cocok
        JIKA tidak ditemukan MAKA
            Tampilkan "Data tidak ditemukan"
            (kembali meminta input nama/no HP)
    SAMPAI transaksi ditemukan

    Tampilkan data transaksi

    JIKA status sudah "Lunas" MAKA
        Kembali ke menu utama
    JIKA TIDAK (belum lunas)
        Minta input nominal pembayaran
        JIKA nominal pembayaran >= total tagihan MAKA
            Ubah status pembayaran menjadi "Lunas"
        JIKA TIDAK
            Tampilkan "Nominal pembayaran kurang, status tetap Belum Lunas"
        Kembali ke menu utama