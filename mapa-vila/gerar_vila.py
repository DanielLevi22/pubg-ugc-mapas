"""Gera o mapa TDM 4x4 Vila (vila mexicana, três rotas): vila-Nrodadas.pugc.

python gerar_vila.py 5     número de rodadas (sem número: 3)

Só usa a biblioteca padrão do Python e o programa openssl (vem com o Git).
Medidas em metros. x = eixo entre as bases (equipe 1 em -x, equipe 2 em +x), y = largura, z = altura.
As ruas são espelhadas em x e as casas em meia-volta: cada equipe tem uma casa vermelha, uma azul e uma laranja.
As regras, as armas e os dispositivos são os mesmos do Armazém v6.
"""
import json
import math
import struct
import subprocess
import sys
import zlib
from pathlib import Path

VERSAO_JOGO = "2612.1.1"
ORIGEM = (51000.0, 45000.0, 8000.0)  # ponto zero em cm; plataforma suspensa sobre a ilha
NOME = "TDM Vila"
RODADAS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 3
MAX_RODADAS = 30  # a troca de lado fica pronta até aqui, qualquer que seja a quantidade escolhida
MX, MY = 54.5, 38  # muros em x = ±MX e y = ±MY
AFASTA = 13  # quanto a base recua em relação ao desenho original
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


def esp(oid, x, y, graus=0, z=0.0, escala=(1, 1, 1), centro=(0, 0)):
    """Par espelhado: a peça e a gêmea do outro lado do mapa."""
    peca(oid, x, y, graus, z, escala, centro)
    peca(oid, -x, y, -graus, z, escala, centro)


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


def tijolo(eixo, pos, ini, fim, z0, z1):
    """Revestimento de tijolo vermelho (12059, 5 x 0,36 x 4,67 m) de 11 cm."""
    meio, k = (ini + fim) / 2, (z1 - z0) / 4.67
    x, y, g = (pos, meio, 90) if eixo == "x" else (meio, pos, 0)
    peca(12059, x, y, g, z0 + 3 * k, ((fim - ini) / 5, 0.3, k), centro=(2.49, 0.19))


def parede(eixo, pos, ini, fim, topo, vaos=(), chapeada=0):
    """Parede de 0,2 m com vãos (ini, fim, z0, z1). eixo = direção perpendicular à parede.
    chapeada = +1/-1: reveste de tijolo o lado de fora."""
    cortes = sorted({ini, fim, *(v[0] for v in vaos), *(v[1] for v in vaos)})
    for a, b in zip(cortes, cortes[1:]):
        z = 0.0
        for z0, z1 in sorted((v[2], v[3]) for v in vaos if v[0] <= a and b <= v[1]) + [(topo, topo)]:
            if z0 > z:
                lim = (pos - 0.1, pos + 0.1), (a, b)
                placa(*(lim[0] + lim[1] if eixo == "x" else lim[1] + lim[0]), z, z0)
                if chapeada:
                    n = math.ceil((b - a) / 5.5)
                    for i in range(n):
                        tijolo(eixo, pos + chapeada * 0.15, a + (b - a) * i / n, a + (b - a) * (i + 1) / n, z, z0)
            z = z1


# ---------------------------------------------------------------- dispositivos
def dispositivo(nome, oid, x, y, z, graus=0, **props):
    indice = 1 + sum(k[0] == oid for k in chaves.values())
    assert nome not in chaves, nome
    chaves[nome] = (oid, indice)
    objeto(oid, indice, (x, y, z), yaw(graus), nome=nome,
           props={"activationRoundPhase": "DeviceCreation", **props})


def ligar(origem, gatilho, destino, acao):
    ref = lambda n, e: {"deviceInstanceId": dict(zip(("objectId", "deviceIndex"), chaves[n])), "eventName": e}
    ligacoes.setdefault((origem, gatilho), {"eventId": ref(origem, gatilho), "relationEventId": []})[
        "relationEventId"].append(ref(destino, acao))


