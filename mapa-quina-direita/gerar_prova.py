"""Gera quina-prova.pugc: o mapa da quina com o botão PROVA (10 bots, pontos e tempo).   python gerar_prova.py [PASTA das imagens]

Os três exercícios vêm de gerar_quina.py sem mudança. A PROVA é um quarto modo: GM_PROVA faz o papel dos outros GM_*.
Tiro em PROVA -> PREPARA (1 s) -> RELIGA (1 s) -> GM_PROVA (5 s, contagem na tela) -> sorteia 1 de 4 bots. Ele nasce ESCONDIDO, porque
bot novo não toma dano por 1 s, e 1,3 s depois aparece (PRIMEIRO ou SEGUINTE). Morreu -> PASSO_k (1 s) -> próximo.
Pontos: até 1 s +5, até 2 s +3, depois +1; cabeça +2; bala que não pega no bot -1 (só com bot à mostra); pisou no vermelho -3.
O cronômetro anda só com bot à mostra: o tempo final é a soma dos 10.
"""
import copy
import json
import sys
from pathlib import Path

import prototipo as p
p.b.atirar("PROVA", "PROVA", p.E + 7.5, p.b.LIN[8])  # antes de importar gerar_quina, que cria os botões
import gerar_quina as g
from gerar_quina import *  # noqa: os simuladores e as conferências procuram os nomes aqui

TOTAL = 10
DESLIGADO = dict(activationRoundPhase="None")

# ---------------------------------------------------------------- pontos, tempo e dano
PONTOS = {"PV_5": 5, "PV_3": 3, "PV_1": 1, "PV_CABECA": 2, "PV_ERROU": -1, "PV_PISOU": -3}
for i, (nome, valor) in enumerate((*PONTOS.items(), ("PV_ZERA", 1))):
    dispositivo(nome, 1, TRAS + 1.5, 9 + .4 * i, 3, **({} if nome == "PV_ZERA" else DESLIGADO), applyTarget=g.EU, point=valor, targetPoint=9999,
                maxPointClamp=9999, minPointClamp=-999, condition={"bLimitActivateCount": False, "maxActivateCount": 1})
dispositivo("TEMPO", 46, TRAS + 1.5, 12, 3, bShowWidget=True, maxRecordCount=5, recordScope="Personal", startSecond=0, timeFormat="MinSecMilli")
partes = {q + "Percent": 1000 for q in ("arms", "head", "legs", "lowerBody", "upperBody")}  # 10 vezes: um acerto mata, mesmo na perna
dispositivo("PV_UM_TIRO", 31, TRAS + 1.5, 12.5, 3, targetInfo=alvo("AllPlayers"), bullet=partes,
            melee={k: 100 for k in partes}, punch={k: 100 for k in partes}, throwablePercent=100)
dispositivo("PV_NA_CABECA", 3, TRAS + 1.5, 13, 3, applyTarget=g.EU, bSendOnEnemyKilledHeadshot=True)

# ---------------------------------------------------------------- placas que contam a bala perdida (a barreira de areia mede 1,61 x 1,6 x 1,31 m)
AREIA = "/Game/Assets/World/Baltic/Props/OldProps/Baltic_BarrierSand01.Baltic_BarrierSand01"
PLACAS_ERRO = [("QUINA", L - .03, L + .23, -1.2, .02, 2.95)]
PLACAS_ERRO += [(f"PAREDE_{d}", L + d - .18, L + d - .02, y0 + .03, y1 - .03, 2.5) for d, y0, y1 in ((15, -3, -.9), (25, 1.6, 2.8), (40, -1.6, .4))]
PLACAS_ERRO += [(f"FUNDO_{i + 1}", L + 44.5, L + 44.7, -7.85 + 3.85 * i, -3.7 + 3.85 * i, 8) for i in range(4)]  # 30 cm uma sobre a outra
for nome, x0, x1, y0, y1, alto in PLACAS_ERRO:
    dispositivo("PLACA_" + nome, 19, (x0 + x1) / 2, (y0 + y1) / 2, 0, escala=((x1 - x0) / 1.61, (y1 - y0) / 1.605, alto / 1.307),
                allowDamageTargetInfo=alvo("AllPlayers"), allowDamageTypes=["Damage_Gun"], bTakePointDamage=True, bTakeRadialDamage=False,
                maxDamageAmount=1000000, maxDamageCount=1000000, meshName=AREIA)
    ligar("PLACA_" + nome, TIRO, "PV_ERROU", "ChangePointEvent")
