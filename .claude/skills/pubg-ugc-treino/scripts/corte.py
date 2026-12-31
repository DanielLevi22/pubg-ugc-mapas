"""Planta baixa de uma peça, para achar portas e paredes: python corte.py PASTA ID [z0 z1 célula]

# = parede na altura do corpo (z0..z1)   - = só parede baixa ou janela   . = piso   espaço = vazio
Cada linha é um Y (menor em cima); X cresce para a direita. Porta = vão de '.' no meio de '#'.
"""
import math
import sys

from malha import caixa, ler

S, k = sys.argv[1:3]
z0, z1, C = (float(a) for a in (sys.argv[3:6] or (.3, 1.7, .5)))
t = ler(S + "/mesh", k)
b = caixa(t)
print(k, "X %.1f..%.1f  Y %.1f..%.1f  Z %.1f..%.1f" % tuple(v for e in b for v in e))
g = {}
for i in range(0, len(t), 9):
    p, q, r = t[i:i+3], t[i+3:i+6], t[i+6:i+9]
    if min(p[2], q[2], r[2]) > z1 or max(p[2], q[2], r[2]) < -.6:
        continue
    n = min(80, int(max(math.dist(p, q), math.dist(p, r), math.dist(q, r)) / .15) + 1)
    for u in range(n + 1):
        for v in range(n + 1 - u):
            x, y, z = ((p[a]*u + q[a]*v + r[a]*(n-u-v)) / n for a in range(3))
            if -.6 < z < z1:
                g.setdefault((math.floor(x / C), math.floor(y / C)), set()).add(math.floor(z / .2))
alto, baixo = math.floor(1.3 / .2), math.floor(z0 / .2)
xs, ys = [c[0] for c in g], [c[1] for c in g]
for j in range(min(ys), max(ys) + 1):
    f = ""
    for i in range(min(xs), max(xs) + 1):
        c = g.get((i, j), set())
        f += " " if not c else "#" if max(c) >= alto else "-" if max(c) >= baixo else "."
    print(f"{j * C:6.1f} {f}")
