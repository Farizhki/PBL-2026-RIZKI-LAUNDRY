============================================================
MENU 1: CATAT TRANSAKSI BARU   (x = kembali ke menu)
============================================================
PROCEDURE Menu1_CatatTransaksi
    REPEAT
        INPUT nama
        IF nama kosong THEN PRINT "Data belum lengkap. Nama wajib diisi"
    UNTIL nama tidak kosong

    REPEAT
        INPUT telepon
        IF telepon bukan 8-15 digit angka THEN
            PRINT "Nomor telepon harus 8-15 digit angka"
        END IF
    UNTIL telepon 8-15 digit angka

    PRINT daftar paket
    REPEAT
        INPUT pilihan_paket
    UNTIL pilihan_paket antara 1 sampai 5

    berat <- 0
    IF paket != "Satuan" THEN
        REPEAT
            INPUT berat
        UNTIL 0 < berat <= 100
    END IF

    REPEAT
        INPUT kecil            // bilangan bulat >= 0
        INPUT besar            // bilangan bulat >= 0
        total <- bulatkan(berat * tarif_paket + kecil * 5000 + besar * 10000)
        IF total = 0 THEN PRINT "Tidak ada cucian yang dihitung"
    UNTIL total > 0

    PRINT total
    INPUT uang                 // bilangan bulat >= 0, 0 = bayar nanti
    dibayar <- minimum(uang, total)
    kembalian <- uang - dibayar
    IF dibayar = total THEN
        status <- "Lunas"
    ELSE
        status <- "Belum Lunas"
    END IF

    SIMPAN transaksi ke Nota.csv
    PRINT nota
    IF kembalian > 0 THEN PRINT kembalian
    IF dibayar < total THEN PRINT total - dibayar
    PRINT "Transaksi tersimpan"
END PROCEDURE