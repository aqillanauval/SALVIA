"""ACCESS LAB: ruang belajar dengan lima stasiun, meja lencana di tengah, meja maket, dan ubin pemandu dari pintu. Seluruhnya rekaan.
bl.sh lab.py intip <nama…> | ekspor [contoh]"""
from perabot import *
import sys
bersih(); M = siapkan(); langit(kuat=1.3, matahari=3.6, arah=(.45, .85, -.55)); R = Ruang('lab'); T = R.titik; D, H = M['dinding'], 3.7
for n, w, k in (('ungu', '#6a4fa3', .5), ('ungumuda', '#b9a6dd', .6), ('toska', '#159087', .5), ('karet_ungu', '#7d68ad', .95), ('gabus', '#c99a63', .9), ('ubinpandu', '#f2c230', .7), ('hangat', '#ffd9a0', .6), ('bata', '#b9554c', .6)): M[n] = bahan(n, w, k)
for n, w in (('kainungu', '#6f5aa5'), ('kainhijau', '#5f9a72')): M[n] = bahan(n, w, .92, gambar='d_kain', ulang=.5)
# warna tiap stasiun: papan nama, karpet, dan lencananya sama
WARNA = {'luna': 'biru', 'mika': 'jingga', 'alex': 'toska', 'raka': 'hijau', 'sari': 'bata'}


def papan_nama(isi, siapa, c, rz, m, l=2.5):
    """Papan nama stasiun: dua baris huruf timbul di atas bilah berwarna."""
    with R.dorong(c, rz): R.kotak((0, -.03, 0), (l, .06, .46), M[m], b=.02); R.teks(isi, (0, -.062, -.02), .165, M['putih'], .016); R.teks(siapa, (0, -.062, -.165), .085, M['kuning'], .008)


def pandu(a, b, ujung=True):
    """Ubin pemandu: garis menerus, dan ubin bulat di ujung atau belokan."""
    a, b = Vector((*a, 0)), Vector((*b, 0)); d = (b - a).normalized(); L = (b - a).length; rz = math.atan2(d.y, d.x); n = max(1, round(L / .3))
    for i in range(n):
        p = a.lerp(b, (i + .5) / n); titik = ujung and i == n - 1
        with R.dorong((p.x, p.y, 0), rz):
            R.kotak((0, 0, .006), (L / n - .006, .30, .012), M['ubinpandu'], b=0, buang='-z')
            if titik: [R.tiang((x, y, .012), .017, .006, M['ubinpandu'], 8, b=.002) for x in (-.1, 0, .1) for y in (-.1, 0, .1)]
            else: [R.kotak((0, y, .015), (L / n * .86, .032, .007), M['ubinpandu'], b=.002, buang='-z') for y in (-.1, -.035, .035, .1)]


