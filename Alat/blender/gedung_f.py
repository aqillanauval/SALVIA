"""Gedung F FILKOM bagian dalam: lobi dua lantai, lantai 2, lantai 4, dan dua tangga darurat. Letak ruang rekaan (lihat GDD).
bl.sh gedung_f.py intip <nama…> | matang"""
from perabot import *
import sys
from motor import buat as motor
bersih(); M = siapkan(); langit(); R = Ruang('gedung_f'); T = R.titik
Z2, Z3, Z4, PL = 4.15, 7.55, 10.95, 14.10
D, G, P = M['dinding'], M['granit'], M['plafon']


def koridor(z, atas, lubang_s, lampu=True):
    """Koridor 38 m dengan dinding utara (lift, mulut tangga) dan selatan."""
    for xs in ((-19, -10), (10, 19)): xs in lubang_s and dinding(R, (xs[0], 8), (xs[1], 8), z, atas - z, D, lubang_s[xs], plint=G)
    dinding(R, (-19, 11.4), (19, 11.4), z, atas - z, D, [(1.5, 3.5, 0, 2.45), (34.5, 36.5, 0, 2.45)], plint=G)
    R.kotak((0, 11.31, z + .95), (28.6, .03, .10), M['kayu'], b=.004)
    for x in (-13.6, 13.6): R.kotak((x, 11.30, z + 1.6), (.10, .02, .5), M['jingga'], b=0)
    if lampu:
        for x in range(-17, 18, 4): lampu_plafon(R, M, (x if abs(x) < 17 else x * .97, 9.7, atas), (1.3, .32), 26)
    # ubin pemandu kuning di sepanjang koridor
    R.kotak((0, 10.6, z + .003), (36.4, .30, .008), M['kuning'], b=0, buang='-z')
    for x in np.arange(-18, 18.1, .30):
        for q in (-.09, 0, .09): R.kotak((x, 10.6 + q, z + .010), (.22, .032, .007), M['kuning'], b=0, buang='-z')
    for x, l in ((-2.1, 'lift'), (2.1, 'lift')): lift(R, M, (x, 11.32, z), layar=l)
    gambar(R, M, 'jangan_lift', (0, 11.32, z + 1.55), .46, bingkai=.01); tanda(R, M, 'tangga_barat', (-9.5, 9.7, z + 2.62), .95); tanda(R, M, 'tangga_timur', (9.5, 9.7, z + 2.62), .95)
    hidran(R, M, (11.6, 11.32, z)); apar(R, M, (-11.6, 11.32, z)); gambar(R, M, {0: 'denah1', Z2: 'denah2', Z4: 'denah4'}[z], (6.2, 11.32, z + 1.62), 1.15, bingkai=.03, papan='hitam')
    # jendela ujung koridor
    for x, q in ((-19, 1), (19, -1)):
        if z == 0 and x < 0: continue
        a, b = ((x, 8), (x, 11.4)); dinding(R, a, b, z, atas - z, D, [(.6, 2.8, .95, 2.65)], plint=G); jendela(R, M, a, b, z, .6, 2.8, .95, 2.65, 3, padat=True)


