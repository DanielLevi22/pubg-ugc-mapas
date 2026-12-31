"""Simula os botões e os bots da estação de treino, sem abrir o jogo: python simula.py GERADOR.py

Aperta botões e mata bots ao acaso, 500 vezes, e para com erro se: dois bots nascem no mesmo lugar, um bot morto não volta,
sobra bot de outro posto, o kit não bate com a luz acesa ou algum dispositivo passa de 100 ações.
Feito para os nomes de mapa-peek/gerar_peek.py (P1_BOT_PEEK_1, P1_TODOS, VERDE_...). Prova só a lógica das ligações: supõe que cada
gatilho do jogo funciona como o nome diz. Inclui dois casos ruins que duplicaram bots no jogo (2026-12-31): a limpeza roda antes de o
detector de morte desligar, e o bot nascido há menos de 1 s é invencível.
"""
import collections
import importlib.util
import json
import random
import sys

sys.dont_write_bytecode = True
e = importlib.util.spec_from_file_location("gerador", sys.argv[1])
g = importlib.util.module_from_spec(e)
e.loader.exec_module(g)
random.seed(1)
nome = {v: k for k, v in g.chaves.items()}
P = {o["userDeviceName"]: json.loads(o["devicePropertyData"]) for o in g.objetos if o["deviceIndex"] > 0}
ref = lambda d: nome[d["objectId"], d["deviceIndex"]]
for n, p in P.items():
    if "_NAV_" in n:
        assert {ref(q["nextPointNavDevice"]) for q in p["cadidateNavPointList"]} == {n[:-1] + ("2" if n[-1] == "1" else "1")}, n
    if "firstNavDevice" in p:
        assert ref(p["firstNavDevice"]) == n.replace("BOT", "NAV") + "_2", n
L = {k: [(ref(r["deviceInstanceId"]), r["eventName"]) for r in v["relationEventId"]] for k, v in g.ligacoes.items()}
acoes = collections.Counter(k[0] for k, v in L.items() for _ in v)
assert max(acoes.values()) <= 100, acoes.most_common(3)
on = {n: p["activationRoundPhase"] != "None" for n, p in P.items()}
vivos, tim, T, pontos = {}, {}, 0, 0  # vivos[bot] = peças de roupa; T em décimos de segundo
nasceu, andar, seguidos = {}, None, {}
MODOS = g.JEITOS + ("VARIADO",) * bool(getattr(g, "VARIA", None))
pontos_usados = collections.defaultdict(set)  # (modo, bot) -> teletransportes de saída usados
lugar, saltos = {}, collections.Counter()
juntos = collections.defaultdict(collections.Counter)  # posto -> quantos bots à mostra ao mesmo tempo, modo PEEK e TODOS
vel, sai, voltas, foras = 3, {}, collections.defaultdict(set), collections.defaultdict(set)  # tempos do vaivém medidos por velocidade


def dispara(n, ev):
    lista = L.get((n, ev), [])
    if random.random() < .5:  # a ordem das ações no jogo não é garantida
        lista = sorted(lista, key=lambda r: r[1] != "DamagePlayer")
    for d, a in lista:
        agir(d, a)


def agir(d, a):
    global pontos, andar
    if a in ("ActivateDevice", "DeactivateDevice"):
        on[d] = a == "ActivateDevice"
        return
    if not on[d]:
        return
    p = P[d]
    if a == "StartTimer":
        tim[d] = T + round(10 * p["intervalSecond"])
    elif a == "StopTimer":
        tim.pop(d, None)
    elif a == "ActionDummySpawn":
        assert d not in vivos, ("dois no mesmo lugar", d)
        vivos[d] = []
        nasceu[d] = T
        lugar[d] = "DENTRO"
        seguidos.pop(d, None)
        sai.clear()
        dispara(d, "TriggerDummySpawn")
    elif a == "Trigger":
        agir(*random.choice(L[d, "OnTrigger"]))
    elif a == "ActionProvideItem" and d.startswith("DAR_C"):
        for b in vivos:
            if P[b]["teamId"] == p["recipientType"]["teamId"]:
                vivos[b].append(d.rsplit("_", 1)[0][4:])
    elif a == "DamagePlayer" and d.startswith("LIMPA"):
        for b in [b for b in vivos if P[b]["teamId"] == p["applyTarget"]["teamId"] and T - nasceu[b] >= 10]:
            del vivos[b]
            morreu(P[b]["teamId"], ("bSendOnDeathByEnemy",))
    elif a == "TeleportToTarget":
        acertou = [b for b in vivos if P[b]["teamId"] == p["teleportTargetInfo"]["teamId"]]
        for b in vivos:
            if b in acertou:
                assert b.replace("BOT_PEEK", "TELE") == d.split("_FORA_")[0].split("_DENTRO_")[0], ("puxou bot de outro posto", b, d)
                saltos["FORA" if "_FORA_" in d else "DENTRO"] += 1
                onde = "FORA" if "_FORA_" in d else "DENTRO"
                if onde != lugar[b]:
                    if onde == "FORA":
                        if (b, vel) in sai:
                            voltas[vel].add(T - sai[b, vel])
                        sai[b, vel] = T
                    elif (b, vel) in sai:
                        foras[vel].add(T - sai[b, vel])
                lugar[b] = onde
                ponto = d.rsplit("_", 1)[1]
                if ponto.isdigit():
                    assert seguidos.get(b) != ponto, ("repetiu o ponto", b, ponto)
                    seguidos[b] = ponto
                if onde == "FORA" and T - max(nasceu.values()) > 12:
                    pontos_usados[modo, b].add(d.split("_FORA_")[1])
        if acertou:
            dispara(d, "TriggerTeleport")
    elif a == "SetSpeedScale":
        andar = P[d]["speedScalePercent"]
    elif a == "ResetPointEvent":
        pontos = 0
    elif a == "ChangePointEvent":
        pontos += 1


