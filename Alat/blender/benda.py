"""Benda kecil yang dipasang, dipindah, atau dibuka selama misi. Tiap lapis = satu benda berpusat di (0,0,0). Semua hambatan rekaan.
bl.sh benda.py intip | jadi"""
from perabot import *
import sys, random
from motor import buat as motor
PARKIR = ('matik-harian', 'matik-ring17', 'maxi-grafiti', 'kecil-ungu', 'klasik-putih', 'bebek-jari', 'maxi-harian', 'kecil-merahmuda', 'klasik-ban-putih', 'bebek-striping')
bersih(); M = siapkan(); R = Ruang('benda'); r = random.Random(4); BENDA = []


def benda(f): BENDA.append(f.__name__); R.lapis = f.__name__; f(); return f


def strip(c, l, t, n, rz=0, tinggi=.012):  # garis kuning-hitam
    for i in range(n): x = (i + .5) / n * l - l / 2; R.kotak((c[0] + x * math.cos(rz), c[1] + x * math.sin(rz), c[2]), (l / n, t, tinggi), M['kuning' if i % 2 else 'hitam'], b=0, rz=rz)


def perdu(c, j, n=70, seed=1):  # semak bulat: daun lebar menutup setengah bola sampai ke tanah
    q = random.Random(seed); R.bola(c, j * .52, M['daun1'], 8, 5)
    for i in range(n):
        a = i * 2.39996 + q.uniform(-.2, .2); u = math.asin(1 - 1.35 * (i + .5) / n); d = np.array([math.cos(u) * math.cos(a), math.cos(u) * math.sin(a), math.sin(u)]); s = np.array([-math.sin(a), math.cos(a), q.uniform(-.35, .35)]); atas = np.cross(d, s)
        p = np.array(c) + d * j * q.uniform(.40, .72); L = j * q.uniform(.42, .60); w = L * q.uniform(.30, .40); arah = d * .8 + np.cross(s, d) * q.uniform(-.5, .9) + s * q.uniform(-.6, .6)
        R.kisi(np.array([[p + arah * L * k + atas * (.10 * L * math.sin(k * PI) + abs(x) * w * .35) - np.array([0, 0, .15 * L * k * k]) + s * w * x * lb for x in (-1, 0, 1)] for k, lb in ((0, .2), (.4, 1), (.75, .7), (1, .05))]), M['daun2' if q.random() < .55 else 'daun1'])


@benda
def trotoar():  # peron pejalan kaki setinggi 14 cm, 12 x 2,4 m memanjang sumbu y
    R.kotak((0, 0, .07), (2.4, 12, .14), M['paving'], b=.012); [R.kotak((s * 1.21, 0, .06), (.10, 12.1, .15), M['terazo'], b=.015) for s in (-1, 1)]
    for y in (-6.05, 6.05): R.kotak((0, y, .06), (2.5, .10, .15), M['terazo'], b=.015); strip((0, y, .139), 2.4, .10, 12)
    for i in range(38): R.kotak((0, -5.7 + i * .3, .145), (.30, .28, .012), M['kuning'], b=0, buang='-z')


@benda
def ramp():  # ramp portabel 2 m untuk undakan 14 cm, naik ke arah +y
    a = math.atan2(.14, 2); R.kotak((0, 0, .075), (1.1, 2.02, .03), M['besi'], rx=a, b=.006)
    for s in (-1, 1): R.kotak((s * .55, 0, .105), (.04, 2.02, .07), M['jingga'], rx=a, b=.01)
    for i in range(12): y = -.9 + i * .165; R.kotak((0, y, .092 + y * .07), (.98, .02, .008), M['besigelap'], rx=a, b=0)


@benda
def tanggapintas():  # teras 60 cm: 4 anak tangga naik lalu turun, berpegangan; memanjang sumbu y
    for i in range(4):
        z = .15 * (i + 1); L = 5.4 - i * .7; R.kotak((0, 0, z - .075), (1.5, L, .15), M['terazo'], b=.008)
        for s in (-1, 1): R.kotak((0, s * (L / 2 - .03), z + .002), (1.5, .05, .006), M['kuning'], b=0)
    for s in (-1, 1): rel(R, M, [(s * .72, -2.7, .02), (s * .72, -1.65, .60), (s * .72, 1.65, .60), (s * .72, 2.7, .02)], .88)
    for s in (-1, 1): R.kotak((s * 1.75, 0, .32), (1.9, 3.2, .64), M['batu'], b=.03); [perdu((s * (1.2 + r.random() * 1.2), -1.2 + k * .48, .74), .34 + r.random() * .1, 60, k + 9) for k in range(6)]


