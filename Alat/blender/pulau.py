"""Lima pulau melayang untuk layar Pilih Misi, dirender ke PNG tembus pandang.
bl.sh pulau.py [nomor…]  → Assets/_RWB/Gambar/pulau0.png … pulau4.png"""
from perabot import *
import sys, random
bersih(); M = siapkan(); PI2 = PI * 2
W = dict(rumputp='#7fc24a', rumputt='#5ea33a', tanah='#a8663c', tanaht='#7b4128', batu='#8d7f96', batut='#64566f', dinding='#fff3dc', dindingb='#dfe9f4', biruub='#2f6fb5', genteng='#d9653b', gentengt='#b14a2c', kayuk='#a96d3d', ungup='#7c54d6', ungut='#42225c', jinggap='#ff9642', kuningp='#ffd45e', tosca='#1fa398', kremp='#fff0ce', merahp='#e2453c', daun1='#4fa04a', daun2='#78bf52', daun3='#2f8557', batang='#7a4f33', jalanp='#d8cbb8', jalant='#5a5266', airp='#3a7f9c', airbuih='#d8eef2', awan='#e9e0f2', awangelap='#6d6384', kacap='#8fd3e8', besi='#8a8f9c', karungp='#dcc79a', kopi='#6b3f28')
for n, w in W.items(): M[n] = bahan(n, w, kasar=.72 if n not in ('kacap', 'airp') else .18)
M['nyalak'] = bahan('nyalak', '#ffd98a', kasar=.5, nyala=2.4); M['nyalam'] = bahan('nyalam', '#ff5a44', kasar=.5, nyala=2.2)