def lobi():
    R.lapis = 'lobi'
    # lantai
    R.kotak((0, -3, -.1), (20, 22, .2), M['lantai'], b=0, padat=True); R.kotak((0, 9.7, -.1), (38, 3.4, .2), M['lantai'], b=0, padat=True)
    for x in (-2.35, 2.35): R.kotak((x, -4.4, .002), (.25, 18.8, .006), G, b=0, buang='-z')
    for y in np.arange(-13.7, 5, 2.82): R.kotak((0, y, .002), (4.45, .16, .006), G, b=0, buang='-z')
    for y in np.arange(-13.8, 10.5, .30): R.kotak((0, y, .003), (.30, .28, .008), M['kuning'], b=0, buang='-z')
    # dinding kaca depan
    a, b = (-10, -14), (10, -14); dinding(R, a, b, 0, 7.6, D, [(.7, 7.6, .35, 6.9), (8.2, 11.8, 0, 6.9), (12.4, 19.3, .35, 6.9)], t=.3, plint=G)
    for u0, u1 in ((.7, 7.6), (12.4, 19.3)):
        for z0, z1 in ((.35, 2.6), (2.6, 4.8), (4.8, 6.9)): jendela(R, M, a, b, 0, u0, u1, z0, z1, 5, .16, 'besigelap', palang=False, padat=z0 < 1)
    jendela(R, M, a, b, 0, 8.2, 11.8, 2.45, 6.9, 3, .16, 'besigelap'); pintu(R, M, (0, -14, 0), 3.4, 2.4, PI, 'besigelap', 1.45, True, kusen='besigelap'); tanda(R, M, 'keluar', (0, -13.2, 2.85), .8, PI)
    for k in (-1, 1): R.kotak((k * 1.95, -14.0, 1.2), (.28, .34, 2.4), G, b=.01, padat=True)
    # dinding samping lobi dengan panel granit dan kayu
    for x, q in ((-10, 1), (10, -1)):
        dinding(R, (x, -14), (x, 8), 0, 7.6 if 1 else 4, D, [(18, 21.95, 4.15, 7.6)] if x < 0 else [(18, 21.95, 4.15, 7.6)], t=.2, plint=G)
        for i in range(6): y = -12.6 + i * 2.8; R.kotak((x + q * .13, y, 3.4), (.06, .5, 6.8), G if i % 2 == 0 else M['kayu'], b=.01)
        R.kotak((x + q * .12, -5, 6.95), (.05, 17.6, .14), M['jingga'], b=.004)
    # plafon lobi bertingkat
    R.kotak((0, -5, 7.7), (20.2, 18.2, .2), M['gipsum'], b=0); R.kotak((0, 6, 7.75), (20.2, 4.2, .3), P, b=0)
    for x in (-8.8, 8.8): R.kotak((x, -5, 7.42), (2.2, 17.8, .36), M['gipsum'], b=.01); R.kotak((x * .868, -5, 7.30), (.05, 17.6, .06), M['lampujingga'], b=0)
    for y in (-12, -8.6, -5.2, -1.8, 1.6): R.kotak((0, y, 7.5), (15.4, .30, .22), M['kayu'], b=.01)
    for y in (-10.3, -6.9, -3.5, -.1):
        for x in (-4.6, 0, 4.6): lampu_plafon(R, M, (x, y, 7.6), (2.4, .22), 95)
    # lampu cincin gantung di tengah
    for (x, y, z, r) in ((-1.0, -9.2, 5.9, 1.05), (1.1, -7.0, 5.3, .8), (-.6, -4.6, 5.7, 1.2)):
        R.pipa([(x + math.cos(t) * r, y + math.sin(t) * r, z) for t in np.linspace(0, 2 * PI, 40, False)], .045, M['lampukuning'], 8, True); R.lampu('titik', (x, y, z - .1), 70, (1, .85, .6), u=r * .6)
        for k in range(3): t = k * 2.094; R.pipa([(x + math.cos(t) * r, y + math.sin(t) * r, z), (x, y, 7.6)], .005, M['besi'], 4)
    # tiang piksel jingga
    rr = random.Random(4)
    for x in (-5.4, 5.4):
        for y in (-12.0, -6.6, -1.2):
            R.kotak((x, y, 3.8), (.60, .60, 7.6), M['putih'], b=.015, padat=True, buang='-z,+z'); R.kotak((x, y, .35), (.68, .68, .7), G, b=.015)
            for f in range(4):
                with R.dorong((x, y, 0), f * PI / 2):
                    for i in range(4):
                        for j in range(44):
                            z = .82 + j * .15; p = .92 * max(0, 1 - (z - .8) / 5.6) ** 1.5 + .03
                            if rr.random() < p: d = rr.choice((.03, .045, .07)); R.kotak((-.225 + i * .15, -.30 - d / 2, z), (.142, d, .142), M[rr.choice(('jingga', 'jingga', 'lampujingga', 'kuning', 'putih', 'jingga'))], b=0, buang='+y')
    # balkon lantai 2 dengan motif sirkuit menyala
    R.kotak((0, 6, 4.0), (20, 4, .3), M['lantai'], b=0, padat=True); R.kotak((0, 6, 3.80), (20, 4, .1), P, b=0); R.kotak((0, 3.93, 3.95), (20, .16, 1.0), M['navy'], b=.01)
    rs = random.Random(9)
    for i in range(26):
        x, z = -9.7 + i * .76, 3.95 + rs.uniform(-.32, .32); q = rs.choice((-1, 1)); L = rs.uniform(.5, 1.5); z2 = max(3.55, min(4.35, z + q * rs.uniform(.15, .4))); T_ = [(x, z), (x + L, z), (x + L + abs(z2 - z), z2), (x + L + abs(z2 - z) + .3, z2)]
        T_ = [(min(9.8, a), b) for a, b in T_]; R.pipa([(a, 3.845, b) for a, b in T_], .014, M['lampujingga' if i % 3 else 'lampukuning'], 5); R.tiang((T_[-1][0], 3.85, T_[-1][1]), .04, .02, M['lampukuning'], 10, rx=PI / 2)
    rel(R, M, [(-9.85, 4.12, Z2), (9.85, 4.12, Z2)], 1.05, kaca=True, dua=False); R.tabrak((0, 4.1, Z2 + .55), (20, .1, 1.1))
    for x in (-8, -4, 0, 4, 8): lampu_plafon(R, M, (x, 5.6, 3.75), (1.2, .3), 24); lampu_plafon(R, M, (x, 6, 7.6), (1.2, .3), 30)
    for x in (-9.7, -5.4, 5.4, 9.7): pilar(R, M, (x, 7.75, 0), .24, 7.6, persegi=True)
    # panel kayu FILKOM dan meja penerima
    R.kotak((0, 5.1, 1.85), (6.6, .22, 3.7), M['kayu'], b=.02, padat=True); R.teks('FILKOM', (0, 4.975, 2.52), .66, M['lampuputih'], .06); R.teks('UNIVERSITAS BRAWIJAYA', (0, 4.98, 2.12), .17, M['putih'], .02)
    for x in np.arange(-3.2, 3.21, .16): R.kotak((x, 4.98, 3.3), (.05, .03, .62), M['kayutua'], b=.004); R.kotak((x, 4.98, .9), (.05, .03, 1.7), M['kayutua'], b=.004)
    G2 = [(3.0 * math.cos(t), 3.55 - 1.15 * math.sin(t)) for t in np.linspace(PI, 0, 25)]
    for (r0, z0, z1, m) in ((0, 0, .98, 'putih'), (.0, .98, 1.04, 'kayumuda')):
        w = .10 if m == 'putih' else .34; Q = [[(x * (1 - a), 3.55 + (y - 3.55) * (1 - a * 1.6), z) for x, y in G2] for a, z in ((0 - (.02 if m != 'putih' else 0), z0), (0 - (.02 if m != 'putih' else 0), z1), (w / 1.6, z1), (w / 1.6, z0))]; R.kisi(np.array(Q)[::-1], M[m])
    for i in range(0, 24): x, y = G2[i]; x2, y2 = G2[i + 1]; R.kotak(((x + x2) / 2, (y + y2) / 2 - .012, .52), (math.hypot(x2 - x, y2 - y) * .62, .02, .7), M['jingga' if i % 4 == 1 else 'navy'], b=.004, rz=math.atan2(y2 - y, x2 - x))
    for x, y, u, r in ((0, 2.55, (3.6, .5, 1), 0), (-2.3, 3.0, (1.4, .5, 1), -.5), (2.3, 3.0, (1.4, .5, 1), .5)): R.tabrak((x, y, .5), u, r)
    komputer(R, M, (.9, 2.72, .98), PI, 'info_layar'); kursi_kantor(R, M, (.9, 3.5, 0), PI); pot(R, M, (-1.4, 2.62, 1.04), .32, 0, 3, padat=False); T('penerima', (0, 1.4, 0), 0, 1)
    # pojok gim
    R.kotak((-7.7, -8.2, .006), (4.0, 7.2, .012), M['karpetabu'], b=.004); R.kotak((-7.7, -8.2, .009), (3.0, 6.0, .012), M['karpetbiru'], b=.004); R.teks('GAME CORNER', (-9.78, -8.2, 3.35), .40, M['lampujingga'], .05, rz=PI / 2)
    for y in (-10.4, -8.9):  # mesin arkade
        with R.dorong((-9.25, y, 0), PI / 2):
            R.prisma([(-.36, 0), (.36, 0), (.36, 1.86), (-.18, 1.86), (-.30, 1.55), (-.12, 1.42), (-.16, 1.02), (-.40, .92), (-.36, .80)], -.36, .36, M['navy' if y < -9 else 'merah'], sumbu='x'); R.bidang((0, -.14, 1.22), .58, .36, M['layar'], uv=uvc('game')); R.kotak((0, -.29, .985), (.62, .24, .02), M['hitam'], b=.004, rx=.38)
            for k in range(4): R.tiang((.02 + k * .07, -.30, .99), .02, .02, M[('merah', 'kuning', 'hijau', 'biru')[k]], 8)
            R.tiang((-.18, -.30, .99), .008, .09, M['hitam'], 6); R.bola((-.18, -.30, 1.09), .025, M['merah'], 8, 5); R.kotak((0, -.235, 1.72), (.62, .02, .2), M['lampukuning'], b=.004); R.tabrak((0, 0, .93), (.74, .74, 1.86))
    R.kotak((-9.62, -6.0, 1.45), (.08, 1.7, .98), M['hitam'], b=.01); R.bidang((-9.575, -6.0, 1.45), 1.6, .9, M['layar'], rz=PI / 2, uv=uvc('game')); R.kotak((-9.55, -6.0, .28), (.5, 2.0, .5), M['kayumuda'], b=.01, padat=True); sofa(R, M, (-6.5, -6.0, 0), 2.0, -PI / 2, 'kainjingga')
    for x, y, k in ((-7.9, -7.6, 'kainteal'), (-7.5, -10.9, 'kainnavy'), (-6.4, -9.6, 'kainjingga')): R.bantal((x, y, .28), (.85, .85, .58), M[k], e=.72, n=14); R.bantal((x + .1, y + .18, .56), (.6, .5, .34), M[k], e=.8, n=12); R.tabrak((x, y, .3), (.7, .7, .6))
    # ruang tunggu kanan
    R.kotak((7.7, -8.6, .006), (3.8, 6.4, .012), M['karpetabu'], b=.004); sofa(R, M, (9.2, -8.6, 0), 2.6, -PI / 2, 'kainnavy'); sofa(R, M, (7.6, -11.2, 0), 1.7, PI, 'kainteal'); sofa(R, M, (7.6, -6.0, 0), 1.7, 0, 'kainteal'); R.tiang((7.4, -8.6, 0), .28, .03, M['besi'], 20); R.tiang((7.4, -8.6, .03), .03, .36, M['besi'], 8); R.tiang((7.4, -8.6, .39), .48, .04, M['kayumuda'], 28); R.tabrak((7.4, -8.6, .2), (.8, .8, .43)); R.kotak((7.3, -8.5, .445), (.22, .3, .018), M['cetak'], b=.002)
    pot(R, M, (9.3, -13.1, 0), 1.25, 0, 5); pot(R, M, (-9.3, -13.1, 0), 1.25, 1, 6); pot(R, M, (9.3, -4.6, 0), 1.1, 0, 7); pot(R, M, (-9.35, 3.1, 0), 1.2, 0, 8); pot(R, M, (4.1, 4.9, 0), 1.0, 1, 9); pot(R, M, (-4.1, 4.9, 0), 1.0, 1, 10)
    R.kotak((9.83, -.6, 1.75), (.08, 2.3, 1.32), M['hitam'], b=.01); R.bidang((9.785, -.6, 1.75), 2.2, 1.24, M['layar'], rz=-PI / 2, uv=uvc('info_layar')); T('layar_info', (8.6, -.6, 0), 90, 1)
    papan_mading(R, M, (9.87, 2.7, 1.65), -PI / 2, ('poster_gempa', 'poster_buddy', 'poster_buku')); papan_mading(R, M, (-9.87, .4, 1.65), PI / 2, ('poster_robot', 'poster_lomba', 'poster_konser'), 2.2); sampah(R, M, (-9.5, -2.6, 0), PI / 2); apar(R, M, (9.88, -3.2, 0), -PI / 2)
    # totem larangan lift
    with R.dorong((3.9, 6.6, 0), .25): R.kotak((0, 0, .03), (.62, .42, .06), M['besigelap'], b=.01); R.kotak((0, 0, .95), (.60, .08, 1.75), M['merah'], b=.02); gambar(R, M, 'jangan_lift', (0, -.042, 1.02), .52, papan=None, tebal=.002); gambar(R, M, 'jangan_lift', (0, .042, 1.02), .52, PI, papan=None, tebal=.002); R.tabrak((0, 0, .9), (.62, .3, 1.8))
    # koridor lantai 1 dan 2
    koridor(0, 3.75, {(-19, -10): [(2, 3, 0, 2.2), (6, 7, 0, 2.2)], (10, 19): [(2, 3, 0, 2.2), (6, 7, 0, 2.2)]})
    for x in (-16.5, -12.5, 12.5, 16.5): pintu(R, M, (x, 8, 0), 1.0, 2.2, 0, kaca=False)
    # pintu samping ke ram
    dinding(R, (-19, 8), (-19, 11.4), 0, 3.75, D, [(.7, 2.7, 0, 2.4)], plint=G); pintu(R, M, (-19, 9.7, 0), 2.0, 2.4, PI / 2, 'besigelap', 1.5, True, kusen='besigelap'); tanda(R, M, 'ramp', (-17.9, 9.7, 2.62), .95, PI / 2); gambar(R, M, 'aksesibel', (-18.92, 8.35, 1.6), .28, PI / 2)
    R.kotak((0, 9.7, 3.80), (38, 3.4, .1), P, b=0); R.kotak((0, 9.7, 4.0), (38, 3.4, .3), M['lantai'], b=0, padat=True)
    koridor(Z2, 7.55, {(-19, -10): [(4, 5.8, 0, 2.3)], (10, 19): [(3.2, 5.0, 0, 2.3)]}); R.kotak((0, 9.7, 7.65), (38, 3.4, .2), P, b=0)
    # ruang baca lantai 2
    z = Z2; R.kotak((-14.5, 3.5, 4.0), (9, 9, .3), M['papan'], b=0, padat=True); R.kotak((-14.5, 3.5, 7.65), (9, 9, .2), P, b=0); a, b = (-19, -1), (-19, 8); dinding(R, b, a, z, 3.4, D, [(.8, 3.6, .9, 2.8), (4.2, 8.2, .9, 2.8)], plint=G)
    for u in ((.8, 3.6), (4.2, 8.2)): jendela(R, M, b, a, z, *u, .9, 2.8, 4, padat=True)
    dinding(R, (-19, -1), (-10, -1), z, 3.4, D, plint=G); jendela(R, M, (-10, -14), (-10, 8), z, 18.0, 21.95, 0, 3.4, 4, .1, 'besigelap', palang=False, padat=True); dinding(R, (-10.1, -1), (-10.1, 4), z, 3.4, D, plint=G)
    pintu(R, M, (-14.1, 8, z), 1.8, 2.3, 0, 'kayumuda', 1.5, True); gambar(R, M, 'n_baca', (-12.3, 8.09, z + 1.7), .62, PI)
    for i in range(7): rak_buku(R, M, (-18.2 + i * 1.02, -.75, z), (1.0, .34, 2.2), PI, 5, i + 1)
    for i in range(4): rak_buku(R, M, (-10.45, -.3 + i * 1.02, z), (1.0, .34, 2.2), -PI / 2, 5, i + 20)
    for i in range(3): rak_buku(R, M, (-16.6 + i * 1.02, 6.3, z), (1.0, .34, 1.35), 0, 3, i + 30); rak_buku(R, M, (-16.6 + i * 1.02, 6.66, z), (1.0, .34, 1.35), PI, 3, i + 40)
    for x, y in ((-16.6, 3.4), (-13.0, 2.6)):
        R.tiang((x, y, z), .34, .03, M['besigelap'], 20); R.tiang((x, y, z), .04, .70, M['besigelap'], 10); R.tiang((x, y, z + .70), .68, .035, M['kayumuda'], 32); R.tabrak((x, y, z + .37), (1.15, 1.15, .74))
        for k in range(4): t = k * PI / 2 + .5; kursi_kantor(R, M, (x + math.cos(t) * 1.0, y + math.sin(t) * 1.0, z), t - PI / 2, ('kainteal', 'kainjingga')[k % 2])
        R.kotak((x - .2, y + .1, z + .75), (.21, .28, .025), M['merah'], b=.003, rz=.4); R.kotak((x + .22, y - .15, z + .755), (.30, .22, .02), M['biru'], b=.003, rz=-.2)
    sofa(R, M, (-12.2, 5.4, z), 1.7, 0, 'kainteal'); pot(R, M, (-10.7, 5.6, z), 1.0, 0, 12); pot(R, M, (-18.5, 7.4, z), 1.1, 1, 13); T('ruang_baca', (-14.6, 4.6, z), 180, 2); T('mika', (-13.0, 1.45, z), 0, 2); T('baca_pintu', (-14.1, 9.4, z), 180, 2)
    for x in (-17, -14.5, -12):
        for y in (.8, 4.6): lampu_plafon(R, M, (x, y, 7.55), (1.2, .6), 38)
    # kelas pintar lantai 2
    R.kotak((14.5, 3.5, 4.0), (9, 9, .3), M['karpetabu'], b=0, padat=True); R.kotak((14.5, 3.5, 7.65), (9, 9, .2), P, b=0); a, b = (19, -1), (19, 8); dinding(R, a, b, z, 3.4, D, [(.8, 4.2, .9, 2.8), (4.8, 8.2, .9, 2.8)], plint=G)
    for u in ((.8, 4.2), (4.8, 8.2)): jendela(R, M, a, b, z, *u, .9, 2.8, 4, padat=True)
    dinding(R, (10, -1), (19, -1), z, 3.4, M['teal'], plint=G); jendela(R, M, (10, -14), (10, 8), z, 18.0, 21.95, 0, 3.4, 4, .1, 'besigelap', palang=False, padat=True); dinding(R, (10.1, -1), (10.1, 4), z, 3.4, D, plint=G)
    pintu(R, M, (14.1, 8, z), 1.8, 2.3, 0, 'kayumuda', 0, True); R.kotak((14.5, -.88, z + 1.75), (3.4, .07, 1.8), M['hitam'], b=.01); R.bidang((14.5, -.84, z + 1.75), 3.2, 1.7, M['layar'], rz=PI, uv=uvc('slide'))
    for i in range(4):
        for j in range(3): x, y = 11.8 + i * 1.75, 2.0 + j * 1.7; meja(R, M, (x, y, z), (1.3, .6, .74), PI, 'putih'); komputer(R, M, (x, y, z + .74), 0, 'kode' if (i + j) % 3 else 'peta_layar') if j < 2 else None; kursi_kantor(R, M, (x, y + .62, z), 0, 'kainabu')
    for x in (12, 14.5, 17):
        for y in (1.2, 5): lampu_plafon(R, M, (x, y, 7.55), (1.2, .6), 38)
    papan_mading(R, M, (-7.4, 8.0, z + 9) if 0 else (18.88, 9.0, z + 9), 0) if 0 else None
    for x, jn in ((-6.6, 1), (6.6, 0)): pot(R, M, (x, 4.7, z), 1.0, jn, int(x) + 40)
    sofa(R, M, (-2.6, 6.8, z), 2.2, 0, 'kainjingga'); sofa(R, M, (2.6, 6.8, z), 2.2, 0, 'kainnavy'); T('balkon', (0, 5.2, z), 180, 2); T('koridor2', (0, 9.6, z), 0, 2)


