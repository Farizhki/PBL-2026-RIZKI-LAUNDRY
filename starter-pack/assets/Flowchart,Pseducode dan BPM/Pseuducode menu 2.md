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
        Ubah status pembayaran menjadi "Lunas"
        Kembali ke menu utama