class Pulau(Ruang):
    def __init__(s, n): super().__init__(f'p{n}'); s.r = random.Random(n * 13 + 5)

    def dasar(s, R=3.1, atas='rumputp', sela=0):
        """Pulau batu meruncing ke bawah dengan tepi rumput yang menjuntai."""
        r = s.r; N = 40; ben = [1 + .09 * math.sin(k / N * PI2 * 3 + 1.3) + .05 * math.sin(k / N * PI2 * 7) + r.uniform(-.015, .015) for k in range(N)]
        def cincin(f, z, g=0): return [(R * f * ben[k] * (1 + g * r.uniform(-1, 1)) * math.cos(k / N * PI2), R * f * ben[k] * (1 + g * r.uniform(-1, 1)) * math.sin(k / N * PI2), z + g * r.uniform(-1, 1)) for k in range(N)]
        s.kisi([cincin(.001, 0), cincin(.6, .02), cincin(.94, .0), cincin(1.0, -.07), cincin(1.01, -.17), cincin(.985, -.27, .012)], M[atas], True)
        s.kisi([cincin(.99, -.20), cincin(.965, -.55, .03), cincin(.86, -.9, .05), cincin(.80, -1.0, .02)], M['tanah'], True, halus=False)
        s.kisi([cincin(.83, -.94), cincin(.70, -1.45, .09), cincin(.48, -2.05, .12), cincin(.24, -2.65, .10), cincin(.03, -3.1, .02)], M['batu'], True, halus=False)
        for _ in range(7): a = r.uniform(0, PI2); f = r.uniform(.45, .8); s.bola((R * f * math.cos(a), R * f * math.sin(a), -.95 - (.85 - f) * 2.6), (r.uniform(.2, .42),) * 3, M[r.choice(['batut', 'tanaht', 'batu'])], 6, 4)
        for k in range(26): a = k / 26 * PI2; q = ben[int(k / 26 * N)]; s.bola((R * q * .975 * math.cos(a), R * q * .975 * math.sin(a), -.16 - r.uniform(0, .10)), (.20, .20, r.uniform(.12, .24)), M['rumputt' if k % 3 else atas], 8, 5)
        for _ in range(4): a = r.uniform(0, PI2); d = R * r.uniform(1.15, 1.35); s.bola((d * math.cos(a), d * math.sin(a), r.uniform(-1.9, -.7)), (r.uniform(.09, .2),) * 3, M['batu'], 6, 4)

    def pohon(s, x, y, t=1.0, w='daun1'):
        s.tiang((x, y, 0), .07 * t, .75 * t, M['batang'], 8, r2=.05 * t)
        for dx, dy, dz, q in ((0, 0, 1.05, .46), (.24, .1, .86, .33), (-.22, -.08, .88, .35), (.02, -.2, .80, .30), (0, .06, 1.38, .28)): s.bola((x + dx * t, y + dy * t, dz * t), (q * t, q * t, q * .88 * t), M[w], 10, 7)

    def semak(s, x, y, t=.3, w='daun2'):
        for i in range(4): a = i * 1.7; s.bola((x + math.cos(a) * t * .5, y + math.sin(a) * t * .5, t * .4), (t * .62,) * 3, M[w], 8, 6)

    def salvia(s, x, y, t=.55):
        s.pipa([(x, y, 0), (x + .02, y, t)], .013, M['daun3'], 5)
        for i in range(7): z = t * (.34 + i * .10); q = .055 * (1 - i * .09); [s.bola((x + math.cos(a + i) * .045, y + math.sin(a + i) * .045, z), (q, q, q * .8), M['ungup'], 6, 4) for a in (0, 2.1, 4.2)]

    def rute(s, T, w='kuningp'):
        """Jejak titik di tanah, seperti jalur di peta."""
        for (x0, y0), (x1, y1) in zip(T, T[1:]):
            n = max(1, int(math.dist((x0, y0), (x1, y1)) / .26))
            for i in range(n): u = i / n; s.tiang((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, .015), .062, .03, M[w], 10, b=.01)

    def kursiroda(s, x, y, a=0):
        with s.dorong((x, y, 0), a):
            for z in (-.2, .2): s.pipa([(z, math.cos(k / 18 * PI2) * .23, .24 + math.sin(k / 18 * PI2) * .23) for k in range(18)], .024, M['ungut'], 6, True)
            s.bantal((0, 0, .32), (.34, .36, .09), M['tosca']); s.bantal((0, .19, .52), (.34, .07, .36), M['tosca'])
            for z in (-.14, .14): s.bola((z, -.28, .07), .07, M['ungut'], 8, 5)

    def kerucut(s, x, y): s.kotak((x, y, .02), (.24, .24, .03), M['jinggap'], b=.008); s.putar([(.09, .03), (.065, .16)], (x, y, 0), M['jinggap'], 12); s.putar([(.066, .16), (.05, .23)], (x, y, 0), M['kremp'], 12); s.putar([(.05, .23), (.02, .36)], (x, y, 0), M['jinggap'], 12)


def jendela(p, x0, x1, z0, n, y, l, t, m='kacap', bingkai='kremp'):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; p.kotak((x, y - .012, z0), (l + .07, .05, t + .07), M[bingkai], b=.008); p.kotak((x, y - .03, z0), (l, .05, t), M[m], b=.004); p.kotak((x, y - .055, z0), (.02, .02, t), M[bingkai], b=0)


def atap(p, c, l, d, t, m='genteng', lebih=.18):
    x, y, z = c; a, b = l / 2 + lebih, d / 2 + lebih; r = max(.02, l / 2 - d / 2 + .1); P = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-r, 0, t), (r, 0, t)]; p.tambah(np.array(P, 'f4') + np.array(c, 'f4'), [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (3, 2, 1, 0)], M[m], halus=False)
    for i in range(1, 6):
        u = i / 6; w = a + (r - a) * u; v = -b * (1 - u); p.pipa([(x - w, y + v, z + t * u + .012), (x + w, y + v, z + t * u + .012)], .018, M['gentengt'], 5)
    p.pipa([(x - r, y, z + t + .02), (x + r, y, z + t + .02)], .05, M['gentengt'], 8)


