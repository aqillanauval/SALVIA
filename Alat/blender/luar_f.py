"""Kulit luar Gedung F untuk adegan ruang dalam: hanya sisi yang menghadap keluar, jadi dari dalam tidak terlihat sama sekali.
bl.sh luar_f.py intip | jadi"""
from perabot import *
import sys
bersih(); M = siapkan(); R = Ruang('luar_f'); R.lapis = 'kulit'
M['fnavy'] = bahan('fnavy', '#55627c', .42, gambar='d_granit', ulang=1.6); M['fkrem'] = bahan('fkrem', '#efe7d2', .8, gambar='d_cat', ulang=3); M['femas'] = bahan('femas', '#d3a13a', .55); M['fkaca'] = bahan('fkaca', '#4b6577', .07); M['fmarun'] = bahan('fmarun', '#6d1c22', .5)
SAMPING = '+y,-x,+x,-z,+z'


def fasad(a, b, tingkat, buka=None, lebar=6.2, tiang=1.05, dalam=.55, atas=None):
    """Muka gedung dari a ke b (kiri ke kanan bila dilihat dari luar). tingkat = [(bawah, atas)]; buka = (u0, u1, z1) lubang pintu di lantai dasar."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); n = max(1, round(L / lebar)); s = L / n; z0, zt = tingkat[0][0], tingkat[-1][1]
    def muka(u0, u1, h0, h1, m, y=0): u1 - u0 > .02 and h1 - h0 > .02 and R.kotak(((u0 + u1) / 2, y + .01, (h0 + h1) / 2), (u1 - u0, .02, h1 - h0), M[m], b=0, buang=SAMPING)
    with R.dorong((a[0], a[1], 0), math.atan2(dy, dx)):
        for k, (h0, h1) in enumerate(tingkat):
            for i in range(n):
                u0, u1 = i * s, (i + 1) * s; ada = k == 0 and buka and buka[0] < u1 and buka[1] > u0
                if ada:
                    p, q, h = buka; muka(u0, p, h0, h1, 'fkrem'); muka(q, u1, h0, h1, 'fkrem'); muka(p, q, h, h1, 'fkrem')
                    for x, l in ((p - .16, .32), (q + .16, .32)): R.kotak((x, -.10, (h0 + h + .2) / 2), (l, .22, h - h0 + .2), M['fmarun'], b=.01, buang='+y')
                    R.kotak(((p + q) / 2, -.10, h + .22), (q - p + .64, .24, .45), M['fmarun'], b=.01, buang='+y'); R.kotak(((p + q) / 2, -.75, h + .62), (q - p + 1.5, 1.5, .10), M['putih'], b=.01, buang='+y'); continue
                muka(u0, u1, h0, h1, 'fkrem'); w0, w1, j0, j1 = u0 + tiang / 2 + .28, u1 - tiang / 2 - .28, h0 + (1.75 if k == 0 else 1.05), h1 - .55
                muka(w0, w1, j0, j1, 'fkaca', -.03); m = max(2, round((w1 - w0) / 1.35))
                for q in range(m + 1): R.kotak((w0 + (w1 - w0) * q / m, -.06, (j0 + j1) / 2), (.07, .09, j1 - j0), M['hitam'], b=0, buang='+y,-z,+z')
                for h in (j0, j0 + (j1 - j0) * .68, j1): R.kotak(((w0 + w1) / 2, -.06, h), (w1 - w0 + .07, .09, .07), M['hitam'], b=0, buang='+y,-x,+x')
                if k: R.kotak(((u0 + u1) / 2, -.26, j0 - .33), (s - tiang + .1, .52, .42), M['femas'], b=.015, buang='+y')
            if k: R.kotak((L / 2, -.05, h0), (L, .10, .16), M['femas'], b=0, buang='+y,-x,+x')
        for i in range(n + 1):
            x = min(max(i * s, tiang / 2), L - tiang / 2)
            if buka and buka[0] - .3 < x + tiang / 2 and buka[1] + .3 > x - tiang / 2: x = buka[0] - .34 - tiang / 2 if x < (buka[0] + buka[1]) / 2 else buka[1] + .34 + tiang / 2
            R.kotak((x, -dalam / 2, (z0 + zt) / 2), (tiang, dalam, zt - z0), M['fnavy'], b=.012, buang='+y,-z')
        R.kotak((L / 2, -.30, zt + .45), (L + .6, .72, .9), M['fnavy'], b=.02, buang='+y,-z'); R.kotak((L / 2, -.34, zt + .02), (L + .7, .84, .12), M['femas'], b=0, buang='+y')


X, S, U = 19.32, -14.34, 17.84; T1 = [(-.75, 4.1), (4.1, 7.75), (7.75, 11.1), (11.1, 14.7)]; T2 = [(14.7 + i * 3.5, 18.2 + i * 3.5) for i in range(7)]
fasad((-X, U), (-X, S), T1, (6.95, 9.3, 2.55)); fasad((X, S), (X, U), T1); fasad((X, U), (-X, U), T1)
fasad((-X, S), (-10.25, S), T1[:2], tiang=.9, lebar=4.5); fasad((10.25, S), (X, S), T1[:2], tiang=.9, lebar=4.5); fasad((-X, S), (X, S), T1[2:])
for (a, b) in (((-12, -6), (12, -6)), ((12, -6), (12, 14)), ((12, 14), (-12, 14)), ((-12, 14), (-12, -6))): fasad(a, b, T2, lebar=4.8, tiang=.8, dalam=.4)
R.kotak((0, (S + U) / 2, 14.72), (2 * X, U - S, .05), M['abu'], b=0, buang='-z,-x,+x,-y,+y'); R.kotak((0, 4, 39.3), (24, 20, .05), M['abu'], b=0, buang='-z,-x,+x,-y,+y')
R.kotak((0, S - .5, 9.05), (9.5, .5, 1.9), M['fmarun'], b=.03, buang='+y'); R.teks('FILKOM', (0, S - .76, 9.05), 1.15, M['lampuputih'], .06)
gambar(R, M, 'aksesibel', (-X - .02, 7.65, 1.5), .42, -PI / 2)
# taman kecil di kaki gedung sisi barat dan depan
for x, y, l, t in ((-20.4, 3.0, 1.5, 9.2), (-20.4, -8.6, 1.5, 9.6), (-14.8, -15.6, 7.4, 1.5), (14.8, -15.6, 7.4, 1.5)): R.kotak((x, y, -.58), (l, t, .36), M['terazo'], b=.03, padat=True); R.kotak((x, y, -.40), (l - .24, t - .24, .06), M['tanah'], b=0, buang='-z')

if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]
    if A[0] == 'intip':
        langit(kuat=1.4, matahari=3.6); o = R.objek('kulit'); print(sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        intip('luarf_a', (-46, -34, 5), (0, 0, 13), fov=66, lebar=1100, contoh=10); intip('luarf_b', (-36, 10, 1.2), (-18, 9, 3), fov=70, lebar=1100, contoh=10)
    else: ekspor(R, {}, lain=['kulit'])
