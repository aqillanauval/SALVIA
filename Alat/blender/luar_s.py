"""Kulit luar Samantha Krida untuk adegan ruang dalam: hanya sisi yang menghadap keluar (dari dalam tidak terlihat).
bl.sh luar_s.py intip | jadi"""
from perabot import *
import sys
bersih(); M = siapkan(); R = Ruang('luar_s'); R.lapis = 'kulit'
M['skrem'] = bahan('skrem', '#ece6d6', .85, gambar='d_cat', ulang=3); M['sgenting'] = bahan('sgenting', '#5b463c', .8, gambar='d_papan', ulang=1.3); M['cokelat'] = bahan('cokelat', '#5a3a28', .5, gambar='d_kayu', ulang=1.1); M['skaca'] = bahan('skaca', '#4b6577', .07)
X, Y0, Y1, H = 27, -.16, 54, 6.8


def dinding_luar(a, b, buka=None, jendela_=True):
    """Dinding dari a ke b (kiri ke kanan dari luar). buka = (u0, u1, tinggi) bagian yang sudah diisi muka foyer."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
    with R.dorong((a[0], a[1], 0), math.atan2(dy, dx)):
        P = [(0, L, -.2, H)] if not buka else [(0, buka[0], -.2, H), (buka[1], L, -.2, H), (buka[0], buka[1], buka[2], H)]
        for u0, u1, z0, z1 in P:
            l, c = u1 - u0, (u0 + u1) / 2; R.kotak((c, .01, (z0 + z1) / 2), (l, .02, z1 - z0), M['skrem'], b=0, buang='+y,-x,+x,-z,+z')
            if z0 < 0:
                R.kotak((c, -.12, .55), (l, .26, 1.5), M['batu'], b=.03, buang='+y,-z'); R.kotak((c, -.14, 1.33), (l + .04, .34, .1), M['putih'], b=.01, buang='+y'); n = max(1, round(l / 4.4)); s = l / n
                for i in range(n + 1): R.kotak((min(max(u0 + i * s, u0 + .3), u1 - .3), -.14, H / 2), (.6, .32, H + .2), M['abu'], b=.02, buang='+y,-z')
                for i in range(n):
                    x = u0 + (i + .5) * s; w = s - 1.5; R.kotak((x, -.05, 3.2), (w, .12, 2.6), M['krawang'], b=.01, buang='+y'); R.kotak((x, -.04, 3.2), (w + .24, .08, 2.84), M['cokelat'], b=.01, buang='+y')
                    R.kotak((x, -.04, 5.55), (w, .06, .9), M['skaca'], b=0, buang='+y')
                    for q in range(5): R.kotak((x - w / 2 + w * q / 4, -.08, 5.55), (.07, .08, .98), M['besigelap'], b=0, buang='+y')
                    for z in (5.08, 6.02): R.kotak((x, -.08, z), (w + .07, .08, .07), M['besigelap'], b=0, buang='+y')


def limas(r0, z0, r1, z1, lisplang=.4):
    """Atap limas dari kotak r0 (x0, y0, x1, y1) naik ke r1."""
    k = lambda r, z: [(r[0], r[1], z), (r[2], r[1], z), (r[2], r[3], z), (r[0], r[3], z)]; A, B = k(r0, z0), k(r1, z1)
    for i in range(4):
        q = [A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]]; R.tambah(q, [(0, 1, 2, 3)], M['sgenting'], halus=False); R.pipa([A[i], B[i]], .16, M['cokelat'], 8)
    x0, y0, x1, y1 = r0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for c, u in (((cx, y0, z0 - .12), (x1 - x0, .12, lisplang)), ((cx, y1, z0 - .12), (x1 - x0, .12, lisplang)), ((x0, cy, z0 - .12), (.12, y1 - y0, lisplang)), ((x1, cy, z0 - .12), (.12, y1 - y0, lisplang))): R.kotak(c, u, M['cokelat'], b=.01)


dinding_luar((-X, Y0), (X, Y0), (X - 14.2, X + 14.2, 4.25)); dinding_luar((X, Y0), (X, Y1)); dinding_luar((X, Y1), (-X, Y1)); dinding_luar((-X, Y1), (-X, Y0))
T_ = 1.9; limas((-X - T_, Y0 - T_, X + T_, Y1 + T_), H + .05, (-14, 14, 14, 40), 13.2)
for c, u in (((0, Y0 - T_ / 2, H), (2 * X + 2 * T_, T_, .06)), ((0, Y1 + T_ / 2, H), (2 * X + 2 * T_, T_, .06)), ((-X - T_ / 2, 27, H), (T_, 58, .06)), ((X + T_ / 2, 27, H), (T_, 58, .06))): R.kotak(c, u, M['putih'], b=0)
R.kotak((0, 27, 13.5), (28, 26, 1.4), M['skrem'], b=0, buang='-z,+z'); limas((-15.8, 12.2, 15.8, 41.8), 14.1, (-6, 26.8, 6, 27.2), 20.4); R.kotak((0, 27, 20.45), (12.6, .5, .4), M['cokelat'], b=.05)
for x in (-20.6, 20.6): R.kotak((x, -2.6, .02), (11.4, 2.4, .44), M['terazo'], b=.03, padat=True); R.kotak((x, -2.6, .24), (11.0, 2.0, .06), M['tanah'], b=0, buang='-z')

if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]
    if A[0] == 'intip':
        langit(kuat=1.4, matahari=3.6); o = R.objek('kulit'); print(sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        intip('luars_a', (-24, -30, 3), (2, 8, 6), fov=66, lebar=1000, contoh=10)
    else: ekspor(R, {}, lain=['kulit'])