def misi0(p):  # Rumah Layanan: rumah kecil hangat dengan ramp
    p.dasar(); p.kotak((0, .75, .06), (3.3, 2.0, .16), M['jalanp'], b=.02); p.kotak((0, .85, .78), (2.9, 1.6, 1.35), M['dinding'], b=.03); atap(p, (0, .85, 1.46), 2.9, 1.6, .95)
    p.kotak((-.55, .03, .62), (.62, .07, 1.05), M['kayuk'], b=.02); p.bola((-.36, -.02, .6), .035, M['kuningp'], 8, 5); jendela(p, .05, 1.35, .82, 2, .06, .46, .52, 'nyalak')
    for x in (-1.2, .12): p.tiang((x, -.32, .12), .055, 1.05, M['kremp'], 10)
    p.kotak((-.54, -.15, 1.2), (1.6, .72, .09), M['ungup'], b=.03); p.kotak((-.54, -.52, 1.2), (1.6, .04, .22), M['ungut'], b=.015); p.teks('LAYANAN', (-.54, -.545, 1.155), .15, M['kremp'], .02)
    p.prisma([(-.95, -.32), (-.15, -.32), (-.15, -1.45), (-.95, -1.45)], .02, .03, M['jalanp']); P = np.array([(-.95, -.30, .14), (-.15, -.30, .14), (-.15, -1.35, .02), (-.95, -1.35, .02)], 'f4'); p.tambah(P, [(0, 3, 2, 1)], M['kremp'], halus=False)
    for x in (-1.0, -.1): p.pipa([(x, -.34, .14), (x, -.34, .5), (x, -1.32, .36), (x, -1.32, 0)], .025, M['besi'], 6)
    p.rute([(-.55, -1.5), (-.4, -1.95), (.3, -2.3), (1.1, -2.15)]); p.pohon(1.95, 1.2, 1.25); p.pohon(-2.2, .9, 1.05, 'daun2'); p.semak(1.55, -.15); p.semak(1.0, -.18, .24, 'daun1'); p.semak(-2.0, -.5, .28)
    for x, y in ((1.7, -1.0), (1.9, -.85), (2.05, -1.1), (-1.6, -1.3), (-1.75, -1.1)): p.salvia(x, y, .5 + p.r.uniform(0, .15))
    p.pipa([(1.35, -1.25, 0), (1.35, -1.25, 1.25)], .035, M['ungut'], 8); p.bola((1.35, -1.25, 1.32), .13, M['nyalak'], 10, 7)


def misi1(p):  # sirene yang menggema di antara gedung
    p.dasar(); p.kotak((-1.35, 1.15, .85), (1.5, 1.1, 1.7), M['dinding'], b=.03); p.kotak((-1.35, 1.15, 1.74), (1.66, 1.26, .12), M['biruub'], b=.02)
    for z in (.5, 1.2): jendela(p, -2.0, -.7, z, 3, .60, .28, .36)
    p.pohon(1.9, 1.3, 1.2); p.pohon(2.25, .2, .85, 'daun2'); p.pohon(-2.4, -.4, .8, 'daun3')
    p.tiang((.35, .2, 0), .22, .18, M['jalant'], 14); p.pipa([(.35, .2, .1), (.35, .2, 2.75)], .075, M['besi'], 10); p.kotak((.35, .2, 2.6), (.42, .42, .32), M['ungut'], b=.04)
    for a in (-PI / 2 - .62, -PI / 2 + .62, PI / 2 - .2):
        with p.dorong((.35, .2, 2.6), a + PI / 2): p.putar([(.09, .16), (.12, .36), (.19, .55), (.34, .74), (.47, .82), (.44, .80), (.16, .5), (.02, .42)], (0, 0, 0), M['merahp'], 22, rx=PI / 2); p.bola((0, -.55, 0), .09, M['kremp'], 8, 6)
    p.bola((.35, .2, 2.86), .14, M['nyalam'], 12, 8)
    for i, q in enumerate((1.25, 1.75, 2.25)):
        for s_, a0 in ((-1, -PI / 2 - .62), (1, -PI / 2 + .62)): p.pipa([(.35 + math.cos(a0 + t) * q, .2 + math.sin(a0 + t) * q, 2.6 + (i * .02)) for t in np.linspace(-.26, .26, 9)], .045 - i * .008, M['kuningp'], 8)
    p.rute([(.3, -.3), (.1, -.95), (-.6, -1.5), (-1.3, -1.7)]); p.kursiroda(-.95, -1.05, .5); p.semak(1.3, -.7); p.semak(-1.8, .1, .25, 'daun1')
    with p.dorong((1.35, -1.45, 0), -.2): p.pipa([(-.4, 0, 0), (-.4, 0, .75)], .03, M['kayuk'], 6); p.pipa([(.4, 0, 0), (.4, 0, .75)], .03, M['kayuk'], 6); p.kotak((0, -.02, .72), (1.05, .06, .6), M['kremp'], b=.02); p.teks('!', (0, -.06, .56), .34, M['merahp'], .03)
    for x, y in ((.9, -2.1), (1.1, -2.2), (-2.0, -1.2)): p.salvia(x, y)


