"""Anda pelo mapa em 3D (cubos de 20 x 20 x 10 cm): caminhos, fuga, visão e linhas de tiro. Leva uns 40 s.

Extras: pontos de interesse NOME:x,y,z (z = altura do piso), por exemplo ponte:0,25,0.57
Esperado: todo ponto com distância, FUGA 0, poucas linhas saída-saída, pontos altos com visão parecida com a do chão.
Degrau de até 0,4 m conta como andar; a colisão do jogo pode diferir um pouco da malha.
"""
import collections
import math

from cena import *
from malha import ler

C, H, Z0 = .2, .1, -1.0
LX, LY = g.MX + 9, g.MY + 8
NX, NY = int(2 * LX / C), int(2 * LY / C)
col, cache = [0] * (NX * NY), {}
G = round(-Z0 / H)
FOLHAS = {"15001", "15002", "15004", "15005", "15006", "15007", "15008", "15028", "15030"}


def pontos(k, e, z0, z1):
    """Pontos da malha entre as alturas z0 e z1 da própria peça (corta alicerce enterrado e telhado alto)."""
    if (k, e, z0) not in cache:
        t, s, q = ler(S + "/mesh", k), set(), .12 / e
        for i in range(0, len(t), 9):
            a, b, c = t[i:i+3], t[i+3:i+6], t[i+6:i+9]
            if max(a[2], b[2], c[2]) < z0 or min(a[2], b[2], c[2]) > z1:
                continue
            n = min(110, int(max(math.dist(a, b), math.dist(a, c), math.dist(b, c)) / q) + 1)
            for u in range(n + 1):
                for v in range(n + 1 - u):
                    s.add(tuple(round((a[x]*u + b[x]*v + c[x]*(n-u-v)) / n / q * 2) for x in (0, 1, 2)))
        cache[k, e, z0] = [tuple(x * q / 2 for x in p) for p in s]
    return cache[k, e, z0]


def cel(x, y):
    return int((y + LY) / C) * NX + int((x + LX) / C)


for it in itens:
    M, k = it["m"], it["k"]
    if k in FOLHAS or (M[14] <= 0 and k in ("13001", "13002", "13010")):  # folhagem e chão
        continue
    if k in ("13001", "13002"):  # placas esticadas: amostra direta
        w = 100 if k == "13001" else 50
        P = [(a / 10, -b / 10, c) for a in range(w + 1) for b in range(101) for c in (0, .2)]
    else:
        e, em_pe = round(max(math.hypot(*M[i:i+3]) for i in (0, 4, 8)), 1) or .1, abs(M[2]) + abs(M[6]) < 1e-3 < M[10]
        P = pontos(k, e, *((round((-.3 - M[14]) / M[10], 2), (5 - M[14]) / M[10]) if em_pe else (-99, 99)))
    for x, y, z in P:
        n = int((M[2]*x + M[6]*y + M[10]*z + M[14] - Z0) / H)
        i, j = M[0]*x + M[4]*y + M[8]*z + M[12], M[1]*x + M[5]*y + M[9]*z + M[13]
        if 0 <= n < 150 and abs(i) < LX and abs(j) < LY:
            col[cel(i, j)] |= 1 << n
lar = [0] * (NX * NY)  # engrossa pela largura do corpo
for n in range(2*NX, NX*(NY-2)):
    lar[n] = (col[n] | col[n-1] | col[n+1] | col[n-NX] | col[n+NX] | col[n-1-NX] | col[n+1-NX] | col[n-1+NX] | col[n+1+NX])


def busca(o, sobe=4, desce=30):
    d, f = {o: 0}, collections.deque([o])
    while f:
        e = n, k = f.popleft()
        for a in (n + 1, n - 1, n + NX, n - NX):
            if not 2*NX < a < NX*(NY-2):
                continue
            b = col[a] | 1 << (G - 1)
            for q in range(k + sobe, max(G, k - desce) - 1, -1):
                if b >> (q - 1) & 1 and not lar[a] & (((1 << 13) - 1) << 4 << q):
                    if q > k + 4 and col[n] >> (k + 5) & ((1 << (q + 8 - k)) - 1):  # teto em cima de quem escala
                        continue
                    if (a, q) not in d:
                        d[a, q] = d[e] + 1
                        f.append((a, q))
                    break
    return d


def ve(a, b):
    n = int(math.dist(a, b) / .1)
    for q in range(4, n - 3):
        x, y, z = (a[i] + (b[i] - a[i]) * q / n for i in range(3))
        if col[cel(x, y)] >> int((z - Z0) / H) & 1:
            return False
    return True


lugar = lambda n, k: ((n % NX) * C - LX + .1, (n // NX) * C - LY + .1, Z0 + k * H)
spawns = [p for o, p, d in disp if o["objectId"] == 2 and d["activationRoundPhase"] != "None"]
# começa pelo spawn do meio: as bases são giradas, e sair de uma ponta daria distâncias diferentes às equipes
lado = {s: sorted((p for p in spawns if (p[0] > 0) == (s > 0)), key=lambda p: abs(p[1])) for s in (-1, 1)}
alvos = {e.split(":")[0]: tuple(map(float, e.split(":")[1].split(","))) for e in EXTRAS}
for s in (-1, 1):
    d = busca((cel(*lado[s][0][:2]), G))
    if s < 0:
        d1 = d
    ruins = [p for p in lado[s] if (cel(*p[:2]), G) not in d]
    print("equipe", 1 if s < 0 else 2, "spawns presos:", ruins)
    for nome, (x, y, z) in {**alvos, "outra base": (*lado[-s][0][:2], 0)}.items():
        v = [d[n, k] for a in range(-4, 5) for b in range(-4, 5) for n in [cel(x + a*C, y + b*C)]
             for k in range(G, 140) if (n, k) in d and abs(Z0 + k*H - z) < .5]
        print("  ", nome, f"{min(v) * C:.0f} m" if v else "NAO CHEGA")
fuga = [p for p in (lugar(*e) for e in busca((cel(*lado[-1][0][:2]), G), 23, 150)) if abs(p[0]) > g.MX + .6 or abs(p[1]) > g.MY + .6]
print("FUGA (escalando até 2,3 m):", len(fuga), fuga[:3])
frente = max(p[0] for p in lado[-1]) + 7.25  # linha logo à frente da porta da base
P = [lugar(n, k) for n, k in d1 if n % NX % 8 == 0 and n // NX % 8 == 0]
P = [p for p in P if p[0] > frente + .7]
Q = P[::3]
visao = lambda p: round(100 * sum(ve(p, (q[0], q[1], q[2] + 1.2)) for q in Q) / len(Q))
veem = [p for p in P if any(ve((*p[:2], p[2] + 1.6), (*s[:2], 1.6)) for s in lado[-1])]
print("pontos do mapa que enxergam o spawn da equipe 1:", len(veem), "de", len(P))
chao = sorted(visao((*p[:2], p[2] + 1.6)) for p in P[5::40] if p[2] < .15)
print("visão do chão: mediana", chao[len(chao)//2], "% máximo", chao[-1], "%")
for nome, (x, y, z) in alvos.items():
    print("   visão de", nome, visao((x, y, z + 1.6)), "%")
A = [(frente, y, 1.6) for y in range(-12, 13)]
L = [(a[1], b[1]) for a in A for b in A if ve(a, (-b[0], b[1], 1.6))]
print("linhas de tiro saída-saída:", len(L), "de", len(A) ** 2, L[:8])
