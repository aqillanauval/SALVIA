"""Pulau, bunga, dan jalur untuk situs. Bentuknya memakai skrip pulau di dalam game; hasilnya alat/kerja/*.rwb.
bash ../Alat/blender/bl.sh "$(cygpath -w "$PWD/alat/pulau_web.py")" [nama…]"""
import sys, os
import tentang as TT
from tentang import *
from motor import buat as motor
SINI = os.path.dirname(os.path.abspath(__file__)); KERJA = os.path.join(SINI, 'kerja'); os.makedirs(KERJA, exist_ok=True)


def lapis(nama, dari):
    """Bahan yang sama rupanya, tetapi menjadi potongan sendiri di berkas web supaya bisa digerakkan."""
    m = M[dari].copy(); m.name = nama; s = json.loads(m['rwb']); s['bahan'] = {'jenis': nama, 'dua': True}; m['rwb'] = json.dumps(s); return m


def keluar(f):
    """Tiga kisi pertama pulau dibuat menghadap ke dalam untuk foto; di web sisi belakang dibuang, jadi dibalik."""
    def g(s, *a, **k):
        n = len(s.B); f(s, *a, **k); s.B[n:n + 3] = [(P, [q[::-1] for q in F], *r) for P, F, *r in s.B[n:n + 3]]
    return g


Pulau.dasar = keluar(Pulau.dasar)
Pulau.rute = lambda s, T, w='kuningp': None  # jalurnya digambar di web, menyala mengikuti langkah Vicent
Pulau.kursiroda = lambda s, *a: None  # di web Alex sendiri yang duduk di sana
pipa0 = Pulau.pipa
def pipa(s, T, r, m, n=8, tutup=False): return None if abs(r - .011) < 1e-6 and m is M.get('airbuih') else pipa0(s, T, r, m, n, tutup)  # hujannya juga digambar di web
Pulau.pipa = pipa


def simpan(nama, bagian):
    B = Berkas(nama)
    for n, R in bagian:
        for o in list(bpy.context.scene.objects): bpy.data.objects.remove(o)
        o = R.objek(R.lapis) if hasattr(R, 'lapis') and R.lapis else R.objek(); q = o.modifiers.new('b', 'BEVEL'); q.width = .012; q.segments = 1; q.limit_method = 'ANGLE'; B.dari_objek(n, [o])
    B.simpan(os.path.join(KERJA, nama + '.rwb'))


def teras(p, R=4.6, y=5.3, z=.14, atas='rumputp'):  # tanah di belakang pulau untuk gedung asli dari kampus game (alat/kampus.mjs)
    with p.dorong((0, y, z), .7): p.dasar(R, atas)


def tapak(p, x, y, l, d, rz=0, z=.15):  # halaman berubin di bawah gedung
    p.kotak((x, y, z), (l, d, .08), M['jalanp'], b=.02, rz=rz)


def misi0(p):  # halaman Rumah Layanan
    p.dasar(); teras(p); tapak(p, 0, 2.15, 1.5, 3.1, z=.10); p.prisma([(-.75, .68), (.75, .68), (.75, -.75), (-.75, -.75)], .02, .03, M['jalanp'])
    for i in range(7): p.kotak((0, -.6 + i * .62, .145 if i > 1 else .04), (.34, .5, .012), M['kuningp'], b=.004)
    for x, y, t, w in ((-2.5, 1.0, 1.2, 'daun1'), (2.6, .9, 1.1, 'daun2'), (-3.9, 3.4, 1.5, 'daun3'), (4.1, 3.9, 1.6, 'daun1'), (-3.0, 8.6, 1.7, 'daun2'), (2.9, 8.8, 1.5, 'daun1')): p.pohon(x, y, t, w)
    for s_ in (-1, 1):
        for k in range(6): p.salvia(s_ * (1.02 + .1 * (k % 2)), .1 + k * .42, .42 + .1 * (k % 3))
        p.semak(s_ * 1.75, 1.35, .3)
    for x, y in ((1.7, -1.0), (1.9, -.85), (2.05, -1.1), (-1.9, -1.0)): p.salvia(x, y, .5 + p.r.uniform(0, .15))
    p.pipa([(2.1, -.35, 0), (2.1, -.35, 1.25)], .035, M['ungut'], 8); p.bola((2.1, -.35, 1.32), .13, M['nyalak'], 10, 7)


