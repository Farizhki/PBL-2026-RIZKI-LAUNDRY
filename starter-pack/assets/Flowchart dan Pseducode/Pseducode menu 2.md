============================================================
MENU 2: CARI & UPDATE STATUS
============================================================
PROCEDURE Menu2_CariTransaksi
    REPEAT
        INPUT bulan            // format YYYY-MM
        WHILE format bulan salah DO
            PRINT "Format bulan salah"
            INPUT bulan
        END WHILE
 
        INPUT kata_kunci       // nama atau nomor telepon
        hasil <- cari kata_kunci pada bulan tersebut
 
        IF hasil kosong THEN
            PRINT "Transaksi tidak ditemukan"
        ELSE
            PRINT tabel hasil
            INPUT id           // 0 = tidak update
 
            IF id != 0 THEN
                IF id tidak ada di hasil THEN
                    PRINT "ID tidak ada di hasil pencarian"
                ELSE
                    PRINT detail transaksi
                    IF status = "Lunas" THEN
                        PRINT "Transaksi ini sudah lunas"
                    ELSE
                        PRINT sisa
                        INPUT nominal      // 0 = batal
                        IF nominal != 0 THEN
                            IF nominal >= sisa THEN
                                dibayar <- total
                                status <- "Lunas"
                                SIMPAN ke Nota.csv
                                PRINT "Lunas" dan kembalian
                            ELSE
                                PRINT "Uang kurang. Status tidak diubah"
                            END IF
                        END IF
                    END IF
                END IF
            END IF
        END IF
 
        INPUT keluar           // y/n
    UNTIL keluar = "y"
    RETURN
END PROCEDURE
 