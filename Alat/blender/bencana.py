"""Abjad timbul Erica One, puing gempa, dan benda yang hanyut saat banjir. Tiap lapis = satu benda berpusat di (0,0,0).
bl.sh bencana.py intip | jadi"""
from perabot import *
import sys, random
from motor import buat as motor
bersih(); M = siapkan(); R = Ruang('bencana'); r = random.Random(11); BENDA = []
for n, w, o in (('muka', '#ffb23c', dict(kasar=.34, nyala=.20)), ('mukaatas', '#ffe08a', dict(kasar=.34, nyala=.24)), ('tintaungu', '#2c143e', dict(kasar=.5)), ('krem2', '#fff0ce', dict(kasar=.55, nyala=.25)), ('gipsumpecah', '#ece8de', dict(kasar=.95)), ('beton', '#a29c93', dict(kasar=.95)), ('bata', '#b1603f', dict(kasar=.95)), ('kertas', '#fbf8ee', dict(kasar=.9, dua=True)), ('birujerigen', '#2b77b8', dict(kasar=.35)), ('kardus', '#c1935c', dict(kasar=.9)), ('karung', '#d9c7a0', dict(kasar=.95)), ('kayubasah', '#5d4632', dict(kasar=.6))):
    M[n] = bahan(n, w, **o)
PAYUNG = (('payung0', '#e2574a', '#ffd9a0'), ('payung1', '#1a9a90', '#f4f1ea'), ('payung2', '#7c54d6', '#ffd35c'), ('payung3', '#2f5fa8', '#f4f1ea'), ('payung4', '#f0a63a', '#7f2f45'))


def benda(f): BENDA.append(f.__name__); R.lapis = f.__name__; f(); return f


def lapis(n): BENDA.append(n); R.lapis = n


# ---------- abjad ----------
def huruf(c):
    """Tiga lapis: tepi krem di belakang, badan ungu, muka jingga yang bagian atasnya lebih terang."""
    lapis('h_' + {'!': 'seru', '?': 'tanya', ':': 'titik'}.get(c, c))
    def bentuk(geser, tebal, tumpul):
        k = bpy.data.curves.new('t', 'FONT'); k.body = c; k.size = 1.35; k.offset = geser; k.extrude = tebal; k.bevel_depth = tumpul; k.bevel_resolution = 1; k.resolution_u = 4; k.align_x = 'CENTER'
        k.font = bpy.data.fonts.load(os.path.join(AKAR, 'Assets/_RWB/Antarmuka/EricaOne-Regular.ttf'), check_existing=True); o = bpy.data.objects.new('t', k); bpy.context.scene.collection.objects.link(o)
        b = bmesh.new(); b.from_mesh(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); bpy.data.objects.remove(o); return b
    d0 = bentuk(0, .1, 0); dasar = np.array([v.co[:2] for v in d0.verts], 'f4'); d0.free()
    def lap(geser, tebal, y, m, tumpul):
        b = bentuk(geser, tebal, tumpul)
        if geser > 0:  # sudut lancip tidak boleh menjulur jadi duri
            for v in b.verts:
                p = np.array(v.co[:2], 'f4'); q = dasar[np.argmin(((dasar - p) ** 2).sum(1))]; e = p - q; l = float(np.hypot(*e)); mx = (geser + tumpul) * 1.45
                if l > mx: v.co[0], v.co[1] = (q + e / l * mx).tolist()
        else: bmesh.ops.bisect_plane(b, geom=[*b.verts, *b.edges, *b.faces], plane_co=(0, .52, 0), plane_no=(.10, 1, 0))
        b.verts.index_update(); P = np.array([v.co for v in b.verts], 'f4'); F = [tuple(v.index for v in f.verts) for f in b.faces]; b.free(); T = [np.mean([P[i][1] + P[i][0] * .10 for i in f]) > .52 for f in F]; P = np.stack([P[:, 0], -P[:, 2] + y, P[:, 1]], 1)
        for f, w in ([([x for x, a in zip(F, T) if not a], 'muka'), ([x for x, a in zip(F, T) if a], 'mukaatas')] if m == 'muka' else [(F, m)]):
            if f: q = sorted({i for x in f for i in x}); ix = {a: j for j, a in enumerate(q)}; R.tambah(P[q], [tuple(ix[i] for i in x) for x in f], M[w])
    lap(.055, .05, .10, 'krem2', .012); lap(.030, .13, 0, 'tintaungu', .012); lap(-.012, .07, -.12, 'muka', .022)


