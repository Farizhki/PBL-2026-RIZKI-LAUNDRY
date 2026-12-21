"""
MOD-01: Main Menu & Navigation (src/main.py)
Sistem Pencatatan dan Pencarian Transaksi Rizky Laundry
Kelompok Tulip (Kelas A) — PIC: M. Faris Ilham (2600016014)
"""

import os

# ============================================================
# INTEGRASI AMAN DENGAN MODUL TIM (MOD-02 s.d. MOD-05)
# ============================================================
# Otomatis terhubung jika file modul teman sudah ada di src/.
# Jika belum ada saat uji mandiri, bernilai None agar tidak crash.
try:
    import storage_module
except ImportError:
    storage_module = None

try:
    import transaksi_module
except ImportError:
    transaksi_module = None

try:
    import pencarian_module
except ImportError:
    pencarian_module = None

try:
    import rekap_module
except ImportError:
    rekap_module = None


# ============================================================
# FUNGSI TAMPILAN & UTILITAS
# ============================================================

def clear_screen():
    """Membersihkan layar terminal (Windows & Linux/Mac)."""
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_header(judul):
    """Menampilkan header yang rapi dan seragam."""
    print("\n" + "=" * 55)
    print(f"  {judul}")
    print("=" * 55)


def jeda_layar():
    """Menahan tampilan agar kasir sempat membaca hasil."""
    input("\nTekan [ENTER] untuk kembali ke Menu Utama...")


def tampilkan_menu():
    """Menampilkan daftar 4 menu utama Rizky Laundry."""
    tampilkan_header("SISTEM KASIR & TRANSAKSI RIZKY LAUNDRY")
    print("  1. Catat Transaksi Baru")
    print("  2. Cari Transaksi & Update Status Pembayaran")
    print("  3. Rekapitulasi Transaksi (Bulanan / Mingguan)")
    print("  4. Keluar")
    print("-" * 55)


def jalankan_inisialisasi():
    """Memastikan file transaksi.csv siap sebelum program dipakai (MOD-03)."""
    if storage_module is not None and hasattr(storage_module, "inisialisasi_csv"):
        storage_module.inisialisasi_csv()


# ============================================================
# PROGRAM UTAMA (LOOP NAVIGASI)
# ============================================================

def main():
    """Fungsi utama pengelola alur navigasi menu 1-4."""
    jalankan_inisialisasi()

    while True:
        clear_screen()
        tampilkan_menu()

        try:
            pilihan = input("Pilih menu (1-4): ").strip()
        except KeyboardInterrupt:
            print("\n\nProgram dihentikan oleh pengguna. Sampai jumpa!")
            break

        if pilihan == "1":
            tampilkan_header("MENU 1: CATAT TRANSAKSI BARU")
            if transaksi_module is not None and hasattr(transaksi_module, "catat_transaksi_baru"):
                transaksi_module.catat_transaksi_baru()
            else:
                print("[INFO] MOD-02 (transaksi_module.py) belum terhubung di folder src/.")
            jeda_layar()

        elif pilihan == "2":
            tampilkan_header("MENU 2: CARI & UPDATE STATUS PEMBAYARAN")
            if pencarian_module is not None and hasattr(pencarian_module, "cari_dan_update_status"):
                pencarian_module.cari_dan_update_status()
            else:
                print("[INFO] MOD-04 (pencarian_module.py) belum terhubung di folder src/.")
            jeda_layar()

        elif pilihan == "3":
            tampilkan_header("MENU 3: REKAPITULASI TRANSAKSI")
            if rekap_module is not None and hasattr(rekap_module, "tampilkan_rekapitulasi"):
                rekap_module.tampilkan_rekapitulasi()
            else:
                print("[INFO] MOD-05 (rekap_module.py) belum terhubung di folder src/.")
            jeda_layar()

        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan Sistem Rizky Laundry.")
            print("Menutup aplikasi...")
            break

        else:
            print("\n[PERINGATAN] Pilihan tidak valid! Masukkan angka 1 sampai 4.")
            jeda_layar()


if __name__ == "__main__":
    main()