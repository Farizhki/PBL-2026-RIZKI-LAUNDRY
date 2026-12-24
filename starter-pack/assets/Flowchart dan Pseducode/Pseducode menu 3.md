============================================================
MENU 3: REKAPITULASI
============================================================
PROCEDURE Menu3_Rekapitulasi
    selesai <- FALSE
    WHILE NOT selesai DO
        INPUT jenis            // 1 = Bulanan, 2 = Mingguan
 
        IF jenis = Bulanan THEN
            INPUT bulan        // YYYY-MM
            IF valid THEN
                PRINT rekap bulan yang diinput
                selesai <- TRUE
            ELSE
                PRINT "Tidak ada transaksi pada bulan ini"
            END IF
        ELSE
            INPUT bulan        // YYYY-MM
            PRINT daftar minggu pada bulan tersebut
            INPUT minggu
            IF valid THEN
                PRINT rekap minggu yang diinput
                selesai <- TRUE
            ELSE
                PRINT "Tidak ada transaksi pada minggu di bulan ini"
            END IF
        END IF
    END WHILE
    RETURN
END PROCEDURE
 