@benda
def motorsempit():  # barisan motor yang menyisakan 80 cm
    for i in range(6): motor(R, PARKIR[i], (1.36 + r.random() * .08, -3.1 + i * 1.2, 0), PI / 2 + .12 * (r.random() - .5), padat=False)
    for i in range(4): motor(R, PARKIR[i + 6], (-1.38 - r.random() * .08, -1.9 + i * 1.25, 0), -PI / 2 + .12 * (r.random() - .5), padat=False)


@benda
def motorrapi():
    for i in range(10): motor(R, PARKIR[i], (2.4, -5 + i * .95, 0), PI / 2 + .04 * (r.random() - .5), padat=False)
    R.kotak((1.25, 0, .004), (.10, 10, .008), M['putih'], b=0)


@benda
def pagarproyek():  # penutup jalan mobil: papan berlis jingga di atas dua kaki
    for x in (-.85, .85): R.kotak((x, 0, .05), (.10, .55, .10), M['karet'], b=.01); R.kotak((x, 0, .52), (.06, .05, .95), M['besi'], b=.006)
    for z, h in ((.86, .24), (.48, .16)):
        R.kotak((0, 0, z), (2.1, .035, h), M['plastik'] if 'plastik' in M else M['putih'], b=.006)
        for k in range(5): R.kotak((-.84 + k * .42, -.019, z), (.17, .006, h * .98), M['jingga'], b=0)


@benda
def portal():  # palang motor: celah 80 cm
    for x in (-.45, .45, -2.0, 2.0): R.tiang((x, 0, 0), .045, 1.05, M['kuning'], 14); [R.tiang((x, 0, z), .048, .14, M['hitam'], 14) for z in (.25, .62)]; R.bola((x, 0, 1.06), .052, M['kuning'], 12, 6)
    for s in (-1, 1): R.pipa([(s * .45, 0, .96), (s * 2, 0, .96)], .032, M['kuning'], 10); R.pipa([(s * .45, 0, .5), (s * 2, 0, .5)], .026, M['hitam'], 10)
    R.kotak((1.25, -.05, 1.28), (1.2, .03, .30), M['biru'], b=.01); R.teks('KHUSUS MOTOR', (1.25, -.075, 1.28), .12, M['putih'], .005)


@benda
def portalbuka():
    for x in (-2.0, 2.0): R.tiang((x, 0, 0), .045, 1.05, M['kuning'], 14); [R.tiang((x, 0, z), .048, .14, M['hitam'], 14) for z in (.25, .62)]; R.bola((x, 0, 1.06), .052, M['kuning'], 12, 6)
    for s in (-1, 1): R.pipa([(s * 2, 0, .96), (s * 2, 1.5, .96)], .032, M['kuning'], 10); R.pipa([(s * 2, 0, .5), (s * 2, 1.5, .5)], .026, M['hitam'], 10)


@benda
def selokan():  # saluran berjeruji di tepi jalan, 8 m sumbu y
    R.kotak((0, 0, .02), (.9, 8.2, .05), M['terazo'], b=.01); R.kotak((0, 0, .046), (.52, 8, .012), M['karet'], b=0); [R.kotak((0, -3.9 + i * .13, .056), (.52, .045, .02), M['besigelap'], b=0) for i in range(61)]


@benda
def sumbatan():
    for i in range(70): a = r.random() * 6.28; R.kotak(((r.random() - .5) * .8, (r.random() - .5) * 6, .08 + r.random() * .07), (.16 + r.random() * .1, .09, .008), M[r.choice(('daun1', 'kayu', 'kayutua', 'daun2'))], b=0, rz=a, rx=(r.random() - .5))
    for i, m in enumerate(('putih', 'biru', 'merah', 'jingga', 'putih')): R.tiang(((r.random() - .5) * .5, -2.2 + i * 1.1, .12), .035, .20, M[m], 10, rx=1.5, rz=r.random() * 3)
    R.bantal((.1, .6, .16), (.5, .45, .24), M['hitam']); R.bantal((-.12, -1.4, .15), (.42, .5, .2), M['abu'])