def misi1(p):  # halaman Gedung G; sirenenya benda asli dari game
    p.dasar(); teras(p); tapak(p, .3, 2.0, 1.5, 2.6, z=.10); p.tiang((.35, .2, -.02), .34, .1, M['jalant'], 20)
    for x, y, t, w in ((2.5, 1.2, 1.2, 'daun1'), (-2.6, .9, 1.0, 'daun3'), (-4.0, 3.6, 1.5, 'daun2'), (4.1, 4.3, 1.5, 'daun1'), (2.6, 8.9, 1.5, 'daun3'), (-2.9, 8.9, 1.6, 'daun1')): p.pohon(x, y, t, w)
    for q in (1.25, 1.75): p.pipa([(.35 + q * math.cos(t), .2 + q * math.sin(t), 2.6) for t in np.linspace(-.2, .2, 5)], .03, M['kuningp'], 6)
    p.semak(1.5, -.7); p.semak(-2.3, -.2, .25, 'daun1')
    with p.dorong((1.35, -1.45, 0), -.2): p.pipa([(-.4, 0, 0), (-.4, 0, .75)], .03, M['kayuk'], 6); p.pipa([(.4, 0, 0), (.4, 0, .75)], .03, M['kayuk'], 6); p.kotak((0, -.02, .72), (1.05, .06, .6), M['kremp'], b=.02); p.teks('!', (0, -.06, .56), .34, M['merahp'], .03)
    for x, y in ((.9, -2.1), (1.1, -2.2), (-2.0, -1.2)): p.salvia(x, y)


def misi2(p):  # halaman Gedung F saat gempa: tanahnya retak dan pagar pengaman jatuh, gedungnya tetap berdiri
    p.dasar(3.1, 'rumputt'); teras(p, 4.9, 5.5, atas='rumputt'); r = p.r; tapak(p, 0, 2.3, 1.7, 2.9, z=.10)
    for T in ([(-.3, .6), (-.1, .0), (.35, -.55), (.15, -1.15), (.6, -1.7), (.5, -2.4), (.8, -3.0)], [(.35, -.55), (1.0, -.75), (1.4, -.5), (2.1, -.8), (2.9, -.6)]):
        for (a, b), (c, d) in zip(T, T[1:]): w = .09; n = math.hypot(c - a, d - b); ex, ey = -(d - b) / n * w, (c - a) / n * w; P = np.array([(a - ex, b - ey, .03), (a + ex, b + ey, .03), (c + ex, d + ey, .03), (c - ex, d - ey, .03)], 'f4'); p.tambah(P, [(0, 1, 2, 3), (3, 2, 1, 0)], M['ungut'], halus=False)
    for _ in range(16): a = r.uniform(-PI, 0); d = r.uniform(1.2, 2.9); q = r.uniform(.05, .13); p.kotak((d * math.cos(a), d * math.sin(a) + .2, q * .5), (q * 1.4, q, q * .8), M[r.choice(['batu', 'batut'])], b=.01, rz=r.uniform(0, 3), rx=r.uniform(-.6, .6))
    p.kerucut(1.55, -1.15); p.kerucut(1.15, -1.6); p.pohon(2.45, .5, .95, 'daun3'); p.pohon(-2.6, 1.0, 1.05, 'daun2')
    for x, y, t, w in ((-4.3, 3.8, 1.5, 'daun1'), (4.4, 4.2, 1.5, 'daun3'), (-3.4, 8.9, 1.6, 'daun3'), (3.3, 9.0, 1.5, 'daun2')): p.pohon(x, y, t, w)


