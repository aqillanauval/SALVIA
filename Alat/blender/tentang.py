"""Benda di pulau melayang pada halaman Tentang: salvia, tiga maket hambatan, empat prinsip, dan empat SDG. Tiap lapis berpusat di (0,0,0), depannya menghadap -y.
bl.sh tentang.py intip [nama…] | jadi"""
from pulau import *
R = Pulau(3); R.nama = 'tentang'; BENDA = []
for n, w, o in (('kelopak', '#8b5cf0', dict(kasar=.5, nyala=.10)), ('kelopakt', '#5b34b4', dict(kasar=.55)), ('kelopakm', '#d9c2ff', dict(kasar=.5, nyala=.12)), ('putihm', '#fffaf0', dict(kasar=.6)), ('kacalayar', '#1d1230', dict(kasar=.3)), ('hijaut', '#13825f', dict(kasar=.55)), ('airm', '#4fa9d6', dict(kasar=.2)), ('kabut', '#f4ecfa', dict(kasar=.9))): M[n] = bahan(n, w, **o)


def benda(f): BENDA.append(f.__name__); R.lapis = f.__name__; f(); return f


def cakram(r, t=.09, atas='kremp', sisi='ungut'):  # alas maket yang bundar
    R.tiang((0, 0, 0), r, t, M[sisi], 40, b=.02); R.tiang((0, 0, t - .01), r * .955, .022, M[atas], 40, b=.006)


def daun(z, a, l, lebar, naik, m='daun3'):  # sepasang daun salvia yang panjang dan melengkung
    for s in (0, PI):
        G = []
        for i in range(8):
            u = i / 7; w = lebar * math.sin(PI * min(1, u * .93 + .05)) ** .8; x = l * u; h = z + naik * math.sin(u * 2.1) - .10 * u * u; G.append([(x * math.cos(a + s) - y * math.sin(a + s), x * math.sin(a + s) + y * math.cos(a + s), h + abs(y) * .45) for y in (-w, -w * .5, 0, w * .5, w)])
        R.kisi(G, M[m]); R.kisi(np.array(G) - (0, 0, .006), M[m], balik=True); R.pipa([G[i][2] for i in range(8)], .011, M['daun2'], 5)


def pion(x, y, w, t=.46, rz=0):  # bidak permainan papan sebagai pengganti orang
    with R.dorong((x, y, 0), rz): R.putar([(.105, 0), (.115, .03), (.085, .07), (.055, t * .45), (.062, t * .62), (.03, t * .68)], (0, 0, 0), M[w], 16); R.bola((0, 0, t * .82), .082, M[w], 14, 9)


@benda
def tp_pulau():
    R.dasar(2.9); R.B[:3] = [(P, [f[::-1] for f in F], *q) for P, F, *q in R.B[:3]]  # permukaannya harus menghadap keluar; permainan membuang sisi belakang
    [R.semak(2.35 * math.cos(a), 2.35 * math.sin(a), .24, w) for a, w in ((.9, 'daun1'), (2.35, 'daun2'), (3.9, 'daun1'), (5.6, 'daun2'))]


@benda
def tp_batang():
    R.pipa([(0, 0, 0), (0, 0, 1.6), (0, 0, 3.02)], .045, M['daun2'], 8); daun(.18, .35, 1.05, .23, .34); daun(.42, 1.85, .88, .19, .36, 'daun1'); daun(.68, .9, .55, .12, .24)
    for k in range(9): a = k * 2.4; z = 2.98 + k * .035; R.bola((math.cos(a) * .05 * (1 - k / 10), math.sin(a) * .05 * (1 - k / 10), z), (.05 - k * .003, .05 - k * .003, .06), M['kelopakt'], 8, 6)


@benda
def tp_kuncup():  # satu lingkar kuntum yang masih menguncup
    for k in range(8): a = k / 8 * PI2; R.putar([(.012, 0), (.045, .06), (.05, .12), (.02, .19)], (math.cos(a) * .05, math.sin(a) * .05, 0), M['kelopakt'], 8, rx=0, ry=0); R.B[-1] = (R.B[-1][0] + np.array((math.cos(a), math.sin(a), 0), 'f4') * ((R.B[-1][0][:, 2:3]) * .75), *R.B[-1][1:])


