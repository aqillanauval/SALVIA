"""Perkakas menyusun ruangan di Blender: bentuk dasar bertepi tumpul, tekstur, lampu, bake cahaya Cycles, dan ekspor .rwb."""
from rwb import *
from mathutils import Vector, Matrix, noise
import bmesh, random
PI = math.pi
KERJA = os.path.join(AKAR, 'Alat', 'blender', 'kerja')


def Rm(rz=0, rx=0, ry=0):
    return np.array(Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(rx, 3, 'X') @ Matrix.Rotation(ry, 3, 'Y'), 'f4')


class Ruang:
    """Kumpulan bentuk. Tiap bentuk = (titik, muka, bahan). `dorong` menggeser dan memutar semua yang dibuat di dalamnya."""

    def __init__(s, nama):
        s.nama, s.B, s.T = nama, [], [(np.eye(3, dtype='f4'), np.zeros(3, 'f4'))]
        s.kotak_, s.lampu_, s.tempat, s.lapis, s.pusat = [], [], [], 'diam', {}

    def dorong(s, p=(0, 0, 0), rz=0):
        s_ = s
        class D:
            def __enter__(d): R, t = s_.T[-1]; s_.T.append((R @ Rm(rz), R @ np.array(p, 'f4') + t)); return s_
            def __exit__(d, *a): s_.T.pop()
        return D()

    def di(s, p):
        R, t = s.T[-1]; return R @ np.array(p, 'f4') + t

    def putar_z(s):
        R, _ = s.T[-1]; return math.atan2(R[1, 0], R[0, 0])

    def tambah(s, P, F, m, uv=None, halus=True, lapis=None):
        R, t = s.T[-1]; P = np.asarray(P, 'f4') @ R.T + t; s.B.append((P, F, m, uv, halus, lapis or ('alam' if m.name in ('rumput', 'paving') else s.lapis)))  # hamparan luar tidak ikut peta cahaya

    # ---- bentuk dasar ----
    def kotak(s, c, u, m, b=None, rz=0, rx=0, ry=0, pepat=False, padat=False, buang='', uv=None):
        """Kotak berpusat c berukuran u. b = lebar tepi tumpul. buang = sisi yang tak perlu, mis. '-z' untuk dasar. padat = penabrak."""
        h = np.array(u, 'f4') / 2; b = min(.012, min(h) * .45) if b is None else min(b, min(h) * .98); R = Rm(rz, rx, ry); sis = ['-x', '+x', '-y', '+y', '-z', '+z']; bg = buang.split(',')
        if b <= .0015:
            P = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], 'f4') * h; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; F = [f for f, n in zip(F, sis) if n not in bg]
        else:
            P, F, ix = [], [], {}
            for a in range(3):
                for t in (-1, 1):
                    for i in (-1, 1):
                        for j in (-1, 1):
                            v = [0, 0, 0]; v[a] = t * h[a]; v[(a + 1) % 3] = i * (h[(a + 1) % 3] - b); v[(a + 2) % 3] = j * (h[(a + 2) % 3] - b); ix[a, t, i, j] = len(P); P.append(v)
            def V(sg, a):  # titik di sisi a pada pojok bertanda sg
                return ix[a, sg[a], sg[(a + 1) % 3], sg[(a + 2) % 3]]
            for a in range(3):
                for t in (-1, 1):
                    if ('-+'[t > 0] + 'xyz'[a]) in bg: continue
                    q = [ix[a, t, i, j] for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F.append(tuple(q if t > 0 else q[::-1]))
            for a in range(3):  # tepi sejajar sumbu a
                p, q = (a + 1) % 3, (a + 2) % 3
                for i in (-1, 1):
                    for j in (-1, 1):
                        g = [0, 0, 0]; g[p], g[q] = i, j; x, y = g[:], g[:]; x[a], y[a] = -1, 1; f = (V(x, p), V(y, p), V(y, q), V(x, q)); F.append(f if i * j < 0 else f[::-1])
            for x in (-1, 1):
                for y in (-1, 1):
                    for z in (-1, 1): f = (V((x, y, z), 0), V((x, y, z), 1), V((x, y, z), 2)); F.append(f if x * y * z > 0 else f[::-1])
            P = np.array(P, 'f4')
        s.tambah(P @ R.T + np.array(c, 'f4'), F, m, uv)
        if padat: s.tabrak(c, u, rz, rx)

    def tabrak(s, c, u, rz=0, rx=0, t=''):
        c = s.di(c); s.kotak_.append({'c': [round(float(c[0]), 3), round(float(c[2]), 3), round(float(c[1]), 3)], 's': [round(float(u[0]), 3), round(float(u[2]), 3), round(float(u[1]), 3)], 'r': -(rz + s.putar_z()), 'm': -rx, 't': t})

    def titik(s, n, p, a=0, l=0):
        """Titik bernama untuk permainan. a = arah hadap dalam derajat Unity (0 = +y denah)."""
        p = s.di(p); s.tempat.append({'n': n, 'x': round(float(p[0]), 3), 'y': round(float(p[1]), 3), 'h': round(float(p[2]), 3), 'a': a, 'l': l})

    def kisi(s, G, m, tutup=False, uv=None, halus=True, balik=False):
        """Permukaan dari larik titik [baris][kolom]."""
        G = np.asarray(G, 'f4'); a, b = G.shape[:2]; F = []
        for i in range(a - 1):
            for j in range(b if tutup else b - 1):
                k = (j + 1) % b; f = (i * b + j, i * b + k, (i + 1) * b + k, (i + 1) * b + j); F.append(f[::-1] if balik else f)
        s.tambah(G.reshape(-1, 3), F, m, uv, halus)

    def putar(s, prof, c, m, n=20, rx=0, rz=0, ry=0):
        """Benda bubut dari profil [(jari-jari, tinggi)…] bawah ke atas."""
        R = Rm(rz, rx, ry); G = np.array([[(r * math.cos(k / n * 2 * PI), r * math.sin(k / n * 2 * PI), z) for k in range(n)] for r, z in prof], 'f4') @ R.T + np.array(c, 'f4'); P = G.reshape(-1, 3); F = []
        for i in range(len(prof) - 1):
            for j in range(n): k = (j + 1) % n; F.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
        if prof[0][0] > .002: F.append(tuple(range(n))[::-1])
        if prof[-1][0] > .002: F.append(tuple((len(prof) - 1) * n + k for k in range(n)))
        s.tambah(P, F, m)

    def tiang(s, c, r, t, m, n=16, r2=None, b=.006, padat=False, rx=0, rz=0, ry=0):
        r2 = r if r2 is None else r2; b = min(b, r * .5, t * .3); s.putar([(r - b, 0), (r, b), (r2, t - b), (r2 - b, t)], c, m, n, rx, rz, ry)
        if padat: s.tabrak((c[0], c[1], c[2] + t / 2), (r * 1.75, r * 1.75, t))

    def pipa(s, T, r, m, n=8, tutup=False):
        T = [Vector(t) for t in T]; N = len(T); G, ref = [], None
        for i, p in enumerate(T):
            d = (T[(i + 1) % N if tutup else min(i + 1, N - 1)] - T[(i - 1) % N if tutup else max(0, i - 1)]).normalized(); ref = ref or (Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))); x = d.cross(ref).normalized(); y = x.cross(d); G.append([p + (x * math.cos(k / n * 2 * PI) + y * math.sin(k / n * 2 * PI)) * r for k in range(n)])
        if tutup: G.append(G[0])
        P = np.array(G, 'f4'); s.kisi(P, m, True, balik=True)

    def prisma(s, poli, z0, z1, m, b=0, sumbu='z', c=(0, 0, 0), rz=0):
        """Ekstrusi poligon berurutan berlawanan jarum jam."""
        n = len(poli); P = [(x, y, z0) for x, y in poli] + [(x, y, z1) for x, y in poli]; F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]; P = np.array(P, 'f4')
        if sumbu == 'y': P = np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)  # poligon tegak (x, z)
        if sumbu == 'x': P = np.stack([P[:, 2], P[:, 0], P[:, 1]], 1)  # poligon (y, z)
        s.tambah(P @ Rm(rz).T + np.array(c, 'f4'), F, m)

    def bidang(s, c, l, t, m, rz=0, rx=PI / 2, uv=((0, 0), (1, 0), (1, 1), (0, 1)), lengkung=None):
        """Lembar tegak menghadap -y (rx=90 derajat) dengan gambar penuh."""
        P = np.array([(-l / 2, -t / 2, 0), (l / 2, -t / 2, 0), (l / 2, t / 2, 0), (-l / 2, t / 2, 0)], 'f4') @ Rm(rz, rx).T + np.array(c, 'f4'); s.tambah(P, [(0, 1, 2, 3)], m, [uv])

    def bola(s, c, r, m, n=14, k=8):
        r = (r, r, r) if np.isscalar(r) else r; s.putar([(max(.001, math.sin(i / k * PI)) , -math.cos(i / k * PI)) for i in range(k + 1)], (0, 0, 0), m, n); P, F, *q = s.B.pop(); R, t = s.T[-1]; P = (P - t) @ R; s.tambah(P * np.array(r, 'f4') + np.array(c, 'f4'), F, m)

    def bantal(s, c, u, m, rz=0, rx=0, e=.32, n=12, k=8):
        """Kotak membulat (jok, bantal)."""
        f = lambda v, p: math.copysign(abs(v) ** p, v); G = [[(f(math.cos(a), e) * f(math.cos(t), e), f(math.sin(a), e) * f(math.cos(t), e), f(math.sin(t), e)) for a in (j / n * 2 * PI + PI / n for j in range(n))] for t in (-PI / 2 + i / k * PI for i in range(k + 1))]
        s.kisi(np.array(G, 'f4') * np.array(u, 'f4') / 2 @ Rm(rz, rx).T + np.array(c, 'f4'), m, True)

    def teks(s, isi, c, tinggi, m, tebal=.02, rz=0, rx=PI / 2, huruf='arialbd.ttf', tengah=True):
        k = bpy.data.curves.new('t', 'FONT'); k.body = isi; k.size = 1; k.extrude = tebal / tinggi / 2; k.resolution_u = 3; k.align_x = 'CENTER' if tengah else 'LEFT'; j = 'C:/Windows/Fonts/' + huruf; k.font = bpy.data.fonts.load(j, check_existing=True); o = bpy.data.objects.new('t', k); bpy.context.scene.collection.objects.link(o)
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); P = np.array([v.co for v in me.vertices], 'f4') * tinggi * 1.39; F = [tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); s.tambah(P @ Rm(rz, rx).T + np.array(c, 'f4'), F, m, halus=False)

    def lampu(s, jenis, p, k, warna=(1, .93, .82), arah=(0, 0, -1), u=.3, sudut=100, uy=None):
        """Lampu Cycles untuk bake. bidang: watt; sorot: watt."""
        l = bpy.data.lights.new('l', {'bidang': 'AREA', 'sorot': 'SPOT', 'titik': 'POINT'}[jenis]); l.energy = k; l.color = warna
        if jenis == 'bidang': l.shape = 'RECTANGLE'; l.size = u; l.size_y = uy or u
        elif jenis == 'sorot': l.spot_size = math.radians(sudut); l.spot_blend = .6; l.shadow_soft_size = u * .3
        else: l.shadow_soft_size = u
        o = bpy.data.objects.new('l', l); R, _ = s.T[-1]; d = Vector(R @ np.array(arah, 'f4')); o.location = s.di(p); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); s.lampu_.append(o); bpy.context.scene.collection.objects.link(o)

    # ---- hasil ----
    def objek(s, lapis='diam'):
        bh, mi, P, F, U, H, n = {}, [], [], [], [], [], 0
        for p, f, m, uv, halus, l in s.B:
            if l != lapis: continue
            k = bh.setdefault(m.name, len(bh)); P.append(p)
            for i, q in enumerate(f):
                F.append(tuple(int(x) + n for x in q)); mi.append(k); H.append(halus)
                if uv is not None: U += list(uv[i % len(uv)])
                else:  # proyeksi kotak dalam meter
                    a, b_, c = p[q[0]], p[q[1]], p[q[2]]; nn = np.cross(b_ - a, c - a); ax = int(np.argmax(np.abs(nn))); ul = m['ulang']; U += [((p[x][1] if ax == 0 else p[x][0]) / ul, (p[x][1] if ax == 2 else p[x][2]) / ul) for x in q]
            n += len(p)
        if not n: return None
        me = bpy.data.meshes.new(s.nama + '_' + lapis); me.from_pydata(np.concatenate(P).tolist(), [], F); me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', H); u = me.uv_layers.new(name='UVMap'); u.uv.foreach_set('vector', np.array(U, 'f4').ravel())
        for k in bh: me.materials.append(bpy.data.materials[k])
        me.set_sharp_from_angle(angle=math.radians(50)); o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o); w = o.modifiers.new('n', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 60
        return o


def langit(warna=(.55, .75, 1), kuat=1.2, matahari=3.2, arah=(.35, .9, -.62)):
    w = bpy.context.scene.world.node_tree.nodes['Background']; w.inputs[0].default_value = (*warna, 1); w.inputs[1].default_value = kuat
    l = bpy.data.lights.new('matahari', 'SUN'); l.energy = matahari; l.angle = .02; l.color = (1, .93, .80); o = bpy.data.objects.new('matahari', l); o.rotation_euler = Vector(arah).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)


