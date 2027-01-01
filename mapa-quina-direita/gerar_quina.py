"""Gera quina.pugc, a estação Quina da direita do centro de treino.   python gerar_quina.py

Cenário e painel vêm de prototipo.py; mesas, kit, relógios de velocidade e roupas dos bots, de mapa-peek/gerar_peek.py.
SAIDA: bot parado na distância escolhida. PRIMEIRA BALA: bot que sai e volta. VER E ATIRAR: bot parado em 1 de 4 lugares.
Só um bot por vez. Amarelo de 60, 45 ou 30 cm; passou dele, 10 de dano.
Nascimento: GM_<modo> (ligado só no modo em uso) -> GD_<modo>_<dist> (ligado só na distância em uso) -> bot; 2 s ao todo.
"""
import copy
import json
import re
from pathlib import Path

import prototipo as p

b, L, P, BOTS, MODOS = p.b, p.L, p.P, p.BOTS, p.MODOS
conferir, empacotar, girar, somar_giro, ORIGEM, R, MX, MY = (getattr(b, n) for n in "conferir empacotar girar somar_giro ORIGEM R MX MY".split())
alvo, dispositivo, ligar, cronometro, TIRO = b.alvo, b.dispositivo, b.ligar, b.cronometro, b.TIRO
EU, TRAS = alvo("SelectedParty", 1), b.TRAS
VAGAS = range(1, len(MODOS) + 1)
VIVE = {15: (1,), 25: (2, 3), 40: (4,)}  # distância -> vagas
LARGURAS = (60, 45, 30)


# ---------------------------------------------------------------- o que vem do mapa-peek
FICA = re.compile(r"(BT|MESA|MESAS|RELOGIO)_|DAR_(?!CAPA|COLETE)|(KIT|SPAWN|INICIO_[12]|PONTO|ABATE|DANO_SAIU)$"
                  rf"|(LIMPA|MARCA|VESTE_\w+|DAR_(CAPA|COLETE)_\d)_[1-{len(MODOS)}]$")
novo, conta = {}, {}
for nome, (oid, _) in b.chaves.items():
    if FICA.match(nome):
        conta[oid] = conta.get(oid, 0) + 1
        novo[nome] = (oid, conta[oid])
volta = {k: n for n, k in b.chaves.items()}
for o in p.TODOS:
    if o["deviceIndex"] > 0 and o["userDeviceName"] in novo:
        b.objetos.append({**o, "deviceIndex": novo[o["userDeviceName"]][1]})
antigas = {k: [(volta[r["deviceInstanceId"]["objectId"], r["deviceInstanceId"]["deviceIndex"]], r["eventName"]) for r in v["relationEventId"]]
           for k, v in b.ligacoes.items()}
b.chaves.clear(); b.chaves.update(novo); b.ligacoes.clear()
for (origem, gatilho), destinos in antigas.items():
    for destino, acao in destinos:
        if origem in novo and destino in novo:
            ligar(origem, gatilho, destino, acao)

# ---------------------------------------------------------------- botões
NOMES = [x[0] for x in b.PLACAS]
GRUPOS = [[n for n in NOMES if re.fullmatch(g, n)] for g in (r"SAIDA|BALA|VER|PROVA", r"D\d+", r"A\d+", r"V\d", r"CAPA\d|SEM", r"COLETE\d|SEM")]
cronometro("BOTOES", 0)
for nome, x, y, z in b.PLACAS:
    b.peca(16103, x - .05, y, 90, z - .4, (.8 / 1.88, .14, .8), centro=(.94, 0))
    dispositivo(nome, 19, x - .16, y, z, escala=(12, 12, 12), allowDamageTargetInfo=alvo("AllPlayers"), allowDamageTypes=["Damage_Gun"],
                bTakePointDamage=True, bTakeRadialDamage=False, maxDamageAmount=1000000, maxDamageCount=1000000, meshName=b.BOLA)
    if nome != "LIMPAR":
        dispositivo("VERDE_" + nome, 6, x - .09, y, z, activationRoundPhase="DeviceCreation" if nome in p.ACESOS else "None", applyTarget=EU,
                    checkInterval=3600, boxExtent={"x": 5, "y": 47, "z": 47}, cubeExtent=50, sphereRadius=50, triggerType="OnEnter",
                    visualizeColor="Green", volumeShape="Box")
    ligar(nome, TIRO, nome, "DeactivateDevice")  # rajada não repete a função
    ligar(nome, TIRO, "BOTOES", "StartTimer")
    ligar("BOTOES", "TriggerTime", nome, "ActivateDevice")