def susun():
    R.lapis = 'ruang'
    R.kotak((0, 6, -.1), (20.2, 12.2, .2), M['papan'], b=0, padat=True); R.kotak((0, 6, H + .1), (20.2, 12.2, .2), M['gipsum'], b=0)
    # selatan: pintu di x = 1,6 dan deret jendela; barat, utara, timur tertutup dengan bidang warna di belakang tiap stasiun
    a, b = (-10, 0), (10, 0); lb = [(.9, 3.6, 1.55, 3.0), (4.3, 7.0, 1.55, 3.0), (10.75, 12.45, 0, 2.6), (13.6, 16.0, .7, 2.9), (16.7, 19.1, .7, 2.9)]; dinding(R, a, b, 0, H, D, lb, plint=M['kayu'])
    for u in lb:
        if u[2] > 0: jendela(R, M, a, b, 0, *u, 3, rangka='kayumuda', padat=True); R.kotak(((u[0] + u[1]) / 2 - 10, .16, u[2] - .03), (u[1] - u[0] + .1, .26, .04), M['kayumuda'], b=.008)
    pintu(R, M, (1.6, 0, 0), 1.7, 2.52, PI, 'kayumuda', 1.5, True, kusen='kayumuda'); tanda(R, M, 'keluar', (1.6, .5, 2.95), .7, PI)
    dinding(R, (-10, 12), (-10, 0), 0, H, D, plint=M['kayu']); dinding(R, (10, 0), (10, 12), 0, H, D, [(1.2, 3.8, 2.0, 3.2), (4.6, 7.2, 2.0, 3.2), (8.0, 10.6, 2.0, 3.2)], plint=M['kayu']); dinding(R, (-10, 12), (10, 12), 0, H, D, plint=M['kayu'])
    for u in ((1.2, 3.8), (4.6, 7.2), (8.0, 10.6)): jendela(R, M, (10, 0), (10, 12), 0, *u, 2.0, 3.2, 3, rangka='kayumuda', padat=True)
    for x in (-5, 0, 5): R.kotak((x, 6, H - .11), (.18, 12, .22), M['kayu'], b=.015)
    for x in (-7.5, -2.5, 2.5, 7.5):
        for y in (2.2, 6.0, 9.8): lampu_plafon(R, M, (x, y, H), (1.3, .5), 40)
    # nama ruang di dinding utara, terlihat dari pintu
    R.kotak((-1.0, 11.90, 3.02), (3.5, .05, 1.0), M['ungu'], b=.03); R.teks('ACCESS LAB', (-1.0, 11.868, 3.02), .36, M['putih'], .03); R.teks('Understand. Experience. Include.', (-1.0, 11.868, 2.70), .135, M['ungumuda'], .01)

    # meja lencana di tengah: lima dudukan
    with R.dorong((-.6, 5.6, 0)):
        R.tiang((0, 0, 0), .62, .70, M['ungu'], 40); R.tiang((0, 0, .70), 1.12, .06, M['kayumuda'], 48, b=.02); R.tabrak((0, 0, .4), (1.9, 1.9, .8))
        for i, w in enumerate(WARNA.values()): q = PI / 2 + (i - 2) * 2 * PI / 5; x, y = .78 * math.cos(q), .78 * math.sin(q); R.tiang((x, y, .76), .15, .05, M[w], 24, b=.012); R.tiang((x, y, .81), .12, .012, M['putih'], 24, b=.004)
        R.tiang((0, 0, .76), .20, .10, M['ungu'], 28); R.lampu('sorot', (0, 0, H - .3), 120, (1, .9, .78), (0, 0, -1), .3, 60)
    T('meja', (-.6, 5.6, .82))

    # jalur pemandu dari pintu ke meja, lalu ke tiap stasiun
    pandu((1.6, .5), (1.6, 3.6)); pandu((1.6, 3.75), (-5.2, 3.75)); pandu((1.6, 3.9), (1.6, 8.0)); pandu((1.75, 3.75), (4.6, 3.75)); pandu((-5.35, 3.75), (-5.35, 7.9)); pandu((-5.5, 8.05), (-7.4, 8.05)); pandu((-5.2, 8.05), (-4.2, 8.05))

    # ---- LUNA: papan braille raksasa di dinding barat ----
    R.kotak((-9.90, 8, 1.75), (.06, 5.2, 3.0), M['biru'], b=.02); R.kotak((-8.4, 7.6, .006), (2.6, 4.4, .012), M['karpetbiru'], b=.004)
    with R.dorong((-9.86, 8, 0), PI / 2):
        R.kotak((0, -.05, 1.62), (1.62, .10, 2.02), M['kayumuda'], b=.03); R.kotak((0, -.105, 1.62), (1.44, .02, 1.84), M['putih'], b=.02)
        for x in (-.34, .34):
            for i in range(3): R.putar([(.205, 0), (.215, .012), (.195, .022), (.19, .010), (.02, .010)], (x, -.114, 2.18 - i * .56), M['abu'], 28, rx=PI / 2)
        R.kotak((-1.75, -.05, 1.75), (1.35, .06, .95), M['gabus'], b=.02); gambar(R, M, 'poster_buku', (-1.75, -.08, 1.75), .52, bingkai=.02)
    papan_nama('STASIUN LUNA', 'meraba, mendengar, menemukan arah', (-9.86, 8, 3.02), PI / 2, 'ungu', 2.7)
    # peta taktil di atas meja miring
    with R.dorong((-9.25, 5.55, 0), PI / 2):
        R.kotak((0, 0, .38), (1.1, .5, .76), M['navy'], b=.02, padat=True); R.kotak((0, 0, .82), (1.2, .62, .05), M['kayumuda'], b=.01, rx=.28)
        for x, y, w, h in ((-.35, .02, .26, .2), (.02, .06, .22, .26), (.36, 0, .24, .16)): R.kotak((x, y, .86 + y * .28), (w, h, .035), M['putih'], b=.008, rx=.28)
        for i in range(9): R.bola((-.46 + i * .115, -.2, .795), .012, M['kuning'], 8, 5)
    T('braille', (-7.2, 8.0, 0), 270, 1); T('luna', (-9.15, 10.0, 0), 118, 1)

    # ---- MIKA: panggung komunikasi visual di dinding utara ----
    R.kotak((-5.1, 11.90, 1.75), (4.4, .06, 3.0), M['jingga'], b=.02); R.kotak((-4.85, 10.3, .006), (4.0, 3.2, .012), M['karpetabu'], b=.004)
    R.kotak((-4.3, 11.82, 1.78), (2.2, .10, 1.34), M['hitam'], b=.02); R.kotak((-4.3, 11.762, 1.78), (2.08, .01, 1.22), M['navy'], b=.004); gambar(R, M, 'aksesibel', (-6.55, 11.86, 1.9), .42)
    R.kotak((-4.3, 11.55, .45), (2.3, .42, .90), M['kayumuda'], b=.012, padat=True); R.kotak((-4.3, 11.55, .915), (2.4, .48, .03), M['putih'], b=.008)
    for x, m in ((-5.1, 'kuning'), (-4.85, 'biru'), (-4.6, 'hijau')): R.kotak((x, 11.5, .94), (.19, .27, .02), M[m], b=.003, rz=.1)
    papan_nama('STASIUN MIKA', 'pesan yang bisa dilihat', (-5.1, 11.86, 3.02), 0, 'ungu', 2.3); T('isyarat', (-4.9, 9.3, 0), 0, 1); T('mika', (-5.75, 10.75, 0), 165, 1)

    # ---- RAKA: sudut tenang dan papan langkah ----
    R.kotak((3.0, 11.90, 1.75), (4.2, .06, 3.0), M['kainhijau'], b=.02); R.kotak((3.0, 10.3, .006), (4.2, 3.2, .012), M['kainhijau'], b=.004)
    for i in range(7):  # bilah peredam suara
        R.kotak((1.15 + i * .16, 11.84, 1.35), (.10, .06, 2.0), M['gabus' if i % 2 else 'kayumuda'], b=.01)
    R.kotak((3.55, 11.83, 1.68), (2.5, .06, 1.30), M['kayumuda'], b=.02); R.kotak((3.55, 11.795, 1.68), (2.38, .02, 1.18), M['putih'], b=.01)
    R.tiang((5.35, 11.3, 0), .13, .03, M['besi'], 18); R.tiang((5.35, 11.3, .03), .014, 1.45, M['besi'], 8); R.tiang((5.35, 11.3, 1.42), .19, .26, M['hangat'], 24, r2=.12); R.lampu('titik', (5.35, 11.1, 1.35), 26, (1, .78, .5), u=.14)
    R.kotak((.72, 10.9, .55), (.10, 1.9, 1.10), M['kayumuda'], b=.02, padat=True); pot(R, M, (.72, 9.75, 0), .8, 1, 5)
    papan_nama('STASIUN RAKA', 'tenang, jelas, satu per satu', (3.0, 11.86, 3.02), 0, 'ungu', 2.5); T('langkah', (3.2, 9.3, 0), 0, 1); T('raka', (1.75, 10.55, 0), 158, 1)

    # ---- ALEX: lintasan ram di sisi timur; ram dan bordesnya disusun saat bermain ----
    R.kotak((9.90, 5.9, .98), (.06, 9.6, 1.7), M['toska'], b=.02); R.kotak((7.5, 5.9, .006), (3.3, 9.6, .012), M['karpetabu'], b=.004)
    for i in range(17):  # penggaris lantai tiap 50 cm, dihitung dari tepi bordes
        y = 7.4 - i * .5 + 1.5; L = .34 if i % 2 else .52; R.kotak((6.12, y, .014), (L, .035, .006), M['kuning' if y <= 7.41 else 'putih'], b=0, buang='-z')
    meja(R, M, (9.3, 1.1, 0), (1.0, .6, .8), -PI / 2, 'kayumuda'); R.prisma([(-.3, 0), (.3, 0), (.3, .16)], -.12, .12, M['jingga'], sumbu='y', c=(9.3, 1.1, .8)); R.kotak((9.25, .8, .83), (.3, .1, .06), M['kuning'], b=.01)
    papan_nama('STASIUN ALEX', 'jalur, ramp, dan cara membantu', (9.86, 5.9, 1.55), -PI / 2, 'ungu', 2.9); T('ramp', (4.9, 5.0, 0), 90, 1); T('alex', (7.6, 1.9, 0), 0, 1); T('bordes', (7.6, 7.4, 0))

    # ---- BU SARI: jalur aman di sisi selatan; hambatannya disusun saat bermain ----
    R.kotak((-5.2, .10, .72), (8.6, .06, 1.2), M['bata'], b=.02); R.kotak((-5.2, 1.35, .008), (8.8, 1.8, .016), M['terazo'], b=.004); R.kotak((-5.2, 2.28, .012), (8.8, .05, .024), M['abu'], b=.004); R.kotak((-5.2, .42, .012), (8.8, .05, .024), M['abu'], b=.004)
    papan_nama('STASIUN BU SARI', 'jalan yang enak buat lutut', (-5.2, .13, 3.33), PI, 'ungu', 2.7); T('jalan', (-5.2, 3.5, 0), 180, 1); T('sari', (-1.2, 1.9, 0), 250, 1); T('jalur0', (-1.3, 1.35, 0)); T('jalur1', (-9.1, 1.35, 0))

    # ---- MEJA MAKET: papannya kosong; kota kecilnya disusun saat bermain ----
    with R.dorong((3.4, 6.7, 0)):
        R.kotak((0, 0, .745), (2.44, 1.64, .07), M['kayumuda'], b=.02); R.kotak((0, 0, .64), (2.24, 1.44, .14), M['ungu'], b=.012); R.kotak((0, 0, .20), (2.10, 1.30, .04), M['kayumuda'], b=.01); R.tabrak((0, 0, .4), (2.4, 1.6, .8))
        for x in (-1.08, 1.08):
            for y in (-.68, .68): R.kotak((x, y, .32), (.10, .10, .64), M['kayu'], b=.012)
        R.teks('MEJA MAKET', (0, -.735, .64), .085, M['putih'], .008)
        for x, w, h, m in ((-.72, .42, .26, 'gabus'), (-.16, .50, .20, 'krem'), (.52, .40, .30, 'biru')): R.kotak((x, 0, .22 + h / 2), (w, .5, h), M[m], b=.012); R.kotak((x, 0, .225 + h), (w + .03, .53, .03), M['kayumuda' if m == 'biru' else m], b=.006)
        R.lampu('sorot', (0, 0, H - .3), 150, (1, .92, .80), (0, 0, -1), .35, 62)
    R.kotak((3.4, 6.7, .006), (3.3, 2.5, .012), M['karpetungu' if 'karpetungu' in M else 'karpetabu'], b=.004); T('maket', (3.4, 6.7, .78))

    # sudut tunggu dekat pintu
    sofa(R, M, (4.9, .75, 0), 1.7, PI, 'kainungu'); pot(R, M, (3.55, .55, 0), 1.1, 0, 3); pot(R, M, (-9.4, 11.4, 0), 1.1, 0, 7); pot(R, M, (-1.0, 11.35, 0), 1.15, 1, 9); pot(R, M, (6.5, 11.35, 0), 1.2, 0, 12); rak_buku(R, M, (8.35, 11.72, 0), (1.9, .32, 1.7), 0, 4, 8); apar(R, M, (2.95, .09, 0), PI); R.kotak((1.6, 1.0, .005), (1.9, 1.0, .010), M['karpetabu'], b=.003)
    T('pintu', (1.6, 1.9, 0), 0, 1); T('naya', (3.3, 2.3, 0), 300, 1); T('keluar', (1.6, .7, 0), 180, 1)
    # teras
    R.kotak((1.6, -1.5, -.1), (9, 3.0, .2), M['terazo'], b=.01, padat=True); R.kotak((0, 0, -.50), (120, 110, .2), M['rumput'], b=0); R.kotak((1.6, -13, -.36), (60, 20, .2), M['paving'], b=0, padat=True); R.kotak((1.6, -1.5, 2.95), (9.4, 3.4, .16), M['kayumuda'], b=.02)
    for x in (-2.6, 5.8): R.kotak((x, -2.8, 1.45), (.18, .18, 2.9), M['kayu'], b=.02, padat=True)


