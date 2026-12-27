"""Foto tim untuk halaman Tentang: latar putihnya dibuat tembus pandang, orangnya tidak diubah.
bl.sh foto_tim.py lembar.jpg a.png b.png c.png  → Assets/_RWB/Gambar/tim0.png … tim2.png
Warna diambil dari lembar yang lebih tajam; batas orangnya dari PNG yang sudah tembus pandang."""
import bpy, sys, os, numpy as np
A = sys.argv[sys.argv.index('--') + 1:]; KE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Assets', '_RWB', 'Gambar')
KOTAK = [(0, 0, 614, 737), (684, 0, 1218, 737), (1311, 0, 1895, 737)]  # letak tiap foto di lembar: x0, y0, x1, y1


def buka(f):
    g = bpy.data.images.load(os.path.abspath(f)); w, h = g.size; q = np.empty(w * h * 4, 'f4'); g.pixels.foreach_get(q); return q.reshape(h, w, 4)[::-1].copy()  # baris pertama = atas


def ambil(a, y, x):  # contoh dwilinear; di luar gambar = 0
    a = np.pad(a, 1); y = np.clip(y + 1, 0, a.shape[0] - 1.001); x = np.clip(x + 1, 0, a.shape[1] - 1.001); i, j = y.astype(int), x.astype(int); v, u = y - i, x - j
    return (a[i, j] * (1 - v) + a[i + 1, j] * v) * (1 - u) + (a[i, j + 1] * (1 - v) + a[i + 1, j + 1] * v) * u


L = buka(A[0])[..., :3]
for n, f in enumerate(A[1:]):
    x0, y0, x1, y1 = KOTAK[n]; C = L[y0:y1, x0:x1]; a = buka(f)[..., 3]; isi = (C.min(-1) < .9).astype('f4'); h, w = isi.shape
    bi, ba = np.argwhere(isi > .5), np.argwhere(a > .5); s = (np.ptp(bi[:, 0]) + 1) / (np.ptp(ba[:, 0]) + 1); dy = bi[:, 0].min() - ba[:, 0].min() * s; dx = bi[:, 1].mean() - ba[:, 1].mean() * s; e = 9
    for lebar, langkah, jarang in ((24, 6, 6), (6, 2, 4), (2, .5, 3)):  # kasar ke halus; sisi foto di lembar boleh terpotong
        Y, X = np.mgrid[0:h:jarang, 0:w:jarang]; q = np.arange(-lebar, lebar + .1, langkah); e, s, dx, dy = min((np.abs(ambil(a, (Y - dy - v) / k, (X - dx - u) / k) - isi[::jarang, ::jarang]).mean(), k, dx + u, dy + v) for k in s * (1 + np.array([-1, -.5, 0, .5, 1]) * lebar / 1600) for u in q for v in q)
    Y, X = np.mgrid[0:h, 0:w]; m = ambil(a, (Y - dy) / s, (X - dx) / s); m = np.clip((m - .42) / .56, 0, 1); m = np.where(m < .995, m * np.clip((1 - C.min(-1)) / .16, 0, 1), m)
    W = np.clip((C - (1 - m[..., None])) / np.maximum(m[..., None], .05), 0, 1); q = np.dstack([W, m]).astype('f4'); q[-2:, :, 3] = q[-3, :, 3]; q[:, [0, -1], 3] = 0; print(n, 'beda', round(float(e), 4), 'skala', round(float(s), 3), q.shape, flush=True)
    g = bpy.data.images.new(f'tim{n}', w, h, alpha=True); g.alpha_mode = 'STRAIGHT'; g.pixels.foreach_set(q[::-1].ravel()); g.filepath_raw = os.path.join(KE, f'tim{n}.png'); g.file_format = 'PNG'; g.save()
