"""Imagens coloridas para o usuário aprovar, e planta com as rotas, direto do .pugc.

python colorida.py PASTA MAPA.pugc GERADOR.py VISTAS.json SAIDA [nome ...]   (sem nome: todas; SAIDA = pasta das imagens)

Modelo comentado pelo uso: mapa-porto/vistas.json. Campos do JSON:
  cores    {id: [r,g,b]}                      cor de cada peça, de 0 a 1, tirada do ícone oficial (icones.py)
  predios  {id: {parede, telhado, z}}         pinta o corpo do prédio; acima de z, as faces deitadas são telhado
                                              ("tudo": true pinta de telhado tudo que passa de z)
  pessoas  [[x, y, z do piso, "azul"|"vermelho"]]   bonecos de 1,8 m para dar escala
  caixas   [[x0, x1, y0, y1, z0, z1, [r,g,b]]]   caixas só da imagem (áreas de acionamento, armas)
  imagens  {nome: [[título, olho, alvo, campo de visão, "limpa"?]]}   "limpa" = sem bonecos nem árvores
  planta   {nome, centro e meia: enquadramento de mapa não centralizado, esconder: [ids], gente: true mostra bonecos e caixas, rotas: [{cor, pontos}], rotulos: [[x, y, [linhas], cor, tamanho?]]}
           cada rota é desenhada para as duas equipes (espelhada em x); pontos em metros
Peça sem cor sai cinza e é avisada na tela.
"""
import array
import gzip
import math
import os
import struct
import subprocess

from cena import *
from ver import EDGE, render

M = S + "/mesh"
arq, saida, nomes = EXTRAS[0], os.path.abspath(EXTRAS[1]), EXTRAS[2:]
J = json.load(open(arq, encoding="utf-8"))
ARVORES = {"15001", "15002", "15004", "15005", "15006", "15007", "15008", "15028", "15030", "15038", "15040"}
DETALHE = [("sign menu poster crate banner cloth", [.82, .45, .25]), ("glass", [.6, .75, .85]),
           ("refriger cooler stair steps", [.8, .8, .77]), ("_int", [.86, .82, .72]), ("", [.5, .42, .34])]


def partes(k):
    """Separa a malha do prédio em parede, telhado e detalhes. Devolve [(arquivo, cor)]."""
    p, cores = J["predios"][k], []
    dados = gzip.decompress(open(f"{M}/{k}.bin.gz", "rb").read())
    nome = [n.split("/")[-1].lower() for n in json.load(open(f"{M}/{k}.json"))["meshPaths"]]
    o = 4

    def u():
        nonlocal o
        o += 4
        return struct.unpack_from("<I", dados, o - 4)[0]

    malhas, area, pecas = [], {}, []
    for _ in range(u()):
        n = u()
        a = array.array("f")
        a.frombytes(dados[o:o + 12*n])
        o += 32*n
        for _ in range(u()):
            o += 12 + struct.unpack_from("<III", dados, o)[2]
        malhas.append(a)
    for _ in range(u()):
        i, m_ = u(), struct.unpack_from("<16f", dados, o)
        o += 64
        t, a = [], malhas[i]
        for x, y, z in zip(a[0::3], a[1::3], a[2::3]):
            t += [m_[0]*x + m_[4]*y + m_[8]*z + m_[12], m_[2]*x + m_[6]*y + m_[10]*z + m_[14], m_[1]*x + m_[5]*y + m_[9]*z + m_[13]]
        pecas.append((i, t))
        for j in range(0, len(t), 9):
            area[i] = area.get(i, 0) + math.hypot(*normal(t[j:j+9]))
    grupos = {}
    for i, t in pecas:
        extra = p["telhado"] if "roof_metal" in nome[i] or "_rf" in nome[i] else next(
            c for p_, c in DETALHE if not p_ or any(w in nome[i] for w in p_.split()))
        corpo = area[i] > .25 * max(area.values()) or "_ext" in nome[i]
        if not corpo:
            grupos.setdefault(tuple(extra), array.array("f")).extend(t)
            continue
        for j in range(0, len(t), 9):
            f = t[j:j+9]
            n = normal(f)
            teto = min(f[2::3]) > p["z"] and (p.get("tudo") or abs(n[2]) > .6 * math.hypot(*n))
            grupos.setdefault(tuple(p["telhado" if teto else "parede"]), array.array("f")).extend(f)
    for i, (cor, t) in enumerate(grupos.items()):
        open(f"{M}/{k}_v{i}.f32", "wb").write(t.tobytes())
        cores.append((f"{k}_v{i}", cor))
    return cores


def normal(f):
    v, w = [f[3+q] - f[q] for q in range(3)], [f[6+q] - f[q] for q in range(3)]
    return v[1]*w[2] - v[2]*w[1], v[2]*w[0] - v[0]*w[2], v[0]*w[1] - v[1]*w[0]