def luar():
    """Teras depan dengan lima anak tangga dan ram samping."""
    R.kotak((0, -15.1, -.1), (9, 2.2, .2), M['terazo'], b=.01, padat=True)
    with R.dorong((0, -16.2, 0), PI): pass
    for i in range(5): R.kotak((0, -16.2 - (i + .5) * .32, -.15 * (i + 1) - .1), (9, .34, .2), M['terazo'], b=.008); R.kotak((0, -16.2 - i * .32 - .30, -.15 * (i + 1) + .002), (8.9, .04, .006), M['kuning'], b=0)
    a = math.atan2(.15, .32); R.tabrak((0, -16.2 - .8, -.45 - .02), (9, 1.78, .12), rx=a)
    for x in (-4.4, 0, 4.4): rel(R, M, [(x, -16.15, 0), (x, -17.8, -.75)], .88); R.tabrak((x, -17, .1), (.06, 1.7, 1.6))
    R.kotak((0, 0, -.96), (150, 130, .2), M['rumput'], b=0); R.kotak((0, -24, -.85), (60, 12.5, .2), M['paving'], b=0, padat=True); R.kotak((0, -15.1, 3.3), (11, 3.4, .22), M['putih'], b=.02)
    for x in (-5, 5): pilar(R, M, (x, -16.4, -.75), .3, 4.1, 'putih', persegi=True)
    for x, s in ((-7.5, 1), (7.5, 2)): pot(R, M, (x, -15.6, -.75), 1.5, 0, s)
    # ram samping 1:12, sembilan meter
    R.prisma([(-9, -.95), (0, -.95), (0, 0), (-9, -.75)], -10.7, -8.7, M['terazo'], sumbu='y', c=(-20.6, 0, 0)); R.kotak((-19.85, 9.7, -.1), (1.6, 3.0, .2), M['terazo'], b=.01, padat=True); L = math.hypot(9, .75)
    with R.dorong((-25.1, 9.7, -.375), -PI / 2): R.tabrak((0, 0, -.06), (2.0, L + .1, .12), rx=math.atan2(.75, 9))
    for y in (8.62, 10.78): rel(R, M, [(-19.2, y, 0), (-20.6, y, 0), (-29.6, y, -.75)], .9); R.tabrak((-24.4, y, .1), (10.6, .06, 1.9))
    R.kotak((-34, 6, -.85), (16, 30, .2), M['paving'], b=0, padat=True); gambar(R, M, 'titik_kumpul', (-33, 11.6, .95), .8); R.tiang((-33, 11.62, -.75), .035, 2.6, M['besi'], 8)
    T('luar_depan', (0, -20.5, -.75), 180, 1); T('luar_ram', (-31.8, 9.7, -.75), 270, 1); T('ram_atas', (-17.6, 9.7, 0), 270, 1); T('titik_kumpul', (-33, 9.2, -.75), 270, 1); T('pintu_depan', (0, -12.6, 0), 0, 1)