@benda
def dahan():  # dahan tumbang setinggi 40 cm, melintang sumbu x
    R.pipa([(-2.3, -.1, .24), (-1.0, .1, .25), (.4, -.05, .23), (1.7, .15, .19), (2.7, .05, .12)], .17, M['kayutua'], 12, True)
    for i in range(9):
        x = -1.8 + i * .52; s = 1 if i % 2 else -1; e = (x + .5, s * (.7 + r.random() * .5), .18 + r.random() * .35); R.pipa([(x, 0, .25), ((x + e[0]) / 2, e[1] * .5, .34), e], .035, M['kayutua'], 6)
        for k in range(20): R.bidang((e[0] + (r.random() - .5) * .9, e[1] + (r.random() - .5) * .8, .10 + r.random() * .42), .24, .13, M['daun1' if k % 3 else 'daun2'], rz=r.random() * 6, rx=r.random() * 2)


@benda
def lampudarurat():
    for a in range(3): t = a * 2.094; R.pipa([(0, 0, 1.0), (.42 * math.cos(t), .42 * math.sin(t), .02)], .016, M['besigelap'], 6)
    R.tiang((0, 0, .9), .022, 1.15, M['besi'], 10); R.kotak((0, 0, 2.14), (.62, .13, .36), M['kuning'], b=.03); R.kotak((0, -.072, 2.14), (.52, .01, .27), M['lampuputih'], b=.01); R.kotak((0, .072, 2.14), (.52, .01, .27), M['lampuputih'], b=.01); R.kotak((0, 0, .32), (.3, .22, .22), M['jingga'], b=.03)


@benda
def lampu():  # lampu tanda kedip pelan
    R.tiang((0, 0, 0), .16, .05, M['besigelap'], 20); R.tiang((0, 0, .05), .035, 2.3, M['navy'], 12); R.tiang((0, 0, 2.35), .12, .05, M['besigelap'], 20); R.tiang((0, 0, 2.40), .105, .22, M['lampujingga'], 20); R.tiang((0, 0, 2.62), .12, .04, M['besigelap'], 20); R.kotak((0, -.05, 1.5), (.34, .03, .34), M['kuning'], b=.02); gambar(R, M, 'berlindung', (0, -.068, 1.5), .30, tebal=0, papan=None) if 0 else R.teks('!', (0, -.07, 1.5), .24, M['hitam'], .008)


@benda
def pelantang():
    R.tiang((0, 0, 0), .16, .05, M['besigelap'], 20); R.tiang((0, 0, .05), .035, 2.0, M['navy'], 12); R.kotak((0, 0, 1.2), (.24, .16, .30), M['jingga'], b=.03)
    for rz in (0, PI / 2, PI, -PI / 2): R.putar([(.035, .06), (.05, .14), (.09, .24), (.17, .36)], (0, 0, 2.12), M['putih'], 20, rx=PI / 2, rz=rz)
    R.kotak((0, 0, 2.12), (.17, .17, .17), M['besigelap'], b=.02)


@benda
def papan():
    for s in (-1, 1): R.tiang((s * .72, 0, 0), .035, 2.05, M['navy'], 12); R.kotak((s * .72, 0, .02), (.12, .5, .04), M['besigelap'], b=.01)
    gambar(R, M, 'aman', (0, -.03, 1.45), 1.36, tebal=.04, bingkai=.03, papan='navy'); gambar(R, M, 'titik_kumpul', (.38, -.03, .82), .40, tebal=.03); gambar(R, M, 'jangan_lift', (-.36, -.03, .80), .22, tebal=.03)


@benda
def sirene():
    R.tiang((0, 0, 0), .07, 4.4, M['besi'], 14); R.kotak((0, 0, 3.4), (.4, .22, .5), M['merah'], b=.03)
    for rz in (0, PI): R.putar([(.05, .05), (.07, .2), (.13, .36), (.27, .55)], (0, 0, 4.2), M['merah'], 22, rx=PI / 2, rz=rz)
    R.kotak((0, 0, 4.2), (.22, .22, .24), M['besigelap'], b=.03)


