"""Baca dan tulis berkas .rwb (model game) dari Blender. Blender: z ke atas; Unity: (x, z, y)."""
import bpy, json, math, os, struct
import numpy as np

AKAR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL = os.path.join(AKAR, 'Assets', '_RWB', 'Model')
TEKSTUR = os.path.join(MODEL, 'tekstur')


def srgb(c):
    c = np.clip(np.asarray(c, dtype=np.float32), 0, 1)
    return np.where(c <= .0031308, c * 12.92, 1.055 * np.power(c, 1 / 2.4) - .055)


def linear(c):
    c = np.asarray(c, dtype=np.float32)
    return np.where(c <= .04045, c / 12.92, np.power((c + .055) / 1.055, 2.4))


def hexa(h):
    h = h.lstrip('#')
    h = ''.join(x * 2 for x in h) if len(h) == 3 else h
    return tuple(float(v) for v in linear([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]))


class Berkas:
    """Isi satu berkas .rwb: `d` = json, larik diambil dengan `ambil`, jala baru ditambah dengan `jala`/`dari_objek`."""

    def __init__(self, nama, sumbu='z'):
        self.d = {'nama': nama, 'sumbu': sumbu, 'bahan': [], 'jala': []}
        self.potong, self.n, self.kunci = [], 0, {}

    @staticmethod
    def baca(jalur):
        b = open(jalur, 'rb').read()
        n = struct.unpack('<I', b[:4])[0]
        s = Berkas('')
        s.d = json.loads(b[4:4 + n])
        s.potong = [b[4 + n + (4 - n % 4) % 4:]]
        s.n = len(s.potong[0])
        s.kunci = {json.dumps(x, sort_keys=True): i for i, x in enumerate(s.d['bahan'])}
        return s

    def ambil(self, o, n, t):
        if len(self.potong) > 1:
            self.potong = [b''.join(self.potong)]
        return np.frombuffer(self.potong[0], t, n, o)

    def tulis(self, a):
        b, o = np.ascontiguousarray(a).tobytes(), self.n
        b += b'\0' * (-len(b) % 4)
        self.potong.append(b)
        self.n += len(b)
        return o

    def bahan(self, **b):
        b.setdefault('dua', False)
        k = json.dumps(b, sort_keys=True)
        if k not in self.kunci:
            self.kunci[k] = len(self.d['bahan'])
            self.d['bahan'].append(b)
        return self.kunci[k]

    def jala(self, nama, p, n, c, u, tri, sub, ganti=True, **o):
        """p,n (Blender), c (0..1 sRGB + kehalusan), u, tri (sudah diurut per bahan), sub [(bahan, mulai, jumlah)]"""
        p, n = np.asarray(p, 'f4')[:, [0, 2, 1]], np.asarray(n, 'f4')[:, [0, 2, 1]]
        nn = np.zeros((len(p), 4), 'i1')
        nn[:, :3] = np.clip(np.round(n * 127), -127, 127)
        j = {'nama': nama, **{k: v for k, v in o.items() if k not in ('lm_uv',)}, 'nv': len(p), 'ni': int(tri.size),
             'sub': [int(x) for s in sub for x in s], 'p': self.tulis(p), 'n': self.tulis(nn),
             'c': self.tulis(np.clip(np.round(np.asarray(c) * 255), 0, 255).astype('u1')), 'u': self.tulis(np.asarray(u, 'f4')),
             'i': self.tulis(np.asarray(tri).reshape(-1, 3)[:, [0, 2, 1]].astype('u4'))}
        if o.get('lm_uv') is not None:
            j['l'] = self.tulis(np.asarray(o['lm_uv'], 'f4'))
        if ganti:
            self.d['jala'] = [x for x in self.d['jala'] if x['nama'] != nama]
        self.d['jala'].append(j)
        return j

    def dari_objek(self, nama, obs, uvlm=None, geser=(0, 0, 0), **o):
        """Gabung beberapa objek Blender (modifier diterapkan) menjadi satu jala. Bahan dibaca lewat `sifat`."""
        P, N, C, U, L, T, dg = [], [], [], [], [], {}, bpy.context.evaluated_depsgraph_get()
        mulai = 0
        for ob in obs:
            ev = ob.evaluated_get(dg)
            m = ev.to_mesh()
            m.calc_loop_triangles()
            nl, nt = len(m.loops), len(m.loop_triangles)
            if not nt:
                ev.to_mesh_clear()
                continue
            mw = np.array(ob.matrix_world, 'f4')
            co = np.empty(len(m.vertices) * 3, 'f4'); m.vertices.foreach_get('co', co)
            vi = np.empty(nl, 'i4'); m.loops.foreach_get('vertex_index', vi)
            no = np.empty(nl * 3, 'f4'); m.corner_normals.foreach_get('vector', no)
            tl = np.empty(nt * 3, 'i4'); m.loop_triangles.foreach_get('loops', tl)
            tm = np.empty(nt, 'i4'); m.loop_triangles.foreach_get('material_index', tm)
            p = (co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3])[vi] - np.array(geser, 'f4')
            im = np.linalg.inv(mw[:3, :3])
            n = no.reshape(-1, 3) @ im
            n = np.nan_to_num(n); q = np.linalg.norm(n, axis=1, keepdims=True); n = np.where(q > .01, n / np.maximum(q, 1e-9), (0, 0, 1))  # segitiga nol punya normal rusak
            tl = tl.reshape(-1, 3)
            if np.linalg.det(mw[:3, :3]) < 0:
                tl = tl[:, [0, 2, 1]]
            lm = np.zeros((nl, 2), 'f4')
            if uvlm and uvlm in m.uv_layers:
                m.uv_layers[uvlm].uv.foreach_get('vector', r := np.empty(nl * 2, 'f4')); lm = r.reshape(-1, 2)
            uv = np.zeros((nl, 2), 'f4')
            if 'UVMap' in m.uv_layers:
                m.uv_layers['UVMap'].uv.foreach_get('vector', r := np.empty(nl * 2, 'f4')); uv = r.reshape(-1, 2)
            wv = np.ones((nl, 4), 'f4')
            if 'warna' in m.color_attributes:
                a = m.color_attributes['warna']; q = np.empty(len(a.data) * 4, 'f4'); a.data.foreach_get('color', q)
                q = q.reshape(-1, 4); wv = q if a.domain == 'CORNER' else q[vi]
            c, u = np.zeros((nl, 4), 'f4'), uv.copy()
            mt_l = np.zeros(nl, 'i4'); mt_l[tl.ravel()] = np.repeat(tm, 3)
            for k in range(max(1, len(ob.material_slots))):
                mt = ob.material_slots[k].material if ob.material_slots else None
                s = sifat(mt); w = mt_l == k
                c[w, :3] = srgb(np.asarray(s['warna']) * wv[w, :3]); c[w, 3] = s['halus']
                if not s['bahan'].get('gambar') and not s.get('uv_asli'):
                    u[w] = (s['logam'], s['nyala'])
                T.setdefault(self.bahan(**s['bahan']), []).append(tl[tm == k] + mulai)
            P.append(p); N.append(n); C.append(c); U.append(u); L.append(lm); mulai += nl
            ev.to_mesh_clear()
        P, N, C, U, L = (np.concatenate(x) for x in (P, N, C, U, L))
        # simpul kembar disatukan
        q = np.concatenate([np.round(P * 4000), np.round(N * 90), np.round(C * 255), np.round(U * 4000), np.round(L * 16384)], 1).astype('i4')
        _, idx, balik = np.unique(np.ascontiguousarray(q).view(np.dtype((np.void, q.shape[1] * 4))).ravel(), return_index=True, return_inverse=True)
        balik = balik.ravel(); tri, sub, a = [], [], 0
        for b, t in T.items():
            t = balik[np.concatenate(t)]
            t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
            if len(t):
                sub.append((b, a, t.size)); a += t.size; tri.append(t)
        return self.jala(nama, P[idx], N[idx], C[idx], U[idx], np.concatenate(tri), sub, lm_uv=L[idx] if uvlm else None, **o)

    def simpan(self, jalur):
        # buang larik lama yang tak dipakai: salin ulang semua larik yang masih dirujuk
        for b in self.d['jala']:
            assert b['nv'] and b['ni'], b['nama']
        j = json.dumps(self.d, separators=(',', ':')).encode()
        with open(jalur, 'wb') as f:
            f.write(struct.pack('<I', len(j)) + j + b'\0' * ((4 - len(j) % 4) % 4))
            for b in self.potong:
                f.write(b)
        t = sum(x['ni'] for x in self.d['jala']) // 3
        print(f"RWB {os.path.basename(jalur)}: {len(self.d['jala'])} jala, {len(self.d['bahan'])} bahan, {t} segitiga, {os.path.getsize(jalur) / 1e6:.1f} MB", flush=True)


