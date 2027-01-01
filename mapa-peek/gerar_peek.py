"""Gera a estação de peek do centro de treino: peek.pugc.

python gerar_peek.py

Só usa a biblioteca padrão do Python e o programa openssl (vem com o Git).
Medidas em metros. x = direção do tiro, +y = direita de quem atira, z = altura.
Um jogador por vez. Cinco postos, cada um para um tipo de peek (técnicas em docs/peeks.md).
"""
import json
import math
import struct
import subprocess
import zlib
from pathlib import Path

VERSAO_JOGO = "2612.1.1"
ORIGEM = (51000.0, 45000.0, 8000.0)  # ponto zero em cm; plataforma suspensa sobre a ilha
NOME = "Treino de Peek"
MX, MY = 36, 28  # muros em x = MX e y = ±MY
TRAS = -48.5  # muro de trás: 26 m até o painel, para ver as opções sem mirar para cima
R = math.sqrt(0.5)
GIRO_90 = (0, 0, R, R)

objetos, ligacoes, chaves = [], {}, {}


# ---------------------------------------------------------------- geometria
def girar(q, v):
    x, y, z, w = q
    cruz = lambda a, b: (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
    t = [2 * c for c in cruz((x, y, z), v)]
    u = cruz((x, y, z), t)
    return [v[i] + w * t[i] + u[i] for i in range(3)]


def somar_giro(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (aw*bx + ax*bw + ay*bz - az*by, aw*by - ax*bz + ay*bw + az*bx,
            aw*bz + ax*by - ay*bx + az*bw, aw*bw - ax*bx - ay*by - az*bz)


def yaw(graus):
    return (0, 0, math.sin(math.radians(graus) / 2), math.cos(math.radians(graus) / 2))


def eixos(X, Y, Z):
    """Giro que leva os eixos da peça para as direções X, Y e Z (base ortonormal direta)."""
    m = [[X[i], Y[i], Z[i]] for i in range(3)]
    assert all(abs(X[(i+1) % 3]*Y[(i+2) % 3] - X[(i+2) % 3]*Y[(i+1) % 3] - Z[i]) < 1e-6 for i in range(3))
    q = [math.sqrt(max(0, 1 + a*m[0][0] + b*m[1][1] + c*m[2][2])) / 2
         for a, b, c in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1), (1, 1, 1))]
    k = q.index(max(q))
    d = 4 * q[k]
    x, y, z = m[2][1] - m[1][2], m[0][2] - m[2][0], m[1][0] - m[0][1]
    a, b, c = m[0][1] + m[1][0], m[0][2] + m[2][0], m[1][2] + m[2][1]
    return ((q[0], a/d, b/d, x/d), (a/d, q[1], c/d, y/d), (b/d, c/d, q[2], z/d), (x/d, y/d, z/d, q[3]))[k]


def objeto(oid, indice, pos, rot=(0, 0, 0, 1), escala=(1, 1, 1), nome="", props=None):
    x, y, z = pos
    mundo = (ORIGEM[0] - y * 100, ORIGEM[1] + x * 100, ORIGEM[2] + z * 100)
    o = {"objectId": oid, "deviceIndex": indice, "userDeviceName": nome,
         "spawnTransform": {"rotation": {k: round(v, 8) for k, v in zip("xyzw", somar_giro(GIRO_90, rot))},
                            "translation": {k: round(v, 3) for k, v in zip("xyz", mundo)},
                            "scale3D": {k: round(v, 3) for k, v in zip("xyz", escala)}},
         "spawnWeight": 1, "groupId": -1}
    if props is not None:
        o["devicePropertyData"] = json.dumps(props, separators=(",", ":"))
    objetos.append(o)


def peca(oid, x, y, graus=0, z=0.0, escala=(1, 1, 1), centro=(0, 0)):
    """Peça em pé; centro = deslocamento entre o pivô e o meio da peça, para posicionar pelo meio."""
    dx, dy, _ = girar(yaw(graus), (centro[0] * escala[0], centro[1] * escala[1], 0))
    objeto(oid, -1, (x - dx, y - dy, z), yaw(graus), escala)


def placa(x0, x1, y0, y1, z0, z1):
    """Bloco reto entre os dois cantos, feito com o piso nativo (10x10x0,2 m ou 5x10x0,2 m)."""
    ini, tam = (x0, y0, z0), (x1 - x0, y1 - y0, z1 - z0)
    fino, menor, maior = sorted(range(3), key=lambda i: tam[i])
    oid, base = (13001, 10) if tam[menor] >= 1 else (13002, 5)
    versor = lambda i: tuple(float(i == j) for j in range(3))
    X, Y = versor(menor), versor(maior)
    Z = tuple(X[(i+1) % 3]*Y[(i+2) % 3] - X[(i+2) % 3]*Y[(i+1) % 3] for i in range(3))
    escala = (tam[menor] / base, tam[maior] / 10, tam[fino] / 0.2)
    assert min(escala) >= 0.1 - 1e-9, (tam, escala)
    # pivô: canto X0, Y máximo, Z0 da peça
    pos = [ini[i] + (tam[i] if i == maior else 0) + (tam[i] if Z[i] < 0 else 0) for i in range(3)]
    objeto(oid, -1, pos, eixos(X, Y, Z), escala)


def parede(x0, x1, y0, y1, z0, z1):
    """Parede reta com o painel branco do campo de treino (12016: 4,04 x 0,26 x 5,34 m, topo em 2,32).
    No chão ela fica enterrada em vez de achatada (ou esticada, se passar de 5,34 m); no alto é achatada."""
    em_x = x1 - x0 > y1 - y0
    comp, fino = (x1 - x0, y1 - y0) if em_x else (y1 - y0, x1 - x0)
    n = max(1, round(comp / 4.5))
    ez = max(1, z1 / 5.34) if z0 == 0 else (z1 - z0) / 5.34
    for i in range(n):
        meio = comp / n * (i + 0.5)
        x, y = (x0 + meio, (y0 + y1) / 2) if em_x else ((x0 + x1) / 2, y0 + meio)
        peca(12016, x, y, 0 if em_x else 90, z1 - 2.32 * ez, (comp / n / 4.04, fino / 0.26, ez), centro=(0, 0.15))


# ---------------------------------------------------------------- dispositivos
def dispositivo(nome, oid, x, y, z, graus=0, escala=(1, 1, 1), **props):
    indice = 1 + sum(k[0] == oid for k in chaves.values())
    assert nome not in chaves, nome
    chaves[nome] = (oid, indice)
    objeto(oid, indice, (x, y, z), yaw(graus), escala, nome,
           props={"activationRoundPhase": "DeviceCreation", **props})


def ligar(origem, gatilho, destino, acao):
    ref = lambda n, e: {"deviceInstanceId": dict(zip(("objectId", "deviceIndex"), chaves[n])), "eventName": e}
    ligacoes.setdefault((origem, gatilho), {"eventId": ref(origem, gatilho), "relationEventId": []})[
        "relationEventId"].append(ref(destino, acao))


def alvo(tipo, equipe=1):
    return {"targetType": tipo, "teamId": equipe, "squadMemberId": 1, "targetPlayerTag": ""}


def item(nome, quantidade=1):
    return {"itemId": f"Item_{nome}_C", "itemCount": quantidade}


# ---------------------------------------------------------------- cenário da estação de peek
# x = direção do tiro, +y = direita de quem atira. LINHA = onde fica a cobertura de cada posto.
LINHA = -22.0
POSTOS = {"P1": -23, "P2": -13, "P3": 0, "P4": 13, "P5": 23}  # centro de cada raia (10 m de largura; a do P3 tem 16)
AREAS = []  # (posto, "curta"|"funda", x0, x1, y0, y1)
BOTS = []  # (posto, x, y, z do piso, (dx, dy) até o esconderijo). x, y = onde ele se mostra
MODOS = []  # um por bot, na mesma ordem: {"PARADO": ponto, "PEEK": (dentro, fora), "ANDANDO": (ponta, ponta)}
LUGARES = []  # (posto, x0, x1, y0, y1): onde o jogador fica, marcado em verde

for i in range(-2, 8):
    for j in range(6):
        placa(-40 + 10*i, -30 + 10*i, -30 + 10*j, -20 + 10*j, -0.3, -0.1)
for i in range(-1, 5):  # piso de estande de tiro
    for j in range(3):
        peca(13005, -32.3 + 16.15*i, -22.15 + 22.15*j, 0, -0.1)
# Muro em volta: 12017 (concreto do campo de treino, 244 triângulos). Os contêineres de antes tinham até 7.618 cada
# e eram 84% dos triângulos do mapa.
for i in range(17):
    for y in (-MY - 0.4, MY + 0.4):
        peca(12017, TRAS - 0.6 + 5.04 * (i + 0.5), y, 0, 0, (5.04 / 3.97, 1, 2), centro=(0, 0.14))
for i in range(11):
    for x in (TRAS - 0.3, MX + 0.4):
        peca(12017, x, -MY - 0.15 + 5.12 * (i + 0.5), 90, 0, (5.12 / 3.97, 1, 2), centro=(0, 0.14))


def fundo(x, c):
    """Parede de tijolo de 10 m atrás dos alvos: mostra onde os tiros bateram."""
    for y in (c - 2.5, c + 2.5):
        peca(12059, x, y, 90, 3, centro=(2.49, 0.19))


# base e topo de cada cobertura baixa, em metros (medidos na malha); o carro 16107 já tem 1,56 m
ALTURA = {16003: (-0.17, 1.22), 16023: (0, 0.92), 16103: (0, 1), 16104: (0, 1), 16083: (-0.51, 0.51), 16119: (-0.51, 0.51)}