for c in 'ABCDEFGHIJKLMNOPRSTUVWXY0123456789!?': huruf(c)


# ---------- gempa ----------
def pecahan(l, t, tebal, m, n=9, kasar=.28, z=0):
    a = sorted(r.uniform(0, 2 * PI) for _ in range(n)); P = [(math.cos(x) * l / 2 * r.uniform(1 - kasar, 1), math.sin(x) * t / 2 * r.uniform(1 - kasar, 1)) for x in a]; R.prisma(P, z, z + tebal, m)


for i in range(3):
    lapis(f'plafon{i}'); pecahan(.62 - i * .1, .60 - i * .14, .014, M['gipsumpecah'], 8 + i); pecahan(.50 - i * .1, .5 - i * .14, .004, M['plafon'], 8, .3, .014)
for i in range(4):
    lapis(f'puing{i}'); n = 7; P = []; F = []
    for k, z in enumerate((-.5, .1, .5)):
        for j in range(n): q = (.5 if k == 1 else .32) * r.uniform(.7, 1.1); P.append((math.cos(j / n * 2 * PI) * q, math.sin(j / n * 2 * PI) * q * .8, z * r.uniform(.6, .9)))
    F = [tuple(range(n))[::-1], tuple(range(2 * n, 3 * n))] + [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in (0, 1) for j in range(n)]
    R.tambah(np.array(P, 'f4') * .16, F, M[('beton', 'gipsumpecah', 'bata', 'beton')[i]], halus=False)


@benda
def pecahkaca():  # serpihan kaca di lantai
    for i in range(34): d = r.uniform(0, 1) ** .7 * .85; a = r.uniform(0, 2 * PI); s = r.uniform(.02, .10); R.prisma([(math.cos(a) * d + math.cos(b) * s, math.sin(a) * d + math.sin(b) * s * r.uniform(.4, 1)) for b in sorted(r.uniform(0, 2 * PI) for _ in range(4))], .002, .007, M['kaca'])


@benda
def tumpahbuku():  # buku dan kertas berserakan
    for i in range(9):
        with R.dorong((r.uniform(-.6, .6), r.uniform(-.45, .45), .02 + (i % 3) * .012), r.uniform(0, 6)): w = M[('kainmerah', 'kainnavy', 'kainteal', 'kainjingga', 'hijau')[i % 5]]; R.kotak((0, 0, .004), (.17, .24, .006), w, b=.001); R.kotak((0, 0, .02), (.16, .23, .026), M['kertas'], b=.001); R.kotak((0, 0, .036), (.17, .24, .006), w, b=.001)
    for i in range(16): R.kotak((r.uniform(-1, 1), r.uniform(-.8, .8), .004 + i * .0006), (.21, .297, .001), M['kertas'], b=0, rz=r.uniform(0, 6))


@benda
def potpecah():
    for i in range(7): a = i / 7 * 2 * PI + r.uniform(-.3, .3); R.kotak((math.cos(a) * r.uniform(.2, .45), math.sin(a) * r.uniform(.2, .45), .05), (.16, .02, .12), M['bata'], b=.004, rz=r.uniform(0, 6), rx=r.uniform(.5, 1.4))
    R.bola((0, 0, .02), (.34, .28, .07), M['tanah'], 12, 6)
    for i in range(9): a = r.uniform(-.7, .7); R.pipa([(0, 0, .07), (.22, a * .22, .12), (.42 + r.uniform(0, .15), a * .5, .05)], .006, M['daun1'], 5); R.kisi(np.array([[(.22, a * .22, .13), (.24, a * .22 + .03, .13)], [(.38, a * .42 - .06, .10), (.38, a * .42 + .06, .10)], [(.62, a * .7, .04), (.62, a * .7 + .005, .04)]], 'f4'), M['daun2'])


