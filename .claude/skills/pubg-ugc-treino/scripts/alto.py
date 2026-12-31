"""Ponto alto é justo? python alto.py PASTA MAPA.pugc GERADOR.py x0,x1,y0,y1,z   (área e altura do piso de cima)

Diz se as duas equipes sobem, a maior altura que dá para escalar e, para cada lado do mapa, quanto do chão se acerta
lá de cima e a que distância fica a cobertura (agachado). Aprovados: Vila e Porto, com 25 a 34% do chão exposto,
cobertura mediana de 1,7 a 2,4 m e pior caso de 6 a 8,5 m. Leva uns 40 s.
"""
import sys

_f = open(__file__.replace("alto.py", "anda.py"), encoding="utf-8").read()
exec(_f[:_f.index("alvos = {")])  # mesma grade, busca e visão do anda.py
x0, x1, y0, y1, piso = map(float, EXTRAS[0].split(","))
for s in (-1, 1):
    d = busca((cel(*lado[s][0][:2]), G))
    v = [c * C for (n, k), c in d.items() if abs(Z0 + k*H - piso) < .25 for x, y, _ in [lugar(n, k)] if x0 < x < x1 and y0 < y < y1]
    print("equipe", 1 if s < 0 else 2, f"sobe andando {min(v):.0f} m" if v else "NAO SOBE")
esc = busca((cel(*lado[-1][0][:2]), G), 23, 150)
topo = max(esc, key=lambda e: e[1])
print("ponto mais alto escalando 2,3 m:", [round(v, 1) for v in lugar(*topo)], "(acima do piso previsto, procure telhado ou escada alcançável)")
W = [p for p in (lugar(n, k) for n, k in d if n % NX % 6 == 0 and n // NX % 6 == 0) if p[2] < .5]
olhos = [(x0 + (x1 - x0) * i / 4, y, piso + 1.6) for i in range(5) for y in (y0 + (y1 - y0) * .25, y0 + (y1 - y0) * .75)]
for s in (-1, 1):
    w = [p for p in W if p[0] * s > max(abs(x0), abs(x1)) + 1]
    exposto = [p for p in w if any(ve(o, (*p[:2], p[2] + 1.5)) for o in olhos)]
    seguro = [p for p in w if not any(ve(o, (*p[:2], p[2] + .9)) for o in olhos)]
    r = sorted((min(math.dist(p[:2], q[:2]) for q in seguro), p) for p in exposto)
    print("lado", "oeste" if s < 0 else "leste", f"exposto {100 * len(exposto) / len(w):.0f}%, cobertura mediana {r[len(r)//2][0]:.1f} m,",
          f"pior {r[-1][0]:.1f} m em", [round(v) for v in r[-1][1][:2]])