def alvo_em(posto, dist, y, oid, graus=90, z=0.0, escala=(1, 1, 1), centro=(0, 0), anda=None):
    """Cobertura baixa com um bot atrás. No PEEK ele some para longe, atrás da parede do fundo, e volta no mesmo lugar: de quem atira, parece
    que agachou e levantou (não há como agachar um bot depois de nascido). anda = (y inicial, y final, recuo) do modo ANDANDO, no eixo do posto."""
    c = POSTOS[posto]
    if oid in ALTURA:  # todas com 1,4 m: de um bot em pé aparecem só cabeça e ombros
        base, topo = ALTURA[oid]
        ez = 1.4 / (topo - min(base, 0) if base < -0.5 else topo)
        z, escala = (-base * ez if base < -0.5 else 0), (*escala[:2], ez)
    peca(oid, LINHA + dist, c + y, graus, z, escala, centro)
    x = LINHA + dist + (1.8 if oid == 16107 else 1.4)  # sem encostar na cobertura
    # O esconderijo fica no fim do terreno. Salto curto o jogo suaviza (o bot desliza até o ponto): com 3 m e um ponto diferente a
    # cada volta, ele vinha em diagonal e parecia andar (usuário, 2026-12-31). Salto longo troca de lugar de uma vez.
    some = MX - 1.5
    BOTS.append((posto, x, c + y, 0, (some - x, 0)))
    y0, y1, recuo = anda or ((1, 4.3, 0) if y > 0 else (-4.3, -1, 0))
    MODOS.append({"PARADO": (x, c + y, 0), "PEEK": ((some, c + y, 0), (x, c + y, 0)),
                  "ANDANDO": ((x + recuo, c + y0, 0), (x + recuo, c + y1, 0))})


def areas(posto, quina, lado, limite):
    """Área curta (0,6 m a partir da quina) e funda (dali até o limite). lado = +1 direita, -1 esquerda."""
    for nome, a, b in (("curta", 0, 0.6), ("funda", 0.6, limite)):
        y0, y1 = sorted((quina + lado * a, quina + lado * b))
        AREAS.append((posto, nome, LINHA - 2.2, LINHA, y0, y1))


def linha(posto, y0, y1, x=0.1):
    """Linha de tiro: barreira vermelha de 0,55 m. Segura quem avança e não atrapalha o tiro, nem agachado."""
    n = max(1, round((y1 - y0) / 2))
    larg = (y1 - y0) / n
    for i in range(n):
        peca(16103, LINHA + x, POSTOS[posto] + y0 + larg * (i + 0.5), 90, 0, (larg / 2, 0.4, 0.55), centro=(0.94, 0))


# De onde o jogador olha ao sair no peek: 0,6 m atrás da linha e este tanto para o lado (no P3, conforme a porta)
OLHO = {"P1": 0.35, "P2": -0.35, "P3": 1.55, "P4": -0.95}


ENCOSTO = 0.55  # do centro do corpo à parede; com menos, o jogo pode empurrar o bot ao teletransportar


def repica(posto, quina, faces, z, fora, fundo, anda=None, porta=1, some=0.95):
    """Bot na ponta de um cover alto, mostrando só cabeça e um ombro (formato aprovado pelo usuário, 2026-12-31).
    quina = ponta do cover; faces = frente e costas dele. Se fora é em y: quina em y e faces em x; se fora é em x, o contrário.
    O bot fica encostado (ENCOSTO metros atrás): longe do cover, cada ângulo mostrava um tanto diferente do corpo.
    fundo = fileira do modo ANDANDO, que vai 2,3 m para dentro e 2 m para fora (ou anda = as duas pontas)."""
    eixo = 1 if fora[1] else 0
    olho = (LINHA - 0.6, POSTOS[posto] + OLHO[posto] * porta)
    sinal, sul = fora[eixo], 1 if faces[-1] > olho[1 - eixo] else -1
    fila = (max(faces) if sul > 0 else min(faces)) + ENCOSTO * sul
    mostra = quina + sinal * (0.12 if z else 0.03)  # onde o centro do corpo deve parecer estar, visto do olho
    fora_em = sinal * max(sinal * (olho[eixo] + (mostra - olho[eixo]) * (fila - olho[1 - eixo]) / (f - olho[1 - eixo])) for f in faces)
    em = lambda v, prof=fila: (prof, v, z) if eixo else (v, prof, z)
    BOTS.append((posto, *em(fora_em), (-some * fora[0], -some * fora[1])))
    MODOS.append({"PARADO": em(fora_em), "PEEK": (em(fora_em - some * sinal), em(fora_em)),
                  "ANDANDO": anda or (em(quina - 2.3 * sinal, fundo), em(quina + 2 * sinal, fundo))})


def espia(posto, dist, y0, y1):
    """Parede estreita no meio da raia, com um bot repicando em cada ponta."""
    c = POSTOS[posto]
    x = LINHA + dist
    parede(x, x + 0.2, c + y0, c + y1, 0, 2.5)
    for recuo, quina, fora in ((0.7, y0, -1), (1.6, y1, 1)):  # no ANDANDO, um atrás do outro, para não se baterem
        repica(posto, c + quina, (x, x + 0.2), 0, (0, fora), x + recuo)


def lugar(posto, y0, y1):
    LUGARES.append((posto, LINHA - 1.3, LINHA - 0.1, POSTOS[posto] + y0, POSTOS[posto] + y1))


for y in (-18, -8, 8, 18):  # divisórias entre os postos; as do P3 seguem mais altas como parede do pátio
    parede(LINHA - 4, LINHA + {-18: 16, 18: 3}.get(y, 0), y - 0.1, y + 0.1, 0, 3)

# P1: parede alta, sai pela direita, alvo a 25 m
c = POSTOS["P1"]
parede(LINHA, LINHA + 0.2, c - 5, c, 0, 3)
areas("P1", c, 1, 3)
fundo(LINHA + 29, c)
alvo_em("P1", 25, -3, 16023)
alvo_em("P1", 25, 3.7, 16023)
espia("P1", 22, -0.2, 2.4)
lugar("P1", -1, 0)
linha("P1", 0.02, 4.88)

# P2: parede alta, sai pela esquerda, alvo a 12 m
c = POSTOS["P2"]
parede(LINHA, LINHA + 0.2, c, c + 4.9, 0, 3)
areas("P2", c, -1, 3)
fundo(LINHA + 16, c)
alvo_em("P2", 12, 3, 16003)
alvo_em("P2", 12, -3.7, 16119, escala=(1.5, 1.1, 1))
espia("P2", 8, -2.2, 0.4)
lugar("P2", 0, 1)
linha("P2", -4.88, -0.02)

# P3: pátio de dois andares (16 x 21 m, sem teto para a luz entrar), visto por duas portas. Bots no térreo, em três janelas
# no alto da frente e em duas janelas no alto de cada lado. r = distância até a parede das portas.
c = POSTOS["P3"]
ALTO, PISO = 6.4, 3.0  # altura das paredes e piso do andar de cima
parede(LINHA, LINHA + 0.2, c - 1.2, c + 1.2, 0, 3)
for s in (-1, 1):
    parede(LINHA, LINHA + 0.2, *sorted((c + s * 2.8, c + s * 7.9)), 0, 3)
    areas("P3", c + s * 1.2, s, 1.6)
    parede(LINHA + 0.2, LINHA + 9, c + s * 8 - 0.1, c + s * 8 + 0.1, 0, ALTO)
    for i in range(2):  # tijolo atrás das janelas: branco sobre branco escondia o vão e o bot
        peca(12059, LINHA + 12.1 + 5.94 * i, c + s * 8, 0, 3 * ALTO / 4.67, (5.94 / 5, 1, ALTO / 4.67), centro=(2.49, 0.19))
for y in (-5.4, 0, 5.4):
    peca(12059, LINHA + 21, c + y, 90, 3 * ALTO / 4.67, (5.4 / 5, 1, ALTO / 4.67), centro=(2.49, 0.19))
lugar("P3", -1.2, -0.2)
lugar("P3", 0.2, 1.2)
linha("P3", -2.78, -1.22)
linha("P3", 1.22, 2.78)


def fachada(vaos, ini, fim, z0, z1, por_):
    """Parede com vãos: por_(a, b, z0, z1) constrói cada pedaço. vaos = [(a, b)], abertos de z0 a z1."""
    cortes = [ini, *(v for vao in vaos for v in vao), fim]
    for a, b in zip(cortes[::2], cortes[1::2]):
        por_(a, b, z0, z1)


frente = lambda a, b, z0, z1: parede(LINHA + 17, LINHA + 17.2, c + a, c + b, z0, z1)
fachada([(-3.8, -2.2), (2.2, 3.8)], -7.9, 7.9, 0, PISO, frente)  # térreo do prédio do fundo, com duas portas
for s in (-1, 1):
    frente(*sorted((s * 2.2, s * 3.8)), 2.4, PISO)
frente(-6.2, 6.2, PISO, PISO + 0.8)  # peitoril de 0,8 m
fachada([(-5.9, -4.1), (-0.9, 0.9), (4.1, 5.9)], -6.2, 6.2, PISO + 0.8, 5.7, frente)
frente(-6.2, 6.2, 5.7, ALTO)  # os corredores do lado se abrem para esta sala
peca(13010, LINHA + 19.1, c, 0, PISO, (3.8 / 36.06, 15.8 / 39.57, 0.2), centro=(0, 0.215))  # piso de cima
for s in (-1, 1):  # corredor alto de cada lado, com duas janelas para o pátio
    lateral = lambda a, b, z0, z1: parede(LINHA + a, LINHA + b, c + s * 6.1 - 0.1, c + s * 6.1 + 0.1, z0, z1)
    lateral(9, 12.7, 0, PISO)
    lateral(15, 17, 0, PISO)
    lateral(12.7, 15, 2.4, PISO)  # vão embaixo do corredor: é para onde o bot da parede do térreo recua
    lateral(9, 17, PISO, PISO + 0.8)
    fachada([(10, 11.8), (13.2, 15)], 9, 17, PISO + 0.8, 5.7, lateral)
    lateral(9, 17, 5.7, ALTO)
    parede(LINHA + 9, LINHA + 9.2, *sorted((c + s * 6.2, c + s * 7.9)), 0, ALTO)
    placa(LINHA + 9.2, LINHA + 17.25, *sorted((c + s * 6.2, c + s * 7.9)), PISO - 0.2, PISO)
    parede(LINHA + 12.5, LINHA + 12.7, *sorted((c + s * 4.2, c + s * 6)), 0, 2.5)  # cobertura do térreo
    fila = 0.9 if s > 0 else 0  # um lado anda mais atrás que o outro, para não se baterem
    predio = (LINHA + 17, LINHA + 17.2)
    repica("P3", c + s * 1.3, (LINHA + 8.33, LINHA + 9.67), 0, (0, s), LINHA + 10.2 + fila, porta=s, some=0.85)  # lateral da caixa
    repica("P3", c + s * 4.2, (LINHA + 12.5, LINHA + 12.7), 0, (0, -s), LINHA + 13.2 + fila, porta=s)  # ponta da parede do térreo
    repica("P3", c + s * 2.2, predio, 0, (0, s), LINHA + 17.9 + fila, porta=s)  # porta do prédio
    repica("P3", c + s * 4.1, predio, PISO, (0, s), LINHA + 18.8, porta=s)  # janela alta da frente
    # janelas altas do lado; no ANDANDO, cada um passa pelas duas, um rente à parede de fora e outro à de dentro
    lado = lambda y, r0, r1: ((LINHA + r0, c + s * y, PISO), (LINHA + r1, c + s * y, PISO))
    corredor = (c + s * 6, c + s * 6.2)
    repica("P3", LINHA + 10, corredor, PISO, (1, 0), 0, lado(6.65, 9.7, 16), s)
    repica("P3", LINHA + 13.2, corredor, PISO, (1, 0), 0, lado(7.45, 10.5, 17.2), s)
