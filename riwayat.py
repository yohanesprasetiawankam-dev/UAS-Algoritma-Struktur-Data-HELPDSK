"""Tahap 2: riwayat aksi memakai Doubly Linked List dengan pointer tail.
Rantai node dibuat sendiri; satu node menyimpan satu dictionary catatan."""
from datetime import datetime


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DaftarRiwayat:
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0
        self._no_terakhir = 0

    def insert_akhir(self, data):
        """Menambah node di akhir lewat tail: O(1)."""
        self._no_terakhir += 1
        data["no_urut"] = self._no_terakhir
        node = Node(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.jumlah += 1


riwayat = DaftarRiwayat()


def catat_riwayat(aksi, kode, nama, nilai_lama="-", nilai_baru="-", aksi_dibatalkan="-"):
    riwayat.insert_akhir({
        "aksi": aksi, "kode_tiket": kode, "nama_pelapor": nama,
        "nilai_lama": nilai_lama, "nilai_baru": nilai_baru,
        "aksi_dibatalkan": aksi_dibatalkan,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})


def _judul():
    print(f"{'No':<4}{'Waktu':<21}{'Aksi':<22}{'Kode':<9}{'Pelapor':<14}{'Lama':<20}{'Baru':<20}")


def _baris(d):
    aksi = d["aksi"] if d["aksi"] != "UNDO" else f"UNDO ({d['aksi_dibatalkan']})"
    print(f"{d['no_urut']:<4}{d['waktu']:<21}{aksi:<22}{d['kode_tiket']:<9}"
          f"{d['nama_pelapor']:<14}{d['nilai_lama']:<20}{d['nilai_baru']:<20}")


def tampil_semua_riwayat():  # R2: traversal dari head
    if riwayat.head is None:
        print("Belum ada riwayat.")
        return
    _judul()
    n_tambah = n_ubah = n_hapus = n_undo = n_antre = 0
    cur = riwayat.head
    while cur:
        _baris(cur.data)
        a = cur.data["aksi"]
        n_tambah += a == "TAMBAH"
        n_ubah += a == "UBAH_STATUS"
        n_hapus += a == "HAPUS"
        n_undo += a == "UNDO"
        n_antre += a == "TAMBAH_ANTREAN"
        cur = cur.next
    print(f"Ringkasan: TAMBAH {n_tambah} | UBAH_STATUS {n_ubah} | HAPUS {n_hapus} | "
          f"UNDO {n_undo} | TAMBAH_ANTREAN {n_antre} | Total {riwayat.jumlah}")


def tampil_riwayat_tiket():  # R3: exact match
    kode = input("Kode tiket: ").strip()
    if not kode:
        print("Kode tiket tidak boleh kosong.")
        return
    ditemukan = 0
    cur = riwayat.head
    while cur:
        if cur.data["kode_tiket"] == kode:
            if ditemukan == 0:
                _judul()
            _baris(cur.data)
            ditemukan += 1
        cur = cur.next
    if ditemukan == 0:
        print(f"Tidak ada riwayat untuk tiket dengan kode '{kode}'.")
    else:
        print(f"Menampilkan {ditemukan} riwayat untuk tiket {kode}.")


def tampil_riwayat_terbaru():  # R4: mundur dari tail lewat prev
    s = input("Jumlah catatan (N): ").strip()
    if not s.isdigit() or int(s) < 1:
        print("N harus berupa angka bulat lebih dari 0.")
        return
    if riwayat.tail is None:
        print("Belum ada riwayat.")
        return
    n = int(s)
    tampil = 0
    cur = riwayat.tail
    _judul()
    while cur and tampil < n:
        _baris(cur.data)
        tampil += 1
        cur = cur.prev
    print(f"Menampilkan {tampil} riwayat terbaru.")