# ---- isi meja maket: benda kecil dari kayu bercat, alasnya di z = 0 ----
MAKET = ['m_' + n for n in ('alas_hijau', 'alas_lantai', 'gedung', 'menara', 'balai', 'pohon', 'bidak', 'bangku', 'atap', 'undakan', 'ramp', 'lubang', 'air', 'motor', 'pot', 'garis', 'titik', 'peta', 'suara', 'label', 'pintu', 'meja', 'mesin', 'keran', 'lift', 'tangga', 'pengeras', 'sekat')]


def maket(L):
    K = lambda c, u, m, b=.004, **o: R.kotak(c, u, M[m], b=b, **o)
    for n, w in (('rumputmaket', '#7fae5b'), ('jalanmaket', '#8d8a92'), ('lantaimaket', '#efe6d6'), ('daun1', '#4f8f4a'), ('daun2', '#6aa84f'), ('gentengmaket', '#b5543c')): M[n] = bahan(n, w, .85)
    for n, m in (('hijau', 'rumputmaket'), ('lantai', 'lantaimaket')):
        L('m_alas_' + n); K((0, 0, .012), (2.20, 1.40, .024), m, .004)
        for y in (-.715, .715): K((0, y, .022), (2.30, .035, .044), 'kayu', .008)
        for x in (-1.125, 1.125): K((x, 0, .022), (.035, 1.40, .044), 'kayu', .008)

    def limas(c, a, b, h, m):  # atap limasan: dua prisma saling silang
        R.prisma([(-a / 2, 0), (a / 2, 0), (a * .22, h), (-a * .22, h)], -b / 2 + .001, b / 2 - .001, M[m], sumbu='y', c=c)
    def jendela_maket(x0, x1, y, z, n, u=.026, v=.034):
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; [K((x, s * y, z), (u, .006, v), 'navy', 0) for s in (1, -1)]
    L('m_gedung'); K((0, 0, .09), (.34, .22, .18), 'putih', .006); K((0, 0, .095), (.346, .226, .012), 'krem', 0); [jendela_maket(-.16, .16, .111, z, 6) for z in (.05, .138)]; K((0, 0, .186), (.38, .26, .014), 'kayu', .004); limas((0, 0, .192), .37, .25, .075, 'gentengmaket')
    L('m_menara'); K((0, 0, .06), (.34, .28, .12), 'navy', .006); K((0, 0, .125), (.36, .30, .014), 'jingga', .004); K((0, 0, .30), (.18, .18, .34), 'krem', .006); [jendela_maket(-.08, .08, .092, .165 + i * .042, 4, .024, .022) for i in range(7)]; [K((s * .092, y, .165 + i * .042), (.006, .024, .022), 'navy', 0) for s in (1, -1) for y in (-.05, 0, .05) for i in range(7)]; K((0, 0, .478), (.22, .22, .016), 'jingga', .004); R.teks('F', (0, -.142, .06), .07, M['putih'], .006)
    L('m_balai'); K((0, 0, .08), (.46, .30, .16), 'krem', .006); limas((0, 0, .16), .52, .36, .10, 'gentengmaket'); K((0, -.22, .125), (.30, .14, .014), 'putih', .004); [R.tiang((x, -.27, 0), .008, .12, M['bata'], 8) for x in (-.13, .13)]; K((0, -.292, .128), (.24, .006, .034), 'biru', 0); jendela_maket(-.2, .2, .151, .09, 7)
    L('m_pohon'); R.tiang((0, 0, 0), .011, .07, M['kayu'], 8, r2=.008); [R.bola((x, y, z), r, M[m], 14, 9) for x, y, z, r, m in ((0, 0, .115, .058, 'daun1'), (.034, .018, .095, .040, 'daun2'), (-.034, .010, .098, .038, 'daun2'), (.004, -.026, .150, .036, 'daun2'))]
    L('m_bidak'); R.tiang((0, 0, 0), .052, .016, M['kayu'], 28, b=.004); R.tiang((0, 0, .016), .040, .008, M['kayumuda'], 28, b=.003); K((0, 0, .100), (.126, .010, .156), 'putih', .004)
    L('m_bangku'); K((0, 0, .030), (.11, .034, .007), 'kayumuda', .002); K((0, .018, .052), (.11, .005, .024), 'kayumuda', .002); [K((x, 0, .014), (.008, .034, .028), 'besigelap', 0) for x in (-.042, .042)]
    L('m_atap'); [R.tiang((x, y, 0), .005, .125, M['besi'], 8) for x in (-.075, .075) for y in (-.05, .05)]; R.prisma([(-.10, 0), (.10, 0), (0, .035)], -.07, .07, M['toska'], sumbu='y', c=(0, 0, .125))
    L('m_undakan'); [K((0, -.022 + i * .022, .009 + i * .009), (.13, .066 - i * .022 + .022, .018 + i * .018), 'abu', .002) for i in range(3)]
    L('m_ramp'); R.prisma([(-.10, 0), (.10, 0), (.10, .036)], -.05, .05, M['jingga'], sumbu='y'); [R.pipa([(-.10, y, .03), (.10, y, .066)], .003, M['besi'], 6) for y in (-.05, .05)]
    n = 22; tepi = lambda r, k: [(math.cos(i / n * 2 * PI) * r * (1 + .16 * math.sin(i * k)), math.sin(i / n * 2 * PI) * r * .72 * (1 + .13 * math.cos(i * k * .7))) for i in range(n)]
    L('m_lubang'); R.prisma(tepi(.056, 1.7), 0, .003, M['besigelap']); R.prisma(tepi(.036, 2.3), .003, .005, M['hitam']); K((.03, .035, .006), (.014, .012, .008), 'abu', .002); K((-.045, -.02, .006), (.012, .010, .008), 'abu', .002)
    M['airmaket'] = bahan('airmaket', '#4f9fd0', .05); L('m_air'); R.prisma(tepi(.085, 1.3), 0, .004, M['airmaket']); R.prisma(tepi(.040, 2.1), .004, .0052, M['putih'])
    L('m_motor')
    for i, m in enumerate(('merah', 'biru', 'hijau')):
        x = (i - 1) * .036
        for y in (-.026, .026): K((x, y, .013), (.008, .024, .024), 'hitam', .003)
        K((x, 0, .028), (.012, .056, .014), m, .003); K((x, -.024, .044), (.022, .005, .005), 'besi', 0)
    L('m_pot'); [(K((x, 0, .018), (.030, .030, .036), 'bata', .004), R.bola((x, 0, .050), .022, M['daun1'], 10, 7)) for x in (-.045, .045)]
    L('m_garis'); K((0, 0, .003), (.074, .074, .006), 'ubinpandu', .001); [K((0, y, .008), (.064, .008, .005), 'ubinpandu', .001) for y in (-.022, 0, .022)]
    L('m_titik'); K((0, 0, .003), (.074, .074, .006), 'ubinpandu', .001); [R.tiang((x, y, .006), .0065, .005, M['ubinpandu'], 8, b=.001) for x in (-.022, 0, .022) for y in (-.022, 0, .022)]
    L('m_peta'); R.tiang((0, .01, 0), .007, .07, M['besi'], 8); K((0, 0, .085), (.10, .064, .008), 'navy', .002, rx=.5); [K((x, y, .092 + y * .5), (u, .016, .004), 'putih', 0, rx=.5) for x, y, u in ((-.025, .010, .03), (.022, .014, .028), (0, -.012, .06))]
    L('m_suara'); R.tiang((0, 0, 0), .018, .008, M['hitam'], 14); R.tiang((0, 0, .008), .004, .11, M['besi'], 8); K((0, 0, .130), (.036, .030, .036), 'toska', .004); [R.pipa([(math.cos(q) * r, -.018, .130 + math.sin(q) * r) for q in np.linspace(-.8, .8, 7)], .0025, M['kuning'], 5) for r in (.034, .048)]
    L('m_label'); R.tiang((0, 0, 0), .005, .07, M['besi'], 8); K((0, -.004, .088), (.070, .006, .038), 'biru', .002); [R.bola((-.024 + i * .012, -.008, .088 + (.007 if i % 2 else -.007)), .0032, M['putih'], 6, 4) for i in range(5)]
    L('m_pintu'); [K((x, 0, .085), (.014, .022, .17), 'kayu', .003) for x in (-.062, .062)]; K((0, 0, .176), (.138, .022, .014), 'kayu', .003); K((.024, -.030, .083), (.110, .008, .160), 'kayumuda', .002, rz=-.55)
    L('m_meja'); K((0, 0, .042), (.17, .07, .012), 'kayumuda', .003); K((0, .02, .020), (.15, .012, .040), 'ungu', .002); K((.03, .006, .064), (.042, .006, .030), 'hitam', .002); K((-.045, -.006, .051), (.034, .024, .004), 'putih', 0)
    L('m_mesin'); K((0, 0, .055), (.10, .07, .11), 'abu', .004); K((0, -.037, .062), (.07, .005, .05), 'besigelap', 0); [K((0, -.041, .046 + i * .011), (.062, .003, .004), 'abu', 0) for i in range(4)]
    L('m_keran'); K((0, 0, .045), (.06, .05, .09), 'putih', .004); R.tiang((0, 0, .09), .022, .045, M['airmaket'], 16, b=.006); K((0, -.028, .070), (.016, .010, .008), 'biru', .002)
    L('m_lift'); K((0, 0, .085), (.13, .03, .17), 'abu', .004); [K((x, -.017, .075), (.048, .005, .14), 'besi', .001) for x in (-.026, .026)]; K((0, -.017, .157), (.04, .005, .012), 'kuning', 0)
    L('m_tangga'); [K((0, -.05 + i * .024, .010 + i * .010), (.13, .024, .020 + i * .020), 'terazo' if 'terazo' in M else 'abu', .001) for i in range(6)]; R.pipa([(.066, -.06, .055), (.066, .07, .165)], .003, M['besi'], 6)
    L('m_pengeras'); R.tiang((0, 0, 0), .018, .008, M['hitam'], 14); R.tiang((0, 0, .008), .004, .08, M['besi'], 8); K((0, 0, .11), (.044, .036, .066), 'hitam', .004); [R.tiang((0, -.018, z), r, .003, M['abu'], 14, rx=PI / 2) for z, r in ((.098, .015), (.126, .008))]
    L('m_sekat'); K((0, 0, .06), (.30, .014, .12), 'merah', .003); [K((x, 0, .06), (.022, .016, .121), 'putih', 0) for x in (-.09, .03)]; [K((x, 0, .006), (.02, .06, .012), 'besigelap', .002) for x in (-.13, .13)]