def sifat(m):
    """Bahan Blender -> sifat untuk game. Sifat tambahan disimpan sebagai properti bahan `rwb` (json)."""
    if m is None:
        return dict(warna=(.8, .8, .8), halus=.2, logam=0, nyala=0, bahan={'jenis': 'polos', 'dua': False})
    return json.loads(m['rwb']) if 'rwb' in m else dict(warna=tuple(m.diffuse_color[:3]), halus=1 - m.roughness, logam=m.metallic, nyala=0, bahan={'jenis': 'polos', 'dua': False})


_B = {}


def bahan(nama, warna='#cccccc', kasar=.7, logam=0, nyala=0, gambar=None, ulang=1.0, jenis=None, dua=False, bening=None, potong=0, nyala_gambar=0, cat=False):
    """Bahan Cycles sekaligus catatan untuk game. `gambar` = nama berkas di folder tekstur; `ulang` = meter per ulangan; cat = kali warna simpul `warna`."""
    if nama in _B:
        return _B[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    w = hexa(warna) if isinstance(warna, str) else tuple(warna)
    N, Lk = m.node_tree.nodes, m.node_tree.links
    b = N['Principled BSDF']
    b.inputs['Base Color'].default_value = (*w, 1); b.inputs['Roughness'].default_value = kasar; b.inputs['Metallic'].default_value = logam
    keluar = None
    if gambar:
        t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(TEKSTUR, gambar + '.png'), check_existing=True); keluar = t.outputs['Color']
        if potong:
            Lk.new(t.outputs['Alpha'], b.inputs['Alpha'])
    for tambah in ([w] if gambar else []) + (['warna'] if cat else []):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1
        A, Bq, H = x.inputs[6], x.inputs[7], x.outputs[2]
        if keluar: Lk.new(keluar, A)
        else: A.default_value = (*w, 1)
        if tambah == 'warna':
            a = N.new('ShaderNodeVertexColor'); a.layer_name = 'warna'; Lk.new(a.outputs['Color'], Bq)
        else: Bq.default_value = (*w, 1)
        keluar = H
    if keluar: Lk.new(keluar, b.inputs['Base Color'])
    if nyala or nyala_gambar:
        if keluar: Lk.new(keluar, b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value = (*w, 1)
        b.inputs['Emission Strength'].default_value = nyala or nyala_gambar
    if bening is not None:
        b.inputs['Alpha'].default_value = bening
    m.diffuse_color = (*w, 1); m.roughness = kasar; m.metallic = logam; m.use_backface_culling = not dua
    bh = {'jenis': jenis or ('bening' if bening is not None else 'tekstur' if gambar else 'polos'), 'dua': dua}
    if gambar: bh['gambar'] = gambar
    if potong: bh['potong'] = potong
    if nyala_gambar: bh['nyala'] = nyala_gambar
    if bening is not None: bh['warna'] = [*w, bening]
    m['rwb'] = json.dumps(dict(warna=w, halus=1 - kasar, logam=logam, nyala=nyala, bahan=bh)); m['ulang'] = ulang
    _B[nama] = m
    return m


def bersih():
    bpy.ops.wm.read_factory_settings(use_empty=True); _B.clear()
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.world = bpy.data.worlds.new('Dunia'); s.world.use_nodes = True
    return s


def ke_blender(s, nama):
    """Jala .rwb -> objek Blender (untuk diolah atau dilihat)."""
    j = next(x for x in s.d['jala'] if x['nama'] == nama)
    p = s.ambil(j['p'], j['nv'] * 3, 'f4').reshape(-1, 3)[:, [0, 2, 1]]
    t = s.ambil(j['i'], j['ni'], 'u4').reshape(-1, 3)[:, [0, 2, 1]]
    m = bpy.data.meshes.new(nama); m.from_pydata(p.tolist(), [], t.tolist()); m.polygons.foreach_set('use_smooth', [True] * len(t))
    c = s.ambil(j['c'], j['nv'] * 4, 'u1').reshape(-1, 4) / 255.
    w = m.color_attributes.new('warna', 'FLOAT_COLOR', 'POINT'); q = np.ones((j['nv'], 4), 'f4'); q[:, :3] = linear(c[:, :3]); w.data.foreach_set('color', q.ravel())
    u = m.uv_layers.new(name='UVMap'); uv = s.ambil(j['u'], j['nv'] * 2, 'f4').reshape(-1, 2); u.uv.foreach_set('vector', uv[t.ravel()].ravel())
    n = s.ambil(j['n'], j['nv'] * 4, 'i1').reshape(-1, 4)[:, [0, 2, 1]] / 127.
    m.normals_split_custom_set_from_vertices(n.tolist())
    for k in range(0, len(j['sub']), 3):
        b = s.d['bahan'][j['sub'][k]]; mt = bpy.data.materials.new(f"{nama}_{k // 3}"); hal = float(c[:, 3].mean())
        mt['rwb'] = json.dumps(dict(warna=(1, 1, 1), halus=hal, logam=0, nyala=0, bahan=b, uv_asli=True)); m.materials.append(mt)
        a, z = j['sub'][k + 1] // 3, j['sub'][k + 2] // 3
        for i in range(a, a + z): m.polygons[i].material_index = k // 3
    o = bpy.data.objects.new(nama, m); bpy.context.scene.collection.objects.link(o)
    return o
