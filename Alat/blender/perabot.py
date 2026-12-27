"""Perabot dan unsur bangunan yang dipakai di semua ruang dalam. Semua fungsi menerima Ruang `R`; depan benda menghadap -y."""
from bangun import *
CT = json.load(open(os.path.join(KERJA, 'cetak.json')))


def siapkan():
    """Daftar bahan bersama."""
    b = bahan; M = {}
    def k(n, *a, **o): M[n] = b(n, *a, **o)
    k('dinding', '#f4f1e8', .82, gambar='d_cat', ulang=3); k('dindingabu', '#c9ced2', .8, gambar='d_cat', ulang=3); k('navy', '#17395f', .55, gambar='d_cat', ulang=3); k('teal', '#1b8f9e', .6, gambar='d_cat', ulang=3)
    k('lantai', '#efe9dc', .22, gambar='d_keramik', ulang=2.4); k('granit', '#56606c', .18, gambar='d_granit', ulang=1.6); k('terazo', '#d9d5cc', .25, gambar='d_terazo', ulang=1.5); k('plafon', '#fbfaf6', .9, gambar='d_plafon', ulang=1.2); k('gipsum', '#fcfbf7', .9, gambar='d_cat', ulang=3)
    k('kayu', '#b98352', .45, gambar='d_kayu', ulang=1.1); k('kayumuda', '#dcb887', .5, gambar='d_kayu', ulang=1.1); k('kayutua', '#6b4329', .42, gambar='d_kayu', ulang=1.1); k('papan', '#b07b4a', .3, gambar='d_papan', ulang=1.6); k('karpetmerah', '#b3202c', .95, gambar='d_karpet', ulang=1.2); k('karpetabu', '#5c6670', .95, gambar='d_karpet', ulang=1.2); k('karpetbiru', '#3d6a8f', .95, gambar='d_karpet', ulang=1.2)
    k('jingga', '#f0861f', .45); k('hitam', '#23262a', .5); k('abu', '#8b9298', .5); k('putih', '#f6f6f3', .5); k('krem', '#e8d8b6', .6); k('besi', '#b9bec3', .28, .85); k('besigelap', '#3b4046', .4, .6); k('emas', '#d9a441', .3, .8); k('merah', '#c4252b', .4); k('kuning', '#f6c62f', .55); k('hijau', '#2f8f5b', .55); k('biru', '#2d6fb5', .5); k('karet', '#1c1d1f', .85)
    for n, w in (('kainnavy', '#2c4a72'), ('kainteal', '#2f8d95'), ('kainjingga', '#e08a3a'), ('kainabu', '#7e868d'), ('kainkrem', '#dccfb4'), ('kainmerah', '#a8323a')): k(n, w, .92, gambar='d_kain', ulang=.5)
    k('daun1', '#3f8f4a', .55, dua=True); k('daun2', '#6db35a', .55, dua=True); k('tanah', '#4a3527', .95); k('kaca', '#bcd8dc', .06, bening=.22); k('kacagelap', '#2b3a44', .08, bening=.62); k('cermin', '#cfd8dc', .05, .9)
    k('lampu', '#fff6e4', .5, nyala=5.5); k('lampujingga', '#ff9a34', .5, nyala=4.0); k('lampuputih', '#ffffff', .5, nyala=3.2); k('lampukuning', '#ffd58a', .5, nyala=5.0); k('hijaunyala', '#2fd07a', .5, nyala=1.6)
    k('cetak', '#ffffff', .55, gambar='cetak'); k('layar', '#ffffff', .4, gambar='cetak', nyala_gambar=1.25); k('tanda', '#ffffff', .5, gambar='cetak', nyala_gambar=.55); k('krawang', '#a5673a', .6, gambar='d_krawang', ulang=1.6); k('paving', '#c3b5a2', .85, gambar='d_keramik', ulang=1.6); k('rumput', '#6d9a3c', .95, gambar='d_karpet', ulang=4); k('batu', '#c79a5e', .85, gambar='d_granit', ulang=.9)
    return M


def uvc(n):
    x, y, w, h = CT[n]; a, b, c, d = x / 2048, 1 - (y + h) / 2048, (x + w) / 2048, 1 - y / 2048; return ((a, b), (c, b), (c, d), (a, d))