def misi3(p):  # halaman kantin; warungnya benda asli dari game
    p.dasar(3.4); tapak(p, 0, .9, 5.4, 4.0, z=0); p.pohon(2.75, 1.7, 1.2); p.pohon(-2.9, 1.5, 1.05, 'daun2'); p.semak(2.5, -.9, .28); p.semak(-2.6, -.7, .24, 'daun1')
    for x in (-2.55, 2.55): p.pipa([(x, -1.25, 0), (x, -1.25, 1.95)], .04, M['ungut'], 8)
    T = [(-2.55 + 5.1 * t, -1.25, 1.92 - .5 * math.sin(t * PI)) for t in np.linspace(0, 1, 17)]; p.pipa(T, .014, M['ungut'], 5)
    for i in range(1, 16, 2): p.bola((T[i][0], T[i][1], T[i][2] - .09), .075, M['nyalak'], 8, 6)
    for x, y in ((2.2, -1.5), (2.35, -1.25), (-2.4, -1.3), (-2.2, -1.5)): p.salvia(x, y)


def misi4(p):  # Samantha Krida di tengah banjir: halamannya ditinggikan, di sekitarnya air
    p.dasar(3.1, 'tanaht'); r = p.r; N = 34
    def h(x, y): return .30 + .05 * math.sin(x * 3.1 + y * 1.7) + .035 * math.sin(y * 5.2 - x * 1.1)
    def tepi(a, k=0): return (3.1 + k) * (1 + .09 * math.sin(a * 3 + 1.3) + .05 * math.sin(a * 7))
    G = np.array([[(q * tepi(a) / 3.1 * math.cos(a), q * tepi(a) / 3.1 * math.sin(a), 0) for a in np.linspace(0, PI2, N * 2, endpoint=False)] for q in np.linspace(.01, 3.1, 22)]); G[..., 2] = [[h(x, y) for x, y, _ in b] for b in G]; p.kisi(G, M['airp'], True)
    for ac, lb in ((-2.55, .30), (-1.62, .46), (-.62, .34)):  # air terjun dari bibir pulau
        A_ = np.linspace(ac - lb, ac + lb, 19); pj = [r.uniform(.9, 1.9) * (1 - .55 * abs((a - ac) / lb) ** 2) for a in A_]
        for m, geser, ambil in (('airp', 0, 1), ('airbuih', .03, 3)):
            G = [[(tepi(a, k + geser) * math.cos(a), tepi(a, k + geser) * math.sin(a), z if q == 0 else -.05 - pj[i] * q) for i, a in enumerate(A_)] for k, z, q in ((-.10, .33, 0), (.02, .29, 0), (.10, .12, 0), (.13, -.25, .25), (.14, 0, .62), (.12, 0, 1))]
            if ambil == 1: p.kisi(G, M[m], halus=True); continue
            for i in range(1, 18, 3): p.kisi([[b[i], tuple((np.array(b[i]) * .62 + np.array(b[i + 1]) * .38).tolist())] for b in G], M[m])
        for a in A_[::2]: p.bola((tepi(a, .05) * math.cos(a), tepi(a, .05) * math.sin(a), .29), (.10, .10, .06), M['airbuih'], 8, 5)
    with p.dorong((0, 5.5, .42), .7): p.dasar(5.0)
    p.kotak((0, .75, .42), (4.1, 1.5, .36), M['jalanp'], b=.03)
    for i in range(13): x = -1.9 + i * .315; [p.bantal((x + (.15 if j else 0), -.16 - .02 * j, .40 + j * .13), (.33, .24, .15), M['karungp'], rz=r.uniform(-.1, .1), n=8, k=5) for j in range(2) if abs(x) > .45]
    p.kotak((-1.9, -1.75, .36), (.36, .28, .24), M['kayuk'], b=.01, rz=.5, rx=.25); p.kotak((1.7, -1.9, .33), (.9, .12, .05), M['kayuk'], b=.01, rz=-.4, ry=.08); p.kerucut(2.2, -1.2)
    for x, y, t, w in ((-4.4, 3.6, 1.5, 'daun2'), (4.5, 4.1, 1.5, 'daun1'), (-3.6, 9.2, 1.6, 'daun1'), (3.4, 9.4, 1.5, 'daun3')):
        with p.dorong((0, 0, .42), 0): p.pohon(x, y, t, w)
    for x, y, z, q in ((-3.6, 5.6, 5.1, 1.0), (-2.2, 5.0, 5.5, 1.35), (-.4, 5.5, 5.5, 1.5), (1.5, 5.1, 5.35, 1.3), (3.0, 5.6, 5.0, .95), (-1.2, 4.2, 4.95, .9), (.9, 4.3, 4.9, .85)): p.bola((x, y, z), (q, q * .8, q * .55), M['awangelap'], 14, 9)
    p.prisma([(1.05, 3.25), (1.42, 3.25), (1.2, 2.86), (1.48, 2.86), (.92, 2.22), (1.10, 2.68), (.86, 2.68)][::-1], -.05, .05, M['nyalak'], sumbu='y', c=(1.6, 4.0, 1.3))


