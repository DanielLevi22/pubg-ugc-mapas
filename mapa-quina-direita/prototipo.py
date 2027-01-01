"""Protótipo só de imagem da estação Quina da direita: aproveita as funções do mapa-peek/gerar_peek.py.

python prototipo.py PASTA   grava em PASTA os .pugc de imagem e os JSON das vistas (não é o mapa do jogo)
"""
import importlib.util, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
_s = importlib.util.spec_from_file_location("base", RAIZ / "mapa-peek/gerar_peek.py")
b = importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
MX, MY, ORIGEM, R, girar, somar_giro, conferir = b.MX, b.MY, b.ORIGEM, b.R, b.girar, b.somar_giro, b.conferir
L = b.LINHA; P = "P3"  # a raia do meio; as laterais ficam livres para as próximas estações
b.POSTOS[P] = 0
def fica(o):
    x = (o["spawnTransform"]["translation"]["y"] - ORIGEM[1]) / 100
    return o["deviceIndex"] < 0 and (o["objectId"] in (13005, 12017) or o["objectId"] == 13001 and o["spawnTransform"]["translation"]["z"] < ORIGEM[2] - 5 or x < -38)
TODOS = list(b.objetos)  # o gerador do mapa reaproveita as mesas de armas
b.objetos[:] = [o for o in b.objetos if fica(o)]
b.BOTS.clear(); b.MODOS.clear(); b.PLACAS.clear(); b.VARIA.clear()
BOTS, MODOS = b.BOTS, b.MODOS
CAIXAS = []
VERDE, AMAR, VERM = [.2, .8, .35], [1, .82, .1], [.95, .2, .15]
AMARELO = .6   # largura do amarelo ao abrir o mapa, em metros; os botões trocam para 0,45 e 0,3
LARG = 8       # meia largura da raia
SAI = .12      # de onde o olho vê ao sair o mínimo: 12 cm para fora da quina
b.OLHO[P] = SAI
def tapete(x0, x1, y0, y1, cor): CAIXAS.append([x0 + .01, x1 - .01, y0 + .01, y1 - .01, 0, .05, cor])

# parede da quina, chão colorido e linha de tiro
b.parede(L, L + .2, -LARG + .1, 0, 0, 3)
for s in (-1, 1): b.parede(L - 4, L + 46, s * LARG - .1, s * LARG + .1, 0, 3)
tapete(L - 2.2, L, -1.2, 0, VERDE); tapete(L - 2.2, L, 0, AMARELO, AMAR); tapete(L - 2.2, L, AMARELO, LARG - .1, VERM)
b.linha(P, .02, LARG - .12)

# quatro lugares de bot: (distância, começo e fim da parede, pontas usadas)
LUGARES = []
for dist, y0, y1, pontas in ((15, -3, -.9, (1,)), (25, 1.6, 2.8, (-1, 1)), (40, -1.6, .4, (1,))):
    x = L + dist
    b.parede(x, x + .2, y0, y1, 0, 2.5)
    for f in pontas:
        b.repica(P, y1 if f > 0 else y0, (x, x + .2), 0, (0, f), x + 1); LUGARES.append(dist)
b.fundo(L + 45, 0)

# painel de botões
SEM = list(b.objetos); CHAO = list(CAIXAS)
b.LETRAS.setdefault("F", [(b.TL, b.BL), (b.TL, b.TR), (b.ML, b.MR)])
b.LETRAS.setdefault("0", [(b.TL, b.TR), (b.TR, b.BR), (b.BR, b.BL), (b.BL, b.TL)])
b.painel(L - .1, -LARG, LARG, 2.95, 15.5)
E = -7.4; at = lambda n, t, y, i: b.atirar(n, t, y, b.LIN[i])
b.escrever("QUINA DIREITA", b.FACE, E, b.LIN[9] - .48, 1.05)
at("SAIDA", "SAIDA", E, 8); at("BALA", "PRIMEIRA BALA", E, 7); at("VER", "VER E ATIRAR", E, 6)
b.escrever("DIST", b.FACE, E, b.LIN[5] - .45, .9)
for i, d in enumerate((15, 25, 40)): at(f"D{d}", str(d), E + 4.4 + 3.3 * i, 5)
b.escrever("AMARELO", b.FACE, E, b.LIN[4] - .45, .9)
for i, d in enumerate((60, 45, 30)): at(f"A{d}", str(d), E + 5.7 + 3.2 * i, 4)
b.escrever("VEL", b.FACE, E, b.LIN[3] - .45, .9)
for v in range(1, 8): at(f"V{v}", str(v), E + 3 + 1.7 * (v - 1), 3)
for t, i in (("CAPA", 2), ("COLETE", 1)):
    b.escrever(t, b.FACE, E, b.LIN[i] - .45, .9)
    for n in (1, 2, 3): at(f"{t}{n}", str(n), E + 5.2 + 1.8 * (n - 1), i)
