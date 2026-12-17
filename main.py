import tiket, riwayat, undo, antrean

MENU = [
    ("1", "Tambah tiket (F1)", tiket.tambah_tiket),
    ("2", "Lihat semua tiket (F2)", tiket.tampil_semua),
    ("3", "Cari tiket (F3)", tiket.cari_tiket),
    ("4", "Update status tiket (F4)", tiket.update_status),
    ("5", "Filter tiket per status (F5)", tiket.filter_tiket),
    ("6", "Hapus tiket (F6)", tiket.hapus_tiket),
    ("7", "Lihat seluruh riwayat (R2)", riwayat.tampil_semua_riwayat),
    ("8", "Riwayat per tiket (R3)", riwayat.tampil_riwayat_tiket),
    ("9", "Riwayat terbaru (R4)", riwayat.tampil_riwayat_terbaru),
    ("10", "Undo aksi terakhir (U3)", undo.undo_terakhir),
    ("11", "Lihat aksi terakhir (U5)", undo.lihat_aksi_terakhir),
    ("12", "Laporkan masalah (Q2)", antrean.laporkan_masalah),
    ("13", "Catat laporan berikutnya menjadi tiket (Q3)", antrean.catat_laporan_berikutnya),
    ("14", "Lihat antrean laporan (Q5)", antrean.lihat_antrean_laporan),
    ("0", "Keluar", None),
]


def main():
    while True:
        print("\n=== SISTEM HELPDESK ===")
        for k, nama, _ in MENU:
            print(f"{k}. {nama}")
        pilih = input("Pilih menu: ").strip()
        aksi = {k: f for k, _, f in MENU}
        if pilih == "0":
            print("Sampai jumpa.")
            break
        if pilih in aksi:
            aksi[pilih]()
        else:
            print("Menu tidak valid.")


if __name__ == "__main__":
    main()
