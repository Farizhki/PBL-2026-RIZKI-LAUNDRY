============================================================
MENU 1: CATAT TRANSAKSI BARU
============================================================
PROCEDURE Menu1_CatatTransaksi
    INPUT nama
    INPUT telepon
 
    IF nama kosong OR telepon kosong THEN
        PRINT "Data belum lengkap. Transaksi tidak disimpan"
        RETURN
    END IF
 
    IF telepon bukan 8-15 digit angka THEN
        PRINT "Nomor telepon harus 8-15 digit angka"
        RETURN
    END IF
 
    PRINT daftar paket
    INPUT pilihan_paket
    WHILE pilihan_paket bukan 1 sampai 5 DO
        PRINT pesan pilihan salah
        INPUT pilihan_paket
    END WHILE
 
    IF paket = "Satuan" THEN
        berat <- 0
    ELSE
        INPUT berat
        WHILE NOT (0 < berat <= 100) DO
            PRINT pesan berat salah
            INPUT berat
        END WHILE
    END IF
 
    INPUT kecil                // sprei/selimut kecil, >= 0
    INPUT besar                // sprei/selimut sedang/besar, >= 0
 
    total <- berat * tarif_paket + kecil * 5000 + besar * 10000
    PRINT total
    INPUT uang                 // 0 = belum lunas
 
    IF uang >= total THEN
        dibayar <- total
        status <- "Lunas"
        PRINT nota
        PRINT kembalian
    ELSE
        status <- "Belum Lunas"
        PRINT nota
        PRINT sisa tagihan
    END IF
 
    PRINT "Transaksi tersimpan"
    RETURN
END PROCEDURE
 