def lantai4():
    R.lapis = 'l4'; z = Z4; R.kotak((0, 9.7, z - .15), (38, 3.4, .3), M['lantai'], b=0, padat=True); R.kotak((0, 9.7, PL + .1), (38, 3.4, .2), P, b=0); R.kotak((-.5, 3, z - .15), (17, 10, .3), M['papan'], b=0, padat=True); R.kotak((-.5, 3, PL + .1), (17, 10, .2), P, b=0)
    koridor(z, PL, {(-19, -10): [(4, 5, 0, 2.2)], (10, 19): [(4, 5, 0, 2.2)]}); dinding(R, (-10, 8), (10, 8), z, PL - z, D, [(2.4, 4.2, 0, 2.3), (6.2, 13.2, 1.0, 2.5), (15.0, 16.8, 0, 2.3)], plint=G); jendela(R, M, (-10, 8), (10, 8), z, 6.2, 13.2, 1.0, 2.5, 6, padat=True)
    for x in (-14.5, 14.5): pintu(R, M, (x, 8, z), 1.0, 2.2, 0, kaca=False)
    pintu(R, M, (-6.7, 8, z), 1.8, 2.3, 0, 'kayumuda', 1.5, True); pintu(R, M, (5.9, 8, z), 1.8, 2.3, 0, 'kayumuda', 1.5, True); gambar(R, M, 'n_latih', (-5.0, 8.09, z + 1.75), .74, PI); papan_mading(R, M, (8.6, 8.09, z + 1.65), PI, ('poster_gempa', 'poster_robot'), 1.6)
    # dinding ruang pelatihan
    dinding(R, (-9, -2), (-9, 8), z, PL - z, M['navy'], plint=G); dinding(R, (8, -2), (8, 8), z, PL - z, D, plint=G); a, b = (-9, -2), (8, -2); lb = [(.7 + i * 4.1, 4.2 + i * 4.1, .9, 2.75) for i in range(4)]; dinding(R, a, b, z, PL - z, D, lb, plint=G)
    for u0, u1, zb, zt in lb: jendela(R, M, a, b, z, u0, u1, zb, zt, 4, padat=True); R.kotak(((u0 + u1) / 2 - 9, -1.84, z + zt + .10), (3.7, .10, .14), M['kayumuda'], b=.01)
    # layar, mimbar, papan tulis
    R.kotak((-8.86, 3.2, z + 1.8), (.06, 3.5, 2.0), M['hitam'], b=.01); R.bidang((-8.82, 3.2, z + 1.8), 3.36, 1.88, M['layar'], rz=PI / 2, uv=uvc('slide')); gambar(R, M, 'papan_tulis', (-8.92, 6.3, z + 1.6), 2.0, PI / 2, bingkai=.03, papan='besi'); R.kotak((-8.0, .6, z + .55), (.5, .62, 1.1), M['kayu'], b=.02, padat=True); R.kotak((-7.98, .6, z + 1.12), (.56, .7, .04), M['kayutua'], b=.008, ry=-.2); R.kotak((-1.2, 3.2, PL - .35), (.42, .36, .14), M['putih'], b=.02); R.tiang((-1.2, 3.2, PL - .28), .02, .28, M['besi'], 8)
    n = 0
    for i in range(4):
        for j in range(3):
            x, y = -5.6 + i * 2.7, .3 + j * 2.75
            if i == 1 and j == 1: T('alex', (x + .55, y, z), 270, 4); n += 1; meja(R, M, (x, y, z), (1.6, .7, .78), -PI / 2, 'kayumuda', panel=False); continue
            meja(R, M, (x, y, z), (1.6, .7, .74), -PI / 2, 'kayumuda', panel=False); n += 1
            for q in (-.38, .38): kursi_kantor(R, M, (x + .62, y + q, z), -PI / 2 , ('kainteal', 'kainnavy')[n % 2]) if not (i == 0 and j == 1) else None
            with R.dorong((x, y - .38, z + .74), -PI / 2): R.kotak((0, 0, .008), (.33, .23, .016), M['besigelap'], b=.004); R.kotak((0, .13, .115), (.33, .012, .21), M['besigelap'], b=.004, rx=-.22); R.bidang((0, .121, .115), .31, .18, M['layar'], rx=PI / 2 - .22, uv=uvc('peta_layar' if n % 2 else 'kode'))
            if n % 3 == 0: R.tiang((x + .1, y + .4, z + .74), .035, .09, M['jingga'], 12)
    for x in (-6.8, -3.5, -.2, 3.1, 6.2):
        for y in (-.2, 3, 6.2): lampu_plafon(R, M, (x, y, PL), (1.2, .6), 36)
    pot(R, M, (7.4, -1.4, z), 1.1, 0, 21); pot(R, M, (-8.4, -1.4, z), 1.1, 1, 22); rak_buku(R, M, (7.75, 4.0, z), (1.0, .34, 1.8), -PI / 2, 4, 77); rak_buku(R, M, (7.75, 5.02, z), (1.0, .34, 1.8), -PI / 2, 4, 78); gambar(R, M, 'jam', (7.9, 1.4, z + 2.35), .42, -PI / 2, papan='hitam'); gambar(R, M, 'poster_gempa', (7.9, .4, z + 1.6), .6, -PI / 2, bingkai=.02)
    T('mulai', (-3.9, 1.75, z), 270, 4); T('luna', (-1.6, 5.8, z), 270, 4); T('raka', (4.6, .5, z), 270, 4); T('kursi_evakuasi', (12.6, 10.95, z), 0, 4); T('koridor4', (0, 9.6, z), 0, 4); T('pintu_latih', (-6.7, 9.2, z), 0, 4); T('penolong1', (1.2, 9.4, z), 180, 4); T('penolong2', (2.2, 9.1, z), 200, 4); T('naya', (-7.6, 4.8, z), 90, 4)
    # tempat kursi evakuasi di dinding
    R.kotak((12.9 + .9, 11.29, z + 1.0) if 0 else (9.6, 11.29, z + 1.05), (.9, .05, 1.5), M['navy'], b=.01); gambar(R, M, 'berlindung', (9.6, 11.26, z + 1.98), .34)


