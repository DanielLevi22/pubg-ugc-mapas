"""Desenha as sequências de cada peek para docs/peeks.md (SVG, desenho próprio: não usa quadros do vídeo).

python desenha_peeks.py PASTA_DE_SAIDA

Vista de trás do jogador. Azul = corpo coberto, vermelho = o que o inimigo vê. O número na tecla é a ordem em que ela é apertada.
"""
import math
import sys
from pathlib import Path

L, A, CHAO = 260, 200, 178  # largura e altura de cada cena; linha do chão sob o jogador
TECLAS = {"Q": (0, 0), "W": (1, 0), "E": (2, 0), "A": (0.25, 1), "S": (1.25, 1), "D": (2.25, 1), "C": (2.0, 2)}
# cada cobertura: (polígono do que ela tapa, onde o inimigo fica)
COBERTURA = {
    "direita": ([(0, 18), (132, 18), (132, 160), (0, 160)], (205, 112)),
    "esquerda": ([(128, 18), (L, 18), (L, 160), (128, 160)], (55, 112)),
    "muro": ([(0, 89), (L, 89), (L, 160), (0, 160)], (192, 74)),
    "rampa esquerda": ([(40, 122), (L, 48), (L, 160), (40, 160)], (48, 88)),
    "rampa direita": ([(0, 48), (220, 122), (220, 160), (0, 160)], (212, 88)),
    "arvore": ([(90, 18), (170, 18), (170, 160), (90, 160)], (222, 112)),
    "nada": ([(0, 18), (40, 18), (40, 160), (0, 160)], (205, 112))}


def boneco(x, agacha, inclina, cor, m=1):
    """Jogador de costas; m = -1 leva a arma no ombro esquerdo. agacha de 0 (em pé) a 1; inclina em graus, positivo = direita."""
    perna, tronco = 56 - 30 * agacha, 46 - 8 * agacha
    qy = CHAO - perna
    joelho = 5 + 13 * agacha
    pernas = "".join(f'<path d="M{x+s*5},{qy} L{x+s*joelho},{(qy+CHAO)/2} L{x+s*8},{CHAO}" fill="none" stroke="{cor[1]}" '
                     f'stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>' for s in (-1, 1))
    o = qy - tronco
    return (f'{pernas}<g transform="rotate({inclina} {x} {qy})"><rect x="{x-15}" y="{o}" width="30" height="{tronco+6}" rx="10" fill="{cor[0]}"/>'
            f'<path d="M{x-13*m},{o+9} L{x-5*m},{o+24} M{x+13*m},{o+9} L{x+19*m},{o+20}" stroke="{cor[1]}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{o-10}" r="11" fill="{cor[2]}"/><rect x="{x+15*m-2.5}" y="{o-9}" width="5" height="26" rx="2" fill="#222"/></g>')


def boca(x, agacha, inclina, m=1):
    """Ponta da arma, já inclinada."""
    perna, tronco = 56 - 30 * agacha, 46 - 8 * agacha
    a, px, py = math.radians(inclina), 15 * m, -tronco - 9
    return x + px * math.cos(a) - py * math.sin(a), CHAO - perna + px * math.sin(a) + py * math.cos(a)