def misi2(p):  # Gedung F yang berguncang: pulau terbelah, puing melayang
    p.dasar(3.1, 'rumputt'); r = p.r
    with p.dorong((0, .75, 0), .10):
        for i in range(4):
            z = .42 + i * .74; g = r.uniform(-.05, .05); p.kotak((g, 0, z), (3.1, 1.5, .70), M['dinding'], b=.02, ry=.012 * (-1) ** i); p.kotak((g, 0, z + .37), (3.26, 1.64, .08), M['biruub'], b=.015, ry=.012 * (-1) ** i)
            for k in range(5): x = -1.24 + k * .62; p.kotak((x + g, -.765, z + .02), (.44, .05, .42), M['nyalak' if (i + k) % 4 == 0 else 'kacap'], b=.006); p.kotak((x + g, -.79, z - .24), (.5, .06, .09), M['jinggap'], b=.01)
        p.kotak((0, 0, 3.02), (2.2, 1.0, .16), M['biruub'], b=.02); p.teks('F', (0, -.87, 2.50), .5, M['ungut'], .05)
        T = [(-.95, 3.0), (-.72, 2.62), (-.98, 2.25), (-.62, 1.85), (-.84, 1.42), (-.44, 1.05), (-.6, .6), (-.3, .1)]
        for (a, b), (c, d) in zip(T, T[1:]): w = .035; P = np.array([(a - w, -.80, b), (a + w, -.80, b), (c + w, -.80, d), (c - w, -.80, d)], 'f4'); p.tambah(P, [(0, 1, 2, 3), (3, 2, 1, 0)], M['ungut'], halus=False)
    T = [(-.3, -.05), (-.1, -.5), (.35, -.85), (.15, -1.35), (.6, -1.8), (.5, -2.5), (.8, -3.05)]
    for (a, b), (c, d) in zip(T, T[1:]): w = .11; P = np.array([(a - w, b, .035), (a + w, b, .035), (c + w, d, .035), (c - w, d, .035)], 'f4'); p.tambah(P, [(0, 1, 2, 3), (3, 2, 1, 0)], M['ungut'], halus=False)
    for _ in range(26): a = r.uniform(-PI, 0); d = r.uniform(1.2, 2.9); q = r.uniform(.05, .19); p.kotak((d * math.cos(a), d * math.sin(a) + .2, r.choice([q * .5, q * .5, r.uniform(.4, 2.2)])), (q * 1.4, q, q * .8), M[r.choice(['dinding', 'batu', 'dinding', 'biruub'])], b=.01, rz=r.uniform(0, 3), rx=r.uniform(-.6, .6))
    p.rute([(-1.15, -.45), (-1.5, -1.0), (-1.4, -1.7), (-.8, -2.1)]); p.kerucut(1.5, -1.0); p.kerucut(1.15, -1.5); p.pohon(2.35, .4, .9, 'daun3'); p.kursiroda(-2.1, -1.1, -.6)
    for s_ in (-1, 1): [p.pipa([(s_ * (2.05 + i * .28), .7 + math.sin(t * 9) * .0, 1.0 + t * 1.5 + i * .12) if False else (s_ * (2.05 + i * .28 + .09 * math.sin(t * 12)), .3, .9 + t * (1.5 - i * .3)) for t in np.linspace(0, 1, 14)], .035, M['kuningp'], 6) for i in range(2)]