@benda
def tp_kuntum():  # lingkar yang sama sesudah mekar: bibir atas membusung, bibir bawah menjuntai
    for k in range(8):
        a = k / 8 * PI2 + .2
        with R.dorong((0, 0, .02), a):
            R.pipa([(.07, 0, .05), (.17, 0, .12), (.26, 0, .16)], .038, M['kelopakt'], 8)
            R.bola((.33, 0, .215), (.12, .062, .066), M['kelopak'], 12, 8); R.bola((.40, 0, .225), (.05, .04, .045), M['kelopak'], 8, 6)
            for y, w, r in ((0, 'kelopakm', .062), (-.062, 'kelopak', .048), (.062, 'kelopak', .048)): R.bola((.355, y, .085 if y == 0 else .11), (.082, r, .022), M[w], 10, 6)
            R.pipa([(.27, 0, .16), (.40, 0, .165), (.45, 0, .14)], .008, M['kuningp'], 5)


# ---------- maket hambatan: alas, bagian yang menghalangi (a), bagian yang memperbaiki (b) ----------
@benda
def tp_maket0():  # pintu di atas tangga; skala maket 1:4, jadi tingginya mewakili 56 cm
    cakram(1.45); R.kotak((0, .90, .17), (1.9, .64, .14), M['batu'], b=.012); R.kotak((0, 1.16, .80), (1.9, .12, 1.14), M['dinding'], b=.02); R.kotak((0, 1.09, .60), (.44, .05, .72), M['hijaut'], b=.02); R.bola((.15, 1.05, .58), .025, M['kuningp'], 8, 5); R.kotak((0, 1.07, 1.12), (.60, .05, .18), M['ungut'], b=.02); R.teks('KELUAR', (0, 1.04, 1.085), .09, M['nyalak'], .012)
    for i in range(3): t = .24 - .035 * (i + 1); R.kotak((-.42, .525 - i * .11, (t + .09) / 2), (.74, .112, t - .09), M['batut'], b=.004); R.kotak((-.42, .478 - i * .11, t + .002), (.72, .022, .006), M['kuningp'], b=0)
    R.pohon(-1.12, .42, .42); R.semak(1.15, .42, .14)


@benda
def tp_maket0b():  # ramp 1:12 (naik .14, panjang 1.68) dengan pegangan tangan di kedua sisi
    R.prisma([(-1.10, .098), (.58, .098), (.58, .24)], .30, .70, M['jinggap'], sumbu='x'); [R.kotak((.5, -1.0 + i * .22, .112 + (i * .22 + .1) / 12), (.34, .05, .006), M['kremp'], b=0, rx=math.atan(1 / 12)) for i in range(7)]
    for x in (.31, .69): R.pipa([(x, -1.05, .10), (x, -1.05, .36), (x, .56, .50), (x, .56, .24)], .014, M['putihm'], 6); [R.pipa([(x, y, .10 + (y + 1.10) / 12), (x, y, .364 + (y + 1.05) / 11.5)], .010, M['putihm'], 5) for y in (-.52, .02)]


@benda
def tp_maket1():  # sirene di tiang
    cakram(1.45); R.pipa([(-.2, .7, .1), (-.2, .7, 1.75)], .045, M['ungut'], 10); R.kotak((-.2, .7, 1.62), (.26, .24, .24), M['ungup'], b=.04)
    for s in (-1, 1): R.putar([(.05, 0), (.08, .10), (.19, .26), (.205, .27)], (-.2 + s * .12, .66, 1.62), M['merahp'], 18, ry=s * PI / 2); R.tiang((-.2 + s * .375, .66, 1.62), .15, .006, M['ungut'], 16, ry=s * PI / 2)
    for x, y in ((.85, -.62), (.98, -.35), (.7, -.4)): R.tiang((x, y, .1), .07, .012, M['hijaut'], 14)
    R.pipa([(1.02, .02, .1), (1.02, .02, .72)], .022, M['besi'], 6); R.kotak((1.02, 0, .84), (.36, .035, .36), M['hijaut'], b=.02); [R.prisma([(-.05, -.02), (.05, -.02), (0, .06)], 0, .012, M['putihm'], sumbu='y', c=(1.02 + .09 * dx, -.018, .84 + .09 * dy)) for dx, dy in ((-1, -1), (1, -1), (0, 1))]
    R.pohon(-1.02, .3, .48, 'daun2')