def tangga_darurat(cx, barat):
    """Satu ruang tangga dari lantai 1 sampai 4. Pegangan Tangga Timur putus di satu ruas."""
    R.lapis = 'tangga'; W = M['dindingabu']; x0, x1 = cx - 2.5, cx + 2.5
    dinding(R, (x0, 11.4), (x0, 17.5), 0, PL, W, [(2.2, 4.2, 5.3, 6.8), ] if barat else [], plint=None); dinding(R, (x1, 11.4), (x1, 17.5), 0, PL, W, [(2.2, 4.2, 5.3, 6.8)] if not barat else [])
    lb = [(1.4, 3.6, 2.6, 3.9)]; dinding(R, (x0, 17.5), (x1, 17.5), 0, PL, W, lb); jendela(R, M, (x0, 17.5), (x1, 17.5), 0, *lb[0], 3); jendela(R, M, *(((x0, 11.4), (x0, 17.5)) if barat else ((x1, 11.4), (x1, 17.5))), 0, 2.2, 4.2, 5.3, 6.8, 3)
    R.kotak((cx, 14.45, PL + .1), (5, 6.1, .2), M['gipsum'], b=0); R.kotak((cx, 14.45, -.1), (5, 6.1, .2), M['terazo'], b=0, padat=True); y0 = 12.85
    for z, th, n, lt in ((0, Z2 / 24, 12, 1), (Z2, (Z3 - Z2) / 20, 10, 2), (Z3, (Z4 - Z3) / 20, 10, 3)):
        run = n * .28; yb = y0 + run; zm = z + n * th; xa, xb = cx - 1.23, cx + 1.23; tangga(R, M, (xa, y0, z), 2.3, n, th, .28); R.kotak((cx, (yb + 17.5) / 2, zm - .1), (5, 17.5 - yb, .2), M['terazo'], b=0, padat=True); tangga(R, M, (xb, yb, zm), 2.3, n, th, .28, PI)
        R.kotak((cx, (11.4 + y0) / 2, z + 2 * n * th - .1), (5, y0 - 11.4, .2), M['terazo'], b=0, padat=True)
        for x, a, b in ((cx - .07, (y0, z), (yb, zm)), (cx + .07, (yb, zm), (y0, z + 2 * n * th))):
            pt = not barat and lt == 3 and x > cx
            if pt: q = [(x, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (0, .3, .62, 1)]; rel(R, M, q[:2], .9); rel(R, M, q[2:], .9); R.pipa([(x, q[1][1], q[1][2] + .9), (x + .16, q[1][1] - .35, q[1][2] + .55)], .021, M['besi'], 8)
            else: rel(R, M, [(x, *a), (x, *b)], .9)
        for x, a, b in ((x0 + .13, (y0, z), (yb, zm)), (x1 - .13, (yb, zm), (y0, z + 2 * n * th))): R.pipa([(x, a[0], a[1] + .9), (x, b[0], b[1] + .9)], .02, M['kayu'], 8)
        R.tabrak((cx, y0 + run / 2, z + n * th + .3), (.16, run, 2 * n * th + .9)); lampu_plafon(R, M, (cx, 12.1, z + 2 * n * th - .2), (1.2, .3), 30); R.kotak((cx, 17.38, zm + 2.2), (1.2, .08, .14), M['lampu'], b=.01); R.lampu('bidang', (cx, 17.25, zm + 2.2), 42, arah=(0, -1, -.6), u=1.2, uy=.2)
        R.teks(f'{lt}', (cx, 17.41, zm + 1.25), .55, M['navy'], .02); gambar(R, M, 'keluar_kanan' if 1 else '', (cx - 1.3, 17.42, zm + 1.7), .62)
    rel(R, M, [(cx - .1, y0 + .02, Z4), (x0 + .1, y0 + .02, Z4)], 1.0, tiang=.6); R.tabrak((cx - 1.25, y0 + .02, Z4 + .5), (2.5, .08, 1.0)); lampu_plafon(R, M, (cx, 14.6, PL), (1.2, .6), 48)
    # pintu lantai: lantai 3 tertutup, lainnya terbuka
    for z in (0, Z2, Z4): pintu(R, M, (cx, 11.4, z), 2.0, 2.4, 0, 'merah', 1.52, True); gambar(R, M, 'keluar', (cx, 11.30, z + 2.72), .8, m='tanda')
    dinding(R, (x0, 11.4), (x1, 11.4), Z3, Z4 - Z3 - .3, W, [(1.5, 3.5, 0, 2.4)]); pintu(R, M, (cx, 11.4, Z3), 2.0, 2.4, PI, 'merah', 0, True, kaca=False); R.teks('LANTAI 3', (cx, 11.49, Z3 + 2.62), .16, M['navy'], .01, rz=PI)
    for z in (0, Z2, Z4): R.teks({0: 'LANTAI 1', Z2: 'LANTAI 2', Z4: 'LANTAI 4'}[z], (cx, 11.49, z + 2.62), .16, M['navy'], .01, rz=PI)
    gambar(R, M, 'berlindung', (x0 + .09 if barat else x1 - .09, 12.1, Z4 + 1.6), .42, PI / 2 if barat else -PI / 2)
    n = 'barat' if barat else 'timur'
    for z, l in ((0, 1), (Z2, 2), (Z4, 4)): T(f'tangga_{n}_{l}', (cx, 10.3, z), 0, l)


def lepas():
    """Benda yang bisa dipindah: loker di Tangga Timur, motor di ram, kursi evakuasi."""
    R.lapis = 'loker_halang'; R.pusat['loker_halang'] = (16.4, 12.1, Z4); n = len(R.kotak_); loker(R, M, (16.0, 12.2, Z4), 6, .35); del R.kotak_[n:]
    for i, (x, y, r, w) in enumerate(((-20.9, 9.2, .3, 'maxi-grafiti'), (-22.6, 10.1, -.2, 'bebek-striping'), (-24.2, 9.3, .15, 'kecil-merahmuda'))):
        l = f'motor_{i}'; R.lapis = l; h = -max(0, -20.6 - x) / 12; R.pusat[l] = (x, y, h); motor(R, w, (x, y, h), PI / 2 + r, padat=False)
    R.lapis = 'kursi_evakuasi'; R.pusat['kursi_evakuasi'] = c = (9.6, 11.05, Z4)
    with R.dorong(c):
        R.bantal((0, 0, .50), (.44, .42, .06), M['kainjingga']); R.bantal((0, .20, .84), (.42, .05, .62), M['kainjingga'], rx=-.18)
        for s in (-1, 1):
            R.pipa([(s * .23, -.34, .10), (s * .23, -.22, .50), (s * .23, .20, .52), (s * .23, .34, 1.28), (s * .23, .48, 1.34)], .016, M['besi'], 8); R.kotak((s * .16, .10, .20), (.06, .72, .10), M['karet'], b=.03, rx=.5)
            for y, r in ((.36, .10), (-.30, .06)): R.tiang((s * .25 - .015, y, r), r, .03, M['karet'], 14, ry=PI / 2)
        R.pipa([(-.23, .48, 1.34), (.23, .48, 1.34)], .016, M['besi'], 8); R.pipa([(-.2, -.30, .12), (.2, -.30, .12)], .02, M['besi'], 8); R.kotak((0, -.02, .60), (.46, .05, .012), M['kuning'], b=.003); R.kotak((0, .15, .95), (.46, .012, .05), M['kuning'], b=.003)


def susun(): lobi(); luar(); lantai4(); tangga_darurat(-16.5, True); tangga_darurat(16.5, False); lepas()


SUDUT = {'f_lobi': ((0, -13.2, 1.7), (0, 4, 2.6)), 'f_lobi2': ((8.6, 6.8, 5.8), (-4, -9, 1.6)), 'f_gim': ((-3.4, -4.6, 1.6), (-9, -9.5, 1.2)), 'f_kor1': ((-17.5, 9.4, 1.65), (10, 10.2, 1.4)), 'f_baca': ((-14.0, 7.2, 5.8), (-14.8, 0, 5.0)), 'f_latih': ((7.2, 7.0, 12.8), (-7, 1.2, 11.9)), 'f_kor4': ((-13, 9.2, 12.6), (12, 10.4, 12.2)), 'f_tangga': ((18.5, 16.6, 11.6), (15.2, 12.2, 9.6)), 'f_tangga1': ((-15.2, 12.0, 1.65), (-17.6, 17, 2.4)), 'f_ram': ((-31, 13.5, 1.2), (-19, 9.4, .6)), 'f_kelas': ((18.2, 7.2, 5.8), (12.5, 0, 5.2)), 'f_depan': ((5, -24, .9), (0, -10, 2.4))}
if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]; susun()
    if A[0] == 'uv': O = [R.objek(l) for l in ('lobi', 'l4', 'tangga')]; buang_tersembunyi(R, O); [uv_cahaya(o, 2048) for o in O]
    elif A[0] == 'intip':
        for l in ('lobi', 'l4', 'tangga', 'loker_halang', 'motor_0', 'motor_1', 'motor_2', 'kursi_evakuasi'): o = R.objek(l); print(l, sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        for n in A[1:]: intip(n, *SUDUT[n], fov=74, lebar=800, contoh=14)
    elif A[0] == 'ganti': ganti(R, A[1:])
    else: ekspor(R, {'lobi': 3072, 'l4': 2048, 'tangga': 1024}, ('loker_halang', 'motor_0', 'motor_1', 'motor_2', 'kursi_evakuasi'), contoh=int(A[1]) if len(A) > 1 else 96)