def misi3(p):  # Jeda: warung kopi, bangku, tawa
    p.dasar(); p.kotak((.2, .95, .55), (2.5, 1.1, 1.05), M['kayuk'], b=.03); p.kotak((.2, .36, 1.06), (2.6, .42, .09), M['kremp'], b=.02); p.kotak((.2, 1.45, 1.6), (2.5, .12, 1.3), M['dinding'], b=.02)
    for x in (-1.0, 1.4): p.tiang((x, .45, 1.05), .045, 1.05, M['kayuk'], 8)
    for i in range(8):
        x = -1.22 + i * .37; w = M['jinggap' if i % 2 else 'kremp']; P = np.array([(x, 1.55, 2.42), (x + .37, 1.55, 2.42), (x + .37, .02, 2.02), (x, .02, 2.02)], 'f4'); p.tambah(np.concatenate([P, P - np.array([0, 0, .05], 'f4')]), [(0, 3, 2, 1), (4, 5, 6, 7), (3, 7, 6, 2)], w, halus=False); p.putar([(.001, -.17), (.12, -.14), (.185, 0)], (x + .185, .02, 2.03), w, 12)
    p.kotak((.2, -.02, 2.62), (1.7, .08, .42), M['ungut'], b=.03, rx=-.1); p.teks('KANTIN', (.2, -.075, 2.54), .24, M['kuningp'], .03)
    for x in (-.5, .1, .7): p.putar([(.055, 0), (.075, .15), (.066, .15), (.05, .02)], (x, .34, 1.1), M['kremp'], 12); p.tiang((x, .34, 1.22), .066, .015, M['kopi'], 12, b=.002)
    p.putar([(.0, 1.02), (.62, 1.05), (.62, 1.10), (.0, 1.12)], (-1.25, -1.1, -.45), M['kremp'], 20); p.tiang((-1.25, -1.1, 0), .06, .62, M['ungut'], 10)
    for a in (.4, 2.4, 4.4): x, y = -1.25 + math.cos(a) * .95, -1.1 + math.sin(a) * .95; p.tiang((x, y, .36), .23, .08, M['tosca'], 14, b=.02); p.tiang((x, y, 0), .04, .38, M['ungut'], 8)
    p.putar([(.085, 0), (.12, .24), (.105, .24), (.08, .03)], (-1.1, -1.05, .67), M['ungup'], 14); p.putar([(.075, 0), (.10, .2), (.088, .2), (.07, .03)], (-1.45, -1.2, .67), M['jinggap'], 14)
    for q in (-.05, .05): p.pipa([(-1.1 + q + .03 * math.sin(t * 9), -1.05, .98 + t * .5) for t in np.linspace(0, 1, 9)], .014, M['awan'], 5)
    p.pipa([(1.6, -1.4, 0), (1.6, -1.4, 1.75)], .045, M['ungut'], 8); T = [(1.6 - 2.6 * t, -1.4 + 1.3 * t + 0, 1.72 + .55 * t - .55 * math.sin(t * PI)) for t in np.linspace(0, 1, 15)]; p.pipa(T, .014, M['ungut'], 5)
    for i in range(1, 14, 2): p.bola((T[i][0], T[i][1], T[i][2] - .09), .075, M['nyalak'], 8, 6)
    p.pohon(2.2, .9, 1.15); p.pohon(-2.3, .7, 1.0, 'daun2'); p.semak(2.0, -.5, .28); p.rute([(.4, -.35), (.7, -1.0), (.5, -1.8), (-.2, -2.3)])
    for x, y in ((2.0, -1.3), (2.15, -1.05), (-2.4, -.6)): p.salvia(x, y)