def misi5(p):  # titik kumpul: alun-alun bundar, papan hijau, ramp, bangku, dan tempat bunga salvia mekar
    p.dasar(3.5); p.tiang((0, .15, -.01), 2.45, .07, M['jalanp'], 56, b=.02); p.tiang((0, .15, .05), 2.3, .02, M['kremp'], 56, b=.004)
    p.tiang((0, .9, .06), .62, .14, M['ungup'], 40, b=.03); p.tiang((0, .9, .19), .54, .02, M['tanaht'], 36, b=0)
    for a in np.linspace(0, PI2, 28, endpoint=False): p.kotak((math.cos(a) * 1.62, .15 + math.sin(a) * 1.62, .076), (.30, .16, .012), M['kuningp'], b=.003, rz=a + PI / 2)
    with p.dorong((1.75, .95, .06), -.32):
        for x in (-.42, .42): p.tiang((x, 0, 0), .035, 1.55, M['besi'], 10)
        p.kotak((0, -.02, 1.22), (1.15, .06, .92), M['hijaut'], b=.03); p.kotak((0, -.055, 1.22), (1.05, .02, .82), M['putihm'], b=.02); p.kotak((0, -.066, 1.22), (.99, .02, .76), M['hijaut'], b=.02)
        p.teks('TITIK KUMPUL', (0, -.082, .90), .115, M['putihm'], .012)
        for x, y in ((-.075, .0), (.075, .0), (-.03, .09), (.03, .09)): p.bola((x, -.08, 1.33 + y * .4), (.034, .012, .034), M['putihm'], 10, 6); p.kotak((x, -.08, 1.25 + y * .4), (.05, .012, .09), M['putihm'], b=.004)
        for sx in (-1, 1):
            for sy in (-1, 1): P = np.array([(sx * .20, -.08, 1.29 + sy * .10), (sx * .36, -.08, 1.29 + sy * .13), (sx * .25, -.08, 1.29 + sy * .23)], 'f4'); p.tambah(P, [(0, 1, 2), (2, 1, 0)], M['putihm'], halus=False)
    with p.dorong((-1.75, 1.2, .06), .5): bangku(p)
    for x, y, t, w in ((-2.6, 1.5, 1.2, 'daun1'), (2.75, 1.7, 1.05, 'daun2'), (-1.2, 2.55, 1.35, 'daun3'), (1.2, 2.6, 1.1, 'daun1')): p.pohon(x, y, t, w)
    for k in range(26): a = PI * 1.02 + k / 25 * PI * .96; d = 2.86 + .16 * math.sin(k * 2.3); p.salvia(d * math.cos(a), .1 + d * math.sin(a), .34 + .1 * (k % 3))
    for x, y in ((-2.7, .3), (2.8, .2)): p.semak(x, y, .28)