def alvo(tipo, equipe=1):
    return {"targetType": tipo, "teamId": equipe, "squadMemberId": 1, "targetPlayerTag": ""}


def item(nome, quantidade=1):
    return {"itemId": f"Item_{nome}_C", "itemCount": quantidade}


def item_na_mesa(nome, x, y, z, conteudo, volta, recarrega=False):
    dispositivo(nome, 11, x, y, z, modItemList=[conteudo], firstSpawnTime=1, respawnTime=volta,
                spawnType="Sequential", bRandomExclusive=False, bVisibleDevice=False, bInfiniteAmmo=False,
                activationRoundPhase="RoundStart_AfterSpawn",
                bReloadWithoutAnyAmmo=recarrega, bReloadedWhenProvide=recarrega)


# ---------------------------------------------------------------- chão e muros
MURO, CERCA_VIVA, CARRO, SUCATA = (2.501, 0.296), (1.013, 0.145), (0.004, -0.031), (-0.002, -0.098)  # meio das peças
TAMBOR = {-1: 16037, 1: 16038}  # azul no lado da base 1, vermelho no da base 2


def meia_volta(oid, x, y, graus=0, z=0.0, escala=(1, 1, 1), centro=(0, 0)):
    """Par em meia-volta: a peça e a gêmea no canto oposto do mapa."""
    peca(oid, x, y, graus, z, escala, centro)
    peca(oid, -x, -y, graus + 180, z, escala, centro)


for i in range(12):
    for j in range(8):
        placa(-60 + 10*i, -50 + 10*i, -40 + 10*j, -30 + 10*j, -0.25, -0.05)
for x in (-36.7, 0, 36.7):  # calçada cor de areia; sobram duas ruas cinza, ao norte e ao sul
    peca(13010, x, 0, 0, 0, (1.018, 1.34, 0.1), centro=(0, 0.217))
for i in range(22):  # muro creme: 4,8 m nos lados, 6,5 m atrás das bases
    for y in (-MY, MY):
        peca(12048, -52.5 + 5*i, y, 0 if y > 0 else 180, 2.6, (1, 1, 1.35), MURO)
for i in range(16):
    for x in (-MX, MX):
        peca(12048, x, -37.5 + 5*i, 90, 3.55, (1, 1, 1.85), MURO)
peca(10291, 0, -46, centro=(0.046, 0.033))  # igreja do lado de fora, só paisagem
for i, x in enumerate((-46, -31, -22, 22, 31, 46)):
    for y in (-45, 45):
        peca((15005, 15028)[i % 2], x, y, 50*i, -0.3, (0.4, 0.4, 0.4))

BAIXO = dict(z=-0.4, centro=MURO)  # muros de cobertura com 1,2 m: dá para atirar por cima em pé
CAIXA = (-0.014, -0.007)

# ---------------------------------------------------------------- centro: mercado fechado, com porta nos quatro lados
CHAO_M = 0.3  # altura do piso do mercado
peca(10258, 0, 0, 0, -0.2)
for y, g in ((-0.5, 2), (0.5, -2)):  # pilha no meio: corta o tiro que atravessaria as portas
    peca(16118, 0, y, g, CHAO_M, (1.7, 1.5, 1.55), CAIXA)
peca(16118, 0, 0, 8, CHAO_M + 1.23, (1.7, 1.5, 1.55), CAIXA)
meia_volta(16118, 0, -7.5, 12, CHAO_M, (1.4, 1.4, 1.2), CAIXA)
meia_volta(16118, 1.5, -13.5, -8, CHAO_M, (1.4, 1.4, 1.2), CAIXA)

# ---------------------------------------------------------------- casas (curta distância e emboscada)
meia_volta(10262, -25.5, -19.5, 90, -0.2, centro=(-0.516, -0.007))  # vermelha
meia_volta(10264, -24.5, 19.5, 90, 0, centro=(-0.201, -0.005))  # azul
meia_volta(10268, -26, 0, 90, -0.2)  # laranja

