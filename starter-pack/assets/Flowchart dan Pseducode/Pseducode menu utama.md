============================================================
MENU UTAMA
============================================================
START
    REPEAT
        PRINT "1. Catat Transaksi Baru"
        PRINT "2. Cari Transaksi / Cek & Ubah Status Pembayaran"
        PRINT "3. Rekapitulasi Transaksi (Bulanan / Mingguan)"
        INPUT pilihan
 
        IF pilihan = 1 THEN
            CALL Menu1_CatatTransaksi
        ELSE IF pilihan = 2 THEN
            CALL Menu2_CariTransaksi
        ELSE IF pilihan = 3 THEN
            CALL Menu3_Rekapitulasi
        END IF
    UNTIL pilihan = 4          // 4 = Keluar
END
 