def bangku(p, l=1.25):  # bangku bersandaran dan berlengan; dudukannya setinggi 47 cm seperti yang diajarkan Rest Point Planner
    for i in range(3): p.kotak((0, -.14 + i * .14, .455), (l, .115, .035), M['kayuk'], b=.01)
    for i in range(2): p.kotak((0, .235 + i * .02, .66 + i * .15), (l, .03, .115), M['kayuk'], b=.01, rx=-.12)
    for x in (-l / 2 + .08, l / 2 - .08): p.pipa([(x, -.18, 0), (x, -.18, .44), (x, -.18, .66), (x, .17, .68)], .022, M['ungut'], 7); p.pipa([(x, .20, 0), (x, .20, .45), (x, .27, .88)], .022, M['ungut'], 7)


@keluar
def lonjong(p, a=6.6, b=3.5):
    """Pulau panjang untuk jalur kampus: superelips bertepi rumput, lapis tanah, dan batu yang meruncing."""
    r = p.r; N = 72
    def cincin(f, z, g=0):
        L = []
        for k in range(N):
            t = k / N * PI2; c, s = math.cos(t), math.sin(t); q = 1 + .025 * math.sin(t * 5 + 1) + .018 * math.sin(t * 9); L.append((a * f * q * math.copysign(abs(c) ** .62, c) * (1 + g * r.uniform(-1, 1)), b * f * q * math.copysign(abs(s) ** .62, s) * (1 + g * r.uniform(-1, 1)), z + g * r.uniform(-1, 1)))
        return L
    p.kisi([cincin(.001, -.02), cincin(.6, -.02), cincin(.96, -.02), cincin(1, -.08), cincin(1.008, -.2), cincin(.99, -.3, .008)], M['rumputp'], True)
    p.kisi([cincin(.995, -.24), cincin(.97, -.62, .02), cincin(.90, -1.0, .03), cincin(.86, -1.1, .015)], M['tanah'], True, halus=False); p.kisi([cincin(.88, -1.04), cincin(.76, -1.6, .05), cincin(.52, -2.3, .07), cincin(.24, -3.0, .06), cincin(.03, -3.5, .02)], M['batu'], True, halus=False)
    for k in range(44): t = k / 44 * PI2; c, s = math.cos(t), math.sin(t); p.bola((a * .985 * math.copysign(abs(c) ** .62, c), b * .985 * math.copysign(abs(s) ** .62, s), -.2 - r.uniform(0, .1)), (.24, .24, r.uniform(.14, .26)), M['rumputt' if k % 3 else 'rumputp'], 8, 5)


