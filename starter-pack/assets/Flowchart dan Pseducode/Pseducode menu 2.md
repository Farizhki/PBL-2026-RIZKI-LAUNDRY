============================================================
MENU 2: CARI & UPDATE STATUS   (x = kembali ke menu)
============================================================
PROCEDURE Menu2_CariUpdate
    REPEAT
        CALL CariDanUpdate
        INPUT keluar           // y/n
    UNTIL keluar = "y"
END PROCEDURE

PROCEDURE CariDanUpdate
    REPEAT
        REPEAT
            INPUT bulan        // YYYY-MM
        UNTIL format bulan benar
        INPUT kata_kunci       // nama atau nomor telepon
        hasil <- cari kata_kunci pada bulan tersebut
        IF hasil kosong THEN PRINT "Transaksi tidak ditemukan"
    UNTIL hasil tidak kosong

    PRINT tabel hasil
    REPEAT
        INPUT id               // angka >= 1
        IF id tidak ada di hasil THEN PRINT "ID tidak ada di hasil pencarian"
    UNTIL id ada di hasil

    PRINT detail transaksi
    IF status = "Lunas" THEN
        PRINT "Transaksi ini sudah lunas"
        RETURN
    END IF

    sisa <- total - dibayar
    PRINT sisa
    REPEAT
        INPUT nominal
        IF nominal < sisa THEN PRINT "Uang kurang"
    UNTIL nominal >= sisa

    dibayar <- total
    status <- "Lunas"
    SIMPAN perubahan ke Nota.csv
    PRINT "Status menjadi Lunas"
    PRINT nominal - sisa       // kembalian
END PROCEDURE