for nome in NOMES:
    for outro in {o for g in GRUPOS if nome in g for o in g}:
        ligar(nome, TIRO, "VERDE_" + outro, "ActivateDevice" if outro == nome else "DeactivateDevice")

# ---------------------------------------------------------------- chão: verde, e um par amarelo e vermelho por largura
area = p.LARG - .1
b.tapete("CHAO_VERDE", L - 2.2, L, -1.2, 0, "Green")
for w in LARGURAS:
    nomes = [f"CHAO_AMARELO_{w}", f"CHAO_VERMELHO_{w}", f"SAIU_{w}"]
    antes = len(b.objetos)
    b.tapete(nomes[0], L - 2.2, L, 0, w / 100, "Yellow")
    b.tapete(nomes[1], L - 2.2, L, w / 100, area, "Red")
    b.area(nomes[2], L - 2.2, L, w / 100, area)
    ligar(nomes[2], "OnEnterEvent", "DANO_SAIU", "DamagePlayer")
    if w != LARGURAS[0]:
        for o in b.objetos[antes:]:
            o["devicePropertyData"] = json.dumps({**json.loads(o["devicePropertyData"]), "activationRoundPhase": "None"}, separators=(",", ":"))
    for outra in LARGURAS:
        for n in nomes:
            ligar(f"A{outra}", TIRO, n, "ActivateDevice" if outra == w else "DeactivateDevice")

# ---------------------------------------------------------------- bots
def fase(ligado):
    return "DeviceCreation" if ligado else "None"


for n, m in zip(VAGAS, MODOS):
    for tipo, (x, y, z) in (("PARADO", m["PARADO"]), ("PEEK", m["PEEK"][0])):
        bot = f"BOT_{tipo}_{n}"
        dispositivo(bot, 34, x, y, z + 1, 180, actionOption="Nothing", bMoveAtDeviceTransform=True, bTeleportToFirstNavDevice=False,
                    maxSpawnCount=90, stanceOption="Stand", teamId=n + 1)
        for roupa in b.NIVEIS:
            ligar(bot, "TriggerDummySpawn", f"VESTE_{roupa}_{n}", "StartTimer")
    for onde, sinal, (x, y, z) in (("FORA", "SAI", m["PEEK"][1]), ("DENTRO", "VOLTA", m["PEEK"][0])):
        for jeito, quem in (("ETIQUETA", {**alvo("HasTagPlayer", n + 1), "targetPlayerTag": f"BOT{n}"}), ("NUMERO", alvo("SelectedPlayer", n + 1))):
            tele = f"TELE_{n}_{onde}_{jeito}"
            dispositivo(tele, 13, x, y, z + 1, 180, activationRoundPhase="None", teleportTargetInfo=quem, visualizeColor="None")
            for modo in ("SAIDA", "BALA", "VER"):
                ligar(modo, TIRO, tele, "ActivateDevice" if modo == "BALA" else "DeactivateDevice")
            for (_, _, quando, _), relogio in b.RELOGIO.items():
                if quando == sinal:
                    ligar(relogio, "TriggerTime", tele, "TeleportToTarget")


def nasce(origem, tipo, vagas):
    """Liga a origem ao bot; com mais de um lugar, passa por um sorteio."""
    if len(vagas) == 1:
        return ligar(origem, "TriggerTime", f"BOT_{tipo}_{vagas[0]}", "ActionDummySpawn")
    sorteio = origem.replace("GD_", "SORTEIO_").replace("GM_", "SORTEIO_")
    dispositivo(sorteio, 22, TRAS + 1.5, 5 + .4 * sum(k[0] == 22 for k in b.chaves.values()), 3, targetCount=1)
    ligar(origem, "TriggerTime", sorteio, "Trigger")
    for n in vagas:
        ligar(sorteio, "OnTrigger", f"BOT_{tipo}_{n}", "ActionDummySpawn")