for w in LARGURAS:
    ligar(f"SAIU_{w}", "OnEnterEvent", "PV_PISOU", "ChangePointEvent")

# ---------------------------------------------------------------- bots da prova: nascem escondidos e aparecem por teletransporte, como no PEEK
dispositivo("PV_SORTEIO", 22, TRAS + 1.5, 14, 3, targetCount=1)
TELES = []
for n, m in zip(VAGAS, MODOS):
    (x, y, z), (fx, fy, fz) = m["PEEK"]
    bot = f"BOT_PROVA_{n}"
    dispositivo(bot, 34, x, y, z + 1, 180, actionOption="Nothing", bMoveAtDeviceTransform=True, bTeleportToFirstNavDevice=False,
                maxSpawnCount=90, stanceOption="Stand", teamId=n + 1)
    ligar("PV_SORTEIO", "OnTrigger", bot, "ActionDummySpawn")
    ligar(bot, "TriggerDummySpawn", f"MARCA_{n}", "ActionAddTag")
    for roupa in b.NIVEIS:
        ligar(bot, "TriggerDummySpawn", f"VESTE_{roupa}_{n}", "StartTimer")
    for jeito, quem in (("ETIQUETA", {**alvo("HasTagPlayer", n + 1), "targetPlayerTag": f"BOT{n}"}), ("NUMERO", alvo("SelectedPlayer", n + 1))):
        TELES.append(f"PV_TELE_{n}_{jeito}")
        dispositivo(TELES[-1], 13, fx, fy, fz + 1, 180, **DESLIGADO, teleportTargetInfo=quem, visualizeColor="None")
        # Ligado só com o bot dele vivo: no jogo (2027-01-01), puxar a vaga de um bot já morto trouxe o morto de volta, em pé e sem roupa.
        ligar(bot, "TriggerDummySpawn", TELES[-1], "ActivateDevice")
        ligar("ABATE", "TriggerEvent", TELES[-1], "DeactivateDevice")
        ligar("PREPARA", "TriggerTime", TELES[-1], "DeactivateDevice")

# ---------------------------------------------------------------- sequência
dispositivo("GM_PROVA", 10, TRAS + 1.5, 5.5, 4, **DESLIGADO, intervalSecond=5, repeatCount=1, bShowWidget=True, bPlayEndSound=True,
            endWarningSoundPlayCount=3, timeFormat="Sec", widgetLoc="Center")
PASSOS = [f"PASSO_{k}" for k in range(1, TOTAL + 1)]
for k, nome in enumerate(PASSOS):
    cronometro(nome, 6 + .2 * k, **DESLIGADO)
cronometro("FAIXA_1", 8.8)
cronometro("FAIXA_2", 9)
for i, nome in enumerate(("PRIMEIRO", "SEGUINTE")):  # o primeiro bot começa o cronômetro; os outros o retomam
    cronometro(nome, 8.2 + .2 * i, 1.3, **({} if i == 0 else DESLIGADO))
    for tele in TELES:  # só existe um bot, então só o lugar dele responde
        ligar(nome, "TriggerTime", tele, "TeleportToTarget")
    ligar(nome, "TriggerTime", "PV_UM_TIRO", "Apply")
    ligar(nome, "TriggerTime", "TEMPO", "ActionResumeWatch" if i else "ActionStartWatch")
    ligar(nome, "TriggerTime", "FAIXA_1", "StartTimer")
    ligar(nome, "TriggerTime", "PV_ERROU", "ActivateDevice")
    for pt in ("PV_5", "PV_3", "PV_1"):
        ligar(nome, "TriggerTime", pt, "ActivateDevice" if pt == "PV_5" else "DeactivateDevice")