# ---------------------------------------------------------------- norte: feira coberta (perto e média distância)
for x, g in ((-7, 0), (7, 180)):
    peca(10437, x, -31, g, 0.05, centro=(0.508, -0.787))
esp(12048, -19, -33.5, 0, **BAIXO)
esp(12048, -24, -30.8, 90, **BAIXO)
esp(16107, -33, -32, -60, centro=CARRO)
esp(12078, -14.5, -28.5, 0, 0, (1.3, 1.6, 0.84), CERCA_VIVA)

# ---------------------------------------------------------------- sul: avenida (longa distância)
peca(16116, 0, 30.5, 82, centro=(0.002, -0.012))  # ônibus
esp(16107, -12.5, 33.5, -70, centro=CARRO)
esp(16050, -20, 29.8, -100, centro=SUCATA)
esp(16050, -31, 33, -80, centro=SUCATA)
esp(12078, -38, 30, 90, 0, (1.3, 1.6, 0.84), CERCA_VIVA)

# ---------------------------------------------------------------- passarela entre o mercado e a avenida
PY, PZ, PX = 24.0, 2.6, 6.5  # meio, altura do piso e meia largura
placa(-PX, PX, PY - 1.4, PY + 1.4, PZ - 0.2, PZ)
for lado in (-1, 1):
    # escada para cada equipe: desce para o lado da base dela
    for n, topo in enumerate((PZ, PZ / 2)):
        peca(14020, lado*(PX + 1.25 + 2.5*n), PY, -90*lado, topo, (2.4 / 4, 1.25, PZ / 2 / 1.18), centro=(1.98, 0.995))
    placa(*sorted((lado*(PX + 0.05), lado*(PX + 2.45))), PY - 1.15, PY + 1.15, -0.02, PZ / 2 - 0.02)  # fecha embaixo do lance de cima
    for y in (PY - 1.2, PY + 1.2):  # colunas de madeira embaixo
        for x in (0.7, 6.1):
            peca(12088, lado*x, y, 0, 0, (1, 1, (PZ - 0.2) / 3.11))
    # parapeito de 1,2 m, com abertura no meio para a avenida
    peca(12048, lado*4.1, PY + 1.25, 0, PZ + 0.57, (0.96, 0.5, 0.39), MURO)
    peca(12048, lado*4.1, PY - 1.25, 180, PZ + 0.57, (0.96, 0.5, 0.39), MURO)
    # cobertura alta para quem está embaixo: pilhas de caixas de 2,5 m
    for x, y, g in ((24.4, 29.2, 4), (10.7, 14.2, 4), (11.3, -12.5, -5), (31.5, 29, 85)):
        for andar in (0, 1.25):
            peca(16118, lado*x, y, lado*(g + 6*andar), andar, (2, 2, 1.57), CAIXA)
esp(16118, -26, 34, 8, 0, (2, 2, 1.5), CAIXA)  # baixa, para não fechar a linha longa da avenida
esp(12048, -46, 33, 90, **BAIXO)
peca(16118, 0, PY, 5, 0, (1.7, 1.7, 1.5), CAIXA)  # caixa embaixo da passarela

# ---------------------------------------------------------------- becos entre as casas e o mercado
for x, y, g in ((-13, -8, 90), (-13, 9.5, 90), (-35, 9.5, 0), (-38, -9.5, 0), (-38, 24, 90), (-39.5, -22, 90)):
    esp(12048, x, y, g, **BAIXO)
for x, y, g in ((-12.2, 0.4, 0), (-13, 1.9, 20)):
    esp(16118, x, y, g, 0, (1.4, 1.4, 1.2), CAIXA)
