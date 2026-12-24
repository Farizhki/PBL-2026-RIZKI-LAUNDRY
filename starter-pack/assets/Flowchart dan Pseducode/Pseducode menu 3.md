============================================================
MENU 3: REKAPITULASI   (x = kembali ke menu)
============================================================
PROCEDURE Menu3_Rekapitulasi
    REPEAT
        REPEAT
            INPUT bulan        // YYYY-MM
        UNTIL format bulan benar
        INPUT minggu           // 0 = satu bulan, 1-4 = mingguan

        // Minggu 1: tgl 1-7, 2: 8-14, 3: 15-21, 4: 22-akhir bulan
        data <- transaksi pada bulan (dan minggu) tersebut
        IF data kosong THEN PRINT "Tidak ada transaksi pada periode ini"
    UNTIL data tidak kosong

    lunas <- data berstatus "Lunas"
    belum <- data berstatus selain "Lunas"
    total_lunas <- jumlah total biaya pada lunas
    total_belum <- jumlah total biaya pada belum
    diterima <- jumlah dibayar pada data

    PRINT daftar transaksi
    PRINT jumlah transaksi
    PRINT total_lunas + total_belum
    PRINT jumlah dan total lunas
    PRINT jumlah dan total belum lunas
    PRINT diterima
    PRINT total_lunas + total_belum - diterima    // sisa piutang
END PROCEDURE