@benda
def tp_maket1a(): [R.pipa([(-.2 + s * (.42 + q * .16) + s * .05 * math.cos(t), .62, 1.62 + (.16 + q * .08) * math.sin(t)) for t in np.linspace(-1.1, 1.1, 9)], .018, M['kuningp'], 6) for s in (-1, 1) for q in range(3)]


@benda
def tp_maket1b():  # pesan yang sama lewat cahaya, tulisan, dan getar
    [R.pipa([(-.2 + s * (.42 + q * .16) + s * .05 * math.cos(t), .62, 1.62 + (.16 + q * .08) * math.sin(t)) for t in np.linspace(-1.1, 1.1, 9)], .018, M['kuningp'], 6) for s in (-1, 1) for q in range(3)]
    R.tiang((-.2, .7, 1.75), .10, .05, M['ungut'], 14); R.putar([(.085, 0), (.085, .08), (.05, .15), (.004, .17)], (-.2, .7, 1.80), M['nyalak'], 14); [R.pipa([(-.2 + math.cos(a) * .17, .68, 1.87 + math.sin(a) * .17), (-.2 + math.cos(a) * .28, .68, 1.87 + math.sin(a) * .28)], .014, M['nyalak'], 5) for a in np.linspace(.15, PI - .15, 6)]
    R.kotak((-.2, .60, 1.12), (.98, .07, .42), M['ungut'], b=.03); R.kotak((-.2, .56, 1.12), (.90, .02, .34), M['kacalayar'], b=.01); R.teks('GEMPA', (-.2, .545, 1.165), .125, M['nyalak'], .012); R.teks('KE TITIK KUMPUL', (-.2, .545, 1.02), .066, M['nyalak'], .010)
    with R.dorong((-.95, -.42, .1), .3):
        R.kotak((0, 0, .21), (.21, .035, .40), M['ungut'], b=.02); R.kotak((0, -.02, .21), (.18, .006, .33), M['nyalak'], b=.002); R.teks('!', (0, -.026, .13), .2, M['merahp'], .01); [R.pipa([(s * (.15 + q * .06), 0, .12), (s * (.17 + q * .06), 0, .21), (s * (.15 + q * .06), 0, .30)], .011, M['jinggap'], 5) for s in (-1, 1) for q in range(2)]


@benda
def tp_maket2():  # jalur menuju pintu keluar
    cakram(1.45, atas='rumputp'); R.kotak((0, 0, .108), (2.62, .74, .03), M['jalanp'], b=.008); R.kotak((1.12, .0, .62), (.1, 1.0, 1.02), M['dinding'], b=.02); R.kotak((1.055, 0, .5), (.05, .52, .78), M['hijaut'], b=.015); R.kotak((1.05, 0, 1.02), (.05, .6, .17), M['ungut'], b=.02); R.teks('KELUAR', (1.02, 0, .985), .085, M['nyalak'], .012, rz=-PI / 2)
    R.kotak((-.02, -.92, .106), (1.0, .46, .02), M['jalant'], b=.005); R.teks('P', (.34, -.98, .118), .22, M['putihm'], .006, rx=0); [R.kotak((-.5 + i * .5, -.92, .118), (.02, .44, .006), M['putihm'], b=0) for i in (0, 2)]
    R.pohon(-.75, .82, .5); R.semak(.25, .85, .16); R.semak(.7, .8, .13, 'daun1')