def jalan(p):  # trotoar kampus selebar 2,4 m dengan ubin pemandu di tengahnya; 1 satuan = 1 meter
    lonjong(p); p.kotak((0, 0, -.02), (12.6, 2.4, .1), M['jalanp'], b=.02)
    for i in range(21):
        for k in range(4): p.kotak((-6.0 + i * .6, -.9 + k * .6, .031), (.575, .575, .008), M['kremp' if (i + k) % 2 else 'jalanp'], b=.003)
    for y in (-1.26, 1.26): p.kotak((0, y, .01), (12.6, .12, .16), M['batu'], b=.02)
    for i in range(41):
        x = -6.15 + i * .3
        if x > 6.2: break
        p.kotak((x, 0, .042), (.29, .29, .014), M['kuningp'], b=.004); titik = i in (0, 1, 39, 40)
        if titik: [p.bola((x + dx, dy, .05), (.022, .022, .012), M['jinggap'], 6, 3) for dx in (-.09, 0, .09) for dy in (-.09, 0, .09)]
        else: [p.kotak((x, d, .052), (.25, .026, .012), M['jinggap'], b=.004) for d in (-.09, -.03, .03, .09)]
    p.kotak((-1.6, 2.35, .005), (4.4, 1.9, .05), M['jalant'], b=.01); [p.kotak((-3.7 + i * 1.05, 2.4, .034), (.05, 1.7, .008), M['putihm'], b=0) for i in range(5)]
    with p.dorong((-4.05, 3.0, 0)): p.tiang((0, 0, 0), .03, 1.5, M['besi'], 8); p.kotak((0, -.02, 1.45), (.44, .05, .44), M['biruub'], b=.03); p.teks('P', (0, -.05, 1.33), .28, M['putihm'], .02)
    p.pohon(4.4, 2.5, 2.0); p.pohon(1.9, 2.9, 1.7, 'daun2'); p.pohon(-5.4, 2.4, 1.8, 'daun3'); p.pohon(5.6, -2.3, 1.2, 'daun2')
    for x, y, t in ((3.1, 1.9, .34), (3.4, 2.1, .26), (-5.0, -2.1, .34), (5.0, -2.5, .3), (-2.4, -2.7, .26)): p.semak(x, y, t)
    for k in range(18): p.salvia(-4.4 + k * .5 + .1 * math.sin(k * 3), -2.15 - .35 * abs(math.sin(k * 1.7)), .42 + .12 * (k % 3))
    with p.dorong((6.05, 1.75, 0), -.35): p.tiang((-.3, 0, 0), .03, 1.7, M['besi'], 8); p.tiang((.3, 0, 0), .03, 1.7, M['besi'], 8); p.kotak((0, -.02, 1.45), (.92, .05, .56), M['hijaut'], b=.03); p.teks('TITIK KUMPUL', (0, -.05, 1.29), .095, M['putihm'], .01); [p.tambah(np.array([(s * .10, -.055, 1.55), (s * .28, -.055, 1.47), (s * .28, -.055, 1.63)], 'f4'), [(0, 1, 2), (2, 1, 0)], M['putihm'], halus=False) for s in (-1, 1)]


def panggung(p):  # tempat enam orang berdiri di sekitar sirene
    lonjong(p, 5.3, 2.9); p.kotak((0, .1, -.02), (8.6, 3.0, .1), M['jalanp'], b=.03)
    for i in range(14):
        for k in range(5): p.kotak((-3.9 + i * .6, -1.1 + k * .6, .031), (.575, .575, .008), M['kremp' if (i + k) % 2 else 'jalanp'], b=.003)
    for x, y, t, w in ((-4.3, 1.5, 1.7, 'daun1'), (4.4, 1.4, 1.5, 'daun2'), (-3.1, 2.1, 1.3, 'daun3'), (3.2, 2.1, 1.4, 'daun1')): p.pohon(x, y, t, w)
    for k in range(14): p.salvia(-4.2 + k * .65, -1.95 - .3 * abs(math.sin(k * 1.7)), .4 + .1 * (k % 3))
    for x, y in ((-4.7, -.9), (4.7, -.8), (1.6, 2.1), (-1.5, 2.15)): p.semak(x, y, .32)
    p.tiang((0, 1.35, .03), .42, .22, M['jalant'], 24, b=.02); p.pipa([(0, 1.35, .2), (0, 1.35, 3.5)], .085, M['besi'], 12); p.kotak((0, 1.35, 3.35), (.5, .5, .36), M['ungut'], b=.05)
    for x in (-3.0, 3.0): p.pipa([(x, 1.45, 0), (x, 1.45, 2.5)], .045, M['ungut'], 10); p.tiang((x, 1.45, 2.48), .16, .05, M['ungut'], 18, b=.01); p.tiang((x, 1.45, 2.80), .16, .05, M['ungut'], 18, b=.01)


