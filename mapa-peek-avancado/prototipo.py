"""Protótipo só de imagem do Peek Avançado: aproveita as funções do gerar_peek.py."""
import importlib.util, json, sys
from pathlib import Path
_s = importlib.util.spec_from_file_location("base", "C:/pessoal/UGC-PUBG/mapa-peek/gerar_peek.py")
b = importlib.util.module_from_spec(_s); _s.loader.exec_module(b)
MX, MY, ORIGEM, R, girar, somar_giro, conferir = b.MX, b.MY, b.ORIGEM, b.R, b.girar, b.somar_giro, b.conferir
L = b.LINHA; C = b.POSTOS
def fica(o):
    x = (o["spawnTransform"]["translation"]["y"] - ORIGEM[1]) / 100
    return o["deviceIndex"] < 0 and (o["objectId"] in (13005, 12017) or o["objectId"] == 13001 and o["spawnTransform"]["translation"]["z"] < ORIGEM[2] - 5 or x < -38)
b.objetos[:] = [o for o in b.objetos if fica(o)]
b.BOTS.clear(); b.MODOS.clear(); b.PLACAS.clear()
parede, peca, fundo, repica, linha = b.parede, b.peca, b.fundo, b.repica, b.linha
CAIXAS, VIS, GENTE = [], {}, {}   # por posto
VERDE, AMAR, VERM, AZUL = [.2, .8, .35], [1, .82, .1], [.95, .2, .15], [.25, .55, 1]
def tapete(x0, x1, y0, y1, cor): CAIXAS.append([x0 + .01, x1 - .01, y0 + .01, y1 - .01, 0, .05, cor])
def zonas(quina, lado, curta, limite, x0=L - 2.2):
    for a, z, cor in ((0, curta, AMAR), (curta, limite, VERM)):
        tapete(x0, L, *sorted((quina + lado * a, quina + lado * z)), cor)
def ponta(posto, dist, y0, y1, olho, z=2.5):
    """Parede estreita com bot repicando nas duas pontas, visto de olho (y relativo ao posto)."""
    b.OLHO[posto] = olho; x = L + dist; c = C[posto]
    parede(x, x + .2, c + y0, c + y1, 0, z)
    for q, f in ((y0, -1), (y1, 1)): repica(posto, c + q, (x, x + .2), 0, (0, f), x + 1)
def cabeca(posto, dist, y, oid=16103, alt=1.5, escala=(1, 1), **k):
    """Cobertura de alt metros: de quem está atrás só aparece a cabeça."""
    base, topo = b.ALTURA[oid]; ez = alt / (topo - min(base, 0) if base < -.5 else topo)
    peca(oid, L + dist, C[posto] + y, 90, -base * ez if base < -.5 else 0, (*escala, ez), **k)
    b.BOTS.append((posto, L + dist + 1, C[posto] + y, 0, (20, 0)))
for y in (-18, -8, 8, 18):
    parede(L - 4, L + {-18: 28, -8: 32}.get(y, 44), y - .1, y + .1, 0, 3)
M = dict(centro=(.94, 0))
# P1 quina fina: parede no meio, sai dos dois lados, 30 cm de amarelo
c = C["P1"]; parede(L, L + .2, c - 1.5, c + 1.5, 0, 3)
tapete(L - 2.2, L, c - 1.5, c + 1.5, VERDE); zonas(c + 1.5, 1, .3, 3.3); zonas(c - 1.5, -1, .3, 3.3)
linha("P1", -4.88, -1.52); linha("P1", 1.52, 4.88)
ponta("P1", 16, -4.5, -3.05, -1.7); ponta("P1", 12, 1.9, 3.8, 1.7); fundo(L + 28, c)
# P2 primeira bala: só a cabeça aparece, três distâncias
c = C["P2"]; parede(L, L + .2, c - 4.9, c, 0, 3)
tapete(L - 2.2, L, c - 1.2, c, VERDE); zonas(c, 1, .6, 4.8); linha("P2", .02, 4.88)
cabeca("P2", 10, 3.2, 16103, **M); cabeca("P2", 17, -1.4, 16104, **M); cabeca("P2", 26, 1.5, 16103, **M)
fundo(L + 32, c)
# P3 fatiar a sala: cinco passos, cinco esconderijos
c = C["P3"]; D = L - 1.6; PASSOS = [3.2, 2.2, 1.1, 0, -1.2]
for s in (-1, 1):
    parede(L, L + .2, *sorted((c + s * 1.2, c + s * 7.9)), 0, 3)
    parede(L + 15, L + 15.2, *sorted((c, c + s * 7.9)), 0, 4)
    parede(L + .2, L + 15, c + s * 8 - .1, c + s * 8 + .1, 0, 4)
for y in (-5.2, 0, 5.2): peca(12059, L + 14.8, c + y, 90, 3 * 4 / 4.67, (5.2 / 5, 1, 4 / 4.67), centro=(2.49, .19))
for i, y in enumerate(PASSOS):
    tapete(D - .45, D + .45, y - .45, y + .45, VERDE if i == 0 else AZUL)
