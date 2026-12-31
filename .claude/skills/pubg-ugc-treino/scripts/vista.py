"""Desenha a planta e vistas do .pugc antes de abrir o jogo (usa o Edge sem janela).

Extras: SAIDA.png planta | SAIDA.png ex,ey,ez,ax,ay,az[,campo]  (olho e alvo; aceita várias vistas)
Cores: CORES por peça; os prédios saem numa cor só. A cor real está no ícone oficial (icones.py).
"""
import os

from cena import *
from ver import render

CORES = {"12059": [.6, .33, .29], "13010": [.78, .7, .62], "12078": [.36, .5, .2], "15004": [.62, .42, .22], "15005": [.34, .45, .3],
         "16014": [.76, .63, .42], "12073": [.66, .6, .5], "16037": [.3, .45, .58], "16038": [.65, .35, .27],
         "13001": [.75, .77, .77], "13002": [.75, .77, .77]}
for i in itens:
    i["c"] = CORES.get(i["k"], [.62, .4, .34] if i["k"].startswith("10") else i["c"])
saida, vistas = os.path.abspath(EXTRAS[0]), EXTRAS[1:]
tmp = os.path.abspath(S) + "/vista"
os.makedirs(tmp, exist_ok=True)
sem = [i for i in itens if i["k"] not in ("15004", "15005", "15028", "15030")]
Q = []
for v in vistas:
    if v == "planta":
        Q.append(dict(t="planta", eye=[0, 0, 100], tgt=[0, 0, 0], orto=max(g.MY, g.MX * .7) + 4, up=[0, -1, 0], itens=sem))
    else:
        n = [float(x) for x in v.split(",")]
        Q.append(dict(t=v, eye=n[:3], tgt=n[3:6], fov=n[6] if len(n) > 6 else 68, itens=itens))
render(S + "/mesh", Q, 1200, 800, 1, saida, tmp)
