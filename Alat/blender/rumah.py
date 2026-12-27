"""Rumah Layanan Disabilitas bagian dalam: ruang utama (meja peta, papan briefing, rak alat) dan ruang konseling. Seluruhnya rekaan.
bl.sh rumah.py intip <nama…> | matang"""
from perabot import *
import sys
bersih(); M = siapkan(); langit(kuat=1.3, matahari=3.6, arah=(.45, .85, -.55)); R = Ruang('rumah'); T = R.titik; D, P, G, H = M['dinding'], M['gipsum'], M['granit'], 3.3


def susun():
    R.lapis = 'ruang'
    R.kotak((1.9, 4, -.1), (16, 8.2, .2), M['papan'], b=0, padat=True); R.kotak((1.9, 4, H + .1), (16, 8.2, .2), P, b=0)
    a, b = (-6, 0), (9.9, 0); lb = [(.6, 3.0, .7, 2.6), (3.5, 5.3, 0, 2.6), (5.9, 8.3, .7, 2.6), (8.9, 11.3, .7, 2.6), (12.7, 15.2, .9, 2.5)]; dinding(R, a, b, 0, H, D, lb, plint=M['kayu'])
    for u in lb:
        if u[2] > 0: jendela(R, M, a, b, 0, *u, 3, rangka='kayumuda', padat=True); R.kotak(((u[0] + u[1]) / 2 - 6, .16, u[2] - .03), (u[1] - u[0] + .1, .26, .04), M['kayumuda'], b=.008)
    pintu(R, M, (-1.6, 0, 0), 1.7, 2.52, PI, 'kayumuda', 1.5, True, kusen='kayumuda'); tanda(R, M, 'keluar', (-1.6, .5, 2.9), .7, PI)
    dinding(R, (-6, 8), (-6, 0), 0, H, M['teal'], [(5.2, 7.2, .7, 2.5)], plint=M['kayu']); jendela(R, M, (-6, 8), (-6, 0), 0, 5.2, 7.2, .7, 2.5, 3, rangka='kayumuda', padat=True); dinding(R, (9.9, 0), (9.9, 8), 0, H, D, plint=M['kayu']); dinding(R, (-6, 8), (9.9, 8), 0, H, D, plint=M['kayu'])
    dinding(R, (6, 0), (6, 8), 0, H, D, [(4.4, 5.5, 0, 2.3)], plint=M['kayu']); pintu(R, M, (6, 4.95, 0), 1.0, 2.25, PI / 2, 'kayumuda', 1.45, True, kusen='kayumuda'); gambar(R, M, 'n_konseling', (5.91, 6.35, 1.8), .8, -PI / 2)
    for x in (-3.9, -.1, 3.7):  # balok kayu dan lampu
        R.kotak((x, 4, H - .10), (.18, 8, .2), M['kayu'], b=.015)
    for x in (-4.9, -2, 1.8, 4.9):
        for y in (2.0, 6.0): lampu_plafon(R, M, (x, y, H), (1.2, .5), 34)
    # meja peta di tengah, dengan ruang putar kursi roda di sekelilingnya
    R.kotak((.4, 4.0, .74), (2.5, 1.7, .08), M['kayumuda'], b=.02); R.kotak((.4, 4.0, .36), (1.4, .8, .70), M['navy'], b=.03); R.tabrak((.4, 4.0, .4), (2.5, 1.7, .8)); R.bidang((.4, 4.0, .783), 2.2, 1.45, M['cetak'], rx=0, uv=uvc('peta_meja'))
    for x, y, h, m in ((-.32, 4.35, .10, 'kuning'), (-.14, 3.55, .07, 'krem'), (.55, 3.75, .07, 'abu'), (1.0, 4.2, .09, 'kayutua'), (1.2, 3.75, .06, 'teal' if 0 else 'hijau')): R.kotak((x, y, .785 + h / 2), (.17, .13, h), M[m], b=.008)
    for x, y, m in ((-.05, 4.5, 'merah'), (.75, 4.0, 'jingga'), (.3, 3.5, 'hijau')): R.tiang((x, y, .785), .006, .13, M['besi'], 6); R.bola((x, y, .93), .026, M[m], 10, 6)
    R.tiang((.4, 4.0, H - 1.15), .30, .16, M['navy'], 24, r2=.12); R.tiang((.4, 4.0, H - 1.16), .27, .02, M['lampukuning'], 24); R.pipa([(.4, 4, H - 1), (.4, 4, H)], .008, M['hitam'], 5); R.lampu('sorot', (.4, 4.0, H - 1.2), 70, (1, .85, .62), (0, 0, -1), .3, 120)
    for x, y, r, k in ((-1.4, 4.2, PI / 2, 'kainteal'), (2.2, 3.8, -PI / 2, 'kainjingga'), (.4, 5.5, 0, 'kainnavy')): kursi_kantor(R, M, (x, y, 0), r, k)
    # papan briefing dan mading di dinding belakang
    gambar(R, M, 'briefing', (-1.0, 7.92, 1.75), 2.1, bingkai=.05, papan='kayutua'); gambar(R, M, 'papan_tulis', (1.75, 7.92, 1.7), 2.3, bingkai=.03, papan='besi'); gambar(R, M, 'poster_buddy', (3.65, 7.92, 1.75), .68, bingkai=.02); gambar(R, M, 'poster_gempa', (4.55, 7.92, 1.75), .68, bingkai=.02); gambar(R, M, 'jam', (.42, 7.92, 2.75), .36, papan='navy')
    R.teks('RUMAH LAYANAN DISABILITAS', (-1.0, 7.90, 2.92), .19, M['navy'], .02) if 0 else R.teks('RUMAH LAYANAN', (-5.90, 4.35, 2.35), .30, M['putih'], .03, rz=PI / 2); R.teks('kampus untuk semua', (-5.91, 4.35, 2.08), .15, M['kuning'], .01, rz=PI / 2)
    # rak alat: helm, senter, pelantang, kotak P3K, ramp lipat
    with R.dorong((-3.9, 7.68, 0)):
        for x in (-1.15, 1.15): R.kotak((x, 0, 1.05), (.05, .5, 2.1), M['besigelap'], b=.006)
        for i, z in enumerate((.22, .80, 1.38, 1.96)): R.kotak((0, 0, z), (2.3, .5, .04), M['kayumuda'], b=.006)
        for i, m in enumerate(('kuning', 'jingga', 'putih', 'kuning')): x = -.85 + i * .55; R.putar([(.15, 0), (.145, .03), (.125, .09), (.075, .145), (.001, .16)], (x, 0, 1.40), M[m], 18); R.tiang((x, -.02, 1.40), .17, .012, M[m], 18)
        for i in range(3): x = -.85 + i * .34; R.tiang((x, 0, .82), .035, .20, M['hitam'], 12); R.tiang((x, 0, 1.0), .055, .06, M['kuning'], 14)
        for x in (.35, .85): R.putar([(.03, 0), (.05, .08), (.075, .18), (.16, .34)], (x, 0, .83), M['putih' if x < .5 else 'merah'], 18); R.tiang((x, 0, .82), .045, .06, M['merah'], 12)
        for x, m in ((-.8, 'merah'), (-.25, 'putih')): R.kotak((x, 0, .37), (.42, .32, .26), M[m], b=.03); c = M['putih' if m == 'merah' else 'merah']; R.kotak((x, -.162, .37), (.14, .006, .045), c, b=0); R.kotak((x, -.162, .37), (.045, .006, .14), c, b=0)
        R.kotak((.55, 0, .30), (.95, .36, .10), M['besi'], b=.01); R.kotak((.55, 0, .41), (.95, .36, .10), M['besi'], b=.01); R.kotak((-.6, 0, 2.06), (.7, .36, .16), M['jingga'], b=.02); R.kotak((.5, 0, 2.08), (.6, .34, .2), M['biru'], b=.02); R.tabrak((0, 0, 1.05), (2.4, .5, 2.1))
    # sudut kerja Bu Naya
    meja(R, M, (4.4, 1.5, 0), (1.5, .7, .74), PI, 'kayumuda', laci=True); komputer(R, M, (4.4, 1.35, .74), PI + .15, 'peta_layar'); kursi_kantor(R, M, (4.4, 2.3, 0), 0, 'kainnavy'); pot(R, M, (5.5, .55, 0), .9, 0, 4); R.kotak((3.95, 1.5, .76), (.21, .29, .03), M['cetak'] if 0 else M['putih'], b=.003)
    # sofa tamu dan rak buku di sisi barat
    R.kotak((-4.3, 3.3, .006), (2.6, 3.2, .012), M['karpetbiru'], b=.004); sofa(R, M, (-5.35, 3.4, 0), 2.1, PI / 2, 'kainjingga'); R.tiang((-3.9, 3.4, 0), .24, .03, M['besi'], 18); R.tiang((-3.9, 3.4, .03), .03, .36, M['besi'], 8); R.tiang((-3.9, 3.4, .39), .40, .035, M['kayumuda'], 26); R.tabrak((-3.9, 3.4, .2), (.66, .66, .42)); R.kotak((-3.95, 3.35, .435), (.2, .28, .016), M['kainteal'], b=.002); pot(R, M, (-5.45, .6, 0), 1.2, 0, 2); pot(R, M, (-5.5, 6.5, 0), .95, 1, 3); rak_buku(R, M, (5.75, 7.3, 0) if 0 else (5.78, 3.2, 0), (1.0, .32, 1.7), -PI / 2, 4, 5); rak_buku(R, M, (5.78, 2.17, 0) if 0 else (3.1, .33, 0), (.9, .32, 1.0), PI, 2, 8) if 0 else None
    R.kotak((-1.6, .9, .006), (1.9, 1.1, .012), M['karpetabu'], b=.004); apar(R, M, (.62, .10, 0) if 0 else (-.35, .09, 0), PI); gambar(R, M, 'aksesibel', (-3.0 + .22, .09, 1.6), .28, PI)
    for y in np.arange(.4, 2.9, .3): R.kotak((-1.6, y, .013), (.30, .28, .008), M['kuning'], b=0, buang='-z')
    # ruang konseling
    R.kotak((7.95, 4.2, .006), (2.8, 3.6, .012), M['karpetabu'], b=.004); sofa(R, M, (9.3, 4.2, 0), 1.7, -PI / 2, 'kainteal'); R.bantal((7.0, 2.9, .34), (.75, .75, .36), M['kainkrem'], rz=.5); R.bantal((6.85, 2.65, .62), (.70, .25, .5), M['kainkrem'], rz=.5 + PI); R.tabrak((7, 2.9, .35), (.7, .7, .7)); R.tiang((8.05, 4.2, 0), .3, .40, M['kayumuda'], 24); R.tabrak((8.05, 4.2, .2), (.6, .6, .4)); R.kotak((8.05, 4.2, .43), (.20, .11, .07), M['putih'], b=.015); pot(R, M, (9.35, 7.4, 0), 1.2, 0, 14); pot(R, M, (6.55, 7.45, 0), .8, 1, 15); gambar(R, M, 'poster_buku', (8.0, 7.92, 1.7), .62, bingkai=.03, papan='kayumuda'); R.kotak((9.3, 1.0, .45), (.9, .4, .9), M['kayumuda'], b=.01, padat=True); R.tiang((9.3, 1.0, .9), .09, .03, M['besi'], 14); R.tiang((9.3, 1.0, .93), .012, .3, M['besi'], 6); R.tiang((9.3, 1.0, 1.2), .17, .22, M['lampukuning'], 20, r2=.11); R.lampu('titik', (9.3, 1.0, 1.55), 22, (1, .78, .5), u=.12); lampu_plafon(R, M, (7.95, 4, H), (1.2, .5), 30)
    # teras dengan ram landai
    R.kotak((-1.6, -1.6, -.1), (9, 3.2, .2), M['terazo'], b=.01, padat=True); R.kotak((0, 0, -.50), (120, 110, .2), M['rumput'], b=0); R.kotak((1.9, -14, -.36), (60, 22, .2), M['paving'], b=0, padat=True); R.prisma([(-3.2, -.26), (0, -.26), (0, 0)], -4, 0, M['terazo'], sumbu='x', c=(.4, -3.2, 0)); R.tabrak((-1.6, -4.8, -.19), (4, 3.22, .12), rx=math.atan2(.26, 3.2)); R.kotak((-1.6, -1.6, 2.95), (9.4, 3.6, .16), M['kayumuda'], b=.02)
    for x in (-5.8, 2.6): R.kotak((x, -3.0, 1.45), (.18, .18, 2.9), M['kayu'], b=.02, padat=True)
    for x in (-3.65, .45): rel(R, M, [(x, -3.2, 0), (x, -6.4, -.26)], .88); R.tabrak((x, -4.8, .3), (.06, 3.2, 1.2))
    pot(R, M, (-5.0, -.6, 0), 1.2, 0, 41); pot(R, M, (2.0, -.6, 0), 1.2, 1, 42)
    T('pintu', (-1.6, 2.2, 0), 0, 1); T('luar', (-1.6, -5.2, -.2), 180, 1); T('meja_peta', (.4, 2.5, 0), 0, 1); T('naya', (3.4, 3.1, 0), 240, 1); T('papan_briefing', (-.4, 6.6, 0), 0, 1); T('rak_alat', (-3.9, 6.6, 0), 0, 1); T('konseling', (7.6, 6.0, 0), 90, 1); T('sofa', (-3.9, 5.0, 0), 180, 1); T('tamu1', (2.4, 5.4, 0), 220, 1); T('tamu2', (-2.0, 5.4, 0), 140, 1)


SUDUT = {'r_utama': ((-5.0, .7, 1.8), (2.6, 6.4, 1.1)), 'r_utama2': ((5.2, 6.9, 1.9), (-3.4, 1.6, 1.0)), 'r_konseling': ((6.6, 7.2, 1.7), (9.0, 1.6, .9))}
if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]; susun()
    if A[0] == 'uv': O = [R.objek(l) for l in ('ruang',)]; buang_tersembunyi(R, O); [uv_cahaya(o, 2048) for o in O]
    elif A[0] == 'intip':
        o = R.objek('ruang'); print(sum(len(p.vertices) - 2 for p in o.data.polygons), 'segitiga', flush=True)
        for n in A[1:]: intip(n, *SUDUT[n], fov=74, lebar=800, contoh=14)
    else: ekspor(R, {'ruang': 2048}, contoh=int(A[1]) if len(A) > 1 else 96)