linha("P3", -1.18, 1.18)
ESC = [None] * 5
def quina_sala(i, x, q, lado, comp):
    """Parede de 2,5 m; o bot mostra cabeça e um ombro na ponta de dentro, visto do passo i."""
    parede(L + x, L + x + .2, *sorted((c + q, c + q + lado * comp)), 0, 2.5)
    ye = PASSOS[i]; bx = x + .2 + .55
    y = [ye + (q - lado * .03 - ye) * (bx + 1.6) / (f + 1.6) for f in (x, x + .2)]
    ESC[i] = (bx, min(y) if lado > 0 else max(y))
quina_sala(0, 1.3, -2.3, -1, 1.5); quina_sala(1, 8.5, -4.6, -1, 2.4)
quina_sala(3, 8.5, 4.6, 1, 2.4); quina_sala(4, 1.3, 2.45, 1, 1.5)
peca(16014, L + 11.4, c, 90, 0, (1, 1, .92), centro=(-.145, 0)); ESC[2] = (12.6, -.5)
# conferência em planta: cada bot só pode aparecer a partir do passo dele
def ve(ye, x, y):
    at = lambda X: ye + (y - ye) * (X + 1.6) / (x + 1.6)
    return all(-1.2 < at(X) < 1.2 for X in (0, .2))
for i, (x, y) in enumerate(ESC):
    print("bot", i + 1, (round(x, 2), round(y, 2)), "visto nos passos", [k + 1 for k, ye in enumerate(PASSOS) if any(ve(ye, x, y + d) for d in (-.25, 0, .25))])
# P4 surpresa: parede alta e muro baixo; seis saídas a distâncias diferentes
c = C["P4"]; parede(L, L + .2, c - 4.9, c - 1.3, 0, 3); parede(L, L + .2, c + 1.2, c + 4.9, 0, 1.2)
tapete(L - 2.2, L, c - 2.5, c - 1.3, VERDE); zonas(c - 1.3, 1, .6, 2.5); tapete(L - 2.2, L, c + 1.2, c + 4.8, VERDE)
linha("P4", -1.28, 1.18)
ponta("P4", 14, -3.2, -1.2, -.95); ponta("P4", 30, .2, 2.4, 3)
b.alvo_em("P4", 20, 3.9, 16104, **M); b.alvo_em("P4", 38, -2.2, 16103, **M); fundo(L + 44, c)
# P5 prova: duas quinas, quatro distâncias
c = C["P5"]; parede(L, L + .2, c - 1.3, c + 1.3, 0, 3)
tapete(L - 2.2, L, c - 1.3, c + 1.3, VERDE); zonas(c + 1.3, 1, .6, 3.5); zonas(c - 1.3, -1, .6, 3.5)
linha("P5", -4.88, -1.32); linha("P5", 1.32, 4.88)
ponta("P5", 12, 2.1, 4, 1.5); ponta("P5", 24, -4, -2, -1.5); cabeca("P5", 18, -.2, 16104, **M); cabeca("P5", 34, 3.6, 16103, **M)
fundo(L + 44, c)
# painel
SEM = list(b.objetos); CHAO = list(CAIXAS)
b.LETRAS["F"] = [(b.TL, b.BL), (b.TL, b.TR), (b.ML, b.MR)]
T = {"P1": "P1 QUINA", "P2": "P2 CABECA", "P3": "P3 FATIAR", "P4": "P4 SURPRESA", "P5": "P5 PROVA"}
b.painel(L - .1, -MY, MY, 2.95, 11.5)
for y in (-18, -8, 8, 18): b.placa(b.FACE - .25, b.FACE + .3, y - .05, y + .05, 3.02, 11.4)
for p, c in C.items():
    b.escrever(T[p], b.FACE, c - 4.7, b.LIN[6] - .48, .95)
    b.atirar(p + "_INI", "INICIAR", c - 4.8, b.LIN[5]); b.atirar(p + "_PARAR", "PARAR", c - 4.8, b.LIN[4])
    b.escrever("VEL", b.FACE, c - 4.7, b.LIN[3] - .45, .9)
    for v in range(1, 8): b.atirar(f"{p}_V{v}", str(v), c - .4 + 1.8 * (v - 1 if v < 4 else v - 5), b.LIN[3 if v < 4 else 2])
    b.escrever("CAPA", b.FACE, c - 4.7, b.LIN[1] - .45, .9); b.escrever("COLETE", b.FACE, c - 4.7, b.LIN[0] - .45, .9)
    for n in (1, 2, 3):
        for l in (1, 0): b.atirar(f"{p}_E{l}{n}", str(n), c - .4 + 1.8 * (n - 1), b.LIN[l])