# ---- benda yang dimunculkan dan digeser saat bermain; pusatnya di (0,0,0) ----
def lepas():
    def L(n): R.lapis = 'lab_' + n
    L('titik'); R.putar([(.17, 0), (.165, .05), (.135, .10), (.08, .135), (.001, .148)], (0, 0, 0), M['biru'], 28)
    L('dus')
    for x, y, z, u, m in ((0, 0, .21, (.55, .45, .42), 'gabus'), (.05, .02, .60, (.42, .38, .34), 'gabus')): R.kotak((x, y, z), u, M[m], b=.01); R.kotak((x, y, z + u[2] / 2 + .002), (.06, u[1] * 1.0, .004), M['krem'], b=0)
    L('bangku')
    for x in (-.62, .62): R.kotak((x, 0, .23), (.07, .44, .46), M['besigelap'], b=.01); R.pipa([(x, .20, .46), (x, .27, .92)], .018, M['besigelap'], 8); R.pipa([(x, -.18, .46), (x, -.18, .68), (x, .22, .68)], .018, M['besigelap'], 8)
    for y in (-.15, 0, .15): R.kotak((0, y, .475), (1.4, .125, .035), M['kayu'], b=.01)
    for z in (.66, .82): R.kotak((0, .235 + (z - .66) * .15, z), (1.4, .03, .12), M['kayu'], b=.01, rx=-.15)
    L('ambang'); R.kotak((0, 0, .04), (.14, 1.8, .08), M['kayutua'], b=.012)
    L('landai'); R.prisma([(-1.04, .004), (1.04, .004), (.08, .085), (-.08, .085)], -.9, .9, M['jingga'], sumbu='y')
    L('genangan')
    n = 40; q = [(math.cos(k / n * 2 * PI) * (.62 + .10 * math.sin(k * .9) + .06 * math.sin(k * 2.1)), math.sin(k / n * 2 * PI) * (.55 + .08 * math.cos(k * 1.3))) for k in range(n)]; M['basah'] = bahan('basah', '#6f9fb8', .03, bening=.55); R.prisma(q, 0, .004, M['basah'])
    L('keset'); R.kotak((0, 0, .008), (1.5, 1.4, .016), M['karpetabu'], b=.004); [R.kotak((x, 0, .018), (.03, 1.3, .006), M['karet'], b=0) for x in np.arange(-.65, .7, .13)]
    L('poster'); R.kotak((0, 0, 0), (.5, .02, .7), M['putih'], b=.004); R.kotak((0, -.012, .1), (.38, .004, .3), M['teal'], b=0); R.kotak((0, -.012, -.18), (.38, .004, .05), M['abu'], b=0)
    L('kartu'); R.kotak((0, 0, 0), (2.2, .03, .18), M['kuning'], b=.01)
    L('kilat'); R.tiang((0, 0, 0), .10, .05, M['hitam'], 20); R.putar([(.085, 0), (.085, .09), (.06, .13), (.001, .145)], (0, 0, .05), M['lampujingga'], 20)
    L('beanbag'); R.bantal((0, 0, .32), (.95, .95, .52), M['kainkrem'], rz=.4); R.bantal((.15, .32, .66), (.8, .32, .56), M['kainkrem'], rz=.4 + PI)
    L('sekat')
    for i in range(3):
        with R.dorong(((i - 1) * .74, (.10 if i == 1 else 0), 0), (0, .24, -.24)[i] if i != 1 else 0): R.kotak((0, 0, .86), (.74, .06, 1.60), M['kainhijau'], b=.02); R.kotak((0, 0, .05), (.70, .10, .04), M['kayumuda'], b=.008); [R.kotak((x, -.034, .86), (.012, .008, 1.5), M['kainungu'], b=0) for x in (-.24, -.08, .08, .24)]
    L('aki'); R.kotak((0, 0, .13), (.34, .20, .26), M['hitam'], b=.015); R.kotak((0, -.104, .15), (.20, .006, .10), M['hijau'], b=.003); [R.tiang((x, 0, .26), .018, .02, M['besi'], 10) for x in (-.10, .10)]
    L('pengeras'); R.tiang((0, 0, 0), .16, .03, M['hitam'], 20); R.tiang((0, 0, .03), .02, 1.1, M['besi'], 8); R.kotak((0, 0, 1.32), (.28, .22, .46), M['hitam'], b=.02); [R.tiang((0, -.112, z), r, .012, M['abu'], 24, rx=PI / 2, b=.003) for z, r in ((1.24, .10), (1.44, .05))]
    maket(L)
    # lencana: medali tegak berwarna stasiun dengan lambang timbul
    def medali(n, w):
        L('lencana_' + n); R.tiang((0, 0, 0), .07, .03, M['besi'], 20); R.tiang((0, 0, .03), .010, .05, M['besi'], 8); R.tiang((0, .016, .21), .145, .032, M['emas'], 40, rx=PI / 2, b=.008); R.tiang((0, .021, .21), .122, .042, M[w], 40, rx=PI / 2, b=.004)
    P = M['putih']; f = -.024
    for s in (1, -1):  # dua muka supaya terbaca dari depan dan belakang
        def B(x, z, u, v): R.kotak((x * s, f * s, .21 + z), (u, .008, v), P, b=.002)
        medali('luna', 'biru') if s > 0 else L('lencana_luna'); [R.tiang((x, (f + .004) * s, .21 + z), .017, .010, P, 12, rx=PI / 2 * s, b=.002) for x in (-.028, .028) for z in (-.05, 0, .05)]
        medali('mika', 'jingga') if s > 0 else L('lencana_mika'); B(0, .012, .13, .085); B(-.03, -.045, .03, .035); [R.kotak((x * s, (f - .005) * s, .222), (.016, .004, .016), M['jingga'], b=0) for x in (-.035, 0, .035)]
        medali('alex', 'toska') if s > 0 else L('lencana_alex'); R.prisma([(-.075, -.045), (.075, -.045), (.075, .045)], -f - .004 if s > 0 else f - .004, -f + .004 if s > 0 else f + .004, P, sumbu='y', c=(0, 0, .21))
        medali('raka', 'hijau') if s > 0 else L('lencana_raka'); R.prisma([(-.034, .05), (.034, .05), (.062, -.005), (-.062, -.005)], f * s - .004, f * s + .004, P, sumbu='y', c=(0, 0, .21)); B(0, -.03, .010, .06); B(0, -.062, .07, .012)
        medali('sari', 'bata') if s > 0 else L('lencana_sari'); B(0, .02, .15, .016); B(-.055, -.018, .014, .075); B(.055, -.018, .014, .075); B(0, -.06, .15, .012)