repica("P3", c + 0.9, predio, PISO, (0, -1), LINHA + 17.9)  # janela alta do meio
peca(16014, LINHA + 9, c, 90, 0, (1, 1, 1.3), centro=(-0.145, 0))  # caixa no meio, 2,6 x 1,3 x 1,9 m: mais baixa, a cabeça de quem se esconde aparecia

# P4: parede alta à esquerda (CDE CAQ) e muro baixo à direita (bad boy de 5 teclas), alvo a 50 m
c = POSTOS["P4"]
parede(LINHA, LINHA + 0.2, c - 4.9, c - 1.3, 0, 3)
areas("P4", c - 1.3, 1, 2.3)
parede(LINHA, LINHA + 0.2, c + 1.2, c + 4.9, 0, 1.2)
fundo(LINHA + 54, c)
alvo_em("P4", 50, -3, 16103, centro=(0.94, 0))
espia("P4", 46, -0.9, 1.7)
alvo_em("P4", 50, 3.5, 16104, centro=(0.94, 0))
lugar("P4", -2.3, -1.3)
lugar("P4", 2.2, 3.8)
linha("P4", -1.28, 1.18)

# P5: carro (bad boy de 4 teclas dos dois lados), alvo a 40 m
c = POSTOS["P5"]
peca(16110, LINHA + 1, c, 0)
fundo(LINHA + 44, c)
alvo_em("P5", 40.9, -3.7, 16083, escala=(1.5, 1.1, 1))
alvo_em("P5", 40, 0, 16107, 0, anda=(-2.2, 2.2, 1.1))
alvo_em("P5", 40.9, 3.5, 16003, escala=(1.5, 1, 1))
lugar("P5", -2.2, -1.2)
lugar("P5", 1.2, 2.2)
linha("P5", -4.88, -2.45, 1)
linha("P5", 2.45, 4.98, 1)

# ---------------------------------------------------------------- placas: painel de tijolo, letras e alvo de atirar
# O editor não tem texto livre. Cada traço da letra é um piso 13002 visto de topo: a borda é creme e lisa, e aparece de
# longe (o cubo 16200 some a poucos metros). O traço precisa ter 0,5 m ou mais, então a letra tem 0,9 m ou mais.
# Pontos: coluna 0 a 1 (esquerda a direita), linha 0 a 2 (base ao topo).
TL, TR, ML, MR, BL, BR, TC, MC, BC = (0, 2), (1, 2), (0, 1), (1, 1), (0, 0), (1, 0), (.5, 2), (.5, 1), (.5, 0)
LETRAS = {"A": [(BL, TL), (BR, TR), (TL, TR), (ML, MR)], "C": [(TL, BL), (TL, TR), (BL, BR)],
          "B": [(BL, TL), ((-.3, 2), (.85, 2)), ((.85, 2), (.85, 1)), ((0, 1), MR), (MR, BR), ((-.3, 0), BR)],
          "D": [(BL, TL), ((-.3, 2), TR), (TR, BR), ((-.3, 0), BR)], "E": [(TL, BL), (TL, TR), (ML, MR), (BL, BR)],
          "G": [(TL, BL), (TL, TR), (BL, BR), (MR, BR)], "I": [(BC, TC)], "K": [(BL, TL), (ML, TR), (ML, BR)],
          "L": [(TL, BL), (BL, BR)], "M": [(BL, TL), (BR, TR), (TL, MC), (TR, MC)], "N": [(BL, TL), (BR, TR), (TL, BR)],
          "O": [(BL, TL), (BR, TR), (TL, TR), (BL, BR)], "P": [(BL, TL), (TL, TR), (ML, MR), (TR, MR)],
          "Q": [(BL, TL), (BR, TR), (TL, TR), (BL, BR), ((.45, .8), (1.25, -.35))],
          "R": [(BL, TL), (TL, TR), (ML, MR), (TR, MR), ((.2, 1), BR)],
          "S": [(TL, TR), (TL, ML), (ML, MR), (MR, BR), (BL, BR)], "T": [(TL, TR), (BC, TC)],
          "U": [(BL, TL), (BR, TR), (BL, BR)], "V": [(TL, BC), (TR, BC)], "Y": [(TL, MC), (TR, MC), (MC, BC)],
          "Z": [(TL, TR), (TR, BL), (BL, BR)], "1": [(BR, TR), (TR, (0, 1.1))], "2": [(TL, TR), (TR, MR), (ML, MR), (ML, BL), (BL, BR)],
          "3": [(TL, TR), (ML, MR), (BL, BR), (TR, BR)], "4": [(TL, ML), (ML, MR), (TR, BR)],
          "5": [(TL, TR), (TL, ML), (ML, MR), (MR, BR), (BL, BR)], "6": [(TL, TR), (TL, BL), (ML, MR), (MR, BR), (BL, BR)],
          "7": [(TL, TR), (TR, (.3, 0))], " ": []}
PLACAS = []  # (nome, x, y, z): pé de cada alvo de atirar


def medidas(letra, alt):
    """Grossura do traço, distância entre os eixos das hastes e largura total da letra."""
    t = alt / 6
    w = 0 if letra in "I " else (0.62 if letra in "MN" else 0.45) * alt
    return t, w, w + t


def largura(texto, alt):
    return sum(medidas(c, alt)[2] + alt / 5 for c in texto) - alt / 5


def escrever(texto, x, y, z, alt, lado=1):
    """x = face do painel, y = começo do texto, z = base. lado = +1 para quem olha para +x, -1 para quem olha para -x."""
    for letra in texto:
        t, w, total = medidas(letra, alt)
        for i, (p, q) in enumerate(LETRAS[letra]):
            (y0, z0), (y1, z1) = [(lado * (t / 2 + c * w), t / 2 + l * (alt - t) / 2) for c, l in (p, q)]
            comp = math.hypot(y1 - y0, z1 - z0)
            uy, uz = (y1 - y0) / comp, (z1 - z0) / comp
            sobra = t / 2 - 0.012  # fecha as quinas; 1,2 cm a menos para a ponta não ficar no plano do outro traço
            comp += 2 * sobra
            assert comp >= 0.5, (letra, comp)
            X, Y = (0, uy, uz), (-lado, 0, 0)  # comprimento da peça ao longo do traço; profundidade para dentro do painel
            Z = tuple(X[(k+1) % 3]*Y[(k+2) % 3] - X[(k+2) % 3]*Y[(k+1) % 3] for k in range(3))
            frente = x - lado * (0.06 + 0.012 * i)  # cada traço num plano, para não piscar no cruzamento
            pos = [frente, y + y0 - uy * sobra - Z[1] * t / 2, z + z0 - uz * sobra - Z[2] * t / 2]
            objeto(13002, -1, pos, eixos(X, Y, Z), (comp / 5, 0.1, t / 0.2))
        y += lado * (total + alt / 5)


def painel(x, y0, y1, z0, z1):
    """Muro de tijolo com o meio em x (0,4 m de espessura)."""
    n = round((y1 - y0) / 5)
    larg, ez = (y1 - y0) / n, (z1 - z0) / 4.7
    for i in range(n):
        peca(12059, x, y0 + larg * (i + 0.5), 90, z0 + 3 * ez, (larg / 5, 1, ez), centro=(2.49, 0.19))


def atirar(nome, texto, y, z):
    """Botão vermelho de atirar no painel da frente e, ao lado, o que ele faz. y = começo, z = meio da linha."""
    PLACAS.append((nome, FACE, y + 0.4, z))
    escrever(texto, FACE, y + 0.95, z - 0.45, 0.9)


TITULOS = {"P1": "P1 DIREITA", "P2": "P2 ESQUERDA", "P3": "P3 SALA", "P4": "P4 MURO", "P5": "P5 CARRO"}
FACE = LINHA - 0.3  # face do painel, no alto da cobertura, virada para quem treina
LIN = [3.6 + 1.2 * i for i in range(10)]  # meio de cada linha, de baixo para cima
painel(LINHA - 0.1, -MY, MY, 2.95, 15)
for y in (-18, -8, 8, 18):  # faixa clara entre um posto e outro
    placa(FACE - 0.25, FACE + 0.3, y - 0.05, y + 0.05, 3.02, 14.9)