def misi4(p):  # Samantha Krida di tengah banjir
    p.dasar(3.1, 'tanaht'); r = p.r; N = 34
    def h(x, y): return .30 + .05 * math.sin(x * 3.1 + y * 1.7) + .035 * math.sin(y * 5.2 - x * 1.1)
    G = [[(q * math.cos(a) * (1 + .09 * math.sin(a * 3 + 1.3) + .05 * math.sin(a * 7)), q * math.sin(a) * (1 + .09 * math.sin(a * 3 + 1.3) + .05 * math.sin(a * 7)), 0) for a in np.linspace(0, PI2, N * 2, endpoint=False)] for q in np.linspace(.01, 3.1, 22)]; G = np.array(G); G[..., 2] = [[h(x, y) for x, y, _ in b] for b in G]; p.kisi(G, M['airp'], True)
    def tepi(a, k=0): return (3.1 + k) * (1 + .09 * math.sin(a * 3 + 1.3) + .05 * math.sin(a * 7))
    for ac, lb in ((-2.55, .30), (-1.62, .46), (-.62, .34)):  # air terjun dari bibir pulau
        A_ = np.linspace(ac - lb, ac + lb, 19); pj = [r.uniform(.9, 1.9) * (1 - .55 * abs((a - ac) / lb) ** 2) for a in A_]
        for m, geser, awal, ambil in (('airp', 0, 0, 1), ('airbuih', .03, 0, 3)):
            G = []
            for k, z, q in ((-.10, .33, 0), (.02, .29, 0), (.10, .12, 0), (.13, -.25, .25), (.14, 0, .62), (.12, 0, 1)): G.append([(tepi(a, k + geser) * math.cos(a), tepi(a, k + geser) * math.sin(a), z if q == 0 else -.05 - pj[i] * q) for i, a in enumerate(A_)])
            if ambil == 1: p.kisi(G, M[m], halus=True); continue
            for i in range(1, 18, 3): p.kisi([[b[i], tuple((np.array(b[i]) * .62 + np.array(b[i + 1]) * .38).tolist())] for b in G], M[m])
        for a in A_[::2]: p.bola((tepi(a, .05) * math.cos(a), tepi(a, .05) * math.sin(a), .29), (.10, .10, .06), M['airbuih'], 8, 5)
    for i in range(16): a = r.uniform(-PI, .1); q = r.uniform(1.6, 2.9); x, y = q * math.cos(a), q * math.sin(a); p.pipa([(x + t, y + .05 * math.sin(t * 9), h(x + t, y) + .012) for t in np.linspace(-.22, .22, 7)], .016, M['airbuih'], 5)
    p.kotak((0, .75, .42), (4.1, 2.35, .36), M['jalanp'], b=.03); p.kotak((0, .85, 1.12), (3.5, 1.8, 1.1), M['dinding'], b=.03)
    s_ = [(-1.95, 0), (-1.95, .10)] + [(-1.95 * math.cos(t), .10 + .82 * math.sin(t)) for t in np.linspace(0, PI, 17)] + [(1.95, 0)]; s_ = [q for i, q in enumerate(s_) if i == 0 or q != s_[i - 1]]; p.prisma(s_[::-1], -.12, 1.95, M['tosca'], sumbu='y', c=(0, 1.8, 1.66)); p.prisma([(-1.78, 0)] + [(-1.78 * math.cos(t), .02 + .70 * math.sin(t)) for t in np.linspace(.01, PI - .01, 15)] + [(1.78, 0)], -.06, .02, M['dindingb'], sumbu='y', c=(0, -.12, 1.68))
    jendela(p, -1.6, 1.6, 1.22, 7, -.06, .26, .62, 'nyalak'); p.kotak((0, -.35, 1.05), (1.3, .8, .09), M['ungup'], b=.03); [p.tiang((x, -.66, .58), .05, .48, M['kremp'], 10) for x in (-.55, .55)]; p.kotak((0, -.05, .86), (.72, .08, .6), M['kayuk'], b=.02)
    p.teks('SAMANTHA KRIDA', (0, -.17, 1.98), .16, M['ungut'], .02)
    for i in range(13): x = -1.9 + i * .315; [p.bantal((x + (.15 if j else 0), -1.0 - .02 * j, .40 + j * .13), (.33, .24, .15), M['karungp'], rz=r.uniform(-.1, .1), n=8, k=5) for j in range(2) if abs(x) > .45]
    p.kotak((-1.9, -1.75, .36), (.36, .28, .24), M['kayuk'], b=.01, rz=.5, rx=.25); p.kotak((1.7, -1.9, .33), (.9, .12, .05), M['kayuk'], b=.01, rz=-.4, ry=.08); p.kerucut(2.2, -1.2)
    for x, y, z, q in ((-1.3, .9, 3.55, .55), (-.6, .8, 3.75, .72), (.2, .9, 3.72, .8), (1.0, .8, 3.6, .66), (1.6, .95, 3.48, .45), (-.2, .4, 3.48, .55), (.7, .4, 3.45, .5)): p.bola((x, y, z), (q, q * .8, q * .62), M['awangelap'], 14, 9)
    for _ in range(46): x, y, z = r.uniform(-2.2, 2.2), r.uniform(-1.6, 1.4), r.uniform(1.0, 3.2); (z < 2.75 and y > -.3 and abs(x) < 1.9) or p.pipa([(x, y, z), (x - .05, y, z - .26)], .011, M['airbuih'], 4)
    p.prisma([(1.05, 3.25), (1.42, 3.25), (1.2, 2.86), (1.48, 2.86), (.92, 2.22), (1.10, 2.68), (.86, 2.68)][::-1], -.05, .05, M['nyalak'], sumbu='y', c=(.3, .25, 0))