def cena(i, p):
    """p = dict(cob, x, agacha, inclina, teclas='DC' ou 'D>C>E', tiro, circulo, texto)"""
    poli, (ix, iy) = COBERTURA[p["cob"]]
    ix, iy = p.get("alvo", (ix, iy))
    pts = " ".join(f"{a},{b}" for a, b in poli)
    fora = f"M0,0H{L}V{A}H0Z M" + " L".join(f"{a},{b}" for a, b in poli) + "Z"
    args, m = (p["x"], p.get("agacha", 0), p.get("inclina", 0)), p.get("ombro", -1 if "esquerda" in p["cob"] else 1)
    if p["cob"] in ("direita", "esquerda", "arvore", "nada"):  # ao lado da parede alta não há nada tapando, nem as pernas
        xs = [a for a, _ in poli]
        pts_clip = f'M{min(xs)},0H{max(xs)}V{A}H{min(xs)}Z'
        fora = f"M0,0H{L}V{A}H0Z {pts_clip}"
    elif p["cob"] == "muro":
        fora = f"M0,0H{L}V89H0Z"
    else:
        (a, b), (c, d) = poli[:2]
        fora = f"M0,0H{L}V{d}L{c},{d}L{a},{b}H0Z"
    s = [f'<clipPath id="f{i}"><path clip-rule="evenodd" d="{fora}"/></clipPath>',
         f'<rect width="{L}" height="{A}" rx="8" fill="#cfe3f1"/><path d="M0,118H{L}V{A-8}q0,8 -8,8H8q-8,0 -8,-8Z" fill="#cdbf9b"/>',
         f'<g fill="#7a2b2b"><circle cx="{ix}" cy="{iy-22}" r="5"/><rect x="{ix-7}" y="{iy-17}" width="14" height="20" rx="4"/><rect x="{ix-6}" y="{iy+2}" width="12" height="17" rx="2"/></g>',
         f'<polygon points="{pts}" fill="#8d9499" stroke="#6b7277" stroke-width="2"/>',
         boneco(*args, ("#2f6fd6", "#1f4c96", "#e3b98f"), m),
         f'<g clip-path="url(#f{i})">{boneco(*args, ("#ef3b2d", "#c22318", "#ff8a70"), m)}</g>']
    if p.get("tiro"):
        bx, by = boca(*args, m)
        fx, fy = p.get("bate", (ix, iy - 12))
        s.append(f'<path d="M{bx:.0f},{by:.0f}L{fx},{fy}" stroke="#ffb300" stroke-width="3" stroke-dasharray="7 5"/>'
                 f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="7" fill="#ffd54a" stroke="#ff8f00" stroke-width="2"/>')
        if "bate" in p:
            s.append(f'<path d="M{fx-8},{fy-8}l16,16m0,-16l-16,16" stroke="#c62828" stroke-width="5" stroke-linecap="round"/>')
    if "circulo" in p:
        cx, cy = p["circulo"]
        s.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="#ffd400" stroke-width="4"/>')
    if p.get("selo"):
        t, cor = p["selo"]
        s.append(f'<rect x="8" y="8" width="{len(t)*9.3+16:.0f}" height="22" rx="11" fill="{cor}"/><text x="15" y="24" font-size="13" fill="#fff">{t}</text>')
    if "teclas" in p:
        grupos = [g for g in p["teclas"].split(">")]
        ordem = {t: n + 1 for n, g in enumerate(grupos) for t in g}
        for t, (kx, ky) in TECLAS.items():
            x, y = 78 + kx * 34, A + 10 + ky * 34
            on = t in ordem
            s.append(f'<rect x="{x}" y="{y}" width="30" height="30" rx="5" fill="{"#ffd400" if on else "#eceff1"}" stroke="{"#8a6d00" if on else "#b0bec5"}" stroke-width="2"/>'
                     f'<text x="{x+15}" y="{y+21}" font-size="16" text-anchor="middle" fill="{"#111" if on else "#90a4ae"}">{t}</text>')
            if on and len(grupos) > 1:
                s.append(f'<circle cx="{x+28}" cy="{y+2}" r="8" fill="#111"/><text x="{x+28}" y="{y+6}" font-size="11" text-anchor="middle" fill="#fff">{ordem[t]}</text>')
    y = A + (132 if "teclas" in p else 24)
    for n, l in enumerate(p["texto"].split("|")):
        s.append(f'<text x="{L/2}" y="{y+n*18}" font-size="{15 if n == 0 else 13}" text-anchor="middle" fill="{"#111" if n == 0 else "#455a64"}">{l}</text>')
    return "".join(s)


ESC, EXP = ("ESCONDIDO", "#2e7d32"), ("APARECENDO", "#c62828")
q = lambda cob, x, agacha, inclina, teclas, texto, selo, **k: dict(cob=cob, x=x, agacha=agacha, inclina=inclina, teclas=teclas, texto=texto, selo=selo, **k)
PEEKS = {
    "classico": [
        q("direita", 98, 0, 0, "", "1. Em pé, colado na parede|sem abrir a mira", ESC),
        q("direita", 112, .5, 6, "DC", "2. D + C|sai já agachando", EXP),
        q("direita", 116, 1, 20, "E", "3. E|inclina e atira sem mira", EXP, tiro=1),
        q("direita", 98, 0, 0, "AC", "4. A + C|volta e levanta", ESC)],
    "bad-boy": [
        q("muro", 130, 1, 0, "", "1. Agachado atrás do muro|mira aberta", ESC),
        q("muro", 124, .1, 0, "AC", "2. A + C|levanta", EXP),
        q("muro", 120, 0, -16, "Q", "3. Q|inclina e atira por cima", EXP, tiro=1),
        q("muro", 130, 1, 0, "DC>E", "4. D + C → E|agacha e some", ESC)],
    "bad-boy-esquerda": [
        q("rampa esquerda", 140, 1, 0, "", "1. Agachado, lado baixo à esquerda|mira aberta", ESC),
        q("rampa esquerda", 126, .1, 0, "AC", "2. A + C|levanta indo para o lado baixo", EXP),
        q("rampa esquerda", 120, 0, -18, "Q", "3. Q|inclina e atira", EXP, tiro=1),
        q("rampa esquerda", 140, 1, 0, "DC", "4. D + C|agacha e some (sem E)", ESC)],
    "bad-boy-direita": [
        q("rampa direita", 120, 1, 0, "", "1. Agachado, lado baixo à direita|mira aberta", ESC),
        q("rampa direita", 120, .1, 0, "AC", "2. A + C|levanta", EXP),
        q("rampa direita", 122, 0, 0, "", "3. Atira lá em cima|sem apertar Q", EXP, tiro=1),
        q("rampa direita", 120, 1, 0, "DC>E", "4. D + C → E|agacha e some", ESC)],
    "sem-mira-esquerda": [
        q("esquerda", 164, 0, 0, "", "1. Em pé, colado na parede|sem abrir a mira", ESC),
        q("esquerda", 146, 0, -20, "QA", "2. Q + A|inclina e atira sem mira", EXP, tiro=1),
        q("esquerda", 158, .8, 0, "DC", "3. Solta o Q, D + C|volta agachando", ESC),
        q("esquerda", 164, 0, 0, "C", "4. C|levanta", ESC)],
    "escopeta-direita": [
        q("direita", 98, 0, 0, "D", "1. D|segura o tiro sem mira e sai", ESC),
        q("direita", 112, 0, 16, "E", "2. E|inclina", EXP),
        q("direita", 116, .5, 18, "C", "3. Mira + tiro + C|tudo no mesmo instante", EXP, tiro=1),
        q("direita", 98, 0, 0, "AC", "4. A + C|volta e levanta", ESC)],
    "escopeta-esquerda": [
        q("esquerda", 164, 0, 0, "", "1. Em pé, colado na parede|segura o tiro sem mira", ESC),
        q("esquerda", 146, 0, -20, "QA", "2. Q + A|sai inclinando", EXP),
        q("esquerda", 145, .5, -18, "DC", "3. Mira + tiro + D + C|atira ao começar a voltar", EXP, tiro=1),
        q("esquerda", 164, 0, 0, "C", "4. C|já coberto, levanta", ESC)],
    "cde-caq": [
        q("direita", 98, 0, 0, "", "1. Em pé, mira aberta|apontada para onde ele está", ESC),
        q("direita", 108, .2, 8, "D>C", "2. D → C|o C logo depois do D", EXP),
        q("direita", 112, .2, 20, "E", "3. E|inclina e atira", EXP, tiro=1),
        q("direita", 98, 0, 0, "A>C>Q", "4. A → C → Q|volta, sem dobrar o joelho", ESC)],
    "ad": [
        q("direita", 104, 0, 0, "A", "1. Segura A|colado na quina, mira aberta", ESC),
        q("direita", 120, 0, 0, "A>D", "2. Toca D sem soltar o A|aparece um pedaço e atira", EXP, tiro=1),
        q("direita", 104, 0, 0, "A", "3. Solta o D|o A puxa de volta", ESC)],
    "direita-sem-inclinar": [
        q("direita", 98, 0, 0, "", "1. Em pé, colado na quina|mira aberta, reta", ESC),
        q("direita", 117, 0, 0, "D", "2. D, um passinho, sem E|atira rente à quina", ("QUASE NADA", "#ef6c00"), tiro=1),
        q("direita", 98, 0, 0, "A", "3. A|volta", ESC)],
    "alto-e-baixo": [
        q("direita", 112, 0, 18, "DE", "1. D + E|sai em pé e atira", EXP, tiro=1),
        q("direita", 98, 0, 0, "A", "2. Solta o E, A|volta inteiro para trás", ESC),
        q("direita", 98, 1, 0, "C", "3. C|agacha escondido", ESC),
        q("direita", 112, 1, 18, "DE", "4. D + E|sai baixo; ele ainda mira alto", EXP, tiro=1)],
    "dois-lados": [
        q("arvore", 154, 0, 18, "DE", "1. D + E|sai pela direita e atira", EXP, tiro=1),
        q("arvore", 130, 0, 0, "A", "2. Solta o E, A|volta para trás do tronco", ESC),
        q("arvore", 106, 0, -18, "QA", "3. A + Q|sai pela esquerda e atira", EXP, tiro=1, ombro=-1, alvo=(38, 112)),
        q("arvore", 130, 0, 0, "D", "4. Solta o Q, D|volta", ESC)],
    "ver-e-atirar": [
        q("arvore", 154, 0, 18, "DE", "1. Saída rápida só para ver|não atira", EXP),
        q("arvore", 130, 0, 0, "A", "2. Volta|já sabe onde ele está", ESC),
        q("arvore", 124, 0, 0, "A", "3. Muda de lado escondido|leva a mira para o lugar dele", ESC, ombro=-1),
        q("arvore", 106, 0, -18, "QA", "4. Sai por outro ângulo|mira pronta: atira", EXP, tiro=1, ombro=-1, alvo=(38, 112))],
    "bala-no-batente": [
        dict(cob="esquerda", x=176, inclina=-12, ombro=1, bate=(138, 84), circulo=(138, 84), texto="Errado|você o vê, mas a bala bate na quina", selo=("ERRADO", "#c62828"), tiro=1),
        dict(cob="esquerda", x=140, inclina=-20, circulo=(55, 98), texto="Certo|saiu até o círculo cair no inimigo", selo=("CERTO", "#2e7d32"), tiro=1)],
    "erros": [
        dict(cob="direita", x=116, inclina=18, texto="Certo|só cabeça e ombro de fora", selo=("CERTO", "#2e7d32"), tiro=1),
        dict(cob="nada", x=112, inclina=0, texto="Errado|o corpo inteiro de fora", selo=("ERRADO", "#c62828"), tiro=1),
        dict(cob="direita", x=116, inclina=18, circulo=(205, 98), texto="Certo|círculo amarelo no inimigo", selo=("CERTO", "#2e7d32")),
        dict(cob="direita", x=116, inclina=18, circulo=(112, 40), texto="Errado|círculo na parede: a bala bate nela", selo=("ERRADO", "#c62828"))]}

saida = Path(sys.argv[1])
saida.mkdir(parents=True, exist_ok=True)
for nome, cenas in PEEKS.items():
    alt = A + (160 if "teclas" in cenas[0] else 52)
    larg = len(cenas) * (L + 14) + 14
    corpo = "".join(f'<g transform="translate({14+i*(L+14)} 14)">{cena(i, p)}</g>' for i, p in enumerate(cenas))
    (saida / f"{nome}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {alt+14}" width="{larg}" font-family="Arial, sans-serif" font-weight="bold">'
        f'<rect width="100%" height="100%" rx="10" fill="#fff"/>{corpo}</svg>\n', encoding="utf-8", newline="\n")
print(len(PEEKS), "desenhos em", saida)