@benda
def dugaair():
    R.kotak((0, 0, .75), (.26, .05, 1.5), M['putih'], b=.008)
    for i in range(15): R.kotak((-.06 if i % 2 else .06, -.028, .05 + i * .1), (.12, .006, .05), M['merah' if i < 5 else 'jingga' if i < 9 else 'biru'], b=0)
    for i, t in enumerate(('0', '50', '100', '150')): R.teks(t, (.0, -.031, .02 + i * .48 + .05), .07, M['hitam'], .003)
    R.tiang((0, .06, 0), .035, 1.75, M['besigelap'], 10)


@benda
def kantin():  # warung terbuka 9 x 6 m, muka ke -y
    H = 2.9; R.kotak((0, 0, .03), (9.4, 6.4, .06), M['terazo'], b=.01); R.kotak((0, 2.95, 1.5), (9, .14, 3), M['krem'], b=0); [R.kotak((s * 4.45, 1.9, 1.5), (.14, 2.2, 3), M['teal'], b=0) for s in (-1, 1)]
    for x in (-4.4, 0, 4.4): R.kotak((x, -2.8, H / 2), (.16, .16, H), M['kayu'], b=.02)
    R.prisma([(-3.7, 2.95), (3.7, 3.75), (3.7, 3.85), (-3.7, 3.05)], -5, 5, M['kayutua'], sumbu='x'); R.kotak((0, -3.68, 2.95), (10, .06, .55), M['navy'], b=.01); R.teks('KANTIN BU SARI', (0, -3.72, 2.95), .36, M['kuning'], .02)
    for x in (-2.9, 0, 2.9): R.kotak((x, 1.1, .52), (2.7, .6, 1.0), M['kayumuda'], b=.02); R.kotak((x, 1.1, 1.04), (2.8, .72, .06), M['granit'], b=.01); R.kotak((x, .86, 1.32), (2.4, .02, .5), M['kaca'], b=0)
    for i in range(14): x = -3.9 + i * .6; R.tiang((x, 1.15, 1.08), .14, .06, M['putih'], 16); R.bola((x, 1.15, 1.13), .10, M[('jingga', 'hijau', 'kayu', 'merah', 'krem')[i % 5]], 12, 6)
    for i in range(20): R.tiang((-4 + i * .42, 2.75, 1.85 + (i % 2) * .4), .05, .18, M[('merah', 'jingga', 'biru', 'hijau', 'kuning')[i % 5]], 12)
    for z in (1.8, 2.2): R.kotak((0, 2.75, z), (8.6, .3, .04), M['kayumuda'], b=.005)
    for x, y in ((-3, -1.6), (0, -1.6), (3, -1.6)):
        R.kotak((x, y, .74), (1.5, .8, .05), M['kayumuda'], b=.02); R.kotak((x, y, .37), (.10, .5, .72), M['besigelap'], b=.01); [R.kotak((x, y + s * .72, .44), (1.4, .3, .05), M['jingga'], b=.02) for s in (-1, 1)]; [R.kotak((x, y + s * .72, .21), (.08, .22, .42), M['besigelap'], b=.01) for s in (-1, 1)]; R.tiang((x + .2, y, .765), .045, .1, M['merah'], 12); R.tiang((x - .1, y + .1, .765), .045, .1, M['hijau'], 12)
    for x in (-2.2, 2.2): R.kotak((x, -.6, 2.94), (1.1, .12, .05), M['lampuputih'], b=.01)


@benda
def papanrumah():
    for s in (-1, 1): R.kotak((s * 1.35, 0, .9), (.14, .14, 1.8), M['kayu'], b=.02)
    R.kotak((0, 0, 1.45), (3.0, .10, .9), M['navy'], b=.03); R.teks('RUMAH LAYANAN', (0, -.06, 1.62), .27, M['putih'], .015); R.teks('disabilitas  •  kampus untuk semua', (0, -.06, 1.27), .125, M['kuning'], .008); [perdu((-1.2 + i * .4, -.16 + .06 * (i % 2), .16), .27 + .04 * (i % 3), 60, i) for i in range(7)]