prontas, limpa, faltam = {}, [], set()
for it in itens:
    k = it["k"]
    if k in J["predios"]:
        prontas[k] = prontas.get(k) or partes(k)
        limpa += [dict(k=a, m=it["m"], c=c, id=k) for a, c in prontas[k]]
    else:
        if k not in J["cores"]:
            faltam.add(k)
        limpa.append(dict(k=k, m=it["m"], c=J["cores"].get(k, [.7, .7, .7]), id=k))
if faltam:
    print("sem cor no JSON (saem cinza):", *sorted(faltam))


def caixa(x0, x1, y0, y1, z0, z1, cor):
    """Caixa só da imagem (bonecos, áreas de acionamento); usa o cubo 16042, de 1,75 m."""
    return dict(k="16042", m=[(x1-x0)/1.75, 0, 0, 0, 0, (y1-y0)/1.75, 0, 0, 0, 0, (z1-z0)/1.75, 0, (x0+x1)/2, (y0+y1)/2, z0, 1], c=cor, id="gente")


gente = [caixa(*c) for c in J.get("caixas", [])]
for x, y, z, q in J["pessoas"]:
    cor = [.1, .35, 1] if q == "azul" else [1, .15, .1]
    for r, l, z0, z1, c in ((.11, .17, 0, .85, [.2, .2, .24]), (.14, .25, .85, 1.48, cor), (.11, .1, 1.52, 1.8, [.88, .68, .52])):
        gente.append(caixa(x-r, x+r, y-l, y+l, z+z0, z+z1, c))
semfolha = [i for i in limpa if i["id"] not in ARVORES]
os.makedirs(saida, exist_ok=True)


def pasta(nome):
    os.makedirs(f"{S}/col_{nome}", exist_ok=True)
    return f"{S}/col_{nome}"


for nome, vistas in J["imagens"].items():
    if not nomes or nome in nomes:
        Q = [dict(t=v[0], eye=v[1], tgt=v[2], fov=v[3], itens=semfolha if len(v) > 4 else limpa + gente) for v in vistas]
        render(M, Q, 1200, 700, 1, f"{saida}/{nome}.png", pasta(nome))
        print("feita", nome)

P = J.get("planta")
if P and (not nomes or P["nome"] in nomes):
    W, A = 1600, 1130
    CX, MEIA = P.get("centro", 0), P.get("meia", g.MY + 4)  # meio da imagem em x e meia altura, em metros
    K = A / 2 / MEIA  # pixels por metro
    fora = ARVORES | set(P.get("esconder", []))
    t = pasta(P["nome"])
    render(M, [dict(t="", eye=[CX, 0, 150], tgt=[CX, 0, 0], orto=MEIA, up=[0, -1, 0], itens=[i for i in limpa + (gente if P.get("gente") else []) if i["id"] not in fora])],
           W, A, 1, t + "/fundo.png", t)
    X, Y, svg, setas = (lambda x: W/2 + (x-CX)*K), (lambda y: A/2 + y*K), "", ""
    for n, r in enumerate(P["rotas"]):
        setas += (f'<marker id="s{n}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto">'
                  f'<path d="M0,0L10,5L0,10z" fill="{r["cor"]}"/></marker>')
        for s in (-1, 1):
            pts = " ".join(f"{X(s*x):.0f},{Y(y):.0f}" for x, y in r["pontos"])
            svg += f'<polyline points="{pts}" fill="none" stroke="{r["cor"]}" stroke-width="7" stroke-dasharray="16 9" marker-end="url(#s{n})"/>'
    for x, y, linhas, cor, *b in P["rotulos"]:
        b = b[0] if b else 17
        w, h = max(map(len, linhas)) * b * .6 + 16, len(linhas) * (b + 5) + 8
        svg += f'<rect x="{X(x)-w/2}" y="{Y(y)-h/2}" width="{w}" height="{h}" rx="6" fill="#fffffff0" stroke="{cor}" stroke-width="2"/>'
        for i, l in enumerate(linhas):
            svg += f'<text x="{X(x)}" y="{Y(y)-h/2+b+3+i*(b+5)}" font-size="{b}" fill="{cor}" text-anchor="middle">{l}</text>'
    svg += f'<path d="M{X(30)},{Y(g.MY)}h{10*K}" stroke="#111" stroke-width="5"/><text x="{X(41)}" y="{Y(g.MY)+6}" font-size="17">10 m</text>'
    open(t + "/p.html", "w", encoding="utf-8").write(
        f'<meta charset=utf-8><body style="margin:0"><svg width={W} height={A} font-family=Arial font-weight=bold><defs>{setas}</defs>'
        f'<image href="fundo.png" width="{W}" height="{A}"/>{svg}</svg>')
    subprocess.run([EDGE, "--headless", "--hide-scrollbars", f"--user-data-dir={t}/e", f"--window-size={W},{A}",
                    f"--screenshot={saida}/{P['nome']}.png", "file:///" + t.replace("\\", "/") + "/p.html"], capture_output=True, timeout=90)
    print("feita", P["nome"])