@benda
def kursijatuh():
    s = len(R.B); kursi_lipat(R, M, (0, 0, 0), 0, 'kainnavy')
    for i in range(s, len(R.B)): P, *q = R.B[i]; P = (P - np.array((0, 0, .25), 'f4')) @ Rm(.5, 0, 1.45).T + np.array((0, 0, .24), 'f4'); R.B[i] = (P, *q)


@benda
def lampugantung():  # lampu plafon yang lepas sebelah, digantung dari (0,0,0)
    R.kotak((.12, 0, -.62), (1.16, .30, .05), M['putih'], b=.008, ry=.62); R.kotak((.10, 0, -.655), (1.06, .24, .012), M['lampu'], b=.002, ry=.62)
    for x, z in ((-.38, -.28), (-.30, -.31)): R.pipa([(x + .1, .05, 0), (x + .02, .06, z * .5), (x, .04, z)], .006, M['hitam'], 5)
    R.pipa([(.4, -.05, 0), (.52, -.08, -.22), (.46, -.02, -.40)], .005, M['merah'], 5); R.kotak((0, 0, .002), (1.24, .62, .01), M['hitam'], b=0)


# ---------- banjir ----------
@benda
def jerigen(): R.bantal((0, 0, .02), (.24, .36, .20), M['birujerigen'], e=.42); R.pipa([(0, -.1, .11), (0, -.08, .16), (0, .06, .16), (0, .08, .11)], .014, M['birujerigen'], 6); R.tiang((0, .14, .10), .025, .05, M['putih'], 10)


@benda
def kardus(): R.kotak((0, 0, .04), (.42, .32, .24), M['kardus'], b=.004, rx=.12, ry=.08); R.kotak((0, .02, .165), (.06, .32, .004), M['karung'], b=0, rx=.12, ry=.08)


@benda
def ember(): R.putar([(.10, 0), (.13, .22), (.145, .23), (.145, .245), (.12, .235), (.09, .02), (.001, .02)], (0, 0, 0), M['merah'], 16, rx=1.2); R.pipa([(-.14, -.2, .08), (-.08, -.32, .10), (.08, -.32, .10), (.14, -.2, .08)], .005, M['besi'], 5)


@benda
def balok(): R.kotak((0, 0, .02), (1.7, .16, .05), M['kayubasah'], b=.006, ry=.03); R.kotak((.2, .14, .05), (1.1, .12, .04), M['kayubasah'], b=.006, rz=.35)


@benda
def ranting():
    R.pipa([(-.8, 0, .02), (-.2, .06, .06), (.5, -.05, .04), (1.0, .1, .02)], .035, M['kayutua'], 7)
    for i in range(26): x = r.uniform(-.2, 1.1); y = r.uniform(-.38, .38); s = r.uniform(.10, .20); a = r.uniform(0, 6); R.kisi(np.array([[(x, y, .05), (x, y, .05)], [(x + math.cos(a) * s * .5 - math.sin(a) * s * .3, y + math.sin(a) * s * .5 + math.cos(a) * s * .3, .09), (x + math.cos(a) * s * .5 + math.sin(a) * s * .3, y + math.sin(a) * s * .5 - math.cos(a) * s * .3, .09)], [(x + math.cos(a) * s, y + math.sin(a) * s, .03), (x + math.cos(a) * s, y + math.sin(a) * s, .03)]], 'f4'), M['daun1' if i % 2 else 'daun2'])


@benda
def botol(): R.putar([(.032, 0), (.034, .02), (.034, .15), (.014, .19), (.014, .215), (.001, .216)], (0, 0, .02), M['kaca'], 12, rx=1.45); R.tiang((0, -.21, .045), .016, .02, M['birujerigen'], 10, rx=1.45)


