============================================================
MENU UTAMA
============================================================
START
    IF tabel Nota kosong THEN
        isi data contoh
    END IF

    REPEAT
        PRINT "[1] Catat Transaksi Baru"
        PRINT "[2] Cari & Update Status"
        PRINT "[3] Rekapitulasi"
        PRINT "[0] Keluar"
        INPUT pilihan

        IF pilihan = 1 THEN
            CALL Menu1_CatatTransaksi
        ELSE IF pilihan = 2 THEN
            CALL Menu2_CariUpdate
        ELSE IF pilihan = 3 THEN
            CALL Menu3_Rekapitulasi
        ELSE IF pilihan != 0 THEN
            PRINT "Pilihan tidak valid"
        END IF
    UNTIL pilihan = 0
    PRINT "Terima kasih. Program selesai"
END

Catatan: di Menu 1-3, mengetik "x" pada input (kecuali y/n)
membatalkan proses dan kembali ke menu utama.