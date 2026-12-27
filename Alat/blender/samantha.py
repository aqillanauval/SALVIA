"""Samantha Krida bagian dalam: teras kanopi, foyer dengan toilet di kedua ujung, aula bertribun, panggung, dan ruang konsumsi.
bl.sh samantha.py intip <nama…> | matang"""
from perabot import *
import sys
bersih(); M = siapkan(); langit(kuat=1.0, arah=(.5, .8, -.7)); R = Ruang('samantha'); T = R.titik
D, G, P = M['dinding'], M['granit'], M['plafon']
YF, YA, YB = 0, 6, 52  # foyer, awal aula, ujung aula
H = 9.2
for n, a in (('cokelat', ('#5b3420', .55)), ('panel', ('#d9782a', .6)), ('gading', ('#f3ead6', .6)), ('tirai', ('#8f1d28', .95))): M[n] = bahan(n, *a, gambar='d_kain' if n == 'tirai' else 'd_kayu' if n == 'cokelat' else 'd_cat', ulang=1.4)


def teras():
    R.lapis = 'foyer'; R.kotak((0, -5.5, -.1), (18, 11, .2), M['terazo'], b=.01, padat=True); R.kotak((0, 15, -.40), (170, 150, .2), M['rumput'], b=0); R.kotak((0, -22, -.26), (70, 24, .2), M['paving'], b=0, padat=True); R.kotak((0, -11.9, -.12), (18, 1.9, .05), M['terazo'], b=.005, rx=.105); R.tabrak((0, -11.9, -.16), (18, 2.1, .12), rx=.105)
    R.kotak((0, -5.6, 3.98), (18.6, 12, .3), M['putih'], b=.02); R.kotak((0, -5.6, 3.80), (16.8, 10.2, .06), M['kayumuda'], b=0); R.kotak((0, -11.45, 4.35), (18.6, .3, .9), M['biru'], b=.02); R.teks('SAMANTHA KRIDA', (0, -11.62, 4.16), .52, M['lampuputih'], .06)
    for x in (-6.9, 6.9):
        for y in (-10.2, -3.2): R.kotak((x, y, 1.9), (.9, .9, 3.8), M['abu'], b=.03, padat=True); R.kotak((x, y, .6), (1.06, 1.06, 1.2), M['batu'], b=.02)
    for x in (-4.4, 0, 4.4):
        for y in (-8.6, -2.6): lampu_plafon(R, M, (x, y, 3.78), (1.2, .3), 26)
    for x, s in ((-8.3, 1), (8.3, 2)): pot(R, M, (x, -1.2, 0), 1.4, 0, s); pot(R, M, (x, -6.5, 0), 1.2, 1, s + 5)
    for y in np.arange(-10.8, 5.8, .30): R.kotak((0, y, .003), (.30, .28, .008), M['kuning'], b=0, buang='-z')
    gambar(R, M, 'titik_kumpul', (-6.9, -10.66, 2.5), .7); T('luar', (0, -16, -.16), 180, 0); T('teras_kanopi', (4.2, -6.4, 0), 180, 1); T('jalur_masuk', (0, -2.6, 0), 180, 1)