def buang_tersembunyi(R, O, jarak=1.1):
    """Menghapus muka yang tidak terlihat dari tempat mana pun yang bisa dicapai kamera: bawah lantai, atas plafon, balik dinding, dasar perabot.
    Titik kamera dicari dengan menjalar dari semua `tempat`; di luar ruangan dibatasi 3 m dari tanah."""
    from mathutils.bvhtree import BVHTree; from mathutils.kdtree import KDTree
    V, F, n = [], [], 0; tembus = lambda m: m.name.startswith('kaca')
    for o in O:
        me = o.data; v = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', v); V += v.reshape(-1, 3).tolist(); F += [tuple(i + n for i in p.vertices) for p in me.polygons if not tembus(me.materials[p.material_index])]; n += len(me.vertices)
    bvh = BVHTree.FromPolygons(V, F); T = [(t['x'], t['y'], t['h'] + 1.3) for t in R.tempat]; lo = np.min(T, 0) - (9, 9, 1.0); hi = np.max(T, 0) + (9, 9, 7); tanah = min(t['h'] for t in R.tempat) + 3.2
    bisa = lambda a, b: bvh.ray_cast(a, b - a, (b - a).length)[0] is None
    antre = [tuple(int(round(q)) for q in (np.array(t) - lo) / jarak) for t in T]; titik = lambda c: Vector([float(lo[k]) + c[k] * jarak for k in range(3)]); ada = set(antre)
    while antre:
        c = antre.pop(); a = titik(c)
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            e = (c[0] + d[0], c[1] + d[1], c[2] + d[2]); b = titik(e)
            if e in ada or any(b[k] < lo[k] or b[k] > hi[k] for k in range(3)) or not bisa(a, b) or b.z > tanah and bvh.ray_cast(b, Vector((0, 0, 1)), 40)[0] is None: continue
            ada.add(e); antre.append(e)
    kd = KDTree(len(ada)); [kd.insert(titik(c), i) for i, c in enumerate(ada)]; kd.balance(); acak = random.Random(1); total = hilang = 0
    for o in O:
        me = o.data; me.calc_loop_triangles(); buang = []; tri = {}; dua = [json.loads(m.get('rwb', '{}')).get('bahan', {}).get('dua') for m in me.materials]
        for t in me.loop_triangles: tri.setdefault(t.polygon_index, []).append(t.vertices[:])
        for p in me.polygons:
            c, N = p.center, p.normal; w = [me.vertices[i].co for i in p.vertices]
            if p.area < .3: S = [c] + [v.lerp(c, .12) for v in w[:: max(1, len(w) // 2)]]
            else:
                S = [c]
                for _ in range(min(70, int(p.area * 1.5) + 5)): a, b, d = (me.vertices[i].co for i in acak.choice(tri[p.index])); u, k = acak.random(), acak.random(); u, k = (1 - u, 1 - k) if u + k > 1 else (u, k); S.append(a + (b - a) * u + (d - a) * k)
            def lihat():
                for sisi in ((1, -1) if dua[p.material_index] else (1,)):
                    for q in S:
                        z = q + N * (.004 * sisi)
                        for m, n in ((1.4, 16), (4.5, 12)):
                            for t, _, _ in kd.find_n(q + N * (m * sisi), n):
                                if (t - q).dot(N) * sisi > .03 and bisa(z, t): return True
                return False
            if not lihat(): buang.append(p.index)
        b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in buang], context='FACES'); total += len(me.polygons); hilang += len(buang); b.to_mesh(me); b.free()
    print(f'titik pandang {len(ada)}, muka dibuang {hilang} dari {total}', flush=True)


def uv_cahaya(o, ukuran):
    """UV kedua untuk peta cahaya; mencetak kerapatan titik cahaya per meter."""
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier='n'); me = o.data; me.uv_layers.new(name='LM'); me.uv_layers.active = me.uv_layers['LM']
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0, area_weight=0, correct_aspect=True, scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=1.6 / ukuran, rotate=True, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
    u = np.empty(len(me.loops) * 2, 'f4'); me.uv_layers['LM'].uv.foreach_get('vector', u); u = u.reshape(-1, 2); me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, 'i4'); me.loop_triangles.foreach_get('loops', t); q = u[t.reshape(-1, 3)]; d1, d2 = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]; lu = np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]).sum() / 2; L = sum(p.area for p in me.polygons); print(f'uv {o.name}: terisi {lu:.2f}, luas {L:.0f} m2, {math.sqrt(lu / L) * ukuran:.1f} titik per meter', flush=True)