def passa(s):
    global T
    for _ in range(10 * s):
        T += 1
        for d in [d for d, q in tim.items() if q <= T]:
            if tim.get(d, T + 1) > T:  # parado por outro no mesmo instante
                continue
            tim.pop(d)
            if on[d]:
                dispara(d, "TriggerTime")
        fora = sorted(int(b.rsplit("_", 1)[1]) for b in vivos if "_BOT_PEEK_" in b and lugar[b] == "FORA")
        if len(vivos) > 1 and all("_BOT_PEEK_" in b for b in vivos) and len({b[:2] for b in vivos}) == 1:
            p = next(iter(vivos))[:2]
            juntos[p][len(fora)] += 1
            for a, b in getattr(g, "VIZINHOS", {}).get(p, ()):
                assert not (a in fora and b in fora), ("vizinhos saíram juntos", p, a, b)


def mata(b):
    del vivos[b]
    morreu(P[b]["teamId"], ("bSendOnEnemyKilled", "bSendOnDeathByEnemy"))


def morreu(eq, avisos):
    for n, p in P.items():
        if on[n] and any(p.get(a) and (a == "bSendOnEnemyKilled" or p["applyTarget"]["teamId"] == eq) for a in avisos):
            dispara(n, "TriggerEvent")


kit, modo, feitos = {"CAPA_2", "COLETE_2"}, "PEEK", collections.Counter()
for i in (1, 2):
    dispara(f"INICIO_{i}", "TriggerEventOnCondition")
    passa(1)
for _ in range(500):
    q = random.choice(list(g.POSTOS))
    if random.random() < .5:
        o = random.choice(["SEM"] + [f"{t}_{k}" for t in ("CAPA", "COLETE") for k in (1, 2, 3)])
        dispara(f"{q}_{o}", "OnDamaged")
        kit = set() if o == "SEM" else {x for x in kit if x[:3] != o[:3]} | {o}
        passa(2)
    if random.random() < .3:
        vel = random.randint(1, max(g.VELOCIDADES))
        sai.clear()
        dispara(f"{random.choice(list(g.POSTOS))}_VEL_{vel}", "OnDamaged")
    assert {n[-1] for n in P if n.startswith("VERDE_") and "_VEL_" in n and on[n]} == {str(vel)}
    luz = {n[9:] for n in P if n.startswith("VERDE_") and on[n] and n[9:] not in ("UM", "TODOS", *MODOS) and "_VEL_" not in n}
    assert luz == (kit or {"SEM"}), (luz, kit)
    if random.random() < .3:  # troca o modo antes, com bots do giro anterior ainda vivos
        modo = random.choice(MODOS)
        dispara(f"{q}_{modo}", "OnDamaged")
        passa(random.randint(0, 5))
    m = random.choice(["UM", "TODOS", "TODOS", "LIMPAR"])
    dispara(f"{q}_{m}", "OnDamaged")
    passa(random.randint(0, 5))
    if random.random() < .3:  # e no meio da função, às vezes antes de os bots nascerem
        modo = random.choice(MODOS)
        dispara(f"{random.choice(list(g.POSTOS))}_{modo}", "OnDamaged")
    passa(6)
    assert {n[9:] for n in P if n.startswith("VERDE_") and on[n] and n[9:] in MODOS} == {modo}
    certo = {"UM": 1, "TODOS": len(g.DOPOSTO[q]), "LIMPAR": 0}[m]
    assert len(vivos) == certo and all(b.startswith(f"{q}_BOT_{modo.replace('VARIADO', 'PEEK')}_") for b in vivos), (m, q, modo, vivos)
    for b, v in vivos.items():
        assert set(v) == kit and len(v) == len(kit), (b, v, kit)
    n = 0
    for _ in range(random.randint(0, 15)):
        if vivos:
            mata(random.choice(list(vivos)))
            n += 1
        passa(random.randint(0, 2))
    assert pontos == n
    assert not getattr(g, "ANDAR", None) or andar == g.ANDAR[vel], (andar, vel)
    passa(6)
    assert len(vivos) == certo, (m, q, len(vivos), certo)
    feitos[m] += 1
for (m, b), usados in pontos_usados.items():  # no PEEK, sempre o mesmo ponto; no VARIADO, só os três do sorteio
    varia = m == "VARIADO" and (b[:2], int(b.rsplit("_", 1)[1])) in g.VARIA
    assert usados == ({"1", "2", "3", "4"} if varia else {"ETIQUETA", "NUMERO"}) or not varia and usados < {"ETIQUETA", "NUMERO"}, (m, b, usados)
print("simulação ok", dict(feitos), "| teletransportes:", dict(saltos), "| mais ações:", acoes.most_common(2))
for p in sorted(juntos):
    print(f"{p}: bots à mostra ao mesmo tempo (quantos: % do tempo):", {k: round(100 * v / sum(juntos[p].values())) for k, v in sorted(juntos[p].items())})
for v in sorted(voltas):  # uma volta curta logo depois do botão é normal: o relógio novo começa do zero
    print(f"velocidade {v}: volta de {min(voltas[v]) / 10} a {max(voltas[v]) / 10} s, fora de {min(foras[v]) / 10} a {max(foras[v]) / 10} s")