def foyer():
    R.lapis = 'foyer'; R.kotak((0, 3, -.1), (28.4, 6.3, .2), M['lantai'], b=0, padat=True); R.kotak((0, 3, 4.1), (28.4, 6.3, .2), P, b=0)
    a, b = (-14.1, 0), (14.1, 0); dinding(R, a, b, 0, 4, D, [(1.2, 6.2, .5, 3.1), (7.2, 11.0, .5, 3.1), (12.3, 15.9, 0, 3.1), (17.2, 21.0, .5, 3.1), (22.0, 27.0, .5, 3.1)], t=.25, plint=G)
    for u in ((1.2, 6.2), (7.2, 11.0), (17.2, 21.0), (22.0, 27.0)): jendela(R, M, a, b, 0, *u, .5, 3.1, 5, .16, 'besigelap', padat=True)
    pintu(R, M, (0, 0, 0), 3.4, 3.0, PI, 'besigelap', 1.5, True, kusen='besigelap', t=.27)
    # tiga pintu ganda menuju aula
    lb = [(5.2, 7.4, 0, 2.6), (13.0, 15.2, 0, 2.6), (20.8, 23.0, 0, 2.6)]; dinding(R, (-14.1, YA), (14.1, YA), 0, H, D, lb, t=.3, plint=G)
    for u0, u1, *_ in lb: x = (u0 + u1) / 2 - 14.1; pintu(R, M, (x, YA, 0), 2.1, 2.52, PI, 'cokelat', 1.52, True, kaca=False, kusen='cokelat', t=.34); tanda(R, M, 'keluar', (x, YA + .45, 2.95), .8, PI)
    for x in (-10.7, -3.9, 3.9, 10.7): R.kotak((x, YA - .19, 2), (1.5, .06, 3.4), M['krawang'], b=.01); R.kotak((x, YA - .17, 2), (1.7, .05, 3.6), M['cokelat'], b=.01)
    R.teks('AULA UTAMA', (0, YA - .18, 3.05), .30, M['emas'], .03)
    # toilet di kedua ujung
    for s in (-1, 1):
        x = s * 14.1; dinding(R, (x, 0), (x, 6), 0, 4, D, [(1.0, 2.0, 0, 2.2), (3.6, 4.8, 0, 2.2)], t=.2, plint=G)
        for y, l in ((1.5, 1.0), (4.2, 1.2)): pintu(R, M, (x, y, 0), l, 2.2, s * PI / 2 + PI, 'biru' if l > 1 else 'kayumuda', kaca=False, t=.22)
        rz = -s * PI / 2; gambar(R, M, 'n_toilet', (x - s * .11, 3.0, 2.0), .8, rz); gambar(R, M, 'aksesibel', (x - s * .11, 5.25, 1.65), .42, rz); R.kotak((x - s * .14, 4.2, .002), (.9, 1.2, .006), M['biru'], b=0)
    for x in range(-12, 13, 4): lampu_plafon(R, M, (x, 3, 4), (1.2, .6), 46)
    for x in np.arange(-12.9, 12.95, .30): R.kotak((x, 4.9, .003), (.28, .30, .008), M['kuning'], b=0, buang='-z')
    papan_mading(R, M, (-5.7, YA - .155, 1.7), 0, ('poster_konser', 'poster_buddy'), 1.5); gambar(R, M, 'poster_gempa', (5.7, YA - .155, 1.7), .75, bingkai=.03, papan='hitam')
    R.kotak((9.8, .95, .5), (2.4, .6, 1.0), M['kayu'], b=.02, padat=True); R.kotak((9.8, .95, 1.02), (2.6, .74, .05), M['kayutua'], b=.01); kursi_kantor(R, M, (9.8, 1.7, 0), 0) if 0 else None; pot(R, M, (-13.2, .8, 0), 1.1, 0, 31); pot(R, M, (13.2, .8, 0), 1.1, 1, 32); sofa(R, M, (-9.8, .9, 0), 2.2, PI, 'kainjingga'); sampah(R, M, (5.3, .62, 0), PI); apar(R, M, (-12.0, YA - .15, 0)); hidran(R, M, (12.0, YA - .15, 0))
    T('pintu_utama', (0, 1.6, 0), 0, 1); T('sisi_toilet', (11.2, 3.4, 0), 270, 1); T('foyer', (-3, 3, 0), 0, 1)


