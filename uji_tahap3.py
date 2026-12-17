"""Uji otomatis lima uji wajib Tahap 3 (jalankan: python uji_tahap3.py)."""
import builtins, io, contextlib
import tiket, undo, riwayat

def jalan(f, *jawab):
    it = iter(jawab); asli = builtins.input
    builtins.input = lambda *_: next(it)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            f()
    finally:
        builtins.input = asli
    return buf.getvalue()

def tambah(kode, nama="A"): return jalan(tiket.tambah_tiket, kode, nama, "Hardware", "x", "Sedang")
kodes = lambda: [t["kode_tiket"] for t in tiket.daftar_tiket]

# (a) LIFO
tambah("A1"); tambah("A2"); jalan(tiket.update_status, "A1", "y")
jalan(undo.undo_terakhir); jalan(undo.undo_terakhir); jalan(undo.undo_terakhir)
assert kodes() == [] and undo.stack_undo.is_empty(); print("(a) LULUS")

# (b) posisi
tambah("B1"); tambah("B2"); tambah("B3")
jalan(tiket.update_status, "B2", "y"); jalan(tiket.update_status, "B2", "y")
jalan(tiket.hapus_tiket, "B2", "y")
assert kodes() == ["B1", "B3"]
jalan(undo.undo_terakhir)
assert kodes() == ["B1", "B2", "B3"] and tiket.cari_inti("B2")["status"] == "Selesai"
print("(b) LULUS")

# (c) konsistensi kode
undo.stack_undo.clear()
tambah("X"); jalan(tiket.update_status, "X", "y"); jalan(tiket.update_status, "X", "y")
jalan(tiket.hapus_tiket, "X", "y"); tambah("X")
jalan(undo.undo_terakhir); jalan(undo.undo_terakhir)
assert kodes().count("X") == 1 and tiket.cari_inti("X")["status"] == "Selesai"
print("(c) LULUS")

# (d) stack kosong
undo.stack_undo.clear(); r = riwayat.riwayat.jumlah
assert "Tidak ada aksi" in jalan(undo.undo_terakhir)
assert "Tidak ada aksi" in jalan(undo.lihat_aksi_terakhir)
assert riwayat.riwayat.jumlah == r
print("(d) LULUS")

# (e) alur satu arah
tambah("E1"); jalan(tiket.update_status, "E1", "y"); jalan(undo.undo_terakhir)
assert tiket.cari_inti("E1")["status"] == "Menunggu"
assert "Hanya tiket berstatus Selesai" in jalan(tiket.hapus_tiket, "E1")
assert "Diproses" in jalan(tiket.update_status, "E1", "y")
print("(e) LULUS")