def motorkecil():
    for x in (-.24, .24): R.pipa([(x + .085 * math.cos(a), 0, .095 + .085 * math.sin(a)) for a in np.linspace(0, PI2, 16, False)], .024, M['ungut'], 6, True)
    R.bantal((.10, 0, .23), (.36, .13, .13), M['merahp'], e=.5); R.bantal((.12, 0, .305), (.30, .11, .05), M['ungut'], e=.5); R.bantal((-.18, 0, .25), (.10, .15, .24), M['merahp'], rx=0, e=.5); R.pipa([(-.24, 0, .1), (-.18, 0, .38)], .014, M['besi'], 6); R.pipa([(-.17, -.12, .39), (-.18, 0, .385), (-.17, .12, .39)], .011, M['ungut'], 6)


@benda
def tp_motor(): motorkecil()


@benda
def tp_maket2a():
    for x, y, u, a in ((.52, .17, .24, .3), (.50, .16, .18, -.2), (.60, -.14, .22, .7)): R.kotak((x, y, .125 + u * .45 + (.22 if u == .18 else 0)), (u, u * .9, u * .9), M['kayuk'], b=.01, rz=a); R.kotak((x, y, .127 + u * .9 + (.22 if u == .18 else 0)), (u * .22, u * .88, .006), M['kremp'], b=0, rz=a)


@benda
def tp_maket2b():
    for i in range(12): x = -1.15 + i * .185; R.kotak((x, .24, .127), (.165, .17, .014), M['kuningp'], b=.004); [R.pipa([(x - .07, .24 + d, .137), (x + .07, .24 + d, .137)], .010, M['jinggap'], 5) for d in (-.05, 0, .05)]


@benda
def tp_pionroda():  # bidak di kursi roda
    R.kursiroda(0, 0, 0); R.putar([(.095, .36), (.10, .42), (.06, .58), (.03, .63)], (0, .02, 0), M['jinggap'], 14); R.bola((0, .02, .73), .085, M['jinggap'], 14, 9)


for i, w in enumerate(('ungup', 'tosca', 'jinggap')):
    BENDA.append(f'tp_pion{i}'); R.lapis = BENDA[-1]; pion(0, 0, w)


# ---------- empat prinsip ----------
@benda
def tp_nilai0():  # satu meja dengan tempat duduk yang berbeda-beda
    cakram(1.15); R.tiang((0, 0, .1), .05, .42, M['ungut'], 10); R.tiang((0, 0, .1), .2, .03, M['ungut'], 20); R.tiang((0, 0, .52), .50, .06, M['ungup'], 32, b=.02); R.salvia(0, 0, .3); R.B[-22:] = [(b[0] + np.array((0, 0, .57), 'f4'), *b[1:]) for b in R.B[-22:]]
    def di(a, f):
        with R.dorong((math.sin(a) * .80, -math.cos(a) * .80, .1), a): f()
    def kursi(m): R.kotak((0, 0, .24), (.27, .26, .04), M[m], b=.015); R.kotak((0, -.12, .42), (.27, .035, .34), M[m], b=.015); [R.pipa([(x, y, 0), (x, y, .23)], .014, M['ungut'], 5) for x in (-.11, .11) for y in (-.1, .1)]
    def bangku(): R.tiang((0, 0, .30), .14, .04, M['kuningp'], 18); [R.pipa([(math.cos(a) * .13, math.sin(a) * .13, 0), (math.cos(a) * .06, math.sin(a) * .06, .3)], .014, M['ungut'], 5) for a in (0, 2.1, 4.2)]
    def sofa(): R.bantal((0, 0, .16), (.40, .36, .24), M['merahp']); R.bantal((0, -.15, .33), (.40, .13, .30), M['merahp']); [R.bantal((x, 0, .26), (.10, .34, .18), M['merahp']) for x in (-.2, .2)]
    def roda():
        with R.dorong((0, 0, 0), PI): R.kursiroda(0, 0, 0)
    di(.62, lambda: kursi('tosca')); di(1.9, bangku); di(3.15, sofa); di(4.4, lambda: kursi('jinggap')); di(-.62, roda)


