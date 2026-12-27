"""Tekstur ruang dalam yang bisa diulang tanpa sambungan. Warnanya netral; warna akhir dikalikan dari bahan."""
from rwb import *
N = 1024
rg = np.random.default_rng(5)


def derau(sk, p=1.8, ax=1, ay=1):
    """Derau berulang dari spektrum; ax, ay memipihkan arah serat."""
    f = np.fft.fftfreq(N) * N; k = np.sqrt((f[None] * ax) ** 2 + (f[:, None] * ay) ** 2); a = np.where(k < sk, 0, 1 / np.maximum(k, 1) ** p); r = np.fft.ifft2(np.fft.fft2(rg.standard_normal((N, N))) * a).real; return (r - r.mean()) / r.std()


def ubin(n, nat, acak=.03, tepi=.012):
    y, x = np.mgrid[0:N, 0:N] / N * n; d = np.minimum(np.minimum(x % 1, 1 - x % 1), np.minimum(y % 1, 1 - y % 1)); a = rg.uniform(-acak, acak, (n, n))[(y.astype(int)) % n, (x.astype(int)) % n]
    t = np.clip((d - tepi * .5) / (tepi * .5), 0, 1); return a, t, nat


def simpan(nama, a, warna=(1, 1, 1)):
    a = np.clip(a, 0, 1)[..., None] * np.array(warna) if a.ndim == 2 else np.clip(a, 0, 1); g = bpy.data.images.new(nama, N, N, alpha=False); g.pixels.foreach_set(np.dstack([a, np.ones((N, N))]).astype('f4').ravel()); g.filepath_raw = os.path.join(TEKSTUR, nama + '.png'); g.file_format = 'PNG'; g.save(); print(nama, round(float(a.mean()), 3), flush=True)


a, t, _ = ubin(4, 0); simpan('d_keramik', (.90 + a + derau(2, 1.6) * .012) * t + .66 * (1 - t))
a, t, _ = ubin(2, 0, .02, .004); b = rg.random((N, N)); simpan('d_granit', ((.82 + a + derau(6, 1.1) * .035) - (b > .985) * .28 + (b < .02) * .15) * t + .5 * (1 - t))
y, x = np.mgrid[0:N, 0:N] / N; w = derau(1, 1.9, 1, .06) * .03; g = np.sin((x * 26 + w * 14 + derau(1, 2.4) * .22) * 2 * np.pi * 1.0) * .045 + derau(18, .9, 1, .04) * .032; simpan('d_kayu', .84 + g + derau(1, 2) * .02)
ki = (x * 8).astype(int); ge = rg.uniform(0, 1, 8)[ki]; pj = ((y * 2 + ge) % 1); br = ((y * 2 + ge).astype(int)) % 2; nada = rg.uniform(-.09, .07, (8, 4))[ki, br]; sela = np.minimum(np.minimum(x * 8 % 1, 1 - x * 8 % 1) * 1.0, np.minimum(pj, 1 - pj) * 4); simpan('d_papan', (.84 + nada + derau(14, .9, 1, .035) * .035) * np.clip(sela * 34, .45, 1))
simpan('d_karpet', .80 + rg.standard_normal((N, N)) * .07 + derau(3, 1.2) * .035)
b = (np.hypot((x * 64 % 1) - .5, (y * 64 % 1) - .5) < .13) * .10; a, t, _ = ubin(2, 0, .006, .010); simpan('d_plafon', (.95 + a - b * (rg.random((64, 64))[(y * 64).astype(int), (x * 64).astype(int)] > .35)) * t + .72 * (1 - t))
z = np.full((N, N), .88)
for i in range(1500):
    cx, cy, r, q, e = rg.uniform(0, N), rg.uniform(0, N), rg.uniform(3, 13), rg.uniform(0, 3.14), rg.uniform(.5, 1); k = int(r + 2); X, Y = np.meshgrid(np.arange(-k, k + 1), np.arange(-k, k + 1)); u, v = X * np.cos(q) + Y * np.sin(q), (Y * np.cos(q) - X * np.sin(q)) / e; m = (np.abs(u) + np.abs(v) * 1.1 < r); z[(Y[m] + int(cy)) % N, (X[m] + int(cx)) % N] = rg.choice([.55, .68, .76, .97, .98])
simpan('d_terazo', z)
simpan('d_kain', .82 + np.sin(x * 2 * np.pi * 128) * .05 * (1 + np.sin(y * 2 * np.pi * 128)) + rg.standard_normal((N, N)) * .035)
simpan('d_cat', .955 + derau(40, .5) * .010 + derau(2, 1.8) * .010)
# krawang: motif anyaman kawung berlubang untuk panel cokelat jingga Samantha Krida
u, v = x * 4 % 1 - .5, y * 4 % 1 - .5; pt = np.minimum.reduce([((np.abs(u) + s1 * v * 0 - .25) / .20) ** 2 + ((np.abs(v) - .25) / .20) ** 2 for s1 in (1,)]); el = lambda a, b: (a / .30) ** 2 + (b / .115) ** 2; p = np.minimum(el((np.abs(u) - .25 + np.abs(v) - .25) * .707, (np.abs(u) - np.abs(v)) * .707), 9); q = np.clip((p - .9) * 5, 0, 1); bg = np.clip((np.minimum(.5 - np.abs(u), .5 - np.abs(v)) - .012) * 80, 0, 1); simpan('d_krawang', .30 + .62 * q * bg + derau(20, .8) * .015)
