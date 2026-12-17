"""Uji otomatis enam uji wajib Tahap 4 (jalankan: python uji_tahap4.py)."""
import builtins, io, contextlib
import tiket, antrean, riwayat, undo

def jalan(fungsi, *jawaban):
    it = iter(jawaban)
    asli = builtins.input
    builtins.input = lambda *_: next(it)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            fungsi()
    finally:
        builtins.input = asli
    return buf.getvalue()

def lapor(n, j, d, p): return jalan(antrean.laporkan_masalah, n, j, d, p)
Q = antrean.antrean_laporan
ukuran = lambda: {p: Q[p].size() for p in Q}

# (a)
for n, p in [("A","Rendah"),("B","Sedang"),("C","Tinggi"),("D","Tinggi"),("E","Sedang")]:
    lapor(n, "Hardware", "x", p)
urut = []
for i, k in enumerate(["T1","T2","T3","T4","T5"]):
    o = jalan(antrean.catat_laporan_berikutnya, "y", k)
    urut.append(o.split("dari ")[-1].split(" dicatat")[0])
assert urut == ["C","D","B","E","A"], urut
print("(a) LULUS", urut)

# (b)
lapor("F", "Software", "x", "Tinggi")
o = jalan(antrean.catat_laporan_berikutnya, "y", "T1", "batal")
assert "sudah dipakai" in o and Q["Tinggi"].size() == 1 and tiket.cari_inti("T1")
r0 = riwayat.riwayat.jumlah
jalan(antrean.catat_laporan_berikutnya, "y", "T6")
assert tiket.cari_inti("T6") and Q["Tinggi"].is_empty()
print("(b) LULUS")

# (c)
lapor("G", "Jaringan", "x", "Sedang"); lapor("H", "Jaringan", "x", "Sedang")
s, r = ukuran(), riwayat.riwayat.jumlah
jalan(antrean.catat_laporan_berikutnya, "n")
assert ukuran() == s and riwayat.riwayat.jumlah == r and Q["Sedang"].front()["nama_pelapor"] == "G"
nt, su = len(tiket.daftar_tiket), undo.stack_undo.size()
jalan(antrean.catat_laporan_berikutnya, "t")
assert Q["Sedang"].front()["nama_pelapor"] == "H" and len(tiket.daftar_tiket) == nt
assert riwayat.riwayat.jumlah == r and undo.stack_undo.size() == su
print("(c) LULUS")

# (d)
jalan(tiket.update_status, "T1", "y")
assert not undo.stack_undo.is_empty()
lapor("I", "Lainnya", "x", "Rendah")
jalan(undo.undo_terakhir)
assert tiket.cari_inti("T1")["status"] == "Menunggu"
jalan(tiket.update_status, "T1", "y")
jalan(antrean.catat_laporan_berikutnya, "y", "T7")
assert "Tidak ada aksi" in jalan(undo.undo_terakhir)
print("(d) LULUS")

# (e)
lapor("J", "Hardware", "x", "Tinggi")
jalan(antrean.catat_laporan_berikutnya, "y", "T8")
jalan(tiket.update_status, "T8", "y"); jalan(tiket.update_status, "T8", "y")
assert tiket.cari_inti("T8")["status"] == "Selesai"
pos = [t["kode_tiket"] for t in tiket.daftar_tiket].index("T8")
jalan(tiket.hapus_tiket, "T8", "y")
jalan(undo.undo_terakhir)
assert [t["kode_tiket"] for t in tiket.daftar_tiket].index("T8") == pos
print("(e) LULUS")

# (f)
while antrean.prioritas_berikutnya():
    Q[antrean.prioritas_berikutnya()].dequeue()
r = riwayat.riwayat.jumlah
assert "Tidak ada laporan" in jalan(antrean.catat_laporan_berikutnya)
assert "Belum ada laporan" in jalan(antrean.lihat_antrean_laporan)
assert riwayat.riwayat.jumlah == r
assert Q["Tinggi"].dequeue() is None and Q["Tinggi"].front() is None
print("(f) LULUS")