@benda
def penunjuk():  # tanda tujuan yang melayang
    R.putar([(.001, 0), (.16, .26), (.001, .62)], (0, 0, 0), M['lampukuning'], 4)


@benda
def istirahat():
    R.kotak((0, 0, .008), (3.4, 2.6, .016), M['karpetbiru'], b=.004)
    for x in (-.95, .75): R.kotak((x, .2, .30), (.95, 2.0, .10), M['putih'], b=.03); R.kotak((x, .2, .16), (.9, 1.95, .16), M['besigelap'], b=.02); R.bantal((x, .95, .40), (.6, .36, .14), M['kainteal']); R.kotak((x, -.25, .36), (.97, 1.05, .04), M['kainjingga'], b=.015)
    gambar(R, M, 'aksesibel', (1.52, 1.15, 1.25), .42, tebal=.03); R.tiang((1.52, 1.17, 0), .02, 1.1, M['besi'], 8)


def rangka_layar(isi):
    for s in (-1, 1): R.tiang((s * .98, 0, 0), .035, 2.1, M['navy'], 12); R.kotak((s * .98, 0, .02), (.12, .6, .04), M['besigelap'], b=.01)
    gambar(R, M, isi, (0, -.03, 1.5), 1.86, m='layar', tebal=.05, bingkai=.03, papan='hitam')


@benda
def papaninformasi(): rangka_layar('info_layar')


@benda
def papansamantha(): rangka_layar('aman')


@benda
def pengeras():
    for x in (-.75, .75): R.tiang((x, 0, .1), .025, 1.45, M['besigelap'], 8); [R.pipa([(x, 0, .7), (x + .35 * math.cos(t), .35 * math.sin(t), .02)], .014, M['besigelap'], 6) for t in (0, 2.09, 4.19)]; R.kotak((x, 0, 1.75), (.42, .36, .68), M['hitam'], b=.03); R.tiang((x, -.181, 1.62), .15, .012, M['besigelap'], 24, rx=PI / 2); R.tiang((x, -.181, 1.92), .07, .012, M['besi'], 20, rx=PI / 2)
    R.kotak((0, .05, .42), (.7, .5, .84), M['besigelap'], b=.03); [R.tiang((-.2 + i * .1, -.21, .55), .018, .02, M['jingga'], 8, rx=PI / 2) for i in range(5)]; R.tiang((0, 0, .84), .012, .3, M['besi'], 6); R.bola((0, 0, 1.17), .045, M['hitam'], 12, 7)


@benda
def kesehatan():
    meja(R, M, (0, .2, 0), (1.6, .7, .74), 0, 'putih', padat=False); R.kotak((-.4, .2, .87), (.46, .3, .26), M['merah'], b=.03); [R.kotak((-.4, .047, .87), u, M['putih'], b=0) for u in ((.16, .006, .05), (.05, .006, .16))]
    [R.tiang((.15 + i * .13, .25, .74), .035, .13, M[m], 12) for i, m in enumerate(('putih', 'biru', 'hijau', 'putih'))]; R.kotak((1.75, .1, .42), (.75, 1.9, .12), M['putih'], b=.04); R.kotak((1.75, .1, .2), (.7, 1.8, .3), M['besi'], b=.02); R.bantal((1.75, .82, .53), (.5, .32, .12), M['kainteal'])
    for s in (-1.2, 2.4): R.tiang((s, .9, 0), .025, 2.2, M['besi'], 8)
    R.kotak((.6, .9, 1.85), (3.6, .04, .55), M['putih'], b=.01); [R.kotak((-.85, .87, 1.85), u, M['merah'], b=0) for u in ((.36, .02, .11), (.11, .02, .36))]; R.teks('POS KESEHATAN', (.85, .875, 1.85), .26, M['navy'], .01)