for n, x, y, z in b.PLACAS:
    cor = [.1, .75, .25] if n.endswith("_V3") else [.85, .08, .08]
    CAIXAS.append([x - .2, x, y - .38, y + .38, z - .38, z + .38, cor])
print("letras até", {p: round(c - 4.7 + b.largura(T[p], .95) - c, 2) for p, c in C.items()})

if __name__ == "__main__":
    out = Path(__file__).parent
    (out / "proto.pugc").write_bytes(b.empacotar({"objects": b.objetos}))
    (out / "sem.pugc").write_bytes(b.empacotar({"objects": SEM}))
    base = json.load(open("C:/pessoal/UGC-PUBG/mapa-peek/vistas.json", encoding="utf-8"))
    P = {p: [[round(x, 2), round(y, 2), z, "vermelho"] for q, x, y, z, _ in b.BOTS if q == p] for p in C}
    P["P3"] = [[L + x, y, 0, "vermelho"] for x, y in ESC]
    eu = lambda y, x=L - .7: [[x, y, 0, "azul"]]
    def salva(nome, imagens, pessoas, planta=None, extra=[]):
        json.dump({"cores": base["cores"], "predios": {}, "pessoas": pessoas, "caixas": CAIXAS if nome == "a" else CHAO, "imagens": imagens,
                   **({"planta": planta} if planta else {})}, open(out / f"{nome}.json", "w", encoding="utf-8"), ensure_ascii=False)
    todos = sum(P.values(), [])
    jog = eu(-21.4) + eu(-13.4) + eu(3.2, D) + eu(11.2) + eu(23.9)
    lab = [[.8, -23, ["1  QUINA FINA", "12 e 16 m"], "#0d47a1", 16], [-16, -13, ["2  PRIMEIRA BALA", "10, 17 e 26 m"], "#ad1457", 15],
           [-16.5, 0, ["3  FATIAR A SALA"], "#1b5e20", 15], [-16, 13, ["4  SURPRESA", "14 a 38 m"], "#4a148c", 15],
           [-16.5, 23, ["5  PROVA", "12 a 34 m"], "#e65100", 15], [-42.7, 0, ["NASCE AQUI"], "#111", 15]]
    salva("a", {"01-geral": [["Peek Avançado: visão geral", [-54, -29, 24], [-16, -1, 0], 62]],
                "07-painel": [["Visto da mesa das armas", [-42, 0, 1.65], [L, 0, 3.4], 62], ["Botões do posto 5 (verde = velocidade ativa)", [-33, 23, 1.65], [L, 23, 6], 60]]},
          todos + jog)
    salva("pl", {}, todos + jog, dict(nome="00-planta", gente=True, esconder=[], rotas=[], rotulos=lab, centro=-6.5, meia=36))
    salva("p1", {"02-quina-fina": [["Posto 1: amarelo de só 30 cm, dos dois lados", [-29.5, C["P1"] - 2, 6], [L + 5, C["P1"], 0], 62],
                 ["Posto 1 saindo só o necessário (FPP)", [L - .6, C["P1"] + 1.7, 1.62], [L + 22, C["P1"] + 2.4, 1.3], 50]]}, P["P1"])
    salva("p2", {"03-primeira-bala": [["Posto 2: visto de trás", [-28.5, C["P2"] + 1, 5], [-12, C["P2"] + .6, 0], 62],
                 ["Posto 2 saindo (FPP): só a cabeça aparece", [L - .6, C["P2"] + .35, 1.62], [L + 17, C["P2"] + 1.9, 1.3], 46]]}, P["P2"])
    for i, y in enumerate(PASSOS):
        x, yb = ESC[i]
        salva(f"p3{i}", {f"p3-passo{i+1}": [[f"Passo {i+1} de 5: o que você passa a ver", [D, y, 1.62], [L + x, yb, 1.1], 62]]}, [P["P3"][i]])
    salva("p3", {"04-fatiar-sala": [["Posto 3 visto de cima: 5 passos no chão, 5 esconderijos (só um bot por vez)", [L - 11, 0, 15], [L + 4.5, 0, 0], 60]]}, P["P3"] + eu(3.2, D))
    salva("p4", {"05-surpresa": [["Posto 4: parede alta e muro baixo, bot sai de um lugar sorteado", [-29, C["P4"] + .6, 5.5], [-10, C["P4"], 0], 62],
                 ["Posto 4 no muro baixo (FPP)", [L - .6, C["P4"] + 2.4, 1.62], [L + 24, C["P4"] + .6, 1.2], 50]]}, P["P4"])
    salva("p5", {"06-prova": [["Posto 5: 60 segundos, duas quinas, quatro distâncias", [-29, C["P5"] + .8, 5.5], [-10, C["P5"], 0], 62],
                 ["Posto 5 pela esquerda (FPP)", [L - .6, C["P5"] - 1.55, 1.62], [L + 20, C["P5"] - 2.4, 1.3], 50]]}, P["P5"])