def panggang(o, nama, ukuran=2048, contoh=96, kuat=1.0):
    """Bake cahaya (tanpa warna bahan) ke tekstur HDR memakai UV kedua."""
    s = bpy.context.scene; uv_cahaya(o, ukuran); me = o.data
    g = bpy.data.images.new('lm_' + nama, ukuran, ukuran, float_buffer=True, alpha=False)
    for m in me.materials:
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = g; m.node_tree.nodes.active = t; uvn = m.node_tree.nodes.new('ShaderNodeUVMap'); uvn.uv_map = 'UVMap'
        for n in m.node_tree.nodes:  # gambar bahan tetap memakai UVMap
            if n.type == 'TEX_IMAGE' and n is not t: m.node_tree.links.new(uvn.outputs[0], n.inputs[0])
    c = s.cycles; c.samples = contoh; c.use_denoising = False; c.max_bounces = 5; c.diffuse_bounces = 4; c.glossy_bounces = 1; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; s.render.bake.margin = 6; s.render.bake.use_pass_direct = s.render.bake.use_pass_indirect = True; s.render.bake.use_pass_color = False
    bpy.ops.object.bake(type='DIFFUSE'); a = np.empty(ukuran * ukuran * 4, 'f4'); g.pixels.foreach_get(a); bpy.data.images.remove(g)
    a = haluskan(bersihkan(isi_kosong(a.reshape(ukuran, ukuran, 4)[:, :, :3]))) * kuat; j = os.path.join(MODEL, 'cahaya'); os.makedirs(j, exist_ok=True); simpan_exr(a, os.path.join(j, nama + '.exr')); print(f'cahaya {nama}: rata {a.mean():.3f}, p99 {np.percentile(a, 99):.2f}', flush=True)