for posto, c in POSTOS.items():
    escrever(TITULOS[posto], FACE, c - 4.7, LIN[9] - 0.48, 0.95)
    atirar(posto + "_UM", "1 BOT", c - 4.8, LIN[8])
    atirar(posto + "_TODOS", "TODOS", c + 0.25, LIN[8])
    atirar(posto + "_PARADO", "PARADO", c - 4.8, LIN[7])
    atirar(posto + "_PEEK", "PEEK", c + 1, LIN[7])
    atirar(posto + "_VARIADO", "PEEK VARIADO", c - 4.8, LIN[6])
    atirar(posto + "_ANDANDO", "ANDANDO", c - 4.8, LIN[5])
    escrever("VEL", FACE, c - 4.7, LIN[4] - 0.45, 0.9)  # vale para PEEK, PEEK VARIADO e ANDANDO
    for v in range(1, 8):
        # 1 a 3 ao lado do nome, 4 a 7 embaixo, nas mesmas colunas
        atirar(f"{posto}_VEL_{v}", str(v), c - 0.4 + 1.8 * (v - 1 if v < 4 else v - 5), LIN[4 if v < 4 else 3])
    for tipo, texto, linha_, inicio in (("CAPA", "CAPA", LIN[2], 4.4), ("COLETE", "COLETE", LIN[1], 4.4)):
        escrever(texto, FACE, c - 4.7, linha_ - 0.45, 0.9)
        for n in (1, 2, 3):
            atirar(f"{posto}_{tipo}_{n}", str(n), c - 4.8 + inicio + 1.8 * (n - 1), linha_)
    atirar(posto + "_LIMPAR", "LIMPAR", c - 4.8, LIN[0])
    atirar(posto + "_SEM", "SEM", c + 1.4, LIN[0])

# ---------------------------------------------------------------- mesas com todas as armas e acessórios (as do TDM, mapa-porto)
AC = "Attach_Weapon_"
ARMAS = [("AR", "ACE32 AK47 AUG BerylM762 FAMASG2 G36C Groza HK416 K2 M16A4 Mk47Mutant QBZ95 SCAR-L"),
         ("DMR", "Dragunov FNFal Mini14 Mk12 Mk14 SKS VSS"), ("SR", "AWM Kar98k L6 M24 Win1894"),
         ("LMG", "M249 MG3 RPD"), ("SMG", "JS9 MP5K MP9 P90 Thompson UMP UZI Vector")]
FUNDO = [a for _, nomes in ARMAS for a in nomes.split()]
ESPINGARDAS = "Berreta686 DP12 OriginS12 Saiga12 Winchester".split() + ["Crossbow", "Pan", "Machete"]
PISTOLAS = "DesertEagle G18 M9 NagantM1895 Sawnoff vz61Skorpion".split() + ["Cowbar", "Sickle"]
ACESSORIOS = [
    *(f"Upper_{n}" for n in ("DotSight_01", "Holosight", "Aimpoint", "Scope3x", "ACOG_01", "Scope6x", "PM2_01",
                             "CQBSS", "DualOptic_4x1x", "Thermal")),
    *(f"Lower_{n}" for n in ("Foregrip", "HalfGrip", "LightweightForeGrip", "ThumbGrip", "TiltedGrip",
                             "LaserPointer")),
    "Stock_AR_Composite", "Stock_AR_HeavyStock", "Stock_SniperRifle_BulletLoops", "Stock_SniperRifle_CheekPad",
    "Stock_UZI",
    *(f"Muzzle_{t}_{n}" for n in ("Large", "Medium", "SniperRifle") for t in ("Compensator", "FlashHider",
                                                                          "Suppressor")),
    "Muzzle_AR_MuzzleBrake", "Muzzle_Choke", "Muzzle_Duckbill",
    *(f"Magazine_{t}_{n}" for n in ("Large", "Medium", "SniperRifle") for t in ("Extended", "ExtendedQuickDraw")),
    "Magazine_QuickDraw_Large", "Magazine_QuickDraw_Medium"]
SUPRIMENTOS = [
    *((f"Ammo_{n}", 60) for n in ("556mm", "762mm", "9mm", "45ACP", "57mm", "12Guage", "300Magnum")),
    *((f"Weapon_{n}", 1) for n in ("Grenade", "SmokeBomb", "FlashBang", "Molotov")),
    ("Head_E_01_Lv1", 1), ("Head_F_01_Lv2", 1),
    ("Armor_E_01_Lv1", 1), ("Armor_D_01_Lv2", 1),
    ("Back_E_01_Lv1", 1), ("Back_F_01_Lv2", 1), ("Back_C_02_Lv3", 1)]


# Montagem de cada arma, só com o que ela aceita (pubg.wiki.gg, 2026-12-30). Fora da lista: arma sem acessório.
FUZIL = "Muzzle_Compensator_Large Magazine_ExtendedQuickDraw_Large"
SNIPER = "Muzzle_Compensator_SniperRifle Magazine_ExtendedQuickDraw_SniperRifle"
SUB = "Muzzle_Compensator_Medium Magazine_ExtendedQuickDraw_Medium"
PUNHO, CORONHA, BOCHECHA = " Lower_Foregrip", " Stock_AR_Composite", " Stock_SniperRifle_CheekPad"
CARTUCHEIRA = "Muzzle_Choke Stock_SniperRifle_BulletLoops"
MONTAGEM = {
    **dict.fromkeys(("AUG", "BerylM762", "G36C", "QBZ95", "SCAR-L"), FUZIL + PUNHO),
    **dict.fromkeys(("ACE32", "HK416", "Mk47Mutant"), FUZIL + PUNHO + CORONHA),
    **dict.fromkeys(("AK47", "FAMASG2", "K2", "Saiga12"), FUZIL), "M16A4": FUZIL + CORONHA,
    "Groza": "Muzzle_Suppressor_Large Magazine_ExtendedQuickDraw_Large",
    **dict.fromkeys(("Dragunov", "FNFal", "Mk14", "AWM", "M24"), SNIPER + BOCHECHA), "Mini14": SNIPER,
    "Mk12": SNIPER + PUNHO + " Upper_Scope6x", "SKS": SNIPER + PUNHO + BOCHECHA,
    "VSS": "Magazine_ExtendedQuickDraw_SniperRifle" + BOCHECHA, "Kar98k": "Muzzle_Compensator_SniperRifle" + BOCHECHA,
    "Win1894": "Stock_SniperRifle_BulletLoops", "M249": "Stock_AR_Composite",
    "JS9": SUB, "UMP": SUB + PUNHO, "UZI": SUB + " Stock_UZI", "Vector": SUB + PUNHO + CORONHA,
    "MP9": "Magazine_ExtendedQuickDraw_Medium", "OriginS12": "Magazine_ExtendedQuickDraw_Large",
    "MP5K": "Muzzle_Suppressor_Medium Magazine_ExtendedQuickDraw_Medium" + PUNHO + CORONHA,
    "Thompson": "Muzzle_Suppressor_Medium Magazine_ExtendedQuickDraw_Medium" + PUNHO,
    "Berreta686": CARTUCHEIRA, "Winchester": CARTUCHEIRA}
SEGUNDA = {a for classe, nomes in ARMAS if classe in ("DMR", "SR") for a in nomes.split()}  # vão para o espaço 2
CONTROLE = "/Game/Assets/World/Tutorial/IndoorRange/Props/Meshes/SM_IndoorRange_Controller_01.SM_IndoorRange_Controller_01"


def montada(arma, mira=""):
    return {"weaponItem": item(f"Weapon_{arma}"),
            "attachmentIDs": [item(AC + a) for a in (mira + " " + MONTAGEM.get(arma, "")).split()],
            "bInfiniteAmmo": False, "bReloadWithoutAnyAmmo": True, "bReloadedWhenProvide": True}


def botao(nome, x, y, z):
    dispositivo(nome, 18, x, y, z, allowTarget=alvo("AllPlayers"), interactDuration=0, bRestrictWhileInteract=False,
                meshName=CONTROLE)


def item_na_mesa(nome, x, y, z, conteudo, volta, recarrega=False):
    dispositivo(nome, 11, x, y, z, modItemList=[conteudo], firstSpawnTime=1, respawnTime=volta,
                spawnType="Sequential", bRandomExclusive=False, bVisibleDevice=False, bInfiniteAmmo=False,
                activationRoundPhase="RoundStart_AfterSpawn",
                bReloadWithoutAnyAmmo=recarrega, bReloadedWhenProvide=recarrega)


def tampo(x0, x1, y0, y1, topo):
    """Tábuas de madeira lado a lado, feitas com a viga 12068 (0,3 x 0,3 x 6 m) achatada para 6 cm."""
    deitada = x1 - x0 > y1 - y0  # comprida em x
    (c0, c1), (l0, l1) = ((x0, x1), (y0, y1)) if deitada else ((y0, y1), (x0, x1))
    n, m = math.ceil((c1 - c0) / 6), max(1, round((l1 - l0) / 0.45))
    comp, larg = (c1 - c0) / n, (l1 - l0) / m
    giro = eixos((0, 0, 1), (0, -1, 0), (1, 0, 0)) if deitada else eixos((0, 0, 1), (1, 0, 0), (0, 1, 0))
    for i in range(n):
        for j in range(m):
            c, l = c0 + comp * i + 0.004, l0 + larg * (j + 0.5)  # frestas de 8 mm
            objeto(12068, -1, (c, l, topo - 0.03) if deitada else (l, c, topo - 0.03), giro,
                   (0.06 / 0.302, (larg - 0.008) / 0.302, (comp - 0.008) / 6))


def mesa(x0, x1, y0, y1, topo, base=0.0):
    tampo(x0, x1, y0, y1, topo)
    alt = topo - 0.06 - base
    nx, ny = max(1, math.ceil((x1 - x0) / 5)), max(1, math.ceil((y1 - y0) / 5))
    for i in range(nx + 1):
        for j in range(ny + 1):  # pés de 9 cm, recuados da borda
            peca(12068, x0 + 0.1 + (x1 - x0 - 0.2) * i / nx, y0 + 0.1 + (y1 - y0 - 0.2) * j / ny, 0, base,
                 (0.3, 0.3, max(0.1, alt / 6)))


def por(nome, x, y, z, conteudo, recarrega=False):
    item_na_mesa("MESA_" + nome, x, y, z + 0.08, conteudo, 1, recarrega)