ligar("PRIMEIRO", "TriggerTime", "PRIMEIRO", "DeactivateDevice")
ligar("PRIMEIRO", "TriggerTime", "SEGUINTE", "ActivateDevice")
ligar("FAIXA_1", "TriggerTime", "FAIXA_2", "StartTimer")
for faixa, sai, entra in (("FAIXA_1", "PV_5", "PV_3"), ("FAIXA_2", "PV_3", "PV_1")):
    ligar(faixa, "TriggerTime", sai, "DeactivateDevice")
    ligar(faixa, "TriggerTime", entra, "ActivateDevice")

ligar("PREPARA", "TriggerTime", "PRIMEIRO", "ActivateDevice")  # volta ao começo 6 s antes do primeiro bot
ligar("PREPARA", "TriggerTime", "SEGUINTE", "DeactivateDevice")
for nome in PASSOS:
    ligar("PREPARA", "TriggerTime", nome, "DeactivateDevice")
ligar("RELIGA", "TriggerTime", "GM_PROVA", "StartTimer")
ligar("GM_PROVA", "TriggerTime", "PV_SORTEIO", "Trigger")
ligar("GM_PROVA", "TriggerTime", "PRIMEIRO", "StartTimer")
for nome in ("PASSO_1", "PV_CABECA", "PV_PISOU", "VERDE_PROVA"):  # PASSO_1 só aqui: ligado nos outros modos, um abate lá chamaria bot da prova
    ligar("GM_PROVA", "TriggerTime", nome, "ActivateDevice")

for pt in ("PV_5", "PV_3", "PV_1"):
    ligar("ABATE", "TriggerEvent", pt, "ChangePointEvent")
ligar("PV_NA_CABECA", "TriggerEvent", "PV_CABECA", "ChangePointEvent")
ligar("ABATE", "TriggerEvent", "TEMPO", "ActionPauseWatch")
ligar("ABATE", "TriggerEvent", "PV_ERROU", "DeactivateDevice")  # bala dada depois que o bot caiu não desconta
for nome in ("FAIXA_1", "FAIXA_2", "PRIMEIRO", "SEGUINTE"):  # os dois últimos: se morreu antes de aparecer, não liga o cronômetro
    ligar("ABATE", "TriggerEvent", nome, "StopTimer")
for k, nome in enumerate(PASSOS):
    ligar("ABATE", "TriggerEvent", nome, "StartTimer")  # só o passo em uso está ligado
    ligar(nome, "TriggerTime", nome, "DeactivateDevice")
    if k + 1 < TOTAL:
        ligar(nome, "TriggerTime", PASSOS[k + 1], "ActivateDevice")
        ligar(nome, "TriggerTime", "PV_SORTEIO", "Trigger")
        for x in ("PRIMEIRO", "SEGUINTE"):  # só o que está ligado responde
            ligar(nome, "TriggerTime", x, "StartTimer")
    else:  # acabou: a luz do botão apaga, e pontos e tempo ficam na tela
        for x in (*PONTOS, "VERDE_PROVA"):
            ligar(nome, "TriggerTime", x, "DeactivateDevice")
        ligar(nome, "TriggerTime", "TEMPO", "ActionRecordWatch")
        ligar(nome, "TriggerTime", "PV_UM_TIRO", "Reset")

# ---------------------------------------------------------------- botões: o PROVA faz o mesmo que os outros modos, e todos param a prova
for f in (*g.FILA, "PREPARA", "RELIGA"):
    ligar("PROVA", TIRO, f, "StopTimer")
ligar("PROVA", TIRO, "ABATE", "DeactivateDevice")
for n in VAGAS:
    ligar("PROVA", TIRO, f"LIMPA_{n}", "DamagePlayer")