LEPAS = [f'lab_{n}' for n in ('titik', 'dus', 'bangku', 'ambang', 'landai', 'genangan', 'keset', 'poster', 'kartu', 'kilat', 'beanbag', 'sekat', 'aki', 'pengeras', *MAKET, *('lencana_' + k for k in WARNA))]
SUDUT = {'l_masuk': ((1.6, .8, 1.7), (-1.6, 9, 1.4)), 'l_maket': ((3.4, 4.2, 2.1), (3.4, 6.8, .8)), 'l_balik': ((8.6, 11.2, 2.3), (-5, 1.5, .9)), 'l_luna': ((-6.4, 7.6, 1.65), (-9.9, 8.1, 1.6)), 'l_ramp': ((1.9, 5.4, 2.1), (7.6, 5.4, .7)), 'l_sari': ((-5.2, 6.4, 2.4), (-5.2, 1.4, .8)), 'l_utara': ((-.9, 7.0, 1.7), (-.9, 12, 1.7))}
if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]; susun(); lepas()
    if A[0] == 'intip':
        o = R.objek('ruang'); print(sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        for n in A[1:]: intip(n, *SUDUT[n], fov=78, lebar=800, contoh=12)
    elif A[0] == 'benda':
        for i, n in enumerate(x for x in LEPAS if 'lab_m_' in x): o = R.objek(n); o.location = ((i % 7) * .30 - .9 + 60, i // 7 * .34, 0) if 'alas' not in n else (60, 1.6 + i * 1.6, 0)
        intip('l_benda', (60, -1.15, 1.15), (60, .55, .02), fov=60, lebar=1400, contoh=24)
    else: ekspor(R, {'ruang': 2048}, lain=LEPAS, contoh=int(A[1]) if len(A) > 1 else 96)