for lado in (-1, 1):  # as cores mostram de que lado do mapa a pessoa está, mesmo com a troca de base
    for x, y in ((15, -13.5), (15.8, -13.2), (36, 13), (20, 8.6), (33.4, -9.4)):
        peca(TAMBOR[lado], lado*x, y)
    for y in (-10.2, -4.9, 4.9, 10.2):  # colunas e viga de madeira na fachada da sala de armas
        peca(12088, lado*(31.35 + AFASTA), y, 0, 0, (1, 1, 1.03))
    objeto(12069, -1, (lado*(31.35 + AFASTA), -10.6, 3.33), eixos((1, 0, 0), (0, 0, -1), (0, 1, 0)), (1, 1, 21.2 / 12))
    for y in (-8.2, 8.2):  # biombos de tijolo: quem renasce não leva tiro pela porta
        peca(12059, lado*41.2, y, 90, 1.93, (1.36, 0.8, 0.643), centro=(2.49, 0.19))
    for y in (-13.6, 13.6):
        peca(12059, lado*42.4, y, 0, 1.93, (1.36, 0.8, 0.643), centro=(2.49, 0.19))

# x, y, z, cor, alcance em metros
LUZES = [(0, y, 3.2, "Orange", 10) for y in (-15, -7.5, 7.5, 15)] + [(0, 2.5, 3.2, "Yellow", 10)]
LUZES += [(x, -31, 3, "Orange", 9) for x in (-7, 7)]
for lado, cor in ((-1, "Blue"), (1, "Red")):
    LUZES += [(lado*x, lado*y, 2.7, "Yellow", 9) for x, y in ((30, 19.5), (20, 19.5), (30, -19.5), (20, -19.5), (30, 0), (21, 0))]
    LUZES += [(lado*38, 0, 3.2, cor, 8), (lado*43, 0, 2.9, cor, 8)]

# ---------------------------------------------------------------- bases com as mesas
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