def aula():
    R.lapis = 'aula'; W2 = 14.0; YP = 45.0
    R.kotak((0, (YA + YB) / 2, -.1), (28.4, YB - YA, .2), M['terazo'], b=0, padat=True); R.kotak((0, 28, .004), (15.6, 32, .008), M['papan'], b=0, buang='-z')
    for x, y0, y1 in ((-7.6, 12.4, 43.6), (7.6, 12.4, 43.6)): R.kotak((x, (y0 + y1) / 2, .010), (.10, y1 - y0, .004), M['putih'], b=0, buang='-z')
    for y in np.arange(6.4, 43, .30): R.kotak((0, y, .009), (.30, .28, .010), M['kuning'], b=0, buang='-z')
    # dinding samping: kolom cokelat, panel jingga, krawang
    for s in (-1, 1):
        x = s * W2; lb = [(25.4 - 6, 27.4 - 6, 0, 2.5)]; dinding(R, (x + s * .1, YA), (x + s * .1, YB), 0, H, D, lb, t=.2, plint=None); pintu(R, M, (x + s * .1, 26.4, 0), 1.9, 2.42, -s * PI / 2 if 0 else s * PI / 2, 'cokelat', 0 if s < 0 else 1.5, True, kaca=False, kusen='cokelat', t=.24); tanda(R, M, 'keluar', (x - s * .5, 26.4, 2.95), .8, -s * PI / 2)
        for i in range(6):
            y = 8.8 + i * 7.0
            R.kotak((x - s * .14, y, H / 2), (.34, 1.05, H), M['cokelat'], b=.03); R.kotak((x - s * .33, y, 5.2), (.05, .62, 5.4), M['krawang'], b=.01); R.kotak((x - s * .34, y, 8.2), (.08, .74, .34), M['lampukuning'], b=.01); R.lampu('sorot', (x - s * .6, y, 7.9), 60, (1, .8, .55), (-s * .1, 0, -1), .2, 95)
            if i < 5: R.kotak((x - s * .04, y + 3.5, 6.1), (.10, 5.3, 3.5), M['panel'], b=.02); R.kotak((x - s * .10, y + 3.5, 6.1), (.05, 4.7, .12), M['emas'], b=.004); R.kotak((x - s * .10, y + 3.5, 7.95), (.10, 5.4, .16), M['cokelat'], b=.01); R.kotak((x - s * .10, y + 3.5, 4.25), (.10, 5.4, .16), M['cokelat'], b=.01)
    # tribun enam undak di tiap sisi, dua blok dengan celah pintu samping
    rk = random.Random(3)
    for s in (-1, 1):
        for y0, y1 in ((9.4, 24.6), (28.2, 43.4)):
            for k in range(6):
                x = s * (8.6 + k * .85); h = .38 * (k + 1); R.kotak((x + s * .0, (y0 + y1) / 2, h / 2), (.86, y1 - y0, h), M['abu'] if 0 else M['dindingabu'], b=.01, padat=True, buang='-z'); R.kotak((x - s * .40, (y0 + y1) / 2, h + .002), (.05, y1 - y0 - .02, .006), M['kuning'], b=0)
                n = int((y1 - y0 - 1.9) / .54)
                for i in range(n):
                    y = y0 + .35 + i * .54 + (1.2 if i >= n // 2 else 0)
                    if y > y1 - .25: continue
                    R.kotak((x + s * .12, y, h + .22), (.40, .46, .05), M['kainnavy' if (i + k) % 7 else 'kainjingga'], b=.015); R.kotak((x + s * .33, y, h + .46), (.05, .46, .42), M['kainnavy' if (i + k) % 7 else 'kainjingga'], b=.015, ry=s * .12); R.kotak((x + s * .14, y, h + .10), (.06, .30, .20), M['besigelap'], b=0, buang='-z,+z')
            for y in (y0, y1): R.prisma([(s * 8.17, 0), (s * 13.7, 0), (s * 13.7, 2.28), (s * 12.85, 2.28)] if s > 0 else [(-13.7, 0), (-8.17, 0), (-12.85, 2.28), (-13.7, 2.28)], -.04, .04, M['cokelat'], sumbu='y', c=(0, y, 0)); rel(R, M, [(s * 8.3, y, .38), (s * 12.9, y, 2.28)], .9, dua=True)
    # plafon bertingkat dengan garis lampu
    R.kotak((0, 29, H + .1), (28.4, 46.2, .2), M['gipsum'], b=0)
    for k, (w, z) in enumerate(((27.6, .0), (21.0, -.0), (13.5, -.0))):
        for s in (-1, 1): R.kotak((s * w / 2, 25.6, H - .18 - k * .16), (1.5, 38.6, .36 + k * .32), M['gading' if k % 2 else 'gipsum'], b=.02); R.kotak((s * (w / 2 - .78), 25.6, H - .30 - k * .30), (.06, 38.2, .05), M['lampukuning'], b=0)
    for y in np.arange(10, 44, 4.25):
        R.kotak((0, y, H - .14), (12.0, .34, .28), M['cokelat'], b=.02)
        for x in (-8.6, -3.2, 3.2, 8.6): lampu_plafon(R, M, (x, y + 2.1, H - (.0 if abs(x) < 5 else 0)), (1.5, .5), 190)
    for y in (16, 26, 36):  # lampu gantung
        for r, z in ((1.7, 6.9), (1.1, 6.35)): R.pipa([(math.cos(t) * r, y + math.sin(t) * r, z) for t in np.linspace(0, 2 * PI, 44, False)], .05, M['emas'], 8, True); R.pipa([(math.cos(t) * r, y + math.sin(t) * r, z - .07) for t in np.linspace(0, 2 * PI, 44, False)], .035, M['lampukuning'], 6, True)
        for k in range(4): t = k * PI / 2; R.pipa([(math.cos(t) * 1.7, y + math.sin(t) * 1.7, 6.9), (0, y, H)], .008, M['emas'], 4)
        R.lampu('titik', (0, y, 6.4), 260, (1, .84, .6), u=1.0)
    # panggung
    R.kotak((0, 48.5, .575), (20, 7.0, 1.15), M['cokelat'], b=.02, padat=True); R.kotak((0, 48.5, 1.155), (19.9, 6.9, .02), M['karpetmerah'], b=.004)
    for i in range(6): R.kotak((-8.6, YP - (i + .5) * .30, 1.15 - .1917 * (i + 1) + .0), (2.2, .31, .1917), M['cokelat'], b=.006); R.kotak((8.6, YP - (i + .5) * .30, 1.15 - .1917 * (i + 1)), (2.2, .31, .1917), M['cokelat'], b=.006)
    for x in (-8.6, 8.6): R.tabrak((x, YP - .95, .50), (2.2, 2.25, .12), rx=math.atan2(1.15, 1.95)); rel(R, M, [(x + (1.15 if x > 0 else -1.15), YP - 1.8, 0), (x + (1.15 if x > 0 else -1.15), YP, 1.15)], .9)
    for i in range(20): R.kotak((-9.5 + i, 44.985, .58), (.86, .03, .86), M['krawang'], b=.006)
    # lengkung putih, tirai, layar, ornamen emas
    a = np.linspace(0, PI, 33); lu = [(math.cos(t) * 9.6, 3.9 + math.sin(t) * 4.6) for t in a]; dl = [(math.cos(t) * 8.6, 3.9 + math.sin(t) * 3.7) for t in a]
    for y, m, q in ((46.2, 'gading', 0), ):
        L = [(9.6, 1.16)] + lu + [(-9.6, 1.16)]; I = [(8.6, 1.16)] + dl + [(-8.6, 1.16)]; Q = np.array([[(x, y + d, z) for (x, z) in K] for K, d in ((L, -.35), (I, -.35), (I, .35), (L, .35), (L, -.35))]); R.kisi(Q, M[m], balik=False); R.pipa([(x * .955, y - .37, z) for x, z in [(9.5, 1.2)] + lu[::1] + [(-9.5, 1.2)]], .05, M['emas'], 6)
    for t in np.linspace(.12, PI - .12, 19): R.bola((math.cos(t) * 9.1, 45.83, 3.9 + math.sin(t) * 4.15), (.15, .05, .15), M['emas'], 10, 5)
    R.kotak((0, 51.86, H / 2), (28.2, .2, H), M['cokelat'], b=0); R.tabrak((0, 51.9, 4.6), (28.2, .3, H)); Q = [[(-9.4 + i * .1, 51.5 + math.sin(i * .95) * .11, z) for i in range(189)] for z in (1.17, 8.6)]; R.kisi(Q, M['tirai']); R.kotak((0, 51.2, 4.75), (6.6, .08, 3.8), M['hitam'], b=.02); gambar(R, M, 'aman', (0, 51.16, 4.75), 6.3, m='layar', papan=None, tebal=.004)
    for s in (-1, 1):
        R.kotak((s * 12.0, 46.0, H / 2), (4.4, .3, H), M['cokelat'], b=.02, padat=True); R.kotak((s * 12.0, 45.82, 4.6), (3.2, .06, 6.6), M['panel'], b=.02); R.kotak((s * 12.0, 45.78, 4.6), (2.2, .04, 5.8), M['krawang'], b=.01); R.kotak((s * 10.7, 45.2, 1.3), (.75, .55, 2.6), M['hitam'], b=.03, padat=True)
        for i in range(5): x = s * (4.6 + i * .8); R.tiang((x, 50.6, 1.16), .022, 2.7, M['emas'], 8); R.tiang((x, 50.6, 1.16), .14, .05, M['emas'], 14); R.bola((x, 50.6, 3.9), .05, M['emas'], 8, 5); c = ('merah', 'biru', 'kuning', 'hijau', 'jingga')[i]; Q = [[(x + .02 + k * .05 + (3.7 - z) * .06, 50.56 + math.sin(k * 1.3 + z * 2) * .05, z - k * .10) for k in range(9)] for z in (2.35, 2.9, 3.4, 3.78)]; R.kisi(Q, M[c]); R.kisi(np.array(Q)[:, ::-1], M[c])
    R.kotak((5.8, 47.0, 1.72), (.62, .48, 1.14), M['kayu'], b=.02, padat=True); R.kotak((5.8, 47.0, 2.31), (.72, .58, .04), M['kayutua'], b=.008, rx=.18); R.pipa([(5.8, 47.1, 2.3), (5.8, 46.95, 2.55)], .008, M['hitam'], 6)
    for s, y in ((-1, 10.4), (1, 10.4)): apar(R, M, (s * 13.85, 7.4, 0), -s * PI / 2)
    # kelambu lantai aula: karpet jalur ke panggung
    T('tengah_aula', (0, 27, 0), 180, 1); T('pojok_tribun', (-11.4, 7.7, 0), 90, 1); T('panggung', (0, 48, 1.17), 180, 1); T('aula_masuk', (0, 8.2, 0), 0, 1); T('area_kanan', (5.6, 20, 0), 0, 1); T('area_kiri', (-5.6, 20, 0), 0, 1); T('area_kanan2', (5.6, 34, 0), 0, 1); T('area_kiri2', (-5.6, 34, 0), 0, 1)


def konsumsi():
    """Ruang konsumsi di balik pintu samping timur."""
    R.lapis = 'foyer'; x0, x1, y0, y1 = 14.2, 21.2, 22.2, 30.6; R.kotak(((x0 + x1) / 2, 26.4, -.1), (7, 8.6, .2), M['lantai'], b=0, padat=True); R.kotak(((x0 + x1) / 2, 26.4, 3.3), (7, 8.6, .2), P, b=0)
    dinding(R, (x0, y0), (x1, y0), 0, 3.2, D, plint=G); dinding(R, (x1, y0), (x1, y1), 0, 3.2, D, [(1.4, 3.8, .95, 2.4), (4.6, 7.0, .95, 2.4)], plint=G); dinding(R, (x1, y1), (x0, y1), 0, 3.2, M['teal'], plint=G)
    for u in ((1.4, 3.8), (4.6, 7.0)): jendela(R, M, (x1, y0), (x1, y1), 0, *u, .95, 2.4, 3, padat=True)
    R.kotak((17.8, 30.16, .45), (5.6, .62, .90), M['kayumuda'], b=.01, padat=True); R.kotak((17.8, 30.14, .92), (5.7, .70, .04), G, b=.008); R.kotak((17.8, 30.35, 2.05), (5.4, .36, .7), M['putih'], b=.01)
    for i in range(6): R.kotak((15.45 + i * .94, 30.155 - .165, 2.05), (.90, .02, .66), M['kayumuda'], b=.005); R.kotak((15.45 + i * .94, 29.835, .44), (.88, .02, .74), M['putih'], b=.005)
    R.kotak((20.6, 23.0, .95), (.72, .70, 1.9), M['besi'], b=.02, padat=True); R.kotak((20.6, 23.36, 1.2), (.66, .02, 1.3), M['abu'], b=.01)
    for x, h, m in ((16.0, .36, 'besi'), (16.6, .30, 'jingga'), (18.9, .42, 'biru')): R.tiang((x, 30.1, .94), .13, h, M[m], 16)
    for x, y in ((16.6, 24.6), (18.9, 27.0)): meja(R, M, (x, y, 0), (1.8, .8, .75), 0, 'putih', panel=False); [R.kotak((x - .6 + k * .3, y, .80), (.22, .22, .09), M[('merah', 'krem', 'hijau', 'krem', 'jingga')[k]], b=.01) for k in range(5)]
    for x in (16.2, 19.2):
        for y in (24.4, 28.2): lampu_plafon(R, M, (x, y, 3.2), (1.2, .6), 44)
    gambar(R, M, 'n_konsumsi', (13.98, 28.2, 1.9), .9, -PI / 2); T('ruang_konsumsi', (17.6, 25.9, 0), 270, 1)


def susun(): teras(); foyer(); aula(); konsumsi()


SUDUT = {'s_aula': ((0, 7.2, 1.7), (0, 46, 3.4)), 's_aula2': ((-7, 43, 3.2), (4, 8, 2.6)), 's_foyer': ((-12.5, 1.2, 1.7), (10, 4.4, 1.6)), 's_teras': ((8, -21, 1.6), (0, -2, 2.4)), 's_panggung': ((6.5, 36, 2.2), (-3, 49, 3.8)), 's_konsumsi': ((15.0, 23.0, 1.7), (19.4, 30, 1.2))}
if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]; susun()
    if A[0] == 'uv': O = [R.objek(l) for l in ('foyer', 'aula')]; buang_tersembunyi(R, O); [uv_cahaya(o, 2048) for o in O]
    elif A[0] == 'intip':
        for l in ('foyer', 'aula'): o = R.objek(l); print(l, sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        for n in A[1:]: intip(n, *SUDUT[n], fov=74, lebar=800, contoh=14)
    else: ekspor(R, {'foyer': 2048, 'aula': 3072}, contoh=int(A[1]) if len(A) > 1 else 96)
