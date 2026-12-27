"""Pohon kampus: daun dimodelkan dan dirender menjadi atlas, lalu tajuk disusun dalam tiga tingkat rincian.
blender -b --factory-startup -P pohon.py -- atlas|susun|jauh"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rwb import *
from mathutils import Vector, Matrix, noise
import random
KERJA = os.path.join(AKAR, 'Alat', 'blender', 'kerja'); os.makedirs(KERJA, exist_ok=True)
SEL = {'lebar1': (0, 1), 'lebar2': (1, 1), 'sirip1': (2, 1), 'sirip2': (3, 1), 'gantung': (0, 0), 'pelepah': (1, 0), 'jarum': (2, 0), 'kulit': (3, 0)}


# ---------- atlas daun ----------
def daun(P, F, C, asal, arah, atas, pj, lb, warna, lengkung=.25, gelombang=0, ruas=6):
    arah = arah.normalized(); s = arah.cross(atas).normalized(); n = s.cross(arah); a0 = len(P)
    for i in range(ruas + 1):
        t = i / ruas; w = lb * math.sin(math.pi * min(1, t * .94 + .05) ** .82) * .5
        c = asal + arah * pj * t - n * (lengkung * pj * t * t) + n * gelombang * math.sin(t * 14)
        for k in (-1, 0, 1):
            P.append(c + s * w * k + n * (abs(k) * w * .35)); C.append([x * (.86 if k == 0 else 1) for x in warna])
    for i in range(ruas):
        for k in range(2):
            q = a0 + i * 3 + k; F.append((q, q + 1, q + 4, q + 3))


def ranting(P, F, C, titik, r0, r1, warna=(.07, .085, .03)):
    a0 = len(P)
    for i, p in enumerate(titik):
        t = i / (len(titik) - 1); d = (titik[min(i + 1, len(titik) - 1)] - titik[max(0, i - 1)]).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); r = r0 + (r1 - r0) * t
        for k in range(5):
            a = k / 5 * 6.2832; P.append(p + (s * math.cos(a) + Vector((0, 0, 1)) * math.sin(a)) * r); C.append(warna)
    for i in range(len(titik) - 1):
        for k in range(5):
            F.append((a0 + i * 5 + k, a0 + i * 5 + (k + 1) % 5, a0 + i * 5 + 5 + (k + 1) % 5, a0 + i * 5 + 5 + k))


def atlas():
    s = bersih(); random.seed(4); R = random.random
    hj = lambda k=1, kun=0: tuple(max(0, v) for v in ((.075 + .05 * R() + kun * .09) * k, (.17 + .07 * R() + kun * .05) * k, (.022 + .018 * R()) * k))
    for nama, (cx, cy) in SEL.items():
        P, F, C = [], [], []; O = Vector((cx, cy, 0))
        if nama.startswith('lebar') or nama.startswith('sirip'):
            sirip = nama.startswith('sirip'); n0 = 13 if sirip else 12
            for q in range(n0):  # ranting memancar dari pusat bawah supaya gumpalan membulat
                a = math.radians(-168 + 336 * (q + .5) / n0 + (R() - .5) * 14); pj = (.40 + .07 * R()) * (1 if abs(a) < 1.6 else .86); d = Vector((math.sin(a), math.cos(a), 0)); z = R() * .10
                tt = [O + Vector((.5, .44, z)) + d * pj * t + Vector((0, -.05 * t * t, .03 * math.sin(3 * t))) for t in (0, .33, .66, 1)]; ranting(P, F, C, tt, .0045, .0015)
                m = 9 if sirip else 7
                for i in range(1, m + 1):
                    t = i / m; p = tt[0].lerp(tt[-1], t) + Vector((0, -.05 * t * t, .012 + .05 * R())); mati = R() < .035
                    for sd in (-1, 1):
                        ar = (Matrix.Rotation(sd * (1.0 + .3 * R()), 3, 'Z') @ d); w = hj(1.05 + .35 * R() + z * 3, .9 if mati else R() * .25)
                        if sirip:
                            pp = .105 * (1.15 - .5 * abs(t - .5)); q0 = [p, p + ar * pp * .5, p + ar * pp]; ranting(P, F, C, q0, .0012, .0006, (.09, .12, .03))
                            for h in range(1, 8):
                                for s2 in (-1, 1):
                                    daun(P, F, C, p + ar * pp * h / 7, (Matrix.Rotation(s2 * 1.15, 3, 'Z') @ ar) + Vector((0, 0, .3 * (R() - .3))), Vector((0, 0, 1)), .026 + .006 * R(), .0125, w, .15, 0, 3)
                        else:
                            daun(P, F, C, p, ar + Vector((0, 0, .45 * (R() - .35))), Vector((0, 0, 1)), .095 + .035 * R(), .044 + .010 * R(), w, .25)
        elif nama == 'gantung':
            for i in range(130):
                x, y = .08 + .84 * R(), .30 + .66 * R() ** .8; daun(P, F, C, O + Vector((x, y, R() * .2)), Vector(((R() - .5) * .35, -1, (R() - .5) * .25)), Vector((0, 0, 1)), .24 + .06 * R(), .036, hj(.75 + .55 * R()), .06, .006, 14)
        elif nama == 'pelepah':
            tt = [O + Vector((.5 + .02 * math.sin(t * 3), .02 + .95 * t, 0)) for t in (0, .25, .5, .75, 1)]; ranting(P, F, C, tt, .012, .003, (.13, .16, .05))
            for i in range(56):
                t = i / 55; p = O + Vector((.5, .10 + .86 * t, .004)); L = .43 * math.sin(math.pi * (.16 + .80 * t)) ** .7
                for sd in (-1, 1):
                    daun(P, F, C, p, Vector((sd * 1, .55 + .5 * t, .10 * (R() - .5))), Vector((0, 0, 1)), L * (.9 + .15 * R()), .017, hj(1 + .3 * R(), .15), .10, 0, 7)
        elif nama == 'jarum':
            for q in range(15):
                y = .05 + .88 * q / 14; L = .44 * (1 - .75 * abs(q / 14 - .3)); sis = (-1, 1)
                for sd in sis:
                    a = O + Vector((.5, y, 0)); b = a + Vector((sd * L, L * .35, 0)); ranting(P, F, C, [a, a.lerp(b, .5), b], .004, .002)
                    for i in range(46):
                        t = i / 45; daun(P, F, C, a.lerp(b, t), Vector((sd * (.4 + R()), .9 * (R() - .4) * 2, .8 * (R() - .3))), Vector((0, 0, 1)), .045, .006, hj(.75 + .4 * R()), .1, 0, 3)
            ranting(P, F, C, [O + Vector((.5, .02, 0)), O + Vector((.5, .5, 0)), O + Vector((.5, .96, 0))], .010, .003)
        else:
            n = 96
            for j in range(n + 1):
                for i in range(n + 1):
                    u, v = i / n, j / n; a = u * 6.2832; q = Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, v * 1.5 if v < 1 else 1.5)); h = noise.fractal(q * 2.6, 1, 2, 5) ; r = abs(noise.noise(Vector((math.cos(a) * 5, math.sin(a) * 5, v * 2.2))))
                    P.append(O + Vector((u, v, -.03 * (1 - min(1, r * 4)) + .02 * h))); k = .75 + .5 * h + .35 * min(1, r * 3); lum = max(0, noise.noise(q * 1.7) - .1) * 1.5; C.append(((.17 + .02 * lum) * k, (.125 + .06 * lum) * k, (.085 + .01 * lum) * k))
            for j in range(n):
                for i in range(n): F.append((j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i))
        m = bpy.data.meshes.new(nama); m.from_pydata(P, [], F); m.polygons.foreach_set('use_smooth', [True] * len(F))
        w = m.color_attributes.new('warna', 'FLOAT_COLOR', 'POINT'); w.data.foreach_set('color', np.c_[np.array(C, 'f4'), np.ones(len(C), 'f4')].ravel()); m.materials.append(bahan('daun', (1, 1, 1), .55, cat=True, dua=True)); s.collection.objects.link(bpy.data.objects.new(nama, m))
    cahaya(s, 1.0, 2.2, (35, -20)); rekam(s, os.path.join(TEKSTUR, 'pohon_daun.png'), 4, 2, (2, 1), 2048, 1024, 48)


def cahaya(s, langit, matahari, sudut):
    s.world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = langit
    if matahari:
        l = bpy.data.lights.new('m', 'SUN'); l.energy = matahari; l.angle = .3; o = bpy.data.objects.new('m', l); o.rotation_euler = (math.radians(sudut[0]), math.radians(sudut[1]), 0); s.collection.objects.link(o)


def rekam(s, jalur, lebar, tinggi, pusat, px, py, contoh, datar=True):
    c = bpy.data.cameras.new('k'); c.type = 'ORTHO'; c.ortho_scale = max(lebar, tinggi); k = bpy.data.objects.new('k', c); s.collection.objects.link(k); s.camera = k
    if datar: k.location = (pusat[0], pusat[1], 10)
    else: k.location = (pusat[0], -500, pusat[1]); k.rotation_euler = (math.pi / 2, 0, 0)
    c.clip_end = 2000; r = s.render; r.resolution_x, r.resolution_y = px, py; r.film_transparent = True; s.cycles.samples = contoh; s.cycles.use_denoising = True; s.cycles.max_bounces = 4
    s.view_settings.view_transform = 'Standard'; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = jalur; bpy.ops.render.render(write_still=True); print('gambar', jalur, flush=True)


# ---------- susunan pohon ----------
class Jala:
    def __init__(s): s.P, s.N, s.C, s.U, s.T, s.n = [], [], [], [], [], 0

    def petak(s, p, n, c, u):
        """larik titik [nv][nu]"""
        p = np.asarray(p, 'f4'); a, b = p.shape[:2]; s.P.append(p.reshape(-1, 3)); s.N.append(np.asarray(n, 'f4').reshape(-1, 3)); s.C.append(np.asarray(c, 'f4').reshape(-1, 3)); s.U.append(np.asarray(u, 'f4').reshape(-1, 2))
        i = np.arange((a - 1) * b).reshape(a - 1, b)[:, :-1].ravel() + s.n; s.T += [np.c_[i, i + 1, i + b + 1], np.c_[i, i + b + 1, i + b]]; s.n += a * b

    def batang(s, titik, jari, sisi, gelap=1.0, akar=0):
        x0, y0 = SEL['kulit']; T = [Vector(t) for t in titik]; p, n, c, u = [], [], [], []
        for i, t in enumerate(T):
            d = (T[min(i + 1, len(T) - 1)] - T[max(0, i - 1)]).normalized(); sy = d.cross(Vector((1, .02, 0))).normalized(); sx = sy.cross(d); r = jari[i]; b = []; m = []
            for k in range(sisi + 1):
                a = k / sisi * 6.28318; f = 1 + (akar * max(0, 1 - t.z / 1.4) ** 2 * (.5 + .5 * math.cos(a * 5 + 1)) if akar else 0); v = sx * math.cos(a) + sy * math.sin(a); b.append(t + v * r * f); m.append(v)
            p.append(b); n.append(m); g = gelap * (.62 + .38 * min(1, i / 1.5)); c.append([(g, g * .98, g * .95)] * (sisi + 1)); vv = (i % 2) * .94 + .03; u.append([((x0 + .02 + .96 * k / sisi) / 4, (y0 + vv) / 2) for k in range(sisi + 1)])
        s.petak(p, n, c, u)

    def kartu(s, pusat, luar, atas, lebar, tinggi, sel, norm, warna, bengkok=.22, ruas=(2, 2), pangkal=.5, cermin=False):
        """Selembar gambar daun yang sedikit melengkung. norm(p) = arah normal halus untuk cahaya."""
        x0, y0 = SEL[sel]; z = Vector(luar).normalized(); y = (Vector(atas) - z * z.dot(Vector(atas))).normalized(); x = y.cross(z); a, b = ruas; p, n, c, u = [], [], [], []
        for j in range(b + 1):
            P_, N_, C_, U_ = [], [], [], []
            for i in range(a + 1):
                f, g = i / a, j / b; X, Y = (f - .5) * lebar, (g - pangkal) * tinggi; q = Vector(pusat) + x * X + y * Y - z * bengkok * (X * X / max(lebar, .01) + (Y * Y) / max(tinggi, .01)) * 1.6
                P_.append(q); N_.append(norm(q)); C_.append(warna(q)); U_.append(((x0 + .006 + .988 * (1 - f if cermin else f)) / 4, (y0 + .006 + .988 * g) / 2))
            p.append(P_); n.append(N_); c.append(C_); u.append(U_)
        s.petak(p, n, c, u)


JENIS = {  # jari-jari x, tinggi, jari-jari z, sel daun, tinggi cabang pertama, warna tajuk, jumlah gumpal
    'mahoni': (6.5, 22.5, 6.1, ('lebar1', 'lebar2'), .30, (.80, .90, .78), 11), 'rindang': (6.5, 26.5, 6.7, ('lebar2', 'lebar1'), .24, (.92, .97, .80), 12), 'kesambi': (6.5, 25.2, 6.8, ('sirip1', 'lebar1'), .26, (.82, .95, .72), 11), 'sono': (6.5, 23.9, 6.0, ('sirip2', 'sirip1'), .30, (1.05, 1.02, .75), 11), 'trembesi': (13, 19, 12, ('sirip1', 'sirip2'), .26, (.88, .98, .75), 17)}


def rimbun(jn, tingkat):
    rx, h, rz, sel, fork, w0, nb = JENIS[jn]; rg = random.Random(sum(map(ord, jn))); R = rg.random; J = Jala(); payung = jn == 'trembesi'
    kaki = h * fork; pus = Vector((0, 0, h * (.72 if payung else .645))); E = Vector((rx, rz, h * (.26 if payung else .355)))
    # gumpal tajuk
    G = []
    for i in range(nb):
        t = (i + .5) / nb; a = i * 2.39996 + R() * .5; z = (1 - 2 * t) * .72; r = math.sqrt(max(0, 1 - z * z)) * (.62 if not payung else .70) * (.85 + .3 * R()); k = (.46 + .12 * R()) * (1 - .15 * abs(z)); G.append((pus + Vector((math.cos(a) * r * E.x, math.sin(a) * r * E.y, z * E.z)), Vector((E.x * k, E.y * k, E.z * k * (.80 if payung else .62)))))
    dasar = pus.z - E.z
    def nor(b):
        c, e = b
        def f(q):
            l = q - c; l = Vector((l.x / e.x, l.y / e.y, l.z / e.z)); g = q - (pus - Vector((0, 0, E.z * .6))); g = Vector((g.x / E.x, g.y / E.y, g.z / E.z)); return (l.normalized() * .55 + g.normalized() * .6 + Vector((0, 0, .35))).normalized()
        return f
    def war(b):
        c, e = b; s0 = .92 + .16 * R()
        def f(q):
            l = (q - c); d = min(1, math.sqrt((l.x / e.x) ** 2 + (l.y / e.y) ** 2 + (l.z / e.z) ** 2)); gl = (q - pus); D = min(1, math.sqrt((gl.x / E.x) ** 2 + (gl.y / E.y) ** 2 + (gl.z / E.z) ** 2)); ao = (.34 + .66 * d * d) * (.50 + .50 * D) * (.66 + .34 * max(0, min(1, (q.z - dasar) / (2 * E.z)))) * (.80 + .20 * max(-1, min(1, l.z / e.z))) * 1.28 * s0; return tuple(min(1.0, x * ao) for x in w0)
        return f
    # batang dan cabang
    rb = .035 * h * (.62 if not payung else .95) * .5; sw = [Vector((0, 0, 0)), Vector((.10 * R(), .1 * R(), kaki * .5)), Vector((.25 * (R() - .5), .25 * (R() - .5), kaki)), Vector((.6 * (R() - .5), .6 * (R() - .5), pus.z)), Vector((.4, .2, pus.z + E.z * .55))]; J.batang(sw[:5 if tingkat == 0 else 4], [rb * 1.25, rb, rb * .85, rb * .5, rb * .15], 8 if tingkat == 0 else 4, akar=.45 if tingkat == 0 else 0)
    if tingkat == 0:
        for c, e in G:
            t0 = sw[2].lerp(sw[3], max(0, min(.9, (c.z - kaki) / (pus.z - kaki) * .55 - .1))); m = t0.lerp(c, .55) + Vector((0, 0, (c - t0).length * (.10 if payung else -.04))); J.batang([t0, m, c], [rb * .42, rb * .26, rb * .07], 5, .8)
    kr = {0: 34 if not payung else 40, 1: 9 if not payung else 10}[tingkat]; uk = (.92 if tingkat == 0 else 1.62) * (E.x if not payung else E.x * .72) * .52
    for b in G:
        c, e = b; f, g = nor(b), war(b); ph = R() * 6.28
        for i in range(kr):
            t = (i + .5) / kr; z = 1 - 1.78 * t; a = i * 2.39996 + ph; r = math.sqrt(max(0, 1 - z * z)); l = Vector((math.cos(a) * r, math.sin(a) * r, z)); q = c + Vector((l.x * e.x, l.y * e.y, l.z * e.z)) * (.74 + .24 * R()); lu = (l + Vector((R() - .5, R() - .5, R() - .2)) * .95); at = Vector((l.x * .5 + (R() - .5) * .8, l.y * .5 + (R() - .5) * .8, .35 - .9 * R())); u = uk * (.80 + .45 * R())
            if abs(lu.normalized().dot(at.normalized())) > .95: at = Vector((l.y, -l.x, .3))
            J.kartu(q, lu, at, u * 1.08, u, sel[0] if R() < .65 else sel[1], f, g, ruas=(2, 2) if tingkat == 0 else (1, 1), cermin=R() < .5)
    return J


def sawit(tk):
    J = Jala(); rg = random.Random(3); R = rg.random; h = 11.; ht = 8.3; tt = [Vector((.22 * math.sin(t * 2.2), .1 * t, t * ht)) for t in ((0, .06, .3, .6, .85, 1) if tk == 0 else (0, .5, 1))]
    J.batang(tt, [.30, .21, .165, .15, .16, .20] if tk == 0 else [.24, .16, .18], 9 if tk == 0 else 4); n = 24 if tk == 0 else 13; up = tt[-1]; rs = 6 if tk == 0 else 3
    for i in range(n):
        t = i / n; a = i * 2.39996; el = 1.25 - 1.75 * t; L = 3.1 * (.9 + .2 * R()); d = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-d.y, d.x, 0)); x0, y0 = SEL['pelepah']; p, n_, c, u = [], [], [], []; q = up + Vector((0, 0, .1)); e = el
        for j in range(rs + 1):
            f = j / rs; w = .62 * (.55 + .6 * math.sin(math.pi * min(1, .25 + f * .75))); nn = (Vector((0, 0, 1)) * math.cos(e) - d * math.sin(e)); g = (.55 + .45 * f) * (1 - .35 * t); W = (.95 * g, 1.0 * g, .72 * g)
            p.append([q + s * w - nn * w * .38, q, q - s * w - nn * w * .38]); n_.append([(nn + s * .5 + Vector((0, 0, .4))).normalized(), (nn + Vector((0, 0, .3))).normalized(), (nn - s * .5 + Vector((0, 0, .4))).normalized()]); c.append([W] * 3); u.append([((x0 + k) / 4, (y0 + .02 + .96 * f) / 2) for k in (.02, .5, .98)]); q = q + (d * math.cos(e) + Vector((0, 0, math.sin(e)))) * L / rs; e -= (1.05 + .5 * R()) / rs * (1.6 * f + .5)
        J.petak(p, n_, c, u)
    return J


def glodokan(tk):
    J = Jala(); rg = random.Random(8); R = rg.random; h, r0 = 8.7, 1.4; J.batang([(0, 0, 0), (0, 0, 1.2), (0, 0, h * .8)], [.15, .12, .04], 7 if tk == 0 else 4); lap, kel = (13, 9) if tk == 0 else (6, 5)
    for j in range(lap):
        t = j / (lap - 1); z = .95 + (h - 1.5) * t; r = r0 * (1 - t) ** .55 * (.80 if t < .9 else .35) + .06
        for i in range(kel):
            a = (i + .5 * (j % 2)) / kel * 6.2832 + R() * .3; l = Vector((math.cos(a), math.sin(a), 0)); H = 1.5 if tk == 0 else 2.6; f = lambda q, l=l: (l + Vector((0, 0, .45))).normalized(); s0 = .85 + .3 * R(); g = lambda q, s0=s0: tuple(min(1, x * s0 * (.55 + .45 * min(1, (Vector((q.x, q.y, 0)).length / max(.2, r)))) * (.75 + .25 * t)) for x in (.66, .82, .72)); J.kartu(l * r + Vector((0, 0, z + .4)), l + Vector((0, 0, .35)), (0, 0, 1), 1.2 * (1 if tk == 0 else 1.5) * (.6 + .4 * (1 - t)), H, 'gantung', f, g, ruas=(1, 2) if tk == 0 else (1, 1), cermin=R() < .5)
    return J


def norfolk(tk):
    J = Jala(); rg = random.Random(5); R = rg.random; h = 26.5; J.batang([(0, 0, 0), (0, 0, 6), (0, 0, h * .97)], [.42, .30, .05], 8 if tk == 0 else 4); lap = 30 if tk == 0 else 13
    for j in range(lap):
        t = j / (lap - 1); z = 3.2 + (h - 4.0) * t; L = 2.75 * (1 - t) ** .75 + .35; kel = 6 if tk == 0 else 4
        for i in range(kel):
            a = i / kel * 6.2832 + j * .5; l = Vector((math.cos(a), math.sin(a), .22)); f = lambda q, l=l: (l * .6 + Vector((0, 0, .8))).normalized(); s0 = .8 + .3 * R(); g = lambda q, s0=s0: tuple(min(1, x * s0 * (.5 + .5 * min(1, Vector((q.x, q.y, 0)).length / L))) for x in (.72, .86, .80)); J.kartu(Vector((0, 0, z)), Vector((-l.x * .2, -l.y * .2, 1)), l, L * .75 * (1 if tk == 0 else 1.5), L, 'jarum', f, g, bengkok=-.05, ruas=(2, 2) if tk == 0 else (1, 1), pangkal=0)
    return J


SEMUA = [*JENIS, 'sawit', 'glodokan', 'norfolk']
UKUR = {**{k: (v[0], v[1], v[2]) for k, v in JENIS.items()}, 'sawit': (3.1, 11, 3.1), 'glodokan': (1.4, 8.7, 1.4), 'norfolk': (2.7, 26.5, 2.7)}


def susun():
    B = Berkas('pohon'); b = B.bahan(jenis='daun', dua=True, gambar='pohon_daun', potong=.42)
    for jn in SEMUA:
        U = np.array([UKUR[jn][0], UKUR[jn][2], UKUR[jn][1]], 'f4')  # x, y(Blender), z
        for tk, k in ((0, 1), (1, 0)):  # bentuk 1 = dekat, 0 = sedang
            J = rimbun(jn, tk) if jn in JENIS else {'sawit': sawit, 'glodokan': glodokan, 'norfolk': norfolk}[jn](tk)
            p, n, c, u = (np.concatenate(x) for x in (J.P, J.N, J.C, J.U)); t = np.concatenate(J.T); p = p / U; print(jn, tk, len(p), len(t), 'batas', p.min(0).round(2), p.max(0).round(2))
            n = n * U; n /= np.linalg.norm(n, axis=1, keepdims=True)  # dibalik lagi oleh skala di shader
            B.jala(f's_p-{jn}_{k}', p, n, np.c_[c, np.full(len(c), .22)], u, t, [(b, 0, t.size)], satuan=True)
    bj = B.bahan(jenis='daun', dua=True, gambar='pohon_jauh', potong=.40, hadap=True)
    for i, jn in enumerate(SEMUA):  # satu bidang yang menghadap kamera
        x0, y0 = i % 4, 1 - i // 4; T = 1.08; L = max(T * UKUR[jn][1] / 2, UKUR[jn][0] * 1.34) / UKUR[jn][0]
        B.jala(f's_p-{jn}_2', [(-L, 0, -.02), (L, 0, -.02), (L, 0, T - .02), (-L, 0, T - .02)], [(0, -1, 0)] * 4, [(1, 1, 1, .2)] * 4, [((x0 + a) / 4, (y0 + b_) / 2) for a, b_ in ((.004, .004), (.996, .004), (.996, .996), (.004, .996))], np.array([(0, 1, 2), (0, 2, 3)]), [(bj, 0, 6)], satuan=True)
    B.simpan(os.path.join(KERJA, 'pohon.rwb'))


def jauh():
    """Gambar pohon untuk jarak jauh: tiap pohon dirender dari depan dengan cahaya rata."""
    s = bersih(); B = Berkas.baca(os.path.join(KERJA, 'pohon.rwb')); dn = bahan('daun', (1, 1, 1), .8, gambar='pohon_daun', potong=.4, cat=True, dua=True)
    for i, jn in enumerate(SEMUA):
        o = ke_blender(B, f's_p-{jn}_1'); o.data.materials.clear(); o.data.materials.append(dn); H = UKUR[jn][1]; T = 1.08; L = max(T * H / 2, UKUR[jn][0] * 1.34); x0, y0 = i % 4, 1 - i // 4
        # satu sel = 1x1; kartu selebar 2L setinggi T*H
        o.scale = (UKUR[jn][0] / (2 * L), UKUR[jn][2] / (2 * L), 1 / T); o.location = (x0 + .5, 0, y0 + .02 / T)
    cahaya(s, .95, 1.3, (30, 0)); rekam(s, os.path.join(TEKSTUR, 'pohon_jauh.png'), 4, 2, (2, 1), 2048, 1024, 48, datar=False)


if __name__ == '__main__':
    for a in sys.argv[sys.argv.index('--') + 1:]: {'atlas': atlas, 'susun': susun, 'jauh': jauh}[a]()
