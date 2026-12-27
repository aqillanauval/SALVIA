"""Gambar tes "tandai hambatan": koridor kampus (tes awal) dan stasiun kereta (tes akhir).
bl.sh tes.py <folder gambar> koridor|stasiun [contoh] . Letak hambatan pada gambar (0-1) ikut dicetak untuk DaftarTes di Misi0.cs."""
from perabot import *
import sys
from bpy_extras.object_utils import world_to_camera_view
from motor import buat as motor
A = sys.argv[sys.argv.index('--') + 1:]; bersih(); M = siapkan(); R = Ruang(A[1]); H = []


def h(nama, p, r=.05): H.append((nama, p, r))
def genang(x, y, l=.42):
    # genangan: beberapa bulatan pipih yang menyatu
    for a, b, r in ((0, 0, .8), (.75, .12, .55), (-.7, -.1, .6), (.35, -.38, .5), (-.3, .36, .52), (1.15, -.1, .3)): R.tiang((x + a * l, y + b * l, .009 + r * .001), r * l, .004, M['kaca'], n=28)
def dus(x, y, z=0, u=(.5, .45, .4), rz=0): R.kotak((x, y, z + u[2] / 2), u, M['kayumuda'], b=.01, rz=rz); R.kotak((x, y, z + u[2] + .002), (u[0], .06, .004), M['krem'], b=0, rz=rz)


if A[1] == 'koridor':
    langit(kuat=1.1, matahari=2.6, arah=(.7, .3, -.6))
    R.kotak((0, 7, -.1), (3.6, 18, .2), M['lantai'], b=0); R.kotak((0, 7, 3.15), (3.6, 18, .1), M['plafon'], b=0)
    dinding(R, (-1.8, -2), (-1.8, 16), 0, 3.1, M['dinding'], [(3.2, 4.2, 0, 2.2), (8.2, 9.2, 0, 2.2)], plint=M['granit']); dinding(R, (1.8, -2), (1.8, 16), 0, 3.1, M['dinding'], [(5.2, 7.8, .95, 2.5), (9.4, 12, .95, 2.5)], plint=M['granit']); dinding(R, (-1.8, 16), (1.8, 16), 0, 3.1, M['dinding'], [(.9, 2.7, 0, 2.3)], plint=M['granit'])
    for y in (.5, 4.5, 8.5, 12.5): lampu_plafon(R, M, (0, y, 3.1), (1.2, .3), 34)
    pintu(R, M, (-1.8, 1.7, 0), rz=-PI / 2); pintu(R, M, (-1.8, 6.7, 0), rz=-PI / 2)
    # ubin pemandu yang tertutup kardus
    for y in np.arange(-1.9, 15.8, .3): R.kotak((.35, y, .004), (.3, .28, .008), M['kuning'], b=0)
    dus(.40, 4.0, u=(.62, .5, .46)); dus(.30, 4.5, u=(.5, .42, .38), rz=.3); dus(.42, 4.05, .46, u=(.42, .36, .3), rz=.15); h('Kardus menutup ubin pemandu', (.38, 4.1, .45), .06)
    motor(R, 'matik-harian', (-.72, 5.1, 0), PI / 2 + .22, padat=False); h('Motor diparkir di jalur keluar', (-.72, 5.1, .55), .075)
    R.kotak((0, 9.0, .085), (3.6, 2.2, .17), M['granit'], b=.01); [R.kotak((.35, y, .174), (.3, .28, .008), M['kuning'], b=0) for y in np.arange(8.1, 10, .3)]; R.kotak((0, 7.89, .16), (3.6, .03, .03), M['hitam'], b=0); h('Undakan tanpa ramp', (.95, 7.9, .1), .055)
    apar(R, M, (1.72, 2.0, .55)); loker(R, M, (1.45, 2.2, 0), 2, -PI / 2); h('APAR terhalang loker', (1.45, 2.2, .95), .075)
    gambar(R, M, 'jalur_evakuasi' if 'jalur_evakuasi' in CT else 'denah1', (1.72, 5.05, 2.62), .52, rz=-PI / 2); h('Poster evakuasi terlalu tinggi dan kecil', (1.7, 5.05, 2.62), .05)
    R.kotak((-1.70, 3.45, 2.55), (.12, .22, .16), M['merah'], b=.02); R.putar([(0, 0), (.11, .0), (.13, .10), (0, .10)], (-1.62, 3.45, 2.40), M['merah'], ry=PI / 2) if False else R.kotak((-1.62, 3.45, 2.55), (.08, .13, .1), M['putih'], b=.02); h('Alarm hanya suara, tanpa lampu', (-1.65, 3.45, 2.55), .05)
    pintu(R, M, (0, 16, 0), l=1.7, ganda=True, daun='merah', kaca=False); tanda(R, M, 'keluar' if 'keluar' in CT else 'tangga_barat', (0, 15.85, 2.65), .8)
    R.pipa([(-.28, 15.86, 1.02), (-.1, 15.80, .82), (.1, 15.80, .82), (.28, 15.86, 1.02)], .03, M['kuning'], 8); R.kotak((0, 15.78, .80), (.13, .07, .15), M['emas'], b=.01); h('Pintu darurat digembok', (0, 15.8, .95), .045)
    papan_mading(R, M, (-1.72, 11.5, 1.6), PI / 2) ; pot(R, M, (1.4, 13.2, 0), 1.0); sampah(R, M, (1.4, 6.6, 0))
    genang(-.6, 2.4, .5); h('Genangan licin tanpa rambu', (-.55, 2.4, .02), .06)
    dari, ke, fov = (.05, -1.75, 1.62), (-.02, 6.5, 1.12), 66