ligar("PROVA", TIRO, "PREPARA", "StartTimer")
for (oid, _), nome in {v: k for k, v in b.chaves.items()}.items():
    if oid == 13 and nome.startswith("TELE_"):
        ligar("PROVA", TIRO, nome, "DeactivateDevice")
for modo in (*MODOS_BOT, "PROVA"):
    ligar(modo, TIRO, "GM_PROVA", "ActivateDevice" if modo == "PROVA" else "DeactivateDevice")
    ligar(modo, TIRO, "PONTO", "DeactivateDevice" if modo == "PROVA" else "ActivateDevice")  # o ponto por abate dos outros modos
    if modo != "PROVA":
        ligar("PROVA", TIRO, f"GM_{modo}", "DeactivateDevice")
for nome in (*MODOS_BOT, "PROVA", *DISTS, "LIMPAR"):
    for x in ("GM_PROVA", *PASSOS, "PRIMEIRO", "SEGUINTE", "FAIXA_1", "FAIXA_2"):
        ligar(nome, TIRO, x, "StopTimer")
    for x in PONTOS:
        ligar(nome, TIRO, x, "DeactivateDevice")
    ligar(nome, TIRO, "PV_ZERA", "ResetPointEvent")
    ligar(nome, TIRO, "TEMPO", "ActionEndWatch")
    ligar(nome, TIRO, "PV_UM_TIRO", "Reset")
cronometro("LIMPA_DE_NOVO", 9.4)  # bot que nasceu há menos de 1 s é invencível e escapava do LIMPAR
ligar("LIMPAR", TIRO, "LIMPA_DE_NOVO", "StartTimer")
for n in VAGAS:
    ligar("LIMPA_DE_NOVO", "TriggerTime", f"LIMPA_{n}", "DamagePlayer")

mapa = copy.deepcopy(g.mapa)
mapa["name"] = mapa["creatorData"]["name"] = "Quina com Prova"
mapa["creatorData"]["description"] = "Saida pela direita, primeira bala, ver e atirar, e prova com pontos"
mapa["objects"], mapa["deviceEventList"] = b.objetos, list(b.ligacoes.values())


def imagens(pasta):
    pasta = Path(pasta)
    cores = json.load(open(p.RAIZ / "mapa-peek/vistas.json", encoding="utf-8"))["cores"]
    areia = [[x0, x1, y0, y1, 0, alto, [.72, .6, .4]] for _, x0, x1, y0, y1, alto in PLACAS_ERRO]
    botoes = [[x - .2, x, y - .38, y + .38, z - .38, z + .38, [.1, .75, .25] if n in ("PROVA", *p.ACESOS[1:]) else [.85, .08, .08]] for n, x, y, z in b.PLACAS]
    gente = [[round(x, 2), round(y, 2), z, "vermelho"] for _, x, y, z, _ in g.BOTS]
    for nome, vistas, pessoas in (
            ("pv-painel", {"06-prova-painel": [["Botão PROVA ao lado de SAIDA", [-40, 0, 1.65], [L, 0, 6.5], 58]]}, []),
            ("pv-jogo", {"07-prova-placas": [["As placas cor de areia contam a bala perdida", [L - .6, p.SAI, 1.6], [L + 25, .7, 2.2], 44],
                                              ["Por trás: a ponta da sua parede também conta", [L - 5.2, 1.6, 2.6], [L, .3, 1.2], 62]]}, gente)):
        json.dump({"cores": cores, "predios": {}, "pessoas": pessoas, "caixas": p.CHAO + areia + botoes, "imagens": vistas, "olhos": {}},
                  open(pasta / f"{nome}.json", "w", encoding="utf-8"), ensure_ascii=False)


if __name__ == "__main__":
    saida = Path(__file__).with_name("quina-prova.pugc")
    arquivo = g.empacotar(mapa)
    assert g.conferir(arquivo) == mapa
    saida.write_bytes(arquivo)
    print(f"{saida.name}: {len(arquivo)} bytes, {len(b.objetos)} objetos, {len(b.chaves)} dispositivos")
    if len(sys.argv) > 1:
        imagens(sys.argv[1])
