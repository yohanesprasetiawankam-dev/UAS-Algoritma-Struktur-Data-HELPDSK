"""Tahap 3: Stack untuk Undo."""


class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        return self._data.pop() if self._data else None

    def peek(self):
        return self._data[-1] if self._data else None

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def clear(self):
        """Dipakai Tahap 4: pop() berulang sampai kosong."""
        while not self.is_empty():
            self.pop()


stack_undo = Stack()


def rekam_undo(aksi, kode, data_pulih, posisi=None):  # U2
    entri = {"aksi": aksi, "kode_tiket": kode, "data_pulih": data_pulih}
    if posisi is not None:
        entri["posisi"] = posisi
    stack_undo.push(entri)


def kosongkan_undo():
    stack_undo.clear()


def lihat_aksi_terakhir():  # U5
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    e = stack_undo.peek()
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    if e["aksi"] == "UBAH_STATUS":
        print(f"Aksi terakhir: UBAH_STATUS tiket {e['kode_tiket']} (status lama: {e['data_pulih']})")
    elif e["aksi"] == "HAPUS":
        print(f"Aksi terakhir: HAPUS tiket {e['kode_tiket']} (posisi semula: {e['posisi']})")
    else:
        print(f"Aksi terakhir: TAMBAH tiket {e['kode_tiket']}")


def undo_terakhir():  # U3 (+ U4)
    import tiket  # impor di dalam fungsi: menghindari import melingkar
    from riwayat import catat_riwayat
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
    e = stack_undo.pop()
    kode, aksi = e["kode_tiket"], e["aksi"]
    if aksi == "TAMBAH":
        t, _ = tiket.hapus_inti(kode)
        catat_riwayat("UNDO", kode, t["nama_pelapor"], tiket.ringkasan(t), "-", aksi)
        print(f"Undo berhasil: pencatatan tiket {kode} dari {t['nama_pelapor']} dibatalkan.")
    elif aksi == "UBAH_STATUS":
        t = tiket.cari_inti(kode)
        sekarang = t["status"]
        tiket.ubah_status_inti(kode, e["data_pulih"])
        catat_riwayat("UNDO", kode, t["nama_pelapor"], sekarang, e["data_pulih"], aksi)
        print(f"Undo berhasil: status tiket {kode} dikembalikan dari {sekarang} menjadi {e['data_pulih']}.")
    elif aksi == "HAPUS":
        t = e["data_pulih"]
        tiket.sisip_inti(e["posisi"], t)
        catat_riwayat("UNDO", kode, t["nama_pelapor"], "-", tiket.ringkasan(t), aksi)
        print(f"Undo berhasil: tiket {kode} dari {t['nama_pelapor']} dikembalikan ke sistem.")