else:
    langit(kuat=1.4, matahari=3.4, arah=(-.55, .35, -.6)); R.kotak((-1, 12, -.5), (7.4, 34, 1.0), M['granit'], b=0); R.kotak((-1, 12, .004), (7.4, 34, .01), M['lantai'], b=0); R.kotak((6.8, 12, -1.0), (8.2, 34, .2), M['tanah'], b=0)
    for x in (4.3, 5.4, 8.2, 9.3): R.kotak((x, 12, -.82), (.08, 34, .14), M['besi'], b=0)
    for y in np.arange(-4, 28, .7): R.kotak((4.85, y, -.89), (1.9, .22, .1), M['kayutua'], b=0); R.kotak((8.75, y, -.89), (1.9, .22, .1), M['kayutua'], b=0)
    # kereta di jalur jauh
    R.kotak((8.75, 13, .95), (2.7, 24, 2.7), M['putih'], b=.12); R.kotak((7.38, 13, 1.35), (.03, 23.4, .8), M['kacagelap'], b=0); R.kotak((7.37, 13, .55), (.03, 23.6, .3), M['jingga'], b=0); [R.kotak((7.36, y, .95), (.04, 1.2, 2.0), M['abu'], b=.01) for y in (4, 10, 16, 22)]
    for y in range(-3, 28, 5): R.tiang((-3.9, y, 0), .11, 3.6, M['navy']); R.kotak((-1.2, y, 3.62), (6.6, .16, .18), M['navy'], b=.01)
    R.kotak((-1.3, 12, 3.8), (7.6, 34, .1), M['plafon'], b=0); dinding(R, (-4.6, -5), (-4.6, 29), 0, 3.6, M['krem'], [(7, 9, 0, 2.4)], plint=M['navy']); [lampu_plafon(R, M, (-1, y, 3.72), (1.4, .3), 30) for y in range(0, 26, 5)]
    # garis tepi peron terputus
    for y in np.arange(-4.8, 27, .3):
        if not 4.2 < y < 8.6: R.kotak((2.1, y, .012), (.3, .28, .012), M['kuning'], b=0)
    h('Ubin peringatan di tepi peron terputus', (2.1, 6.3, .02), .07)
    R.kotak((.30, 2.9, .22), (.6, 1.5, .06), M['biru' if 'biru' in M else 'navy'], b=.02, rz=.05); [R.tiang((.30 + a, 2.9 + b, 0), .06, .19, M['hitam']) for a in (-.24, .24) for b in (-.6, .6)]; [R.kotak((.20 + a, 2.5 + b, .48), (.42, .5, .44), M[c], b=.04) for a, b, c in ((0, 0, 'jingga'), (.2, .62, 'teal'))]; R.pipa([(0, 2.1, .25), (0, 1.95, 1.05), (.5, 1.95, 1.05), (.5, 2.1, .25)], .02, M['besi']); h('Troli barang menutup jalur jalan', (.30, 2.6, .5), .075)
    # tangga penyeberangan, tanpa ramp atau lift
    for i in range(11): R.kotak((-2.6, 12.2 + i * .32, .09 + i * .18), (2.2, .34, .18), M['terazo'], b=.005); R.kotak((-2.6, 12.04 + i * .32, .175 + i * .18), (2.2, .03, .02), M['jingga'], b=0)
    for x in (-3.65, -1.55): R.pipa([(x, 12.1, .95), (x, 15.6, 2.95)], .03, M['besi'])
    R.kotak((-2.6, 16.6, 1.95), (2.2, 1.6, .12), M['terazo'], b=0); h('Penyeberangan hanya tangga', (-2.5, 12.6, .7), .085)
    # jarak peron dan kereta di jalur dekat
    R.kotak((3.35, 17.5, .9), (1.9, 10, 2.7), M['putih'], b=.1); R.kotak((3.35, 12.46, 1.4), (1.5, .04, .9), M['kacagelap'], b=0); R.kotak((3.35, 12.45, .55), (1.8, .04, .26), M['jingga'], b=0); R.kotak((2.38, 14.2, 1.0), (.04, 1.2, 2.0), M['hitam'], b=.01); h('Celah lebar antara peron dan pintu kereta', (2.35, 14.0, .1), .05)
    # pengeras saja, papan informasi mati
    R.kotak((-.4, 8.5, 2.95), (1.9, .12, .62), M['hitam'], b=.02); [R.tiang((x, 8.5, 3.25), .02, .5, M['besi']) for x in (-1.1, .3)]; h('Layar pengumuman mati, info hanya suara', (-.4, 8.45, 2.95), .06)
    for z in (1.35,): R.kotak((-4.42, 4.6, z), (.3, 1.2, .8), M['teal'], b=.03); R.kotak((-4.25, 4.6, z + .75), (.05, 1.1, .5), M['putih'], b=.01); R.kotak((-4.2, 4.6, z + .5), (.18, 1.2, .06), M['besi'], b=.01)
    h('Loket terlalu tinggi', (-4.25, 4.6, 1.8), .07)
    R.kotak((-3.2, 8.9, .55), (1.5, .06, .9), M['kuning'], b=.02); [R.kotak((x, 8.9, .28), (.06, .5, .56), M['besi'], b=.01) for x in (-3.8, -2.6)]; [R.kotak((-3.2 + (k - 1.5) * .36, 8.86, .55), (.16, .01, .88), M['hitam'], b=0, rz=0) for k in range(4)]; h('Pintu keluar ditutup palang', (-3.6, 8.8, .6), .065)
    for y in (17, 20): R.kotak((-3.6, y, .45), (.5, 1.8, .06), M['kayu'], b=.02); R.kotak((-3.6, y, .22), (.4, .1, .42), M['besigelap'], b=.01)
    genang(-.9, 5.2, .75); R.tiang((-1.7, 6.0, 0), .13, .02, M['hitam']); R.tiang((-1.7, 6.0, .02), .09, .42, M['jingga'], r2=.025) if 'r2' in R.tiang.__code__.co_varnames else R.tiang((-1.7, 6.0, .02), .07, .42, M['jingga']); h('Lantai basah', (-.9, 5.4, .02), .055)
    sampah(R, M, (-4.0, 11, 0)); pot(R, M, (-4.1, 1.8, 0), .9)
    dari, ke, fov = (-.75, -3.6, 1.95), (-.55, 8, 1.05), 72
R.objek(); lampu = [bpy.data.objects.new('l', o) for o in []]
import bangun
bangun.KERJA = A[0]; intip('tes_' + A[1], dari, ke, fov=fov, lebar=1600, contoh=int(A[2]) if len(A) > 2 else 24)
s = bpy.context.scene; bpy.context.view_layer.update(); c = s.camera
print('LETAK', ','.join('new(%.3ff,%.3ff,%.3ff)' % (*(lambda v: (v.x, 1 - v.y))(world_to_camera_view(s, c, Vector(p))), r) for _, p, r in H)); print('NAMA', ','.join('"%s"' % n for n, _, _ in H), flush=True)