def base(eq):
    s = 1 if eq == 1 else -1  # a base 2 é a base 1 girada meia-volta

    def p(x0, x1, y0, y1, z0, z1):
        x0, x1 = x0 - AFASTA, x1 - AFASTA
        placa(*sorted((s*x0, s*x1)), *sorted((s*y0, s*y1)), z0, z1)

    def muro(eixo, pos, ini, fim, topo, vaos, fora):
        if eixo == "x":
            pos -= AFASTA
        else:
            ini, fim, vaos = ini - AFASTA, fim - AFASTA, [(a - AFASTA, b - AFASTA, *z) for a, b, *z in vaos]
        if s < 0:
            ini, fim, vaos = -fim, -ini, [(-b, -a, z0, z1) for a, b, z0, z1 in vaos]
        parede(eixo, s*pos, ini, fim, topo, vaos, s*fora)

    muro("x", -40, -10, 10, 3.2, [], -1)
    muro("x", -32, -10, 10, 3.2, [(-9, -6, 0, 2.6), (6, 9, 0, 2.6)], 1)
    for y in (-10, 10):
        muro("y", y, -40, -32, 3.2, [(-34.5, -32.5, 0, 2.6)], 1 if y > 0 else -1)
    p(-40.4, -36.8, -10.4, 10.4, 3.2, 3.4)  # telhado com claraboia sobre a mesa do meio
    p(-34.8, -31.6, -10.4, 10.4, 3.2, 3.4)

    def tampo(x0, x1, y0, y1, topo):
        """Concreto liso (13004, 12 x 4,6 x 0,1 m): menos contraste que o piso comum, para enxergar os itens."""
        dx, dy = x1 - x0, y1 - y0
        peca(13004, s*((x0 + x1) / 2 - AFASTA), s*(y0 + y1) / 2, 0 if dx > dy else 90, topo - 0.06,
             (max(dx, dy) / 12.02, min(dx, dy) / 4.6, 0.6), centro=(0.023, 0))

    def mesa(x0, x1, y0, y1, topo, base=0.0):
        tampo(x0, x1, y0, y1, topo)
        if x1 - x0 < y1 - y0:
            p(x0 + 0.15, x0 + 0.23, y0, y1, base, topo - 0.06)
        else:
            meio = (y0 + y1) / 2
            p(x0, x1, meio - 0.04, meio + 0.04, base, topo - 0.06)

    def por(nome, x, y, z, conteudo, volta, recarrega=False):
        item_na_mesa(f"E{eq}_{nome}", s*(x - AFASTA), s*y, z + 0.08, conteudo, volta, recarrega)

    def arma_montada(a, x, y, z):
        """Botão que entrega a arma já montada; a arma ao lado dele na mesa serve de vitrine."""
        botao(f"E{eq}_BT_{a}", s*(x - AFASTA), s*y, z)
        dispositivo(f"E{eq}_DAR_{a}", 12, s*(x - AFASTA), s*y, z - 0.4, recipientType=alvo("ActivatingPlayer"),
                    receivePosition="PlayerInventory", inventoryAction="PreserveInventory",
                    fulledBackpackAction="DropItem",
                    itemInfo={"primaryWeapon2" if a in SEGUNDA else "primaryWeapon1": montada(a)})
        ligar(f"E{eq}_BT_{a}", "OnFinishInteract", f"E{eq}_DAR_{a}", "ActionProvideItem")

    # parede do fundo, de baixo para cima: botões e armas (0,9 m), armas (1,45 m), botões das armas de cima (1,95 m)
    mesa(-39.9, -38.5, -9.9, 9.9, 0.9)
    mesa(-39.9, -39.4, -9.9, 9.9, 1.45, 0.87)
    tampo(-39.9, -39.4, -9.9, 9.9, 1.95)
    for i, a in enumerate(FUNDO):
        y, andar = -8.1 + 16.2 * (i % 18) / 17, i // 18
        por(a, (-39.1, -39.65)[andar], y, (0.9, 1.45)[andar], item(f"Weapon_{a}"), 1, True)
        arma_montada(a, (-38.65, -39.65)[andar], y, (0.9, 1.95)[andar])
    for lado, armas in ((-1, ESPINGARDAS), (1, PISTOLAS)):
        mesa(-38.5, -34.7, *sorted((lado*9.9, lado*8.6)), 0.9)
        mesa(-38.5, -34.7, *sorted((lado*9.9, lado*9.4)), 1.45, 0.87)
        if lado < 0:
            tampo(-38.5, -34.7, -9.9, -9.4, 1.95)
        for i, a in enumerate(armas):
            x, andar, branca = -38.0 + (i % 4), i // 4, a in ("Pan", "Machete", "Cowbar", "Sickle")
            por(a, x, lado * (9.25, 9.65)[andar], (0.9, 1.45)[andar], item(f"Weapon_{a}"), 1, not branca)
            if lado < 0 and not branca:
                arma_montada(a, x, lado * (8.75, 9.65)[andar], (0.9, 1.95)[andar])
    mesa(-36.4, -35.2, -5.8, 6.5, 0.9)          # mesa do meio: acessórios em duas fileiras
    meia = math.ceil(len(ACESSORIOS) / 2)
    for i, a in enumerate(ACESSORIOS):
        por(a, (-36.1, -35.5)[i // meia], -5.4 + 10.8 * (i % meia) / (meia - 1), 0.9, item(AC + a), 1)
    mesa(-32.8, -32.15, -5.8, 5.8, 0.9)         # mesa da frente: munição, granadas, cura e proteção
    for i, (n, q) in enumerate(SUPRIMENTOS):
        por(n, -32.5, -5.5 + 11 * i / (len(SUPRIMENTOS) - 1), 0.9, item(n, q), 1)

    kit = f"E{eq}_KIT"
    dispositivo(kit, 12, s*(-34 - AFASTA), 0, 2.4, recipientType=alvo("ActivatingPlayer"),
                receivePosition="PlayerInventory", inventoryAction="AllClear", fulledBackpackAction="DropItem",
                itemInfo={"backpackId": item("Back_C_02_Lv3"), "helmetId": item("Head_F_01_Lv2"),
                          "vestId": item("Armor_D_01_Lv2"),
                          "primaryWeapon1": montada("AUG", "Upper_DotSight_01"),
                          "primaryWeapon2": montada("Mk12"),
                          "stackableItems": [item("Heal_FirstAid", 2), item("Boost_PainKiller"),
                                             item("Boost_EnergyDrink"), item("Weapon_Grenade"),
                                             item("Weapon_FlashBang")]})
    for i, y in enumerate((-7.6, -4, 0, 4, 7.6)):
        # NORMAL vale nas rodadas ímpares (equipe da casa); TROCA vale nas pares (a outra equipe nasce aqui)
        for turno, dono, fase in (("NORMAL", eq, "DeviceCreation"), ("TROCA", 3 - eq, "None")):
            nome = f"E{eq}_SPAWN_{turno}_{i + 1}"
            dispositivo(nome, 2, s*(-37.45 - AFASTA), s*y, 1, 0 if s > 0 else 180, activationRoundPhase=fase,
                        applyTarget=alvo("SelectedParty", dono), bBaseSpawner=True, enemyDetectionSize=0)
            ligar(nome, "TriggerPlayerSpawnInDevice", kit, "ActionProvideItem")
    dispositivo(f"E{eq}_ABATE", 3, s*(-34 - AFASTA), s*2, 2.4, applyTarget=alvo("SelectedParty", eq), bSendOnEnemyKilled=True)
    dispositivo(f"E{eq}_PONTO", 1, s*(-34 - AFASTA), s*-2, 2.4, applyTarget=alvo("SelectedParty", eq), point=1, targetPoint=40,
                maxPointClamp=9999, minPointClamp=0, condition={"bLimitActivateCount": False, "maxActivateCount": 1})
    ligar(f"E{eq}_ABATE", "TriggerEvent", f"E{eq}_PONTO", "ChangePointEvent")


base(1)
base(2)
for i, (x, y, z, cor, raio) in enumerate(LUZES):
    dispositivo(f"LUZ_{i + 1}", 33, x, y, z, lightColor=cor, lightType="PointLight", intensity=5000,
                attenuationRadius=raio * 100, bCastShadows=False)

# ---------------------------------------------------------------- colocar os itens nas mesas
# Ativar o #11 não põe o item no mundo: quem faz isso é a ação ActionSpawnItem. Um cronômetro por grupo (até 90
# itens) dispara uma vez por rodada, chamado pelo início da rodada ou pelo primeiro jogador que nascer nela.

def cronometro(nome, x, y, fase):
    dispositivo(nome, 10, x, y, 2.4, activationRoundPhase=fase, intervalSecond=2, repeatCount=1, bShowWidget=False,
                bPlayEndSound=False, endWarningSoundPlayCount=0, timeFormat="Sec", widgetLoc="Center")


INICIOS = {"RoundStart_AfterSpawn": "INICIO_1", "AfterRoundStartDelay": "INICIO_2"}
for i, (evento, nome) in enumerate(INICIOS.items()):
    dispositivo(nome, 9, -34 - AFASTA, 4 + i, 2.4, applyRoundScope={"roundConditionScope": "AllRounds", "specificRound": 1},
                sendRoundEvent={"roundEventCondition": evento, "delayedRoundStartEventSecond": 1})
for eq in (1, 2):
    s = 1 if eq == 1 else -1
    itens = [n for n, (oid, _) in chaves.items() if oid == 11 and n[:3] == f"E{eq}_"]
    reserva = f"E{eq}_BOTAO_MESAS"  # recoloca os itens se a mesa ficar vazia
    botao(reserva, s * (-35.8 - AFASTA), s * 6.1, 0.9)
    for g in range(0, len(itens), 90):
        auto, manual = f"E{eq}_MESAS_{g // 90 + 1}", f"E{eq}_MANUAL_{g // 90 + 1}"
        cronometro(auto, s * (-34 - AFASTA), s * (-4 - g / 90), "RoundStart_BeforeSpawn")
        cronometro(manual, s * (-34 - AFASTA), s * (-7 - g / 90), "DeviceCreation")
        for origem in INICIOS.values():
            ligar(origem, "TriggerEventOnCondition", auto, "StartTimer")
        for turno in ("NORMAL", "TROCA"):
            for i in range(5):
                ligar(f"E{eq}_SPAWN_{turno}_{i + 1}", "TriggerPlayerSpawnInDevice", auto, "StartTimer")
        ligar(reserva, "OnFinishInteract", manual, "StartTimer")
        for n in itens[g:g + 90]:
            ligar(auto, "TriggerTime", n, "ActionSpawnItem")
            ligar(manual, "TriggerTime", n, "ActionSpawnItem")
        ligar(auto, "TriggerTime", auto, "DeactivateDevice")  # só uma vez por rodada

# ---------------------------------------------------------------- troca de lado a cada rodada
for rodada in range(1, MAX_RODADAS + 1):
    liga, desliga = ("NORMAL", "TROCA") if rodada % 2 else ("TROCA", "NORMAL")
    for i, momento in enumerate(("Standby_BeforeSpawn", "RoundStart_BeforeSpawn")):  # dois momentos, por garantia
        nome = f"LADO_R{rodada}_{i + 1}"
        dispositivo(nome, 9, 34 + AFASTA, -9 + 0.6 * rodada, 2.4 + i / 4,
                    applyRoundScope={"roundConditionScope": "SpecificRound", "specificRound": rodada},
                    sendRoundEvent={"roundEventCondition": momento, "delayedRoundStartEventSecond": 1})
        for eq in (1, 2):
            for n in range(1, 6):
                ligar(nome, "TriggerEventOnCondition", f"E{eq}_SPAWN_{liga}_{n}", "ActivateDevice")
                ligar(nome, "TriggerEventOnCondition", f"E{eq}_SPAWN_{desliga}_{n}", "DeactivateDevice")
            ligar(nome, "TriggerEventOnCondition", f"E{eq}_PONTO", "ResetPointEvent")

mapa = {
    "name": NOME, "dataVersion": 3, "buildVersion": VERSAO_JOGO,
    "editFileData": {"createAccountId": "", "createTime": 0, "lastModifierAccountId": "", "lastModifiedTime": 0,
                     "editPlayers": [], "lastHostPlayerData": None},
    "creatorData": {"name": NOME, "description": "TDM 4x4, rodadas de 40 abates, com troca de lado",
                    "mainTagId": "MainTag_None", "subTagIds": [], "versionMajor": 1, "versionMinor": 0,
                    "ownerAccountId": "", "ownerNickName": ""},
    "objects": objetos, "deviceEventList": list(ligacoes.values()),
    "userSelectableData": {"modUserSelectPlayType": "SHOOTING_DEATHMATCH"},
    "roundRuleData": {"roundGameCount": RODADAS, "goalScore": 40, "timeLimit": 600, "warmupTime": 10,
                      "roundWarmupTime": 5, "goalRoundCount": 0, "bSaveInventoryWhenRoundEnded": False,
                      "bSaveInventoryWhenDied": False},
    "characterRuleData": {"characterHP": 100},
    "gameRuleData": {"teamDistributionMethod": "Balanced", "teamSize": 2, "squadMinSize": 0, "squadSize": 4,
                     "perTeamRules": [], "teamKillDamageModifier": 0, "enableDBNO": False,
                     "cameraViewBehaviour": "FpsAndTps", "useRespawn": True, "respawnPeriod": 3,
                     "respawnBuffEnabled": True, "respawnInvincibleDuration": 3, "enableLootBox": True,
                     "lootBoxLifeTime": 30, "showKillFeedSquadNumber": True, "useScoreLeaderboard": True},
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
    saida = Path(__file__).with_name(f"vila-{RODADAS}rodadas.pugc")
    arquivo = empacotar(mapa)
    assert conferir(arquivo) == mapa
    saida.write_bytes(arquivo)
    print(f"{saida.name}: {len(arquivo)} bytes, {len(objetos)} objetos, {len(chaves)} dispositivos, "
          f"{sum(len(r['relationEventId']) for r in ligacoes.values())} ligações")