FILA = []
for i, (modo, tipo) in enumerate((("SAIDA", "PARADO"), ("BALA", "PEEK"), ("VER", "PARADO"))):
    cronometro(f"GM_{modo}", 2 + i, activationRoundPhase=fase(modo == "SAIDA"))
    FILA.append(f"GM_{modo}")
    if modo == "VER":
        nasce("GM_VER", tipo, tuple(VAGAS))
        continue
    for k, (dist, vagas) in enumerate(VIVE.items()):
        gd = f"GD_{modo}_{dist}"
        cronometro(gd, 2 + i + .2 * k + .2, activationRoundPhase=fase(dist == 15))
        FILA.append(gd)
        ligar(f"GM_{modo}", "TriggerTime", gd, "StartTimer")
        nasce(gd, tipo, vagas)
MODOS_BOT = ("SAIDA", "BALA", "VER")
for modo in MODOS_BOT:
    ligar("ABATE", "TriggerEvent", f"GM_{modo}", "StartTimer")
    ligar("INICIO_2", "TriggerEventOnCondition", f"GM_{modo}", "StartTimer")
for n in VAGAS:
    ligar("ABATE", "TriggerEvent", f"LIMPA_{n}", "DamagePlayer")  # se sobrou algum, sai junto

# Trocar de exercício: tira o bot com o aviso de morte desligado, limpa de novo 1 s depois (bot novo é invencível por 1 s) e recomeça.
cronometro("PREPARA", -2)
cronometro("RELIGA", -2.4)
for n in VAGAS:
    ligar("PREPARA", "TriggerTime", f"LIMPA_{n}", "DamagePlayer")
ligar("PREPARA", "TriggerTime", "RELIGA", "StartTimer")
ligar("RELIGA", "TriggerTime", "ABATE", "ActivateDevice")
for modo in MODOS_BOT:
    ligar("RELIGA", "TriggerTime", f"GM_{modo}", "StartTimer")
DISTS = [f"D{d}" for d in VIVE]
for nome in (*MODOS_BOT, *DISTS, "LIMPAR"):
    ligar(nome, TIRO, "ABATE", "DeactivateDevice")
    for f in (*FILA, "PREPARA", "RELIGA"):
        ligar(nome, TIRO, f, "StopTimer")
    for n in VAGAS:
        ligar(nome, TIRO, f"LIMPA_{n}", "DamagePlayer")
    ligar(nome, TIRO, "PONTO", "ResetPointEvent")
    if nome != "LIMPAR":
        ligar(nome, TIRO, "PREPARA", "StartTimer")
for modo in MODOS_BOT:
    for outro in MODOS_BOT:
        ligar(modo, TIRO, f"GM_{outro}", "ActivateDevice" if outro == modo else "DeactivateDevice")
for d in VIVE:
    for e in VIVE:
        for modo in ("SAIDA", "BALA"):
            ligar(f"D{d}", TIRO, f"GD_{modo}_{e}", "ActivateDevice" if e == d else "DeactivateDevice")
for v in b.VELOCIDADES:
    b.ritmo(f"V{v}", TIRO, v)
for roupa in b.NIVEIS:
    for n in VAGAS:
        ligar("SEM", TIRO, f"VESTE_{roupa}_{n}", "DeactivateDevice")
        for k in (1, 2, 3):
            ligar(f"{roupa}{k}", TIRO, f"VESTE_{roupa}_{n}", "ActivateDevice")
            for m in (1, 2, 3):
                ligar(f"{roupa}{k}", TIRO, f"DAR_{roupa}_{m}_{n}", "ActivateDevice" if m == k else "DeactivateDevice")
            ligar(f"{roupa}{k}", TIRO, f"DAR_{roupa}_{k}_{n}", "ActionProvideItem")

mapa = copy.deepcopy(b.mapa)
mapa["name"] = mapa["creatorData"]["name"] = "Quina da Direita"
mapa["creatorData"]["description"] = "Saida pela direita, primeira bala, ver e atirar"
mapa["objects"], mapa["deviceEventList"] = b.objetos, list(b.ligacoes.values())
mapa["gameRuleData"]["teamSize"] = 1 + len(MODOS)

if __name__ == "__main__":
    saida = Path(__file__).with_name("quina.pugc")
    arquivo = empacotar(mapa)
    assert conferir(arquivo) == mapa
    saida.write_bytes(arquivo)
    print(f"{saida.name}: {len(arquivo)} bytes, {len(b.objetos)} objetos, {len(b.chaves)} dispositivos")
