PROSEDUR Rekapitulasi:

    ULANGI:
        Minta pengguna memilih jenis rekap:
            1. Bulanan
            2. Mingguan

        JIKA pilihan = Bulanan MAKA
            Minta input bulan (format YYYY-MM)
            JIKA ada transaksi pada bulan tersebut MAKA
                Tampilkan rekap bulan yang diinput
                Kembali ke menu utama
                SELESAI
            JIKA TIDAK
                Tampilkan "Tidak ada transaksi pada bulan ini"
                (kembali ke pilihan jenis rekap)

        JIKA pilihan = Mingguan MAKA
            Minta input bulan (format YYYY-MM)
            Tampilkan daftar minggu pada bulan yang diinput
            Minta pengguna memilih minggu
            JIKA ada transaksi pada minggu tersebut MAKA
                Tampilkan rekap minggu yang diinput
                Kembali ke menu utama
                SELESAI
            JIKA TIDAK
                Tampilkan "Tidak ada transaksi pada minggu di bulan ini"
                (kembali ke pilihan jenis rekap)