at("LIMPAR", "LIMPAR", E, 0); at("SEM", "SEM", E + 6.5, 0)
ACESOS = ("SAIDA", "D15", "A60", "V3", "CAPA2", "COLETE2")
for n, x, y, z in b.PLACAS:
    CAIXAS.append([x - .2, x, y - .38, y + .38, z - .38, z + .38, [.1, .75, .25] if n in ACESOS else [.85, .08, .08]])

if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(exist_ok=True)
    (out / "proto.pugc").write_bytes(b.empacotar({"objects": b.objetos}))
    (out / "sem.pugc").write_bytes(b.empacotar({"objects": SEM}))
    cores = json.load(open(RAIZ / "mapa-peek/vistas.json", encoding="utf-8"))["cores"]
    gente = [[round(x, 2), round(y, 2), z, "vermelho"] for _, x, y, z, _ in BOTS]
    atras, fora = [[L - .7, -.45, 0, "azul"]], [[L - .6, SAI, 0, "azul"]]
    def salva(nome, imagens, pessoas, caixas=CHAO, planta=None):
        json.dump({"cores": cores, "predios": {}, "pessoas": pessoas, "caixas": caixas, "imagens": imagens, **({"planta": planta} if planta else {}),
                   "olhos": {P: [["escondido", L - .7, -.45, 1.65], ["escondido no fundo do verde", L - 2.1, -.4, 1.65], ["saiu", L - .6, SAI, 1.6],
                                 ["fim do amarelo", L - .6, AMARELO, 1.6]]}}, open(out / f"{nome}.json", "w", encoding="utf-8"), ensure_ascii=False)
    alvo = [L + 25, .7, 1.3]
    salva("geral", {"01-geral": [["Quina da direita: visão geral", [-50, -15, 15], [-8, 1, 0], 58]]}, gente + atras, CAIXAS)
    salva("jogo", {"02-escondido-e-saindo": [["No verde (FPP): nenhum bot à vista", [L - .7, -.45, 1.65], [L + 25, .7, 1.6], 70],
                                            ["No amarelo (FPP): os quatro lugares (no jogo, um bot por vez)", [L - .6, SAI, 1.6], [L + 25, .7, 1.6], 40]]}, gente)
    salva("chao", {"03-chao": [["Por trás: verde, amarelo (60 cm para começar) e vermelho", [L - 5.2, 1.6, 3.4], [L - .3, .5, .3], 62],
                               ["O que o inimigo a 15 m vê de você", [L + 15, BOTS[0][2], 1.6], [L, .2, 1.1], 16]]}, fora)
    for i, n in ((0, 15), (1, 25), (3, 40)):
        salva(f"d{n}", {f"d{n}": [[f"Primeira bala a {n} m (imagem aproximada)", [L - .6, SAI, 1.6], [BOTS[i][1], BOTS[i][2], 1.35], 24]]}, [gente[i]])
    salva("painel", {"05-painel": [["Botões, vistos da mesa das armas", [-40, 0, 1.65], [L, 0, 6.5], 58]]}, [], CAIXAS)
    rot = [[L - 6.5, -.6, ["VOCÊ"], "#0d47a1", 16], [L + 15, -5.4, ["15 m"], "#b71c1c", 16], [L + 25, 5.4, ["25 m, dos", "dois lados"], "#b71c1c", 16],
           [L + 40, -4, ["40 m"], "#b71c1c", 16], [-16, 18, ["livre para a", "próxima estação"], "#555", 16], [-16, -18, ["livre para a", "próxima estação"], "#555", 16], [-42, 0, ["ARMAS"], "#111", 16]]
    salva("planta", {}, gente + atras, CHAO, dict(nome="00-planta", gente=True, esconder=[], rotas=[], rotulos=rot, centro=-9, meia=33))
    print("bots", [(d, round(x - L, 2), round(y, 2)) for d, (_, x, y, *_r) in zip(LUGARES, BOTS)], "| peças", len(b.objetos))
    print("ids", *sorted({str(o["objectId"]) for o in b.objetos} | {"16042"}))