def haluskan(a, r=3, beda=.32, ulang=2):
    """Meratakan bintik yang dilewatkan OIDN: rata-rata tetangga yang terangnya mirip, hanya di daerah berbintik, jadi tepi bayangan tetap tajam."""
    a = a.astype('f4')
    def geser(x, dy, dx): return np.roll(x, (dy, dx), (0, 1))
    def kabur(x):
        for s in (1, 2, 4): x = (x + geser(x, s, 0) + geser(x, -s, 0) + geser(x, 0, s) + geser(x, 0, -s)) / 5
        return x
    def bintik(L, awal, lebar): return np.clip((kabur(np.minimum(np.abs(L * 4 - geser(L, 1, 0) - geser(L, -1, 0) - geser(L, 0, 1) - geser(L, 0, -1)) / 4 / (L + .02), .25)) - awal) / lebar, 0, 1)
    for _ in range(ulang):  # titik gelap atau terang yang menyendiri: median 3x3
        m = bintik(a.mean(2), .03, .03)
        for k in range(3): c = a[:, :, k]; a[:, :, k] = c + (np.median(np.stack([geser(c, y, x) for y in (-1, 0, 1) for x in (-1, 0, 1)]), 0) - c) * m
    for _ in range(ulang):
        L = a.mean(2); m = bintik(L, .012, .02)
        A, W, b = a.copy(), np.ones_like(L), beda * L + .01
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dy or dx: w = (np.abs(geser(L, dy, dx) - L) < b).astype('f4'); W += w; A += geser(a, dy, dx) * w[..., None]
        a = a + (A / W[..., None] - a) * m[..., None]
    return a