@benda
def tp_nilai1():  # satu pesan dalam empat bentuk: tulisan, gambar, braille, dan suara
    cakram(1.15); [R.pipa([(x, .1, .1), (x, .1, 1.7)], .04, M['ungut'], 8) for x in (-.72, .72)]; R.kotak((0, .08, 1.05), (1.62, .10, 1.32), M['ungut'], b=.05)
    for x, z, w in ((-.38, 1.37, 'kremp'), (.38, 1.37, 'tosca'), (-.38, .73, 'jinggap'), (.38, .73, 'ungup')): R.kotak((x, .02, z), (.70, .06, .58), M[w], b=.04)
    R.teks('Aa', (-.38, -.015, 1.24), .30, M['ungut'], .03); R.bola((.38, -.03, 1.52), (.07, .03, .07), M['putihm'], 14, 8); R.prisma([(-.05, -.14), (.05, -.14), (.09, .08), (-.09, .08)], 0, .035, M['putihm'], sumbu='y', c=(.38, -.012, 1.35)); R.prisma([(-.055, 0), (.055, 0), (0, .10)], 0, .03, M['kuningp'], sumbu='y', c=(.60, -.012, 1.32)); R.prisma([(-.055, 0), (.055, 0), (0, .10)], 0, .03, M['kuningp'], sumbu='y', c=(.60, -.012, 1.42))
    for i, h in enumerate((0b011100, 0b000001, 0b000111)):  # s a l
        for t in range(6):
            x, z = -.60 + i * .20 + (t // 3) * .075, .84 - (t % 3) * .095; R.bola((x, -.012, z), (.029, .026, .029) if h >> t & 1 else (.012, .008, .012), M['putihm' if h >> t & 1 else 'kremp'], 10, 7)
    R.putar([(.04, 0), (.055, .05), (.11, .13)], (.24, -.012, .73), M['kuningp'], 14, ry=PI / 2); R.kotak((.22, -.03, .73), (.07, .05, .08), M['kuningp'], b=.01); [R.pipa([(.42 + q * .075, -.03, .73 + (.07 + q * .035) * math.sin(t)) if abs(t) < .01 else (.42 + q * .075 - .03 * (1 - math.cos(t)), -.03, .73 + (.08 + q * .04) * math.sin(t)) for t in np.linspace(-1.1, 1.1, 7)], .013, M['putihm'], 5) for q in range(3)]


@benda
def tp_nilai2():  # jembatan dari papan yang dibawa orang berbeda
    cakram(1.15, atas='airm')
    for s in (-1, 1): R.bola((s * .92, .05, .13), (.34, .52, .24), M['batu'], 12, 7); R.bola((s * .93, .05, .24), (.30, .46, .17), M['rumputp'], 12, 7)
    for i, w in enumerate(('ungup', 'tosca', 'kuningp', 'jinggap', 'merahp')): x = -.46 + i * .23; z = .40 + .09 * math.cos(x * 2.6); R.kotak((x, .05, z), (.205, .56, .045), M[w], b=.012, ry=x * .22)
    for y in (-.22, .32): R.pipa([(-.62 + i * .155, y, .62 + .09 * math.cos((-.62 + i * .155) * 2.6)) for i in range(9)], .016, M['ungut'], 6); [R.pipa([(x, y, .36), (x, y, .70)], .018, M['ungut'], 6) for x in (-.6, .6)]
    for x, y, w, z in ((-.92, .02, 'ungup', .38), (-.80, .28, 'jinggap', .36), (.92, .05, 'tosca', .38), (-.02, .05, 'kremp', .50)): R.B, k = [], R.B; pion(x, y, w, .44); R.B = k + [(b[0] + np.array((0, 0, z), 'f4'), *b[1:]) for b in R.B]


@benda
def tp_nilai3():  # titik kumpul, helm, dan kotak P3K
    cakram(1.15); R.pipa([(0, .3, .1), (0, .3, 1.0)], .045, M['besi'], 8); R.kotak((0, .27, 1.28), (.98, .06, .98), M['putihm'], b=.05); R.kotak((0, .235, 1.28), (.90, .02, .90), M['hijaut'], b=.04)
    for a in range(4):
        q = PI / 4 + a * PI / 2; c = (math.cos(q), math.sin(q)); P = [(-.05, .15), (.05, .15), (.05, .03), (.11, .03), (0, -.10), (-.11, .03), (-.05, .03)]; t = q - PI / 2; P = [(x * math.cos(t) - y * math.sin(t) + c[0] * .34, x * math.sin(t) + y * math.cos(t) + c[1] * .34) for x, y in P]; R.prisma(P[::-1], 0, .02, M['putihm'], sumbu='y', c=(0, .222, 1.28))
    for x, u in ((-.10, .8), (.10, .8), (0, 1)): R.bola((x, .205, 1.28 + .10 * u), (.042 * u, .015, .042 * u), M['putihm'], 12, 7); R.prisma([(-.05 * u, -.13 * u), (.05 * u, -.13 * u), (.05 * u, .045 * u), (-.05 * u, .045 * u)], 0, .018, M['putihm'], sumbu='y', c=(x, .218, 1.28))
    with R.dorong((-.55, -.42, .1), .3): R.putar([(.27, 0), (.275, .03), (.225, .05), (.215, .13), (.16, .22), (.07, .265), (.004, .275)], (0, 0, 0), M['jinggap'], 24); [R.pipa([(x, math.cos(t) * .225, .045 + math.sin(t) * .24) for t in np.linspace(.12, PI - .12, 11)], .018, M['kremp'], 6) for x in (-.05, .05)]; R.bola((0, -.25, .03), (.16, .13, .022), M['jinggap'], 14, 6)
    with R.dorong((.52, -.40, .1), -.28): R.kotak((0, 0, .18), (.50, .25, .34), M['merahp'], b=.04); R.kotak((0, -.13, .18), (.20, .02, .065), M['putihm'], b=.004); R.kotak((0, -.13, .18), (.065, .02, .20), M['putihm'], b=.004); R.pipa([(-.1, 0, .35), (-.1, 0, .43), (.1, 0, .43), (.1, 0, .35)], .018, M['ungut'], 6)


# ---------- empat SDG; angkanya memakai huruf timbul dari bencana.py ----------
@benda
def tp_sdg0():  # 4 pendidikan
    cakram(1.15, atas='kremp', sisi='merahp')
    for i, (w, u, a) in enumerate((('ungup', .62, .1), ('kuningp', .56, -.15), ('tosca', .50, .25))): z = .12 + i * .10; R.kotak((-.62, -.55, z + .04), (u, .40, .085), M[w], b=.012, rz=a); R.kotak((-.62, -.555, z + .04), (u - .03, .40, .06), M['putihm'], b=0, rz=a)
    with R.dorong((-.62, -.55, .44), .3): R.putar([(.15, 0), (.17, .10)], (0, 0, 0), M['ungut'], 18); R.kotak((0, 0, .115), (.46, .46, .025), M['ungut'], b=.006, rz=PI / 4); R.pipa([(0, 0, .135), (.2, -.16, .13), (.21, -.17, -.05)], .010, M['kuningp'], 5); R.bola((.21, -.17, -.08), (.025, .025, .045), M['kuningp'], 8, 5)
    pion(.62, -.62, 'tosca', .5); R.B[-2:] = [(b[0] + np.array((0, 0, .1), 'f4'), *b[1:]) for b in R.B[-2:]]


@benda
def tp_sdg1():  # 10 kesenjangan berkurang: neraca yang seimbang
    cakram(1.15, atas='kremp', sisi='ungup')
    with R.dorong((0, -.72, .1)):
        R.tiang((0, 0, 0), .17, .05, M['ungut'], 18); R.pipa([(0, 0, .04), (0, 0, .60)], .032, M['ungut'], 8); R.pipa([(-.62, 0, .60), (.62, 0, .60)], .026, M['ungut'], 8); R.bola((0, 0, .62), .055, M['kuningp'], 10, 7)
        for s in (-1, 1): [R.pipa([(s * .60, 0, .59), (s * .60 + math.cos(a) * .22, math.sin(a) * .22, .17)], .007, M['ungut'], 4) for a in (0, 2.1, 4.2)]; R.tiang((s * .60, 0, .14), .25, .035, M['kuningp'], 22)
        R.B, k = [], R.B; pion(-.60, 0, 'jinggap', .34); pion(.60, 0, 'tosca', .34); R.B = k + [(b[0] + np.array((0, 0, .17), 'f4'), *b[1:]) for b in R.B]


@benda
def tp_sdg2():  # 11 kota yang aman dan mudah dijangkau
    cakram(1.15, atas='rumputp', sisi='jinggap'); R.kotak((0, -.62, .11), (1.75, .24, .02), M['jalanp'], b=.004); R.rute([(-.8, -.62), (.8, -.62)])
    for x, w, t, m in ((-.72, .34, .52, 'dinding'), (-.36, .28, .34, 'ungup'), (.42, .30, .42, 'tosca'), (.78, .30, .62, 'dindingb')): R.kotak((x, -.26, .1 + t / 2), (w, .28, t), M[m], b=.015); R.kotak((x, -.26, .1 + t + .02), (w + .05, .33, .045), M['ungut'], b=.01); [R.kotak((x + dx, -.405, .1 + z), (.07, .012, .09), M['nyalak'], b=0) for dx in (-w * .24, w * .24) for z in np.arange(.14, t - .04, .17)]
    R.pohon(.05, -.30, .40)


@benda
def tp_sdg3():  # 13 iklim: awan hujan, air, dan rumah yang siaga
    cakram(1.15, atas='airm', sisi='hijaut'); R.bola((-.60, -.55, .10), (.36, .30, .12), M['rumputp'], 14, 7); R.kotak((-.60, -.52, .36), (.30, .26, .28), M['dinding'], b=.012); R.tambah(np.array([(-.79, -.69, .50), (-.41, -.69, .50), (-.41, -.35, .50), (-.79, -.35, .50), (-.60, -.69, .70), (-.60, -.35, .70)], 'f4'), [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5)], M['merahp'], halus=False); R.kotak((-.60, -.655, .32), (.09, .02, .18), M['ungut'], b=.004)
    for dx, dz, q in ((0, 0, .20), (.20, -.03, .16), (-.20, -.03, .15), (.08, .12, .15)): R.bola((.60 + dx, -.55, .98 + dz), (q, q * .8, q * .85), M['kabut'], 14, 9)
    for i in range(7): x = .42 + (i % 4) * .12 + (i // 4) * .05; z = .70 - (i // 4) * .22 - (i % 2) * .06; R.bola((x, -.55 + (i % 3 - 1) * .06, z), (.022, .022, .05), M['airm'], 7, 5)


if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]
    if A[0] == 'intip':  # a+b = beberapa lapis di tempat yang sama; nama@z*skala = digeser naik
        langit(kuat=1.4, matahari=3.2); G = A[1:] or [n for n in BENDA if n != 'tp_pulau']; K = min(4, len(G)); b = (len(G) - 1) // K
        for i, g in enumerate(G):
            for x in g.split('+'):
                n, _, q = x.partition('@'); z, _, k = q.partition('*'); o = R.objek(n); k = float(k or 1); o.scale = (k, k, k); o.location = ((i % K - (K - 1) / 2) * 3.1, 0, -(i // K) * 2.7 + float(z or 0)); print(n, sum(len(p.vertices) - 2 for p in o.data.polygons), flush=True)
        intip('tentang_a', (0, -15 - b * 5, 3.2 - b), (0, 0, .75 - b * 1.35), fov=46, lebar=1500, contoh=12)
    else: ekspor(R, {}, lain=BENDA)
