"""Tahap 1: tiket di array (list) of dictionary. Modul ini tidak meng-import antrean.py."""
from riwayat import catat_riwayat
from undo import rekam_undo

daftar_tiket = []
JENIS = ["Hardware", "Software", "Jaringan", "Lainnya"]
PRIORITAS = ["Rendah", "Sedang", "Tinggi"]
STATUS = ["Menunggu", "Diproses", "Selesai"]


def valid_jenis(teks):
    t = teks.strip().capitalize()
    return t if t in JENIS else None


def valid_prioritas(teks):
    t = teks.strip().capitalize()
    return t if t in PRIORITAS else None


def ringkasan(t):
    return f"{t['jenis_masalah']}; {t['prioritas']}"


# ---- fungsi inti (tanpa riwayat dan tanpa undo), dipakai fitur, Undo, dan Tahap 4
def cari_inti(kode):
    for t in daftar_tiket:
        if t["kode_tiket"] == kode:
            return t
    return None


def kode_dipakai(kode):
    return cari_inti(kode) is not None


def tambah_inti(kode, nama, jenis, deskripsi, prioritas):
    t = {"kode_tiket": kode, "nama_pelapor": nama, "jenis_masalah": jenis,
         "deskripsi": deskripsi, "prioritas": prioritas, "status": "Menunggu"}
    daftar_tiket.append(t)
    return t


def ubah_status_inti(kode, status_baru):
    cari_inti(kode)["status"] = status_baru


def hapus_inti(kode):
    for i, t in enumerate(daftar_tiket):
        if t["kode_tiket"] == kode:
            return daftar_tiket.pop(i), i
    return None, -1


def sisip_inti(posisi, data):
    daftar_tiket.insert(posisi, data)


# ---- fitur
def tambah_tiket():  # F1
    kode = input("Kode tiket: ").strip()
    if not kode:
        print("Kode tiket tidak boleh kosong.")
        return
    if kode_dipakai(kode):
        print(f"Kode tiket '{kode}' sudah dipakai.")
        return
    nama = input("Nama pelapor: ").strip()
    jenis_in = input("Jenis masalah (Hardware/Software/Jaringan/Lainnya): ")
    deskripsi = input("Deskripsi: ").strip()
    prio_in = input("Prioritas (Rendah/Sedang/Tinggi): ")
    if not nama:
        print("Nama pelapor tidak boleh kosong.")
        return
    jenis = valid_jenis(jenis_in)
    if jenis is None:
        print("Jenis masalah hanya boleh diisi Hardware, Software, Jaringan, atau Lainnya.")
        return
    if not deskripsi:
        print("Deskripsi tidak boleh kosong.")
        return
    prioritas = valid_prioritas(prio_in)
    if prioritas is None:
        print("Prioritas hanya boleh diisi Rendah, Sedang, atau Tinggi.")
        return
    t = tambah_inti(kode, nama, jenis, deskripsi, prioritas)
    rekam_undo("TAMBAH", kode, "-")
    catat_riwayat("TAMBAH", kode, nama, "-", ringkasan(t))
    print(f"Tiket {kode} berhasil dicatat dengan status Menunggu.")


def tampil_semua():  # F2
    if not daftar_tiket:
        print("Belum ada tiket.")
        return
    print(f"{'Kode':<9}{'Pelapor':<16}{'Jenis':<10}{'Prioritas':<10}{'Status':<10}")
    for t in daftar_tiket:
        print(f"{t['kode_tiket']:<9}{t['nama_pelapor']:<16}{t['jenis_masalah']:<10}"
              f"{t['prioritas']:<10}{t['status']:<10}")


def cari_tiket():  # F3
    kode = input("Kode tiket: ").strip()
    t = cari_inti(kode)
    if t is None:
        print(f"Tiket dengan kode '{kode}' tidak ditemukan.")
    else:
        print(t)


def update_status():  # F4
    kode = input("Kode tiket: ").strip()
    t = cari_inti(kode)
    if t is None:
        print(f"Tiket dengan kode '{kode}' tidak ditemukan.")
        return
    i = STATUS.index(t["status"])
    if i == len(STATUS) - 1:
        print("Tiket sudah Selesai dan tidak bisa dimajukan lagi.")
        return
    lama, baru = t["status"], STATUS[i + 1]
    if input(f"Ubah status {kode} dari {lama} menjadi {baru}? (y/n): ").strip().lower() != "y":
        print("Perubahan status dibatalkan.")
        return
    rekam_undo("UBAH_STATUS", kode, lama)
    ubah_status_inti(kode, baru)
    catat_riwayat("UBAH_STATUS", kode, t["nama_pelapor"], lama, baru)
    print(f"Status tiket {kode} diubah dari {lama} menjadi {baru}.")


def filter_tiket():  # F5
    s = input("Status (Menunggu/Diproses/Selesai): ").strip().capitalize()
    if s not in STATUS:
        print("Status hanya boleh diisi Menunggu, Diproses, atau Selesai.")
        return
    hasil = [t for t in daftar_tiket if t["status"] == s]
    if not hasil:
        print(f"Tidak ada tiket berstatus {s}.")
        return
    for t in hasil:
        print(f"{t['kode_tiket']:<9}{t['nama_pelapor']:<16}{t['jenis_masalah']:<10}{t['prioritas']:<10}")


def hapus_tiket():  # F6
    kode = input("Kode tiket: ").strip()
    t = cari_inti(kode)
    if t is None:
        print(f"Tiket dengan kode '{kode}' tidak ditemukan.")
        return
    if t["status"] != "Selesai":
        print("Hanya tiket berstatus Selesai yang boleh dihapus.")
        return
    if input(f"Hapus tiket {kode}? (y/n): ").strip().lower() != "y":
        print("Penghapusan dibatalkan.")
        return
    salinan = dict(t)  # salinan sebelum dikeluarkan
    _, posisi = hapus_inti(kode)
    rekam_undo("HAPUS", kode, salinan, posisi)
    catat_riwayat("HAPUS", kode, salinan["nama_pelapor"], ringkasan(salinan), "-")
    print(f"Tiket {kode} dihapus.")
