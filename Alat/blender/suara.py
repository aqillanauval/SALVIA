"""Membuat semua suara permainan dari nol (tanpa rekaman). bl.sh suara.py <folder hasil>"""
import sys, os, wave, math
import numpy as np
F = 32000; r = np.random.default_rng(7); H = sys.argv[sys.argv.index('--') + 1]; os.makedirs(H, exist_ok=True)
T = lambda d: np.arange(int(d * F)) / F


def simpan(n, x, ulang=False, puncak=.8):
    x = np.atleast_2d(np.asarray(x, float)); x = x if x.shape[0] <= 2 else x.T
    if ulang:  # sambung mulus: silang-pudar ujung ke awal
        k = int(.6 * F); w = np.linspace(0, 1, k); y = x[:, :-k].copy(); y[:, :k] = y[:, :k] * np.sqrt(w) + x[:, -k:] * np.sqrt(1 - w); x = y
    x = x - x.mean(1, keepdims=True); x = x / max(1e-6, np.abs(x).max()) * puncak
    if not ulang: k = min(int(.04 * F), x.shape[1] // 3); x[:, -k:] *= np.linspace(1, 0, k); x[:, :64] *= np.linspace(0, 1, 64)  # tanpa bunyi klik di ujung
    with wave.open(os.path.join(H, n + '.wav'), 'wb') as w: w.setnchannels(x.shape[0]); w.setsampwidth(2); w.setframerate(F); w.writeframes((x.T * 32767).astype('<i2').tobytes())
    print(n, x.shape, round(x.shape[1] / F, 2), flush=True)


def saring(x, lo=0, hi=1e9, lereng=2):
    """Penyaring lewat spektrum."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / F); g = 1 / np.sqrt(1 + (f / hi) ** (2 * lereng))
    if lo: g = g / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * lereng))
    return np.fft.irfft(X * g, len(x))


def derau(d): return r.standard_normal(int(d * F))
def redam(d, t, a=.004): x = T(d); return np.minimum(1, x / a) * np.exp(-x / t)
def nada(f, d, t=.3, h=(1, .35, .12, .05), a=.004): x = T(d); return sum(k * np.sin(2 * np.pi * f * (i + 1) * x) * np.exp(-x / t * i * .7) for i, k in enumerate(h)) * redam(d, t, a)


def taruh(y, x, t, k=1.0):
    i = int(t * F); n = min(len(x), len(y) - i)
    if n > 0: y[i:i + n] += x[:n] * k


def gema(x, lama=1.3, k=.22):
    """Ruang: konvolusi dengan derau yang meluruh."""
    n = int(lama * F); ir = r.standard_normal(n) * np.exp(-np.arange(n) / F / (lama * .28)); ir = saring(ir, 180, 5200); ir /= np.sqrt((ir ** 2).sum()); m = len(x) + n; y = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m); y[:len(x)] += x / max(k, 1e-3); return y * k


def petik(f, d=2.6, terang=.5, lembut=.996):
    """Senar gitar (Karplus-Strong)."""
    N = int(d * F); p = F / f; n = int(p); b = saring(r.standard_normal(n), 0, 1200 + terang * 4200); b -= b.mean(); y = np.zeros(N); y[:n] = b; fr = p - n
    # diolah per periode supaya cepat: y[i] = c*(rata dua contoh satu periode sebelumnya)
    for s in range(n, N, n - 1):
        e = min(N, s + n - 1); i = np.arange(s, e); g = lembut * ((1 - fr / 2 - .25) * y[i - n] + (.25 + fr / 2) * y[np.maximum(0, i - n - 1)]); y[s:e] = g
    return y * np.minimum(1, (N - np.arange(N)) / (.2 * F))


MIDI = lambda m: 440 * 2 ** ((m - 69) / 12)


def gitar(akor, bpm, pola, melodi, putaran=1, tambahan=None):
    q = 60 / bpm; bar = q * 4; L = len(akor) * bar * putaran + .6; kiri = np.zeros(int(L * F)); kanan = np.zeros(int(L * F)); cache = {}
    def P(m, t, k, pan):
        if m not in cache: cache[m] = petik(MIDI(m))
        k *= r.uniform(.85, 1.05); t += r.uniform(-.006, .006); taruh(kiri, cache[m], max(0, t), k * math.cos(pan)); taruh(kanan, cache[m], max(0, t), k * math.sin(pan))
    for b in range(len(akor) * putaran):
        A = akor[b % len(akor)]
        for u, i, k in pola: P(A[i % len(A)], b * bar + u * q, k, .5 + .12 * i)
    for t, m, k in melodi:
        for z in range(putaran): P(m, (t + z * len(akor) * 4) * q, k, .95)
    if tambahan is not None: tambahan(kiri, kanan, q)
    # bantal lembut di bawahnya
    x = np.arange(len(kiri)) / F; pad = np.zeros(len(kiri))
    for b in range(len(akor) * putaran):
        s = slice(int(b * bar * F), min(len(pad), int((b * bar + bar + .6) * F))); t = x[s] - b * bar; e = np.clip(t / .9, 0, 1) * np.clip((bar + .6 - t) / .6, 0, 1)
        for m in akor[b % len(akor)][1:4]: f = MIDI(m + 12); pad[s] += e * (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 1.003 * t))
    pad = saring(pad, 150, 1500) * .012; g = lambda y: gema(y, 1.6, .16)[:len(y)]
    return np.stack([g(kiri) + pad, g(kanan) + pad])


# ---- musik: G D/F# Em C yang hangat; versi santai; versi tegang
G_, D_, Em, C_, Am = (43, 50, 55, 59, 62), (42, 50, 57, 62, 66), (40, 47, 55, 59, 64), (48, 52, 55, 60, 64), (45, 52, 57, 60, 64)
arp = [(0, 0, .9), (.5, 2, .5), (1, 3, .55), (1.5, 4, .5), (2, 1, .6), (2.5, 3, .5), (3, 4, .55), (3.5, 2, .45)]
mel = [(0, 71, .5), (1.5, 74, .45), (2, 76, .5), (4, 74, .5), (6, 69, .4), (8, 71, .5), (9.5, 67, .4), (10, 66, .4), (12, 67, .5), (14, 64, .4), (15, 62, .4), (16, 71, .5), (17.5, 74, .45), (18, 79, .5), (20, 78, .5), (22, 74, .4), (24, 76, .5), (26, 74, .4), (27, 71, .4), (28, 72, .5), (30, 71, .4), (31, 69, .4)]
simpan('tema', gitar([G_, D_, Em, C_, G_, D_, C_, C_], 84, arp, mel), True, .7)
simpan('santai', gitar([C_, G_, Am, Em, C_, G_, C_, G_], 76, [(0, 0, .8), (1, 2, .45), (1.5, 3, .45), (2, 1, .5), (3, 4, .45), (3.5, 3, .35)], [(2, 72, .3), (6, 74, .3), (10, 76, .32), (11, 72, .28), (14, 71, .3), (18, 67, .3), (22, 71, .3), (26, 72, .3), (30, 74, .28)]), True, .55)


def denyut(kiri, kanan, q):
    d = nada(55, .5, .13, (1, .2)); s = saring(derau(.12), 3000, 9000) * redam(.12, .025)
    for b in range(int(len(kiri) / F / q)):
        if b % 2 == 0: taruh(kiri, d, b * q, .55); taruh(kanan, d, b * q, .55)
        taruh(kiri, s, (b + .5) * q, .05); taruh(kanan, s, (b + .5) * q, .07)


simpan('tegang', gitar([Em, Em, C_, D_, Em, Em, Am, Am], 96, [(0, 0, .8), (.5, 1, .35), (1, 0, .5), (1.5, 2, .4), (2, 0, .7), (2.5, 1, .35), (3, 3, .4), (3.5, 2, .35)], [(8, 67, .28), (12, 66, .28), (24, 64, .28), (28, 69, .26)], 1, denyut), True, .6)

# ---- suasana
d = 9
def tetes(n, lo, hi, d):
    y = np.zeros(int(d * F))
    for _ in range(n): f = r.uniform(lo, hi); L = r.uniform(.006, .02); x = T(L * 4); taruh(y, np.sin(2 * np.pi * f * x * (1 + .5 * x / L)) * np.exp(-x / L), r.uniform(0, d - .1), r.uniform(.1, 1) ** 3)
    return y


simpan('hujan', np.stack([saring(derau(d), 500, 7500) * .5 + saring(derau(d), 90, 420) * .35 + tetes(1500, 900, 4200, d) * .8 for _ in range(2)]), True, .6)
def burung(y, t):
    f0 = r.uniform(2300, 4300)
    for k in range(r.integers(2, 6)): L = r.uniform(.05, .13); x = T(L); taruh(y, np.sin(2 * np.pi * (f0 * x + r.uniform(-7000, 7000) * x * x)) * np.sin(np.pi * x / L) ** 2, t + k * r.uniform(.12, .2), .5)
def ramai(d, n=26):
    """Obrolan jauh: bunyi vokal acak yang disaring, tidak ada kata."""
    y = np.zeros(int(d * F))
    for _ in range(int(n * d)):
        f = r.uniform(100, 240); L = r.uniform(.09, .24); x = T(L); s = np.sign(np.sin(2 * np.pi * f * x)) * .4 + np.sin(2 * np.pi * f * x); taruh(y, s * np.sin(np.pi * x / L) ** 2, r.uniform(0, d - .3), r.uniform(.2, 1))
    return saring(y, 250, 1100)
def kampus(sisi):
    y = saring(derau(14), 60, 500) * .10 + saring(derau(14), 2500, 7000) * .012 + ramai(14) * .05
    for _ in range(7): burung(y, r.uniform(0, 13)) if r.random() < .8 else None
    m = T(5); motor = saring(np.sign(np.sin(2 * np.pi * np.cumsum(62 + 14 * np.sin(m * .9)) / F)) + .3 * derau(5), 70, 600) * np.sin(np.pi * m / 5) ** 2; taruh(y, motor, 4 if sisi else 4.12, .12); return y
simpan('kampus', np.stack([kampus(0), kampus(1)]), True, .5)
simpan('ruang', np.stack([saring(derau(7), 60, 260) * .5 + saring(derau(7), 900, 2200) * .03 + ramai(7, 8) * .03 + .02 * np.sin(2 * np.pi * 100 * T(7)) for _ in range(2)]), True, .35)
m = T(6.4); simpan('gempa', np.stack([(saring(derau(6.4), 18, 95) * 3 + saring(derau(6.4), 90, 380) * (.5 + .5 * np.sin(2 * np.pi * 5.3 * m)) * .7 + tetes(420, 1400, 5200, 6.4) * .22) * np.sin(np.pi * m / 6.4) ** .7 for _ in range(2)]), False, .85)
m = T(4.6); simpan('guntur', gema((saring(derau(4.6), 24, 210) * 2.2 + saring(derau(4.6), 200, 1400) * np.exp(-m * 5) * .8) * np.minimum(1, m / .05) * np.exp(-m / 1.2) * (1 + .5 * np.sin(m * 9)), 1.5, .5), False, .8)
m = T(6); f = 420 + 330 * np.sin(np.pi * np.clip(m / 6, 0, 1)) ** .7; simpan('sirene', gema(saring(np.sin(2 * np.pi * np.cumsum(f) / F) + .3 * np.sin(4 * np.pi * np.cumsum(f) / F), 200, 3000) * np.minimum(1, np.minimum(m, 6 - m) / .4), 1.4, .4), False, .6)
m = T(4.8); simpan('alarm', saring((np.sin(2 * np.pi * 660 * m) * (m % 1.2 < .5) + np.sin(2 * np.pi * 880 * m) * ((m % 1.2 >= .6) & (m % 1.2 < 1.1))), 300, 2500), True, .45)

# ---- efek antarmuka dan benda
simpan('klik', nada(1500, .09, .02) + .4 * nada(2300, .09, .012), puncak=.35)
y = np.zeros(int(.6 * F)); [taruh(y, nada(f, .4, .10), t) for f, t in ((880, 0), (1175, .09), (1568, .18))]; simpan('ukur', gema(y, .7, .3), puncak=.5)
y = np.zeros(int(.9 * F)); [taruh(y, nada(f, .7, .22), t) for f, t in ((659, 0), (988, .12))]; simpan('aman', gema(y, .9, .3), puncak=.5)
y = np.zeros(int(.6 * F)); [taruh(y, nada(f, .4, .13, (1, .2)), t) for f, t in ((392, 0), (311, .13))]; simpan('terhalang', gema(y, .7, .3), puncak=.5)
y = np.zeros(int(2.4 * F)); [taruh(y, petik(MIDI(n), 2.2), t, .8) for n, t in ((55, 0), (59, .1), (62, .2), (67, .3), (71, .42), (79, .6))]; simpan('selesai', gema(y, 1.5, .3), puncak=.7)
y = np.zeros(int(1.4 * F)); [taruh(y, nada(196, .9, .35, (1, .5, .25, .12)), t) for t in (0, .42)]; simpan('fase', gema(y, 1.2, .35), puncak=.6)
simpan('langkah', saring(derau(.16), 120, 900) * redam(.16, .03) + .5 * nada(130, .16, .04), puncak=.4)
for i in range(4): simpan(f'jejak{i}', saring(derau(.2), 90 + 30 * i, 1500 + 260 * i) * redam(.2, .032, .006) + .5 * nada(84 + 7 * i, .2, .03, (1, .2)), puncak=.35)
y = np.zeros(int(.12 * F)); taruh(y, nada(1900, .1, .012, (1, .6, .4)), 0); simpan('tongkat', gema(y, .5, .3), puncak=.4)
y = np.zeros(int(1.1 * F)); [taruh(y, saring(derau(.2), 200, 2600) * redam(.2, .04) + nada(f, .2, .05), t, k) for f, t, k in ((210, 0, 1), (170, .22, .8), (260, .5, 1), (330, .72, .7))]; simpan('pasang', gema(y, .7, .4), puncak=.55)
m = T(1.6); simpan('listrik', saring(np.sin(2 * np.pi * np.cumsum(120 * np.exp(-m * 1.6) + 14) / F) + .2 * derau(1.6) * np.exp(-m * 9), 30, 900) * np.exp(-m * 1.8), puncak=.7)
# halaman utama dan ACCESS LAB: lonceng kayu (nadanya diatur permainan) dan air mengalir dari keran
simpan('lonceng', gema(nada(523.25, 1.1, .32, (1, .12, .30, .05)) + .25 * nada(2093, 1.1, .06, (1,)), .5, .12), False, .75)
d = 2.6; simpan('keran', saring(derau(d), 900, 6500) * .5 + tetes(420, 700, 2600, d) * .9, True, .55)
# ---------- bencana: gemuruh, hentakan, runtuhan, kaca, derit, jantung, angin, arus, petir dekat, ceburan ----------
def gelombang(d, f, a): x = T(d); return 1 + a * sum(np.sin(2 * np.pi * f * k * x + k * 1.7) / k for k in (1, 1.63, 2.41)) / 1.8
d = 7.6; g0 = saring(derau(d), 16, 62, 3) * gelombang(d, .9, .55) * 5 + saring(derau(d), 50, 190) * gelombang(d, 3.1, .7) * 1.5; y = g0.copy()
for t in np.arange(0, d - .3, .061): taruh(y, saring(derau(.09), 900, 4200) * redam(.09, .014), t + r.uniform(0, .03), r.uniform(.05, .5) * (.5 + .5 * np.sin(t * 5)))
simpan('gemuruh', np.stack([y, np.roll(y, 900)]) + .35 * np.stack([saring(derau(d), 40, 160), saring(derau(d), 40, 160)]), True, .95)
y = np.zeros(int(1.9 * F)); taruh(y, np.sin(2 * np.pi * np.cumsum(92 * np.exp(-T(1.4) * 5) + 30) / F) * redam(1.4, .42), 0, 1.3); taruh(y, saring(derau(.5), 60, 1500) * redam(.5, .07), 0, 1.1); simpan('hentak', gema(y, 1.5, .5), puncak=.95)
y = np.zeros(int(2.4 * F)); taruh(y, saring(derau(1), 40, 420) * redam(1, .22), 0, 2.2)
for t in np.sort(r.exponential(.32, 60)): t < 2 and taruh(y, saring(derau(.16), r.uniform(120, 700), r.uniform(1200, 5200)) * redam(.16, r.uniform(.012, .05)), t, r.uniform(.2, 1.1) * np.exp(-t * 1.1))
simpan('runtuh', gema(y, 1.2, .35), puncak=.85)
y = np.zeros(int(1.8 * F)); taruh(y, saring(derau(.3), 2400, 14000) * redam(.3, .035), 0, 1.4)
for t in np.sort(r.exponential(.22, 46)): t < 1.4 and taruh(y, nada(r.uniform(2300, 7800), .3, r.uniform(.02, .10), (1, .5, .3, .2), .001), t, r.uniform(.08, .5) * np.exp(-t * 1.5))
simpan('kaca', gema(y, .9, .3), puncak=.6)
d = 2.6; x = T(d); f = 88 + 46 * np.sin(x * 2.1) + 15 * np.sin(x * 9.3); q = np.cumsum(f) / F; gig = np.maximum(0, np.sin(2 * np.pi * q)) ** 9; simpan('derit', gema(saring(gig * (1 + .5 * derau(d)), 260, 2600) * np.sin(np.pi * x / d) ** .7, 1.1, .4), puncak=.55)
y = np.zeros(int(4.56 * F)); [taruh(y, nada(f, .3, .06, (1, .4, .1), .008) + saring(derau(.3), 30, 130) * redam(.3, .05, .01), k * .66 + t, w) for k in range(6) for f, t, w in ((52, 0, 1), (44, .19, .75))]; simpan('jantung', saring(y, 25, 240), True, .9)
d = 9.6; x = T(d); w = sum(saring(derau(d), a, b, 4) * gelombang(d, s, .85) for a, b, s in ((120, 420, .23), (380, 760, .41), (700, 1200, .33))); simpan('angin', np.stack([w, np.roll(w, 2600)]) + .2 * np.stack([saring(derau(d), 60, 260), saring(derau(d), 60, 260)]), True, .8)
d = 6.6; w = saring(derau(d), 90, 900) * gelombang(d, .8, .3) + .5 * saring(derau(d), 700, 5200) * gelombang(d, 1.9, .4); simpan('arus', np.stack([w, np.roll(w, 1700)]), True, .7)
y = np.zeros(int(4.6 * F)); taruh(y, saring(derau(.5), 300, 9000) * redam(.5, .045, .001), 0, 2.4)
for t in np.sort(r.exponential(.10, 14)): taruh(y, saring(derau(.2), 500, 7000) * redam(.2, .02, .001), t, r.uniform(.4, 1.6))
taruh(y, saring(derau(4.4), 24, 210) * redam(4.4, 1.15, .05) * gelombang(4.4, 2.3, .6), .05, 4.5); simpan('petir', gema(y, 2.2, .4), puncak=.95)
for i in range(3): y = saring(derau(.5), 260 + 90 * i, 3600 - 500 * i) * redam(.5, .075, .012); taruh(y, np.sin(2 * np.pi * np.cumsum(240 + 420 * T(.12) / .12) / F) * redam(.12, .04), .05, .5); simpan(f'cebur{i}', gema(y, .4, .2), puncak=.5)
y = np.zeros(int(.62 * F)); taruh(y, saring(derau(.5), 900, 7800) * redam(.5, .16, .10), 0); taruh(y, saring(derau(.16), 300, 3200) * redam(.16, .03), .24, .6); simpan('kertas', y, puncak=.5)
