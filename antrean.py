"""Tahap 4: antrean laporan masuk dengan tiga Queue (Tinggi, Sedang, Rendah).
antrean.py boleh memanggil tiket, riwayat, dan undo; tidak sebaliknya."""
from collections import deque

import tiket
from riwayat import catat_riwayat
from undo import kosongkan_undo


class Queue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        return self._data.popleft() if self._data else None

    def front(self):
        return self._data[0] if self._data else None

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):
        return list(self._data)


antrean_laporan = {"Tinggi": Queue(), "Sedang": Queue(), "Rendah": Queue()}
_no_laporan_terakhir = 0


def prioritas_berikutnya():
    """Prioritas antrean yang dilayani berikutnya, atau None jika semua kosong."""
    for p in ("Tinggi", "Sedang", "Rendah"):
        if not antrean_laporan[p].is_empty():
            return p
    return None


def laporkan_masalah():  # Q2
    global _no_laporan_terakhir
    nama = input("Nama pelapor: ").strip()
    jenis_in = input("Jenis masalah (Hardware/Software/Jaringan/Lainnya): ")
    deskripsi = input("Deskripsi: ").strip()
    prio_in = input("Prioritas (Rendah/Sedang/Tinggi): ")
    if not nama:
        print("Nama pelapor tidak boleh kosong.")
        return
    jenis = tiket.valid_jenis(jenis_in)
    if jenis is None:
        print("Jenis masalah hanya boleh diisi Hardware, Software, Jaringan, atau Lainnya.")
        return
    if not deskripsi:
        print("Deskripsi tidak boleh kosong.")
        return
    prioritas = tiket.valid_prioritas(prio_in)
    if prioritas is None:
        print("Prioritas hanya boleh diisi Rendah, Sedang, atau Tinggi.")
        return
    _no_laporan_terakhir += 1
    antrean_laporan[prioritas].enqueue({
        "no_laporan": _no_laporan_terakhir, "nama_pelapor": nama,
        "jenis_masalah": jenis, "deskripsi": deskripsi, "prioritas": prioritas})
    posisi = antrean_laporan[prioritas].size()
    print(f"Laporan dari {nama} masuk antrean (no. laporan {_no_laporan_terakhir}, "
          f"prioritas {prioritas}, posisi {posisi} di antrean {prioritas}).")


def catat_laporan_berikutnya():  # Q3 (+ Q4)
    p = prioritas_berikutnya()
    if p is None:
        print("Tidak ada laporan dalam antrean.")
        return
    lap = antrean_laporan[p].front()  # hanya dilihat, belum dikeluarkan
    print(f"Laporan berikutnya: no. {lap['no_laporan']} | {lap['nama_pelapor']} | "
          f"{lap['jenis_masalah']} | {lap['prioritas']} | {lap['deskripsi']}")
    while True:
        pilih = input("y (catat sebagai tiket), t (laporan dibatalkan), n (kembali): ").strip().lower()
        if pilih in ("y", "t", "n"):
            break
        print("Pilihan hanya y, t, atau n.")
    if pilih == "n":
        print(f"Proses dibatalkan. Laporan dari {lap['nama_pelapor']} tetap menjadi yang berikutnya.")
        return
    if pilih == "t":
        antrean_laporan[p].dequeue()
        print(f"Laporan dari {lap['nama_pelapor']} dikeluarkan dari antrean (dibatalkan).")
        return
    # pilihan y: validasi kode SEBELUM dequeue()
    while True:
        kode = input('Kode tiket baru (atau "batal"): ').strip()
        if kode.lower() == "batal":
            print("Proses dibatalkan. Tidak ada yang berubah.")
            return
        if not kode:
            print("Kode tiket tidak boleh kosong.")
        elif tiket.kode_dipakai(kode):
            print(f"Kode {kode} sudah dipakai. Masukkan kode lain.")
        else:
            break
    antrean_laporan[p].dequeue()
    t = tiket.tambah_inti(kode, lap["nama_pelapor"], lap["jenis_masalah"],
                          lap["deskripsi"], lap["prioritas"])
    catat_riwayat("TAMBAH_ANTREAN", kode, t["nama_pelapor"], "-", tiket.ringkasan(t))  # Q4
    kosongkan_undo()                                                # Q4
    print(f"Laporan dari {lap['nama_pelapor']} dicatat sebagai tiket {kode} berstatus Menunggu.")


def lihat_antrean_laporan():  # Q5
    p_next = prioritas_berikutnya()
    if p_next is None:
        print("Belum ada laporan dalam antrean.")
        return
    for p in ("Tinggi", "Sedang", "Rendah"):
        q = antrean_laporan[p]
        if q.is_empty():
            continue
        print(f"\nAntrean prioritas {p} ({q.size()} laporan)")
        print(f"{'Posisi':<8}{'No. Laporan':<13}{'Nama Pelapor':<18}{'Jenis Masalah':<14}")
        for i, lap in enumerate(q.to_list(), 1):
            print(f"{i:<8}{lap['no_laporan']:<13}{lap['nama_pelapor']:<18}{lap['jenis_masalah']:<14}")
    lap = antrean_laporan[p_next].front()
    print(f"\nBerikutnya: no. laporan {lap['no_laporan']} dari {lap['nama_pelapor']} "
          f"(prioritas {lap['prioritas']}).")