def arma_montada(a, x, y, z):
    """Botão de mão que entrega a arma já montada; a arma ao lado dele na mesa serve de vitrine."""
    botao("BT_" + a, x, y, z)
    dispositivo("DAR_" + a, 12, x, y, z - 0.4, recipientType=alvo("ActivatingPlayer"), receivePosition="PlayerInventory",
                inventoryAction="PreserveInventory", fulledBackpackAction="DropItem",
                itemInfo={"primaryWeapon2" if a in SEGUNDA else "primaryWeapon1": montada(a)})
    ligar("BT_" + a, "OnFinishInteract", "DAR_" + a, "ActionProvideItem")


F = TRAS + 0.1  # borda de trás da mesa do fundo, encostada no muro
mesa(F, F + 1.4, -9.9, 9.9, 0.9)
mesa(F, F + 0.5, -9.9, 9.9, 1.45, 0.85)
mesa(F, F + 0.5, -9.9, 9.9, 1.95, 1.4)
for i, a in enumerate(FUNDO):
    y, andar = -8.1 + 16.2 * (i % 18) / 17, i // 18
    por(a, F + (0.8, 0.25)[andar], y, (0.9, 1.45)[andar], item(f"Weapon_{a}"), True)
    arma_montada(a, F + (1.25, 0.25)[andar], y, (0.9, 1.95)[andar])
for lado, armas in ((-1, ESPINGARDAS), (1, PISTOLAS)):
    mesa(F + 1.4, F + 5.2, *sorted((lado*9.9, lado*8.6)), 0.9)
    mesa(F + 1.4, F + 5.2, *sorted((lado*9.9, lado*9.4)), 1.45, 0.85)
    if lado < 0:
        mesa(F + 1.4, F + 5.2, -9.9, -9.4, 1.95, 1.4)
    for i, a in enumerate(armas):
        x, andar, branca = F + 1.9 + (i % 4), i // 4, a in ("Pan", "Machete", "Cowbar", "Sickle")
        por(a, x, lado * (9.25, 9.65)[andar], (0.9, 1.45)[andar], item(f"Weapon_{a}"), not branca)
        if lado < 0 and not branca:
            arma_montada(a, x, lado * (8.75, 9.65)[andar], (0.9, 1.95)[andar])