@benda
def kerucut(): R.kotak((0, 0, .015), (.36, .36, .03), M['jingga'], b=.01); R.putar([(.13, .03), (.10, .22), (.075, .36)], (0, 0, 0), M['jingga'], 18); R.putar([(.103, .20), (.085, .32)], (0, 0, 0), M['putih'], 18); R.putar([(.075, .36), (.03, .62), (.001, .63)], (0, 0, 0), M['jingga'], 18)


@benda
def karungpasir():  # tanggul dua susun, 3 m sumbu x
    for b in range(2):
        for i in range(6 - b): R.bantal((-1.25 + i * .5 + b * .25, r.uniform(-.02, .02), .10 + b * .17), (.54, .32, .20), M['karung'], rz=r.uniform(-.07, .07), e=.5)


@benda
def motorroboh():
    s = len(R.B); motor(R, 'matik-harian', padat=False)
    for i in range(s, len(R.B)): P, *q = R.B[i]; R.B[i] = (P @ Rm(0, 0, 1.32).T + np.array((-.35, 0, 0), 'f4'), *q)
    z = min(P[:, 2].min() for P, *_ in R.B[s:]) + .01; print('motorroboh turun', z)  # rebah tepat di tanah
    for i in range(s, len(R.B)): P, *q = R.B[i]; R.B[i] = (P - np.array((0, 0, z), 'f4'), *q)


for n, a, b in PAYUNG:  # payung terbuka; pegangan di (0,0,0), tudung 1 m di atasnya
    lapis(n); m0, m1 = bahan(n + 'a', a, .55, dua=True), bahan(n + 'b', b, .55, dua=True); N = 8; K = 5
    def tt(j, k): a_ = j / 16 * 2 * PI; q = k / K; rr = .56 * math.sin(q * 1.25) / math.sin(1.25) * (1 - .055 * (j % 2 == 1) * q); return (math.cos(a_) * rr, math.sin(a_) * rr, 1.0 - .30 * (1 - math.cos(q * 1.25)) / (1 - math.cos(1.25)) * .8 + (.02 * (j % 2 == 1) * q))
    for j in range(16): R.kisi(np.array([[tt(j, k), tt(j + 1, k)] for k in range(K + 1)], 'f4'), (m0, m1)[(j // 2) % 2], balik=True)
    R.tiang((0, 0, -.12), .008, 1.16, M['besigelap'], 8); R.pipa([(0, 0, -.12), (0, 0, -.17), (.03, 0, -.20), (.06, 0, -.17)], .013, M['kayutua'], 6)


@benda
def bangku():  # bangku taman 1,6 m, muka ke -y
    for i in range(4): R.kotak((0, -.17 + i * .115, .44), (1.6, .10, .035), M['kayu'], b=.008)
    for i in range(3): R.kotak((0, .25 + i * .028, .58 + i * .13), (1.6, .03, .10), M['kayu'], b=.008, rx=.2)
    for x in (-.62, .62): R.pipa([(x, -.20, 0), (x, -.18, .42), (x, .20, .42), (x, .33, .92)], .022, M['besigelap'], 6); R.pipa([(x, .26, 0), (x, .20, .42)], .022, M['besigelap'], 6)


if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]
    if A[0] == 'intip':
        langit(kuat=1.3, matahari=3.2); H = [n for n in BENDA if n[:2] == 'h_']; L = [n for n in BENDA if n[:2] != 'h_']
        for i, n in enumerate(H): o = R.objek(n); o.location = ((i % 12) * 1.15 - 6.3, 0, 4.4 - (i // 12) * 1.25)
        for i, n in enumerate(L): o = R.objek(n); o.location = ((i % 9) * 1.55 - 6.2, -4 - (i // 9) * -1.9, .02)
        R.lapis = 'l'; R.kotak((0, 0, -.05), (40, 40, .1), M['abu'], b=0); R.objek('l'); intip('bencana_a', (0, -11, 3.2), (0, 0, 3.0), fov=58, lebar=1300, contoh=10)
    else: ekspor(R, {}, lain=BENDA)
