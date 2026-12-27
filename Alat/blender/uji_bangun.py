"""Uji kecil: semua bentuk tertutup harus menghadap keluar (volume positif)."""
from perabot import *
bersih(); M = siapkan(); m = M['putih']
def vol(P, F): return sum(float(np.dot(P[f[0]], np.cross(P[f[i]], P[f[i + 1]]))) for f in F for i in range(1, len(f) - 1)) / 6
for n, f in {'kotak': lambda R: R.kotak((3, 2, 1), (1, 2, 3), m, b=.05, rz=.4, rx=.3), 'kotakpolos': lambda R: R.kotak((3, 2, 1), (1, 2, 3), m, b=0), 'tiang': lambda R: R.tiang((1, 1, 1), .4, 2, m), 'pipa': lambda R: R.pipa([(0, 0, 0), (0, 0, 1), (1, 0, 2)], .1, m), 'cincin': lambda R: R.pipa([(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 6.283, 16, False)], .1, m, 8, True), 'prisma z': lambda R: R.prisma([(0, 0), (1, 0), (1, 1), (0, 1)], 0, 1, m), 'prisma y': lambda R: R.prisma([(0, 0), (1, 0), (1, 1), (0, 1)], 0, 1, m, sumbu='y'), 'prisma x': lambda R: R.prisma([(0, 0), (1, 0), (1, 1), (0, 1)], 0, 1, m, sumbu='x'), 'bola': lambda R: R.bola((1, 2, 3), (.5, .4, .3), m), 'bantal': lambda R: R.bantal((1, 2, 3), (1, 1, 1), m)}.items():
    R = Ruang('t'); f(R); P, F = R.B[0][0], R.B[0][1]; P = P - P.mean(0); print(n, 'OK' if vol(P, F) > 0 else 'TERBALIK', round(vol(P, F), 3), len(F))