mesa(F + 3.5, F + 4.7, -5.8, 6.5, 0.9)  # mesa do meio: acessórios em duas fileiras
meia = math.ceil(len(ACESSORIOS) / 2)
for i, a in enumerate(ACESSORIOS):
    por(a, F + (3.8, 4.4)[i // meia], -5.4 + 10.8 * (i % meia) / (meia - 1), 0.9, item(AC + a))
mesa(F + 7.1, F + 7.75, -5.8, 5.8, 0.9)  # mesa da frente: munição, granadas e proteção
for i, (n, q) in enumerate(SUPRIMENTOS):
    por(n, F + 7.4, -5.5 + 11 * i / (len(SUPRIMENTOS) - 1), 0.9, item(n, q))

# "RedBall" na lista do #19. No jogo tem uns 6 cm (print de 2026-12-31); aqui vai 12 vezes maior.
BOLA = "/Game/Assets/World/Arcade/Boardwalk/Props/Common/Boardwalk_Ball_01/SM_Boardwalk_Ball_01.SM_Boardwalk_Ball_01"


def cronometro(nome, y, segundos=1, **props):
    dispositivo(nome, 10, TRAS + 1.5, y, 4, **props, intervalSecond=segundos, repeatCount=1, bShowWidget=False, bPlayEndSound=False,
                endWarningSoundPlayCount=0, timeFormat="Sec", widgetLoc="Center")


dispositivo("KIT", 12, TRAS + 1.5, -1, 3, recipientType=alvo("ActivatingPlayer"), receivePosition="PlayerInventory",
            inventoryAction="AllClear", fulledBackpackAction="DropItem",
            itemInfo={"backpackId": item("Back_C_02_Lv3"), "helmetId": item("Head_F_01_Lv2"), "vestId": item("Armor_D_01_Lv2"),
                      "primaryWeapon1": montada("AUG", "Upper_DotSight_01"), "primaryWeapon2": montada("Mk12"),
                      "stackableItems": [item("Heal_FirstAid", 5)]})
dispositivo("SPAWN", 2, F + 2.45, 0, 1, applyTarget=alvo("SelectedParty", 1), bBaseSpawner=True, enemyDetectionSize=0)
ligar("SPAWN", "TriggerPlayerSpawnInDevice", "KIT", "ActionProvideItem")

# Ativar o #11 não põe o item no mundo: é a ação ActionSpawnItem, disparada por um #10 (até 90 itens cada).
ITENS = [n for n, (oid, _) in chaves.items() if oid == 11]
for i, evento in enumerate(("RoundStart_AfterSpawn", "AfterRoundStartDelay"), 1):
    dispositivo(f"INICIO_{i}", 9, TRAS + 1.5, -4 - i, 3, applyRoundScope={"roundConditionScope": "AllRounds", "specificRound": 1},
                sendRoundEvent={"roundEventCondition": evento, "delayedRoundStartEventSecond": 1})
for g in range(0, len(ITENS), 90):
    nome = f"MESAS_{g // 90 + 1}"
    dispositivo(nome, 10, TRAS + 1.5, -8 - g / 90, 3, activationRoundPhase="RoundStart_BeforeSpawn", intervalSecond=2, repeatCount=1,
                bShowWidget=False, bPlayEndSound=False, endWarningSoundPlayCount=0, timeFormat="Sec", widgetLoc="Center")
    ligar("INICIO_1", "TriggerEventOnCondition", nome, "StartTimer")
    ligar("INICIO_2", "TriggerEventOnCondition", nome, "StartTimer")
    ligar("SPAWN", "TriggerPlayerSpawnInDevice", nome, "StartTimer")
    for n in ITENS[g:g + 90]:
        ligar(nome, "TriggerTime", n, "ActionSpawnItem")

for nome, x, y, z in PLACAS:  # placa vermelha e, na frente dela, a bola que recebe o tiro
    # barreira 16103 achatada: um #6 vermelho faria o mesmo, mas são 100 dispositivos (o limite é 1000)
    peca(16103, x - 0.05, y, 90, z - 0.4, (0.8 / 1.88, 0.14, 0.8), centro=(0.94, 0))
    dispositivo(nome, 19, x - 0.16, y, z, escala=(12, 12, 12), allowDamageTargetInfo=alvo("AllPlayers"),
                allowDamageTypes=["Damage_Gun"], bTakePointDamage=True, bTakeRadialDamage=False, maxDamageAmount=1000000,
                maxDamageCount=1000000, meshName=BOLA)
dispositivo("PONTO", 1, TRAS + 1.5, 1, 3, applyTarget=alvo("SelectedParty", 1), point=1, targetPoint=9999, maxPointClamp=9999,
            minPointClamp=0, condition={"bLimitActivateCount": False, "maxActivateCount": 1})

# Opção ativa: placa verde maior que a vermelha. Já nasce aceso o kit padrão dos bots.
PADRAO = ("CAPA_2", "COLETE_2", "PEEK", "VEL_3")


def fase(nome):
    return "DeviceCreation" if nome.endswith(PADRAO) else "None"


for nome, x, y, z in PLACAS:
    if nome.endswith("_LIMPAR"):
        continue
    dispositivo("VERDE_" + nome, 6, x - 0.09, y, z, activationRoundPhase=fase(nome), applyTarget=alvo("SelectedParty", 1),
                checkInterval=3600, boxExtent={"x": 5, "y": 47, "z": 47}, cubeExtent=50, sphereRadius=50,
                triggerType="OnEnter", visualizeColor="Green", volumeShape="Box")


def acender(botao_, grupo):
    """No tiro em botao_, apaga o grupo inteiro e acende só ele."""
    for nome in grupo:
        if nome != botao_:
            ligar(botao_, "OnDamaged", "VERDE_" + nome, "DeactivateDevice")
    if not botao_.endswith("_LIMPAR"):
        ligar(botao_, "OnDamaged", "VERDE_" + botao_, "ActivateDevice")


# ---------------------------------------------------------------- punição, igual em todos os postos
def area(nome, x0, x1, y0, y1):
    """boxExtent é meia medida, em cm (confirmado no jogo)."""
    dispositivo(nome, 6, (x0 + x1) / 2, (y0 + y1) / 2, 1, applyTarget=alvo("SelectedParty", 1), checkInterval=0.101,
                boxExtent={"x": (x1 - x0) * 50, "y": (y1 - y0) * 50, "z": 100}, cubeExtent=50, sphereRadius=50,
                triggerType="Both", visualizeColor="None", volumeShape="Box")


def tapete(nome, x0, x1, y0, y1, cor):
    """Área só de enfeite, com 6 cm de altura: a cor dela marca o chão sem tapar a visão."""
    dispositivo(nome, 6, (x0 + x1) / 2, (y0 + y1) / 2, 0.04, applyTarget=alvo("SelectedParty", 1), checkInterval=3600,
                boxExtent={"x": (x1 - x0) * 50, "y": (y1 - y0) * 50, "z": 3}, cubeExtent=50, sphereRadius=50,
                triggerType="OnEnter", visualizeColor=cor, volumeShape="Box")


TAPETES = [("Green", *lados) for _, *lados in LUGARES]
for _, tipo, x0, x1, y0, y1 in AREAS:
    TAPETES.append(("Yellow" if tipo == "curta" else "Red", x0, x1, y0, y1))
for i, (cor, *lados) in enumerate(TAPETES, 1):
    tapete(f"TAPETE_{i}", *lados, cor)
dispositivo("DANO_SAIU", 17, TRAS + 1.5, 2, 3, applyTarget=alvo("ActivatingPlayer"), damageAmount=10)
dispositivo("DANO_DEMOROU", 17, TRAS + 1.5, 3, 3, applyTarget=alvo("SelectedParty", 1), damageAmount=10)
cronometro("DEMORA", 0)
ligar("DEMORA", "TriggerTime", "DANO_DEMOROU", "DamagePlayer")
for i, (posto, tipo, *lados) in enumerate(AREAS, 1):
    nome = f"{posto}_{tipo.upper()}_{i}"
    area(nome, *lados)
    if tipo == "curta":
        ligar(nome, "OnEnterEvent", "DEMORA", "StartTimer")
        ligar(nome, "OnExitEvent", "DEMORA", "StopTimer")
    else:
        ligar(nome, "OnEnterEvent", "DANO_SAIU", "DamagePlayer")

# ---------------------------------------------------------------- bots e funções de cada posto, ativadas no tiro
# 1 BOT: um por vez, em lugar sorteado; morreu, nasce outro. TODOS: todos os lugares; cada um que morre volta sozinho em 3 s.
# CAPA e COLETE: valem para os bots vivos e para os próximos, em todos os postos; o padrão é 2. SEM: próximos sem nada.
# LIMPAR: tira os bots e zera o placar; o kit escolhido continua.
# Cada bot é uma equipe só dele (vaga n = equipe n + 1): só assim o jogo diz qual morreu e o renascimento não amontoa.
TIRO, NIVEIS = "OnDamaged", {"CAPA": ("helmetId", ("Head_E_01_Lv1", "Head_F_01_Lv2", "Head_G_01_Lv3")),
                             "COLETE": ("vestId", ("Armor_E_01_Lv1", "Armor_D_01_Lv2", "Armor_C_01_Lv3"))}
DOPOSTO = {p: [b for b in BOTS if b[0] == p] for p in POSTOS}
VAGAS = range(1, 1 + max(map(len, DOPOSTO.values())))
dispositivo("ABATE", 3, TRAS + 1.5, 4, 3.5, applyTarget=alvo("SelectedParty", 1), bSendOnEnemyKilled=True)
ligar("ABATE", "TriggerEvent", "PONTO", "ChangePointEvent")
for n in VAGAS:
    y = 4 + 0.6 * n
    dispositivo(f"MORTE_{n}", 3, TRAS + 2, y, 3.5, activationRoundPhase="None", applyTarget=alvo("SelectedParty", n + 1),
                bSendOnDeathByEnemy=True)
    dispositivo(f"LIMPA_{n}", 17, TRAS + 1.5, y, 3, applyTarget=alvo("SelectedParty", n + 1), damageAmount=10000)
    cronometro(f"VOLTA_{n}", y, 3)
    ligar(f"MORTE_{n}", "TriggerEvent", f"VOLTA_{n}", "StartTimer")
    ligar(f"MORTE_{n}", "TriggerEvent", f"LIMPA_{n}", "DamagePlayer")  # se sobrou um repetido nesta vaga, sai junto
    dispositivo(f"MARCA_{n}", 8, TRAS + 2.5, y + 0.3, 3.5, tag=f"BOT{n}", targetInfo=alvo("SelectedParty", n + 1))
    for tipo, (campo, itens_) in NIVEIS.items():  # veste uma vez só, 1 s depois de nascer: duas entregas largam peças no chão
        cronometro(f"VESTE_{tipo}_{n}", y + 0.2 + 0.2 * (tipo == "CAPA"))
        for k, coisa in enumerate(itens_, 1):
            nome = f"DAR_{tipo}_{k}_{n}"
            dispositivo(nome, 12, TRAS + 3 + 0.3 * k, y, 3 + 0.3 * (tipo == "CAPA"), activationRoundPhase="DeviceCreation" if k == 2 else "None",
                        recipientType=alvo("SelectedParty", n + 1), receivePosition="PlayerInventory",
                        inventoryAction="PreserveInventory", fulledBackpackAction="DoNotProvide", itemInfo={campo: item(coisa)})
            ligar(f"VESTE_{tipo}_{n}", "TriggerTime", nome, "ActionProvideItem")


# O jogo dá o ponto por alcançado uns 0,7 a 0,8 m antes de o bot chegar (2026-12-31: com pontos a 0,8 a 1,4 m ele só virava no
# lugar; com 4,3 m andou quase tudo, de uma janela à outra). Por isso andar só serve ao modo ANDANDO; o PEEK é por teletransporte.
def caminho(nome, equipe, a, b):
    """Dois pontos de navegação que se chamam: o bot vai e volta entre eles."""
    base = sum(k[0] == 39 for k in chaves.values())
    ponto = lambda i: {"objectId": 39, "deviceIndex": base + i}
    for i, (x, y, z) in enumerate((a, b), 1):  # equipe 100 foi a que andou no teste do P1; vai junto com a do bot
        dispositivo(f"{nome}_{i}", 39, x, y, z + 0.5, cadidateNavPointList=[
            {"availAITeamId": e, "nextPointNavDevice": ponto(3 - i), "weight": 100} for e in (equipe, 100)])
    return ponto(2)  # primeiro sai para b


# Modo dos bots: o comportamento é fixo em cada #34, então cada lugar tem três, e só os do modo e do posto em uso ficam ligados.
# PREPARA_<modo> (ligado só no modo atual) faz essa troca. RELE (ligado só no posto e na função em uso) recomeça ao trocar o modo.
JEITOS = ("PARADO", "PEEK", "ANDANDO")

# PEEK por teletransporte (#13), aprovado pelo usuário no P1 em 2026-12-31: bot parado e sempre de frente. É o mesmo bot, então o
# dano vai somando. O ritmo vem de um relógio por velocidade (botões 1 a 7), que roda desde o início da partida; só os #13 do
# lugar em uso ficam ligados. Quem sai junto com quem está em RITMO.
# O #10 não conta menos de 1 s: cada SAI já dispara os tempos do próximo SAI (uma volta) e do VOLTA seguinte (uma volta + fora),
# em dois pares que se revezam. A velocidade 5 tem volta de 0,7 s: são duas correntes de 1,4 s, a segunda meia volta depois.
# ZERA_* desliga os #13 1 s depois de qualquer botão de função ou de modo, para não puxar para cá o bot de outro posto.
VELOCIDADES = {1: (2.2, 0.9), 2: (1.7, 0.7), 3: (1.3, 0.55), 4: (1.0, 0.45), 5: (0.7, 0.3), 6: (0.5, 0.2),
               7: (0.4, 0.2)}  # (volta inteira, fora), em segundos
CORRENTES = {v: math.ceil(1 / volta) for v, (volta, _) in VELOCIDADES.items()}  # nenhuma corrente pode dar a volta em menos de 1 s
ZERAS = ("ZERA_1", "ZERA_2")  # dois, por causa do limite de 100 ações
for i, z in enumerate(ZERAS):
    cronometro(z, 3 + 0.2 * i)
# Segunda limpeza, 1 s depois do botão e antes de os novos nascerem (2 s). A do botão não basta: a morte por ela pode contar como abate
# e agendar um retorno, e o bot nascido há menos de 1 s é invencível. Sobravam dois por vaga, um empurrando o outro para longe da quina.
for n in VAGAS:
    ligar("ZERA_1", "TriggerTime", f"VOLTA_{n}", "StopTimer")
    ligar("ZERA_1", "TriggerTime", f"LIMPA_{n}", "DamagePlayer")
# Ritmo de cada bot, na ordem de BOTS. Regra: dois vizinhos do mesmo lado nunca saem juntos (pedido do usuário, 2026-12-31).
# I = sai no SAI e volta no VOLTA; P = o contrário. A, B, C e D = rodízio de duas voltas, um grupo fora por vez: para o P3, com 13 bots.
RITMO = {"P1": "PIIP", "P2": "IPIP", "P3": "CDABDA" "ABCDBC" "A", "P4": "PIPI", "P5": "IPI"}
assert all(len(RITMO[p]) == len(DOPOSTO[p]) for p in POSTOS)
VIZINHOS = {"P1": [(1, 3), (2, 4), (3, 4)], "P2": [(1, 4), (2, 3), (3, 4)], "P4": [(1, 2), (3, 4), (2, 3)], "P5": [(1, 2), (2, 3)],
            "P3": [(1, 2), (1, 3), (2, 3), (4, 5), (5, 6), (4, 13), (7, 8), (7, 9), (8, 9), (10, 11), (11, 12), (10, 13)]}  # simula.py confere
PUXA = {"I": ("SAI", (0, 1), "VOLTA", (0, 1)), "P": ("VOLTA", (0, 1), "SAI", (0, 1)), "A": ("SAI", (0,), "VOLTA", (0,)),
        "C": ("VOLTA", (0,), "SAI", (1,)), "B": ("SAI", (1,), "VOLTA", (1,)), "D": ("VOLTA", (1,), "SAI", (0,))}
RELOGIO = {}  # (velocidade, corrente, "SAI" ou "VOLTA", par) -> nome
for v, (volta, fora) in VELOCIDADES.items():
    correntes = CORRENTES[v]
    for c in range(correntes):
        for k in (1, 2):
            for onde, seg in (("SAI", volta * correntes), ("VOLTA", volta * correntes + fora)):
                nome = RELOGIO[v, c, onde, k] = f"RELOGIO_{v}_{c + 1}_{onde}_{k}"
                cronometro(nome, 3 - v / 2 - c / 5, round(seg, 2))
        for k in (1, 2):
            for onde in ("SAI", "VOLTA"):
                ligar(RELOGIO[v, c, "SAI", 3 - k], "TriggerTime", RELOGIO[v, c, onde, k], "StartTimer")
ATRASOS = {}  # (velocidade, corrente) -> #10 que dá a partida nela, uma fração de volta depois da primeira
for v, m in CORRENTES.items():
    for c in range(1, m):
        nome = ATRASOS[v, c] = "RELOGIO_ATRASO" + (f"_{v}_{c + 1}" if v > 5 else "")
        cronometro(nome, 0.2 if v == 5 else -v / 5 - c / 10, round((c + m) * VELOCIDADES[v][0], 2))
        for onde in ("SAI", "VOLTA"):
            # com número ímpar de correntes, começa no par 2: ela parte uma volta depois da primeira e sairia do rodízio
            ligar(nome, "TriggerTime", RELOGIO[v, c, onde, 1 + m % 2], "StartTimer")
# A velocidade vale também para o ANDANDO (pedido do usuário, 2026-12-31): o relógio em uso repassa a velocidade dele a todos os bots, que
# têm em comum a etiqueta BOTS. 200% é o máximo do #20; a 3 é o andar normal. No PEEK não muda nada, porque o bot não anda.
ANDAR = {1: 50, 2: 75, 3: 100, 4: 125, 5: 150, 6: 175, 7: 200}
for n in VAGAS:
    dispositivo(f"TURMA_{n}", 8, TRAS + 2.5, 4.4 + 0.6 * n, 3, tag="BOTS", targetInfo=alvo("SelectedParty", n + 1))
for v, por_cento in ANDAR.items():
    dispositivo(f"ANDAR_{v}", 20, TRAS + 2.5, 2 + v / 5, 3, targetInfo={**alvo("HasTagPlayer", 2), "targetPlayerTag": "BOTS"}, speedScalePercent=por_cento,
                bCanTakeFallDamage=False, bGodMode=False, bHealthBarTextVisible=False, characterScalePercent=100, gravityScalePercent=100,
                health=100, maxHealth=100, jumpScalePercent=100, soundRangeScalePercent=100)
for (v, c, onde, k), nome in RELOGIO.items():
    if onde == "SAI" and c == 0:
        ligar(nome, "TriggerTime", f"ANDAR_{v}", "SetSpeedScale")
        for n in VAGAS:
            ligar(nome, "TriggerTime", f"TURMA_{n}", "ActionAddTag")
    if onde == "SAI":
        for n in VAGAS:
            ligar(nome, "TriggerTime", f"MARCA_{n}", "ActionAddTag")


def ritmo(origem, gatilho, v):
    """Para todos os relógios e começa só o da velocidade v."""
    for nome in (*RELOGIO.values(), *ATRASOS.values()):
        ligar(origem, gatilho, nome, "StopTimer")
    for onde in ("SAI", "VOLTA"):
        ligar(origem, gatilho, RELOGIO[v, 0, onde, 1], "StartTimer")
    for (w, _), nome in ATRASOS.items():
        if w == v:
            ligar(origem, gatilho, nome, "StartTimer")


for i in (1, 2):
    ritmo(f"INICIO_{i}", "TriggerEventOnCondition", 3)
for posto in POSTOS:
    for v in VELOCIDADES:
        ritmo(f"{posto}_VEL_{v}", TIRO, v)
        for o in POSTOS:
            for w in VELOCIDADES:
                ligar(f"{posto}_VEL_{v}", TIRO, f"VERDE_{o}_VEL_{w}", "ActivateDevice" if w == v else "DeactivateDevice")


# PEEK VARIADO: igual ao PEEK, mas atrás de cobertura baixa o bot some e volta em um de quatro pontos sorteados (#22), sempre atrás da
# própria cobertura. Nunca repete o ponto: o #13 usado se desliga e religa os outros. Se o sorteio cai no desligado, o bot fica escondido
# mais uma volta, e assim o ritmo também varia (o usuário não quer padrão). (posto, bot) -> (jeito de achar o bot, deslocamentos para o lado, em metros). Os bots são os mesmos do PEEK; TRAVA,
# ligada só neste modo, troca o ponto do meio pelo sorteio 1 s depois de nascer.
VARIA = {("P1", 1): ("ETIQUETA", (-0.9, -0.3, 0.3, 0.9)), ("P1", 2): ("ETIQUETA", (-0.5, -0.05, 0.4, 0.85)),
         ("P2", 1): ("NUMERO", (0, 0.33, 0.67, 1)), ("P2", 2): ("NUMERO", (-0.9, -0.6, -0.3, 0)),
         ("P4", 1): ("ETIQUETA", (-0.6, -0.2, 0.2, 0.6)), ("P4", 4): ("NUMERO", (-0.6, -0.2, 0.2, 0.6)),
         ("P5", 1): ("ETIQUETA", (-1, -0.33, 0.33, 1)), ("P5", 2): ("ETIQUETA", (-0.6, -0.1, 0.4, 0.9)), ("P5", 3): ("NUMERO", (-0.8, -0.3, 0.25, 0.75))}
cronometro("TRAVA", -3, activationRoundPhase="None")
for i, nome in enumerate(("COM_VARIADO", "SEM_VARIADO")):  # 1 s depois do botão: os botões de modo já estão em 100 ações
    cronometro(nome, -3.2 - 0.2 * i)
    acao = "DeactivateDevice" if i else "ActivateDevice"
    ligar(nome, "TriggerTime", "TRAVA", acao)
    for o in POSTOS:
        ligar(nome, "TriggerTime", f"VERDE_{o}_VARIADO", acao)


def variado(posto, n, bot, fora, gatilhos):
    jeito, passos = VARIA[posto, n]
    sorteio = f"{posto}_VARIA_{n}"
    dispositivo(sorteio, 22, TRAS + 1.5, 20 + n / 5, 3, activationRoundPhase="None", targetCount=1)
    ligar("TRAVA", "TriggerTime", sorteio, "ActivateDevice")
    ligar("ZERA_2", "TriggerTime", sorteio, "DeactivateDevice")
    ligar(bot, "TriggerDummySpawn", "TRAVA", "StartTimer")
    for nome in gatilhos:
        ligar(nome, "TriggerTime", sorteio, "Trigger")
    quem = {**alvo("HasTagPlayer", n + 1), "targetPlayerTag": f"BOT{n}"} if jeito == "ETIQUETA" else alvo("SelectedPlayer", n + 1)
    for i, passo in enumerate(passos, 1):
        tele = f"{posto}_TELE_{n}_FORA_{i}"
        dispositivo(tele, 13, fora[0], fora[1] + passo, fora[2] + 1, 180, activationRoundPhase="None", teleportTargetInfo=quem, visualizeColor="None")
        ligar(bot, "TriggerDummySpawn", tele, "ActivateDevice")
        ligar("ZERA_2", "TriggerTime", tele, "DeactivateDevice")
        ligar(sorteio, "OnTrigger", tele, "TeleportToTarget")
    pontos = [f"{posto}_TELE_{n}_FORA_{i}" for i in range(1, len(passos) + 1)]
    for a in pontos:
        for b in pontos:
            ligar(a, "TriggerTeleport", b, "DeactivateDevice" if a == b else "ActivateDevice")


def teletransporte(posto, n, bot, dentro, fora):
    for onde, (x, y, z) in (("FORA", fora), ("DENTRO", dentro)):
        for modo, quem in (("ETIQUETA", {**alvo("HasTagPlayer", n + 1), "targetPlayerTag": f"BOT{n}"}),
                           ("NUMERO", alvo("SelectedPlayer", n + 1))):  # dois jeitos de achar o bot
            if posto == "P3" and modo == "NUMERO":
                continue  # poupa 26 dispositivos; a etiqueta já moveu bots sozinha no PEEK VARIADO
            tele = f"{posto}_TELE_{n}_{onde}_{modo}"
            dispositivo(tele, 13, x, y, z + 1, 180, activationRoundPhase="None", teleportTargetInfo=quem, visualizeColor="None")
            ligar(bot, "TriggerDummySpawn", tele, "ActivateDevice")
            ligar("ZERA_2" if posto == "P3" else "ZERA_1", "TriggerTime", tele, "DeactivateDevice")
            sinal, vezes = PUXA[RITMO[posto][n - 1]][0 if onde == "FORA" else 2:][:2]
            for (v, c, quando, k), nome in RELOGIO.items():
                if quando == sinal and (c + CORRENTES[v] * (k - 1)) % 2 in vezes:  # volta par ou ímpar
                    ligar(nome, "TriggerTime", tele, "TeleportToTarget")
            if onde == "FORA" and (posto, n) in VARIA:
                ligar("TRAVA", "TriggerTime", tele, "DeactivateDevice")
    if (posto, n) in VARIA:
        variado(posto, n, bot, fora, [k[0] for k, r in ligacoes.items() if k[1] == "TriggerTime" and k[0].startswith("RELOGIO") and any(
            q["deviceInstanceId"] == dict(zip(("objectId", "deviceIndex"), chaves[f"{posto}_TELE_{n}_FORA_ETIQUETA"])) for q in r["relationEventId"])])


lugares = {q: [m for b, m in zip(BOTS, MODOS) if b[0] == q] for q in POSTOS}
for i, (posto, modos) in enumerate(lugares.items()):
    y = 5 + 2.5 * i
    for k, nome in enumerate(("INICIO_UM", "INICIO_TODOS", "BOTOES")):
        cronometro(f"{posto}_{nome}", y + 0.4 * k, 2 if "INICIO" in nome else 1)
    cronometro(posto + "_VOLTA_UM", y + 1.6, activationRoundPhase="None")
    ligar("ABATE", "TriggerEvent", posto + "_VOLTA_UM", "StartTimer")
    for k, jeito in enumerate(JEITOS):
        dispositivo(f"{posto}_SORTEIO_{jeito}", 22, TRAS + 1.5, y + 0.3 * k, 3, activationRoundPhase="None", targetCount=1)
        cronometro(f"{posto}_PREPARA_{jeito}", y + 1.7 + 0.1 * k, activationRoundPhase=fase(f"{posto}_{jeito}"))
    for f in ("UM", "TODOS"):
        cronometro(f"{posto}_RELE_{f}", y + 2 + 0.1 * (f == "UM"), activationRoundPhase="None")
        ligar(f"{posto}_RELE_{f}", "TriggerTime", f"{posto}_INICIO_{f}", "StartTimer")
        for jeito in JEITOS:
            ligar(f"{posto}_RELE_{f}", "TriggerTime", f"{posto}_PREPARA_{jeito}", "StartTimer")
    for n, modo in enumerate(modos, 1):
        ligar(posto + "_INICIO_TODOS", "TriggerTime", f"MORTE_{n}", "ActivateDevice")
        for jeito in JEITOS:
            b = f"{posto}_BOT_{jeito}_{n}"
            comum = dict(activationRoundPhase="None", bMoveAtDeviceTransform=True, bTeleportToFirstNavDevice=False,
                         maxSpawnCount=90, stanceOption="Stand", teamId=n + 1)
            if jeito != "ANDANDO":
                x, yb, z = modo[jeito][0] if jeito == "PEEK" else modo[jeito]
                dispositivo(b, 34, x, yb, z + 1, 180, actionOption="Nothing", **comum)
            else:  # nasce na ponta de dentro
                (x, yb, z), fora = modo[jeito]
                dispositivo(b, 34, x, yb, z + 1, 180, actionOption="NavigationMove", firstNavDevice=caminho(
                    f"{posto}_NAV_{jeito}_{n}", n + 1, (x, yb, z), fora), **comum)
            ligar(f"{posto}_SORTEIO_{jeito}", "OnTrigger", b, "ActionDummySpawn")
            ligar(posto + "_INICIO_TODOS", "TriggerTime", b, "ActionDummySpawn")
            ligar(f"VOLTA_{n}", "TriggerTime", b, "ActionDummySpawn")  # só o posto e o modo em uso estão ligados
            if jeito == "PEEK":
                teletransporte(posto, n, b, *modo[jeito])
            for tipo in NIVEIS:
                ligar(b, "TriggerDummySpawn", f"VESTE_{tipo}_{n}", "StartTimer")
    ligar(posto + "_INICIO_UM", "TriggerTime", posto + "_VOLTA_UM", "ActivateDevice")
    for origem in ("_INICIO_UM", "_VOLTA_UM"):
        for jeito in JEITOS:
            ligar(posto + origem, "TriggerTime", f"{posto}_SORTEIO_{jeito}", "Trigger")
for posto in POSTOS:  # 1 s depois do tiro: liga os bots do posto e do modo, desliga o resto
    for jeito in JEITOS:
        prepara = f"{posto}_PREPARA_{jeito}"
        for j in JEITOS:
            ligar(prepara, "TriggerTime", f"{posto}_SORTEIO_{j}", "ActivateDevice" if j == jeito else "DeactivateDevice")
            for outro, modos in lugares.items():
                for n in range(1, len(modos) + 1):
                    ligar(prepara, "TriggerTime", f"{outro}_BOT_{j}_{n}", "ActivateDevice" if (outro, j) == (posto, jeito) else "DeactivateDevice")

for posto in POSTOS:
    for botao_ in ("UM", "TODOS", "LIMPAR"):
        b = f"{posto}_{botao_}"
        for n in VAGAS:  # para tudo antes de tirar os bots
            ligar(b, TIRO, f"MORTE_{n}", "DeactivateDevice")
            ligar(b, TIRO, f"VOLTA_{n}", "StopTimer")
        for outro in POSTOS:
            for nome in ("INICIO_UM", "INICIO_TODOS", "VOLTA_UM", "RELE_UM", "RELE_TODOS"):
                ligar(b, TIRO, f"{outro}_{nome}", "StopTimer")
            for f in ("UM", "TODOS"):
                ligar(b, TIRO, f"{outro}_RELE_{f}", "ActivateDevice" if (outro, f) == (posto, botao_) else "DeactivateDevice")
            ligar(b, TIRO, outro + "_VOLTA_UM", "DeactivateDevice")
        for n in VAGAS:
            ligar(b, TIRO, f"LIMPA_{n}", "DamagePlayer")
        ligar(b, TIRO, "PONTO", "ResetPointEvent")
        for z in ZERAS:
            ligar(b, TIRO, z, "StartTimer")
        acender(b, [f"{o}_{m}" for o in POSTOS for m in ("UM", "TODOS")])
        if botao_ != "LIMPAR":
            for jeito in JEITOS:
                ligar(b, TIRO, f"{posto}_PREPARA_{jeito}", "StartTimer")
            ligar(b, TIRO, f"{posto}_INICIO_{botao_}", "StartTimer")
    for modo in JEITOS + ("VARIADO",):  # troca o modo em todos os postos: tira os bots e recomeça a função em uso
        b, jeito = f"{posto}_{modo}", "PEEK" if modo == "VARIADO" else modo
        certo, outro = ("COM_VARIADO", "SEM_VARIADO")[::1 if modo == "VARIADO" else -1]
        ligar(b, TIRO, outro, "StopTimer")
        ligar(b, TIRO, certo, "StartTimer")
        for z in ZERAS:
            ligar(b, TIRO, z, "StartTimer")
        for n in VAGAS:
            ligar(b, TIRO, f"MORTE_{n}", "DeactivateDevice")
            ligar(b, TIRO, f"VOLTA_{n}", "StopTimer")
            ligar(b, TIRO, f"LIMPA_{n}", "DamagePlayer")
        for o in POSTOS:
            for nome in ("INICIO_UM", "INICIO_TODOS", "VOLTA_UM"):
                ligar(b, TIRO, f"{o}_{nome}", "StopTimer")
            for j in JEITOS:
                for nome in (f"{o}_PREPARA_{j}", f"VERDE_{o}_{j}"):
                    ligar(b, TIRO, nome, "ActivateDevice" if j == (modo if "VERDE" in nome else jeito) else "DeactivateDevice")
            for f in ("UM", "TODOS"):
                ligar(b, TIRO, f"{o}_RELE_{f}", "StartTimer")
    # o kit é um só para todos os postos, então a luz acende em todos
    for tipo in NIVEIS:
        for k in (1, 2, 3):
            b = f"{posto}_{tipo}_{k}"
            for n in VAGAS:
                for m in (1, 2, 3):
                    ligar(b, TIRO, f"DAR_{tipo}_{m}_{n}", "ActivateDevice" if m == k else "DeactivateDevice")
                ligar(b, TIRO, f"VESTE_{tipo}_{n}", "ActivateDevice")
                ligar(b, TIRO, f"DAR_{tipo}_{k}_{n}", "ActionProvideItem")
            for o in POSTOS:
                for nome in [f"{tipo}_{m}" for m in (1, 2, 3)] + ["SEM"]:
                    ligar(b, TIRO, f"VERDE_{o}_{nome}", "ActivateDevice" if nome == f"{tipo}_{k}" else "DeactivateDevice")
    for tipo in NIVEIS:
        for n in VAGAS:
            ligar(posto + "_SEM", TIRO, f"VESTE_{tipo}_{n}", "DeactivateDevice")
    for o in POSTOS:
        for nome in [f"{tipo}_{m}" for tipo in NIVEIS for m in (1, 2, 3)] + ["SEM"]:
            ligar(posto + "_SEM", TIRO, f"VERDE_{o}_{nome}", "ActivateDevice" if nome == "SEM" else "DeactivateDevice")
    # o botão desliga ao ser atingido e volta em 1 s: senão rajada e chumbo de escopeta repetem a função
    for nome in [p[0] for p in PLACAS if p[0].startswith(posto)]:
        ligar(nome, TIRO, posto + "_BOTOES", "StartTimer")
        ligar(nome, TIRO, nome, "DeactivateDevice")
        ligar(posto + "_BOTOES", "TriggerTime", nome, "ActivateDevice")

mapa = {
    "name": NOME, "dataVersion": 3, "buildVersion": VERSAO_JOGO,
    "editFileData": {"createAccountId": "", "createTime": 0, "lastModifierAccountId": "", "lastModifiedTime": 0,
                     "editPlayers": [], "lastHostPlayerData": None},
    "creatorData": {"name": NOME, "description": "Cinco postos de peek com bots e punicao",
                    "mainTagId": "MainTag_None", "subTagIds": [], "versionMajor": 1, "versionMinor": 0,
                    "ownerAccountId": "", "ownerNickName": ""},
    "objects": objetos, "deviceEventList": list(ligacoes.values()),
    "userSelectableData": {"modUserSelectPlayType": "NONE"},
    "roundRuleData": {"roundGameCount": 1, "goalScore": 9999, "timeLimit": 3600, "warmupTime": 5,
                      "roundWarmupTime": 1, "goalRoundCount": 0, "bSaveInventoryWhenRoundEnded": False,
                      "bSaveInventoryWhenDied": False},
    "characterRuleData": {"characterHP": 100},
    "gameRuleData": {"teamDistributionMethod": "Sequential", "teamSize": 1 + len(VAGAS), "squadMinSize": 0, "squadSize": 4,
                     "perTeamRules": [], "teamKillDamageModifier": 0, "enableDBNO": False,
                     "cameraViewBehaviour": "FpsAndTps", "useRespawn": True, "respawnPeriod": 1,
                     "respawnBuffEnabled": False, "respawnInvincibleDuration": 1, "enableLootBox": False,
                     "lootBoxLifeTime": 0, "showKillFeedSquadNumber": True, "useScoreLeaderboard": True},
}


# ---------------------------------------------------------------- arquivo .pugc
def cifra(dados, tamanho, crc, decifrar=False):
    """AES-256-ECB; a chave do formato v3 deriva do tamanho e do CRC do próprio conteúdo."""
    p = crc * crc & 0xFFFFFFFF
    chave = (f"{tamanho}-{crc}-{p}-{p >> 11}".encode() * 32)[:32]
    cmd = ["openssl", "enc", "-aes-256-ecb", "-K", chave.hex(), "-nopad", "-nosalt"] + (["-d"] if decifrar else [])
    return subprocess.run(cmd, input=dados, capture_output=True, check=True).stdout


def empacotar(dados):
    texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode() + b"\0"
    z = zlib.compress(texto, 6)
    corpo = struct.pack("<II", len(z), len(texto)) + z
    crc = zlib.crc32(corpo)
    cab = b".pugc" + struct.pack("<I", 3)
    return cab + struct.pack("<I", zlib.crc32(cab)) + cifra(corpo + b"\0" * (-len(corpo) % 16), len(corpo), crc) \
        + struct.pack("<II", len(corpo), crc)


def conferir(arquivo):
    """Reabre o arquivo gerado por este script e devolve o conteúdo."""
    tamanho, crc = struct.unpack("<II", arquivo[-8:])
    corpo = cifra(arquivo[13:-8], tamanho, crc, True)[:tamanho]
    assert zlib.crc32(corpo) == crc
    return json.loads(zlib.decompress(corpo[8:]).rstrip(b"\0"))


if __name__ == "__main__":
    saida = Path(__file__).with_name("peek.pugc")
    arquivo = empacotar(mapa)
    assert conferir(arquivo) == mapa
    saida.write_bytes(arquivo)
    print(f"{saida.name}: {len(arquivo)} bytes, {len(objetos)} objetos, {len(chaves)} dispositivos, "
          f"{sum(len(r['relationEventId']) for r in ligacoes.values())} ligações")