def foto(n, contoh=72):
    s = bpy.context.scene
    for o in list(s.objects): bpy.data.objects.remove(o)
    p = Pulau(n); globals()[f'misi{n}'](p); o = p.objek(); q = o.modifiers.new('b', 'BEVEL'); q.width = .012; q.segments = 1; q.limit_method = 'ANGLE'
    s.world = s.world or bpy.data.worlds.new('w'); s.world.use_nodes = True; bg = s.world.node_tree.nodes.get('Background') or s.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.62, .50, .86, 1); bg.inputs[1].default_value = .85
    def L(jenis, p_, ke, k, w, u):
        l = bpy.data.lights.new('l', jenis); l.energy = k; l.color = w; b = bpy.data.objects.new('l', l); s.collection.objects.link(b); b.location = p_; b.rotation_euler = (Vector(ke) - Vector(p_)).to_track_quat('-Z', 'Y').to_euler()
        if jenis == 'AREA': l.size = u
        else: l.angle = u
    L('SUN', (-5, -5, 7), (0, 0, 0), 3.6, (1, .80, .56), .12); L('AREA', (6, 3, 4), (0, 0, 0), 650, (1, .45, .40), 4); L('AREA', (0, -7, -4), (0, 0, -1), 520, (.55, .40, 1), 5)
    c = bpy.data.cameras.new('c'); c.lens = 62; k = bpy.data.objects.new('c', c); s.collection.objects.link(k); d = Vector((3.4, -12.6, 6.6)); t = Vector((0, 0, .42 if n not in (2, 4) else .75)); k.location = d + t; k.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.camera = k
    r = s.render; r.engine = 'CYCLES'; r.film_transparent = True; r.resolution_x = r.resolution_y = 640; r.resolution_percentage = 100; s.cycles.samples = contoh; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Punchy'; s.view_settings.exposure = .35; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
    r.filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Assets', '_RWB', 'Gambar', f'pulau{n}.png'); bpy.ops.render.render(write_still=True); print('pulau', n, flush=True)


if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[sys.argv.index('--') + 1:]] or range(5): foto(n)