def simpan_exr(a, berkas):
    h, w = a.shape[:2]; g = bpy.data.images.new('simpan', w, h, float_buffer=True, alpha=False); g.pixels.foreach_set(np.dstack([a, np.ones((h, w), 'f4')]).astype('f4').ravel())
    s = bpy.context.scene; f = s.render.image_settings; s.view_settings.view_transform = 'Raw'; f.file_format = 'OPEN_EXR'; f.color_mode = 'RGB'; f.color_depth = '16'; g.save_render(berkas, scene=s); bpy.data.images.remove(g)


def baca_gambar(berkas):
    g = bpy.data.images.load(berkas, check_existing=False); w, h = g.size; a = np.empty(w * h * 4, 'f4'); g.pixels.foreach_get(a); bpy.data.images.remove(g); return a.reshape(h, w, 4)[:, :, :3]


def isi_kosong(a):
    """Titik tanpa cahaya (di luar bidang, atau bidang yang lebih kecil dari satu titik) mengambil nilai tetangga terdekat."""
    def turun(a, w):
        h2 = a.shape[0] // 2; A = (a * w[..., None]).reshape(h2, 2, h2, 2, 3).sum((1, 3)); W = w.reshape(h2, 2, h2, 2).sum((1, 3)); return A / np.maximum(W, 1e-9)[..., None], (W > 0).astype('f4')
    P = [(a, (a.sum(2) > 1e-5).astype('f4'))]
    while P[-1][0].shape[0] % 2 == 0: P.append(turun(*P[-1]))
    x, w = P[-1]; b = np.where(w[..., None] > 0, x, (x * w[..., None]).sum((0, 1)) / max(1, w.sum()))
    for x, w in P[-2::-1]: b = np.where(w[..., None] > 0, x, b.repeat(2, 0).repeat(2, 1))
    return b.astype('f4')