@benda
def tenang():
    R.kotak((0, 0, .008), (2.8, 2.4, .016), M['karpetabu'], b=.004)
    for c, u in (((0, 1.2, .85), (2.8, .08, 1.7)), ((-1.4, .3, .85), (.08, 1.8, 1.7)), ((1.4, .3, .85), (.08, 1.8, 1.7))): R.kotak(c, u, M['kainteal'], b=.03)
    for x, m in ((-.65, 'kainnavy'), (.65, 'kainjingga')): R.bantal((x, .35, .26), (.85, .85, .52), M[m]); R.bantal((x, .62, .52), (.7, .4, .4), M[m])
    R.tiang((0, .85, 0), .16, .42, M['kayumuda'], 18); R.tiang((0, .85, .42), .07, .2, M['lampukuning'], 14, r2=.05); R.kotak((0, 1.155, 1.35), (1.2, .01, .3), M['navy'], b=0); R.teks('AREA TENANG', (0, 1.145, 1.35), .16, M['putih'], .006)


@benda
def isidaya():
    meja(R, M, (0, 0, 0), (1.8, .7, .74), 0, 'kayumuda', padat=False); R.kotak((0, .1, .78), (1.2, .12, .07), M['putih'], b=.01); [R.kotak((-.45 + i * .3, .1, .82), (.09, .06, .03), M['hitam' if i % 2 else 'hijau'], b=.005) for i in range(4)]
    for i in range(3): x = -.6 + i * .6; R.kotak((x, -.15, .77), (.09, .17, .012), M['hitam'], b=.004); R.pipa([(x, -.06, .775), (x + .05, .02, .80), (x + .1, .08, .82)], .005, M['jingga'], 5)
    R.kotak((1.2, .1, .22), (.42, .5, .44), M['kuning'], b=.03); R.kotak((0, -.36, .5), (.9, .01, .26), M['hijau'], b=0); R.teks('ISI DAYA', (0, -.372, .5), .16, M['putih'], .006)


@benda
def komunikasi():
    meja(R, M, (0, 0, 0), (1.7, .75, .74), 0, 'kayumuda', padat=False); kursi_kantor(R, M, (-.4, .8, 0), PI, 'kainteal'); kursi_kantor(R, M, (.4, -.85, 0), 0, 'kainjingga'); R.kotak((-.45, 0, .757), (.42, .3, .012), M['putih'], b=.003); [R.kotak((.1 + i * .16, (i % 2) * .1, .755), (.12, .16, .008), M[m], b=.002) for i, m in enumerate(('jingga', 'teal', 'kuning', 'hijau'))]
    R.kotak((0, .36, .95), (1.0, .02, .34), M['teal'], b=.01); R.teks('TULIS • TUNJUK • ISYARAT', (0, .345, .95), .072, M['putih'], .004)


@benda
def troli():
    R.kotak((0, 0, .2), (.6, .95, .04), M['besi'], b=.01); [R.tiang((x, y, .08), .08, .04, M['karet'], 16, ry=PI / 2) for x in (-.26, .22) for y in (-.38, .38)]; R.pipa([(-.26, -.47, .2), (-.26, -.6, 1.0), (.26, -.6, 1.0), (.26, -.47, .2)], .018, M['besi'], 8); R.kotak((0, .1, .42), (.5, .6, .4), M['kayu'], b=.01); R.kotak((.02, .05, .77), (.4, .45, .3), M['kayu'], b=.01)


if __name__ == '__main__' and '--' in sys.argv:
    A = sys.argv[sys.argv.index('--') + 1:]
    if A[0] == 'intip':
        langit(kuat=1.5, matahari=3.5); x = 0
        if len(A) > 1:  # intip nama…: dari dekat
            for i, n in enumerate(A[1:]): o = R.objek(n); o.location = (i * 6, 0, 0); print(n, sum(len(p.vertices) - 2 for p in o.data.polygons), flush=True)
            intip('benda_a', (3 * (len(A) - 2), -7.5, 2.2), (3 * (len(A) - 2), 0, .7), fov=58, lebar=1280, contoh=16); sys.exit()
        for i, n in enumerate(BENDA): o = R.objek(n); o.location = ((i % 7) * 6.5 - 19, (i // 7) * -10, 0); print(n, sum(len(p.vertices) - 2 for p in o.data.polygons), flush=True)
        intip('benda_a', (0, -46, 24), (0, -14, 0), fov=62, lebar=1280, contoh=10)
    else: ekspor(R, {}, lain=BENDA)