def corong(p):  # pengeras sirene; dipisah supaya bisa bergetar
    for a in (-PI / 2 - .75, -PI / 2 + .75, PI / 2):
        with p.dorong((0, 0, 0), a + PI / 2): p.putar([(.11, .2), (.15, .42), (.23, .64), (.40, .84), (.55, .93), (.52, .91), (.19, .58), (.03, .48)], (0, 0, 0), M['merahp'], 28, rx=PI / 2); p.bola((0, -.64, 0), .11, M['kremp'], 10, 7)


def lampu(p): p.tiang((0, 0, 0), .13, .30, M['lampu'], 18, b=.03)


def podium(p):  # tempat satu tokoh diputar
    p.dasar(1.75); p.tiang((0, 0, -.01), .86, .10, M['ungup'], 48, b=.03); p.tiang((0, 0, .08), .78, .03, M['kremp'], 48, b=.008)
    for k in range(16): a = k / 16 * PI2; p.kotak((math.cos(a) * .66, math.sin(a) * .66, .112), (.17, .07, .008), M['kuningp'], b=.002, rz=a + PI / 2)
    for k in range(9): a = PI * (.08 + k * .105); p.salvia(1.32 * math.cos(a), 1.32 * math.sin(a), .42 + .12 * (k % 3))
    p.semak(-1.25, -.55, .24); p.semak(1.3, -.45, .2)


def dus(p):
    for x, y, z, u, a in ((0, 0, 0, .52, .06), (.03, .02, .52, .42, -.2)): p.kotak((x, y, z + u * .45), (u, u * .95, u * .9), M['kayuk'], b=.012, rz=a); p.kotak((x, y, z + u * .902), (u * .2, u * .94, .006), M['kremp'], b=0, rz=a); p.kotak((x, y, z + u * .45), (u * .2, u * .955, u * .905), M['kremp'], b=0, rz=a)


def papan(p):  # papan promosi yang bisa dilipat
    for s in (-1, 1): p.kotak((0, s * .17, .46), (.62, .03, .95), M['ungup' if s < 0 else 'ungut'], b=.015, rx=s * .19)
    p.kotak((0, -.205, .47), (.52, .012, .78), M['kremp'], b=.01, rx=-.19); p.teks('PROMO', (0, -.235, .60), .13, M['ungut'], .008, rx=PI / 2 - .19); p.teks('KOPI', (0, -.20, .38), .17, M['jinggap'], .008, rx=PI / 2 - .19)


if __name__ == '__main__':
    mau = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; asli = dict(M)
    for n in range(6):
        if mau and f'pulau{n}' not in mau: continue
        M.update(asli)
        if n == 1: M['kuningp'] = lapis('gelombang', 'kuningp')
        if n == 4: M['airp'] = lapis('air', 'airp')
        p = Pulau(n); globals()[f'misi{n}'](p); simpan(f'pulau{n}', [(f'pulau{n}', p)])
    M.update(asli)
    if not mau or 'alas' in mau: p = Pulau(4); p.dasar(6.5); simpan('alas', [('alas', p)])
    if not mau or 'salvia' in mau:
        T = [];
        for f in ('tp_batang', 'tp_kuncup', 'tp_kuntum'): p = Pulau(3); TT.R = p; getattr(TT, f)(); T.append((f[3:], p))
        simpan('salvia', T)
    if not mau or 'jalur' in mau:
        T = []
        for f in (jalan, bangku, dus, papan): p = Pulau(3); f(p); T.append((f.__name__, p))
        p = Pulau(3); motor(p, 'matik-harian', rz=0, D=1, padat=False); T.insert(1, ('motor', p)); simpan('jalur', T)
    if not mau or 'panggung' in mau:
        M['lampu'] = lapis('lampu', 'kremp'); T = []
        for f in (panggung, corong, lampu, podium): p = Pulau(3); f(p); T.append((f.__name__, p))
        simpan('panggung', T)