def bersihkan(a):
    """Penghilang bintik OIDN lewat kompositor."""
    lama = bpy.context.window.scene if bpy.context.window else bpy.context.scene; t = os.path.join(KERJA, 'oidn_masuk.exr'); k = os.path.join(KERJA, 'oidn_keluar.exr'); simpan_exr(np.log1p(a * 4), t); s = bpy.data.scenes.new('oidn'); h, w = a.shape[:2]; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.engine = 'BLENDER_WORKBENCH'; s.view_settings.view_transform = 'Raw'
    c = bpy.data.objects.new('kam', bpy.data.cameras.new('kam')); s.collection.objects.link(c); s.camera = c; n = bpy.data.node_groups.new('oidn', 'CompositorNodeTree'); n.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); s.compositing_node_group = n; g = n.nodes.new('CompositorNodeImage'); g.image = bpy.data.images.load(t, check_existing=False); d = n.nodes.new('CompositorNodeDenoise'); o = n.nodes.new('NodeGroupOutput')
    n.links.new(g.outputs[0], d.inputs[0]); n.links.new(d.outputs[0], o.inputs[0]); r.use_compositing = True; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '16'; r.filepath = k; bpy.ops.render.render(write_still=True, scene=s.name); b = baca_gambar(k); bpy.data.scenes.remove(s); return np.maximum(np.expm1(b) / 4, 0)