def gambar(R, M, n, c, l, rz=0, m='cetak', papan='putih', tebal=.02, t=None, bingkai=0, rx=0):
    """Papan bergambar dari atlas cetak, menempel di dinding: c = titik tengah sisi belakang."""
    _, _, w, h = CT[n]; t = t or l * h / w
    with R.dorong(c, rz):
        if papan: R.kotak((0, -tebal / 2, 0), (l + bingkai * 2, tebal, t + bingkai * 2), M[papan], b=.004)
        R.bidang((0, -tebal - .002, 0), l, t, M[m], uv=uvc(n))


def dinding(R, a, b, z, h, m, lubang=(), t=.15, padat=True, plint=None, buang='-z'):
    """Dinding dari a ke b (denah) dengan lubang [(mulai, sampai, bawah, atas)] diukur dari a."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); P = []; u = 0
    for q0, q1, zb, zt in sorted(lubang):
        P.append((u, q0, 0, h)); zb > .01 and P.append((q0, q1, 0, zb)); zt < h - .01 and P.append((q0, q1, zt, h)); u = q1
    P.append((u, L, 0, h))
    with R.dorong((a[0], a[1], z), math.atan2(dy, dx)):
        for u0, u1, z0, z1 in P:
            if u1 - u0 < .01: continue
            R.kotak(((u0 + u1) / 2, 0, (z0 + z1) / 2), (u1 - u0, t, z1 - z0), m, b=0, padat=padat)
            if plint and z0 == 0:
                for s in (-1, 1): R.kotak(((u0 + u1) / 2, s * (t / 2 + .006), .05), (u1 - u0, .012, .10), plint, b=.003)


def jendela(R, M, a, b, z, u0, u1, zb, zt, n=3, t=.15, rangka='putih', kaca='kaca', palang=True, padat=False):
    """Kusen dan kaca pada lubang dinding a->b."""
    with R.dorong((a[0], a[1], z), math.atan2(b[1] - a[1], b[0] - a[0])):
        l, h, x, y = u1 - u0, zt - zb, (u0 + u1) / 2, (zb + zt) / 2; k = M[rangka]
        for zz in (zb + .03, zt - .03): R.kotak((x, 0, zz), (l, t + .05, .06), k, b=.006)
        for i in range(n + 1): R.kotak((u0 + .03 + (l - .06) * i / n, 0, y), (.055, t * .7, h - .1), k, b=.006)
        if palang: R.kotak((x, 0, zb + h * .68), (l - .06, t * .5, .045), k, b=.006)
        R.kotak((x, 0, y), (l - .08, .012, h - .1), M[kaca], b=0, buang='-x,+x,-z,+z')
        if padat: R.tabrak((x, 0, y), (l, .12, h))


def pintu(R, M, c, l=.95, h=2.15, rz=0, daun='kayu', buka=0, ganda=False, kaca=True, padat=True, kusen='putih', t=.18):
    """Pintu berkusen; buka = sudut daun. c = tengah ambang."""
    with R.dorong(c, rz):
        for s in (-1, 1): R.kotak((s * (l / 2 + .04), 0, h / 2), (.08, t + .04, h), M[kusen], b=.008)
        R.kotak((0, 0, h + .04), (l + .16, t + .04, .08), M[kusen], b=.008)
        for s in ((-1, 1) if ganda else (-1,)):
            w = l / 2 if ganda else l
            with R.dorong((s * l / 2, 0, 0), -s * buka):
                x = -s * w / 2; m = M[daun]
                if kaca:  # daun berkaca: rangka + kaca
                    for q in (-1, 1): R.kotak((x + q * (w / 2 - .06), 0, h / 2), (.12, .045, h - .02), m, b=.005)
                    for zz, tt in ((.13, .24), (1.0, .10), (h - .08, .14)): R.kotak((x, 0, zz), (w - .22, .042, tt), m, b=.005)
                    R.kotak((x, 0, h / 2 + .06), (w - .2, .01, h - .36), M['kaca'], b=0, buang='-x,+x,-z,+z')
                else:
                    R.kotak((x, 0, h / 2), (w - .015, .045, h - .02), m, b=.005)
                    for zz, tt in ((.55, .7), (1.5, .9)): R.kotak((x, -.024, zz), (w - .28, .012, tt), m, b=.005); R.kotak((x, .024, zz), (w - .28, .012, tt), m, b=.005)
                for q in (-1, 1):
                    xh = x - s * (w / 2 - .10); R.pipa([(xh, q * .024, 1.02), (xh, q * .07, 1.02), (xh + s * .11, q * .07, 1.02)], .010, M['besi'], 6)
                if padat: R.tabrak((x, 0, h / 2), (w, .06, h))


def rel(R, M, T, h=.9, m='besi', tiang=1.2, r=.021, dua=True, kaca=False):
    """Pegangan tangan mengikuti titik T (di lantai)."""
    T = [Vector(t) for t in T]; R.pipa([t + Vector((0, 0, h)) for t in T], r, M[m], 8)
    if dua: R.pipa([t + Vector((0, 0, h * .55)) for t in T], r * .7, M[m], 6)
    for a, b in zip(T, T[1:]):
        L = (b - a).length; n = max(1, round(L / tiang)); rz = math.atan2(b.y - a.y, b.x - a.x)
        for i in range(n + 1): p = a.lerp(b, i / n); R.tiang(p, r * .75, h, M[m], 6)
        if kaca: c = (a + b) / 2; R.kotak((c.x, c.y, c.z + h * .5), (L - .08, .012, h * .78), M['kaca'], b=0, rz=rz, buang='-x,+x,-z,+z')


def tangga(R, M, c, l, n, th, tr, rz=0, m='terazo', pinggir='kuning', bawah=True, padat=True):
    """n anak tangga naik ke arah +y mulai dari c (tepi depan bawah)."""
    with R.dorong(c, rz):
        for i in range(n):
            R.kotak((0, (i + .5) * tr, (i + 1) * th - th / 2), (l, tr + .02, th), M[m], b=.006); R.kotak((0, i * tr + .022, (i + 1) * th + .001), (l - .02, .035, .006), M[pinggir], b=0)
        if bawah:
            H, D = n * th, n * tr; k = .16; R.prisma([(0, -.0), (tr, 0), (D, H - th - k * .4), (D, H - .02), (D - .01, H - .02), (0, .02)][:4] + [(0, th * .9)], -l / 2 + .01, l / 2 - .01, M['gipsum'], sumbu='x')
        if padat: a = math.atan2(th, tr); L = math.hypot(n * th, n * tr); nx = -math.sin(a) * .06, math.cos(a) * .06; R.tabrak((0, n * tr / 2 - nx[0], n * th / 2 + th * .5 - nx[1]), (l, L + .05, .12), rx=a)


def kursi_lipat(R, M, c, rz=0, kain='kainnavy'):
    with R.dorong(c, rz):
        R.bantal((0, 0, .45), (.44, .42, .07), M[kain]); R.bantal((0, .20, .74), (.42, .06, .34), M[kain], rx=-.12)
        for s in (-1, 1): R.pipa([(s * .21, -.20, .01), (s * .21, -.15, .42), (s * .21, .20, .45), (s * .20, .24, .9)], .011, M['besigelap'], 6); R.pipa([(s * .21, .22, .01), (s * .21, .15, .43)], .011, M['besigelap'], 6)


def kursi_kantor(R, M, c, rz=0, kain='kainteal'):
    with R.dorong(c, rz):
        R.bantal((0, 0, .47), (.50, .48, .10), M[kain]); R.bantal((0, .24, .83), (.46, .08, .52), M[kain], rx=-.10); R.tiang((0, 0, .10), .028, .34, M['besigelap'], 8)
        for k in range(5): a = k * 1.2566; R.pipa([(0, 0, .10), (math.cos(a) * .27, math.sin(a) * .27, .065)], .017, M['besigelap'], 6); R.bola((math.cos(a) * .28, math.sin(a) * .28, .032), .03, M['karet'], 8, 5)


def meja(R, M, c, u=(1.4, .7, .74), rz=0, atas='kayumuda', kaki='besigelap', laci=False, padat=True, panel=True):
    w, d, h = u
    with R.dorong(c, rz):
        R.kotak((0, 0, h - .018), (w, d, .036), M[atas], b=.008)
        for s in (-1, 1):
            for q in (-1, 1): R.kotak((s * (w / 2 - .05), q * (d / 2 - .05), h / 2 - .02), (.045, .045, h - .04), M[kaki], b=.005, buang='+z,-z')
        if panel: R.kotak((0, d / 2 - .06, h * .68), (w - .14, .016, h * .42), M[atas], b=.003)
        if laci:
            R.kotak((w / 2 - .27, 0, h - .30), (.38, d - .1, .52), M[atas], b=.006)
            for i in range(3): R.kotak((w / 2 - .27, -d / 2 + .045, h - .13 - i * .17), (.34, .016, .15), M['putih'], b=.004); R.kotak((w / 2 - .27, -d / 2 + .03, h - .11 - i * .17), (.12, .016, .012), M['besi'], b=.003)
        if padat: R.tabrak((0, 0, h / 2), (w, d, h))


def komputer(R, M, c, rz=0, g='kode', l=.56):
    with R.dorong(c, rz):
        R.kotak((0, 0, .008), (.22, .16, .016), M['hitam'], b=.005); R.kotak((0, .03, .10), (.05, .02, .18), M['hitam'], b=.004); R.kotak((0, .01, .30), (l, .028, l * .60), M['hitam'], b=.008); R.bidang((0, -.0052, .305), l - .03, l * .54, M['layar'], uv=uvc(g)); R.kotak((-.02, -.21, .009), (.42, .13, .016), M['hitam'], b=.004); R.bola((.27, -.21, .012), (.03, .05, .016), M['hitam'], 8, 5)


def sofa(R, M, c, l=1.8, rz=0, kain='kainnavy', padat=True):
    with R.dorong(c, rz):
        R.kotak((0, 0, .20), (l, .78, .22), M[kain], b=.04); n = max(1, round(l / .7)); w = (l - .3) / n
        for i in range(n): x = -l / 2 + .15 + w * (i + .5); R.bantal((x, -.05, .37), (w * 1.04, .66, .20), M[kain], e=.28); R.bantal((x, .27, .62), (w * 1.02, .22, .46), M[kain], rx=-.18, e=.3)
        for s in (-1, 1): R.kotak((s * (l / 2 - .07), 0, .36), (.15, .80, .46), M[kain], b=.05)
        for s in (-1, 1):
            for q in (-1, 1): R.tiang((s * (l / 2 - .1), q * .3, 0), .02, .10, M['kayutua'], 8)
        if padat: R.tabrak((0, 0, .35), (l, .8, .7))


def pot(R, M, c, s=1.0, jenis=0, seed=1, m='putih', padat=True):
    r = random.Random(seed)
    with R.dorong(c, r.random() * 6):
        R.putar([(.15 * s, 0), (.17 * s, .02), (.23 * s, .42 * s), (.245 * s, .44 * s), (.22 * s, .44 * s), (.205 * s, .40 * s)], (0, 0, 0), M[m], 18); R.tiang((0, 0, .36 * s), .205 * s, .03, M['tanah'], 14)
        n = 15 if jenis == 0 else 22
        for i in range(n):
            a, L, bk = i * 2.4 + r.random() * .5, s * (.62 + r.random() * .5) * (1 if jenis == 0 else .85), .35 + .9 * i / n; lb = s * (.085 if jenis == 0 else .035); G = []
            for k in range(7):
                t = k / 6; ang = 1.45 - bk * (t ** 1.3) * 1.5; x = L * t * math.cos(ang) if k else 0; x = sum(L / 6 * math.cos(1.45 - bk * ((j + .5) / 6) ** 1.3 * 1.5) for j in range(k)); z = sum(L / 6 * math.sin(1.45 - bk * ((j + .5) / 6) ** 1.3 * 1.5) for j in range(k)); w = lb * (math.sin(PI * min(1, .12 + t * .88)) ** .8 if jenis == 0 else (1 - t) ** .7 + .05); ca, sa = math.cos(a), math.sin(a); G.append([(ca * x - sa * w * q, sa * x + ca * w * q, .38 * s + z - abs(q) * w * .25) for q in (-1, 0, 1)])
            R.kisi(G, M['daun1' if i % 3 else 'daun2'])
        if padat: R.tabrak((0, 0, .5 * s), (.44 * s, .44 * s, 1.0 * s))


def sampah(R, M, c, rz=0):
    with R.dorong(c, rz):
        for i, m in enumerate(('hijau', 'kuning', 'biru')): x = (i - 1) * .40; R.kotak((x, 0, .38), (.36, .36, .74), M[m], b=.035); R.kotak((x, 0, .78), (.38, .38, .08), M['abu'], b=.02); R.kotak((x, -.183, .62), (.22, .01, .11), M['hitam'], b=.003)
        R.tabrak((0, 0, .4), (1.2, .4, .8))


def apar(R, M, c, rz=0):
    """Tabung pemadam tergantung di dinding beserta papannya."""
    with R.dorong(c, rz):
        R.putar([(.065, 0), (.075, .02), (.075, .42), (.05, .49), (.022, .51), (.022, .55)], (0, -.10, .62), M['merah'], 14); R.kotak((0, -.10, 1.19), (.05, .10, .03), M['hitam'], b=.005); R.pipa([(.02, -.10, 1.15), (.10, -.11, 1.10), (.10, -.11, .80)], .010, M['karet'], 6); gambar(R, M, 'apar', (0, 0, 1.62), .20, papan='merah', tebal=.012)


def hidran(R, M, c, rz=0):
    with R.dorong(c, rz):
        R.kotak((0, -.10, .85), (.78, .20, 1.25), M['merah'], b=.012); R.kotak((0, -.206, .78), (.66, .012, .92), M['merah'], b=.006); R.kotak((0, -.214, .92), (.42, .006, .42), M['kaca'], b=0); R.putar([(.02, 0), (.15, .004), (.15, .05), (.02, .054)], (0, -.19, .92), M['kainkrem'], 16, rx=PI / 2); R.tiang((.26, -.205, .8), .012, .1, M['besi'], 6); gambar(R, M, 'hidran', (0, -.20, 1.33), .32, papan=None, tebal=.004, t=.18); R.kotak((0, -.02, 1.75), (.17, .05, .17), M['merah'], b=.01); R.tiang((0, -.045, 1.75), .035, .015, M['putih'], 10, rx=PI / 2); R.bola((0, -.05, 1.98), .05, M['merah'], 12, 6)


def lampu_plafon(R, M, c, u=(1.2, .6), k=42, warna=(1, .94, .85), m='lampu'):
    R.kotak((c[0], c[1], c[2] - .012), (u[0] + .05, u[1] + .05, .024), M['putih'], b=.006, buang='+z'); R.kotak((c[0], c[1], c[2] - .026), (u[0], u[1], .01), M[m], b=0, buang='+z,-x,+x,-y,+y')
    k and R.lampu('bidang', (c[0], c[1], c[2] - .05), k, warna, u=u[0], uy=u[1])


def tanda(R, M, n, c, l=.62, rz=0):
    """Papan arah menyala, dua sisi, tergantung dari plafon."""
    with R.dorong(c, rz):
        _, _, w, h = CT[n]; t = l * h / w; R.kotak((0, 0, 0), (l + .03, .05, t + .03), M['putih'], b=.008); R.bidang((0, -.027, 0), l, t, M['tanda'], uv=uvc(n))
        for s in (-1, 1): R.tiang((s * l * .35, 0, t / 2), .006, .22, M['besi'], 6)


def rak_buku(R, M, c, u=(1.0, .32, 2.0), rz=0, n=5, seed=1, m='kayumuda', padat=True):
    w, d, h = u; r = random.Random(seed)
    with R.dorong(c, rz):
        for s in (-1, 1): R.kotak((s * (w / 2 - .012), 0, h / 2), (.024, d, h), M[m], b=.004)
        R.kotak((0, d / 2 - .006, h / 2), (w - .04, .012, h), M[m], b=0)
        for i in range(n + 1): R.kotak((0, 0, .05 + (h - .065) * i / n), (w - .04, d - .01, .024), M[m], b=.004)
        x, y, bw, bh = CT['buku']; t = (h - .065) / n - .035
        for i in range(n):
            if r.random() < .12: continue
            z = .062 + (h - .065) * i / n; o = r.random() * .62; q = (w - .07) / t * bh / bw; a = (x + o * bw) / 2048; b = a + min(q, 1 - o) * bw / 2048; v0, v1 = 1 - (y + bh) / 2048, 1 - y / 2048; R.bidang((0, -d / 2 + .06, z + t / 2), w - .07, t, M['cetak'], uv=((a, v0), (b, v0), (b, v1), (a, v1))); R.kotak((0, .03, z + t * .44), (w - .08, d - .12, t * .86), M['kayutua'], b=0, buang='-z')
        if padat: R.tabrak((0, 0, h / 2), (w, d, h))


def loker(R, M, c, n=6, rz=0, warna=('biru', 'abu')):
    """Deret loker besi dua susun; satu benda per pintu."""
    with R.dorong(c, rz):
        w = .38; R.kotak((0, 0, .92), (n * w, .46, 1.80), M['abu'], b=.01)
        for i in range(n):
            for j in range(2):
                x, z = (i - (n - 1) / 2) * w, .48 + j * .88; R.kotak((x, -.236, z), (w - .03, .018, .84), M[warna[(i + j) % 2]], b=.005); R.kotak((x + .13, -.252, z), (.018, .018, .10), M['besi'], b=.004)
                for k in range(3): R.kotak((x, -.247, z + .30 - k * .035), (.18, .004, .010), M['hitam'], b=0)
        R.tabrak((0, 0, .92), (n * w, .48, 1.84))


def lift(R, M, c, rz=0, layar='lift'):
    with R.dorong(c, rz):
        for s in (-1, 1): R.kotak((s * .70, -.03, 1.12), (.14, .10, 2.24), M['besi'], b=.01); R.kotak((s * .315, .02, 1.09), (.62, .04, 2.16), M['besi'], b=.004)
        R.kotak((0, -.03, 2.31), (1.54, .10, .16), M['besi'], b=.01); R.kotak((0, .0, 1.09), (.012, .05, 2.16), M['hitam'], b=0); gambar(R, M, layar, (0, -.082, 2.31), .36, m='layar', papan=None, tebal=.002); R.kotak((.98, -.02, 1.05), (.11, .03, .24), M['besi'], b=.006)
        for q in (-1, 1): R.tiang((.98, -.034, 1.05 + q * .05), .022, .01, M['lampujingga' if q > 0 else 'putih'], 10, rx=PI / 2)


def papan_mading(R, M, c, rz=0, isi=('poster_lomba', 'poster_buddy', 'poster_robot'), l=2.0):
    with R.dorong(c, rz):
        R.kotak((0, -.02, 0), (l, .04, 1.05), M['kayutua'], b=.01); R.kotak((0, -.043, 0), (l - .1, .008, .95), M['krem'], b=0); w = (l - .2) / len(isi)
        for i, n in enumerate(isi): gambar(R, M, n, ((i - (len(isi) - 1) / 2) * w, -.046, (i % 2) * .04 - .02), min(.52, w * .86), papan=None, tebal=.004)


def pilar(R, M, c, r, h, m='putih', kaki='granit', persegi=False):
    if persegi: R.kotak((c[0], c[1], c[2] + h / 2), (r * 2, r * 2, h), M[m], b=.02, padat=True, buang='-z,+z'); R.kotak((c[0], c[1], c[2] + .3), (r * 2 + .05, r * 2 + .05, .6), M[kaki], b=.01)
    else: R.tiang(c, r, h, M[m], 24, padat=True); R.tiang(c, r + .02, .5, M[kaki], 24)


def motor(R, M, c, rz=0, w='merah', padat=True):
    """Motor bebek/matik parkir."""
    with R.dorong(c, rz):
        for y in (-.62, .62):
            R.pipa([(0, y + .235 * math.cos(a), .27 + .235 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20, False)], .052, M['karet'], 8, True); R.tiang((-.03, y, .27), .15, .06, M['besi'], 14, ry=PI / 2)
        R.bantal((0, .38, .55), (.30, .92, .30), M[w], e=.5); R.bantal((0, .34, .76), (.27, .78, .11), M['karet'], e=.45); R.bantal((0, -.02, .33), (.32, .48, .13), M['hitam'], e=.3); R.bantal((0, -.44, .70), (.36, .20, .62), M[w], rx=.35, e=.5); R.bantal((0, -.62, .56), (.13, .44, .10), M[w], e=.5)
        R.pipa([(0, -.62, .27), (0, -.46, .85), (0, -.42, 1.0)], .028, M['besigelap'], 8); R.pipa([(-.34, -.30, 1.02), (-.18, -.40, 1.03), (.18, -.40, 1.03), (.34, -.30, 1.02)], .017, M['karet'], 8); R.bola((0, -.52, .94), (.11, .07, .08), M['putih'], 12, 6); R.bola((0, .87, .60), (.09, .03, .05), M['merah'], 10, 5)
        for s in (-1, 1): R.pipa([(s * .22, -.40, 1.04), (s * .27, -.42, 1.20)], .006, M['besi'], 5); R.bola((s * .28, -.42, 1.23), (.06, .012, .04), M['hitam'], 8, 5)
        R.pipa([(.17, .30, .25), (.17, .80, .33)], .042, M['besi'], 8); R.pipa([(-.10, .05, .25), (-.20, .0, .02)], .012, M['besi'], 6)
        if padat: R.tabrak((0, 0, .55), (.62, 1.75, 1.1))