def ekspor(R, peta, lain=(), contoh=96, kuat=1.0, data=None):
    """peta = {lapis: ukuran peta cahaya}; lain = lapis tanpa peta cahaya (benda yang bisa dipindah)."""
    B = Berkas(R.nama); lain = (*lain, 'alam'); O = {l: R.objek(l) for l in [*peta, *lain]}; peta and buang_tersembunyi(R, [O[l] for l in peta])
    for l, u in peta.items():
        o = O[l]; n = f'{R.nama}_{l}'; print(n, len(o.data.polygons), 'muka', flush=True); panggang(o, n, u, contoh, kuat); B.dari_objek(n, [o], uvlm='LM', peta=n, tanpaBayang=True)
    for l in lain: O[l] and B.dari_objek(l, [O[l]], geser=R.pusat.get(l, (0, 0, 0)), letak=[float(R.pusat.get(l, (0, 0, 0))[k]) for k in (0, 2, 1)])
    B.d['kotak'] = R.kotak_; B.d['tempat'] = R.tempat; B.d.update(data or {}); B.simpan(os.path.join(MODEL, R.nama + '.rwb')); simpan_blend(R.nama)


def ganti(R, lapis):
    """Ganti beberapa lapis tanpa peta cahaya di berkas yang sudah ada, tanpa memanggang ulang cahayanya."""
    j = os.path.join(MODEL, R.nama + '.rwb'); B = Berkas.baca(j)
    for l in lapis: assert any(x['nama'] == l for x in B.d['jala']), l; c = R.pusat.get(l, (0, 0, 0)); B.dari_objek(l, [R.objek(l)], geser=c, letak=[float(c[k]) for k in (0, 2, 1)])
    B.simpan(j)


def simpan_blend(nama):
    j = os.path.join(AKAR, 'SumberBlender'); os.makedirs(j, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(j, nama + '.blend'), compress=True)


def intip(nama, dari, ke, fov=62, lebar=960, contoh=24):
    """Gambar cepat untuk memeriksa susunan ruangan."""
    s = bpy.context.scene; c = bpy.data.cameras.new('i'); c.angle = math.radians(fov); c.clip_start = .05; k = bpy.data.objects.new('i', c); s.collection.objects.link(k); k.location = dari; k.rotation_euler = (Vector(ke) - Vector(dari)).to_track_quat('-Z', 'Y').to_euler(); s.camera = k
    r = s.render; r.resolution_x, r.resolution_y = lebar, lebar * 9 // 16; s.cycles.samples = contoh; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; s.view_settings.view_transform = 'AgX'; r.image_settings.file_format = 'JPEG'; r.filepath = os.path.join(KERJA, nama + '.jpg'); bpy.ops.render.render(write_still=True); print('intip', nama, flush=True)
