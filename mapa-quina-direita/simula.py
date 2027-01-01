"""Aperta botões e mata bots ao acaso, sem abrir o jogo: python simula.py   (ou: python simula.py prova [semente], para quina-prova.pugc)
Para com erro se houver dois bots, bot no lugar errado, bot que não volta, luz errada ou dispositivo com mais de 100 ações.
Supõe que cada gatilho do jogo faz o que o nome diz."""
import collections, json, random, sys
PROVA = "prova" in sys.argv
if PROVA: import gerar_prova as g
else: import gerar_quina as g
random.seed(next((int(x) for x in sys.argv[1:] if x.isdigit()), 2))
nome = {v: k for k, v in g.b.chaves.items()}
P = {o["userDeviceName"]: json.loads(o["devicePropertyData"]) for o in g.b.objetos if o["deviceIndex"] > 0}
assert set(P) == set(g.b.chaves)
ref = lambda d: nome[d["objectId"], d["deviceIndex"]]
L = {k: [(ref(r["deviceInstanceId"]), r["eventName"]) for r in v["relationEventId"]] for k, v in g.b.ligacoes.items()}
acoes = collections.Counter(k[0] for k, v in L.items() for _ in v)
assert max(acoes.values()) <= 100, acoes.most_common(3)
on = {n: q["activationRoundPhase"] != "None" for n, q in P.items()}
vivos, tim, T, sai = {}, {}, 0, collections.Counter()   # vivos[bot] = [nasceu, lugar]
placar, relogio, aperto = 0, None, -99   # relogio = [andando desde ou None, somado], em décimos
def dispara(n, ev):
    global aperto
    if ev == g.TIRO: aperto = T
    l = L.get((n, ev), [])[:]
    if random.random() < .5: l.sort(key=lambda r: r[1] != "DamagePlayer")   # a ordem no jogo não é garantida
    for d, a in l: agir(d, a)
def agir(d, a):
    global placar, relogio
    if a in ("ActivateDevice", "DeactivateDevice"): on[d] = a[0] == "A"; return
    if not on[d]: return
    if a == "StartTimer": tim[d] = T + round(10 * P[d]["intervalSecond"])
    elif a == "StopTimer": tim.pop(d, None)
    elif a == "Trigger": agir(*random.choice(L[d, "OnTrigger"]))
    elif a == "ActionDummySpawn":
        vivos[d] = [T, "DENTRO"]; assert len(vivos) == 1, ("dois bots", list(vivos)); dispara(d, "TriggerDummySpawn")
    elif a == "DamagePlayer" and d.startswith("LIMPA_"):
        for k in [k for k in vivos if k.endswith(d[-1]) and T - vivos[k][0] >= 10]: morre(k)
    elif a == "ChangePointEvent": placar += P[d]["point"]
    elif a == "ResetPointEvent": placar = 0
    elif a == "ActionStartWatch": assert relogio is None, "cronômetro começou duas vezes"; relogio = [T, 0]
    elif a == "ActionResumeWatch": assert relogio[0] is None; relogio[0] = T
    elif a == "ActionPauseWatch":
        if relogio and relogio[0] is not None: relogio = [None, relogio[1] + T - relogio[0]]
    elif a == "ActionEndWatch": relogio = None
    elif a == "TeleportToTarget" and d.startswith("PV_"):
        assert any(k.endswith("_" + d.split("_")[2]) for k in vivos), "puxou a vaga de um bot morto"
        for k in vivos:
            if k.endswith("_" + d.split("_")[2]): assert "PROVA" in k, k; vivos[k] = [vivos[k][0], "FORA", T]
    elif a == "TeleportToTarget":
        for k in vivos:
            if k.endswith("_" + d.split("_")[1]):
                if "PEEK" not in k: assert T - aperto <= 11, "puxou bot parado"; continue   # sobra do modo anterior, some em 1 s
                onde = d.split("_")[2]; sai[vel] += onde == "FORA" and vivos[k][1] != onde; vivos[k][1] = onde
def morre(k, cabeca=False):
    vivos.pop(k)
    if cabeca and PROVA: dispara("PV_NA_CABECA", "TriggerEvent")
    if on["ABATE"]: dispara("ABATE", "TriggerEvent")
def passa(s):
    global T
    for _ in range(round(10 * s)):
        T += 1
        for d in [d for d, q in tim.items() if q <= T]:
            if d in tim and tim[d] <= T:
                tim.pop(d); on[d] and dispara(d, "TriggerTime")
modo, dist, vel, parou = "SAIDA", 15, 3, False
for i in ("INICIO_1", "INICIO_2"): dispara(i, "TriggerEventOnCondition")
def confere():
    if modo == "PROVA": assert len(vivos) <= 1 and sum(on["VERDE_" + n] for n in g.MODOS_BOT) == 0; return
    assert (len(vivos) == 0) if parou else len(vivos) == 1, ("bots", vivos, modo, dist, parou)
    for k in vivos:
        _, t, n = k.split("_"); assert t == ("PEEK" if modo == "BALA" else "PARADO") and (modo == "VER" or int(n) in g.VIVE[dist]), (k, modo, dist)
    for n in (modo, f"D{dist}", f"V{vel}"): assert on["VERDE_" + n], n
    for gr in g.GRUPOS: assert sum(on["VERDE_" + n] for n in gr) == 1 or "SEM" in gr, gr
    for r in g.b.NIVEIS:  # luz de capa ou colete acesa = bot vestido com aquele nível
        aceso = [k for k in (1, 2, 3) if on[f"VERDE_{r}{k}"]]; assert len(aceso) <= 1
        for n in g.VAGAS: assert on[f"VESTE_{r}_{n}"] == bool(aceso) and all(on[f"DAR_{r}_{k}_{n}"] for k in aceso), (r, n)
    assert sum(on[f"SAIU_{w}"] for w in g.LARGURAS) == 1
passa(4); confere(); vistos = collections.Counter()
for _ in range(1500):
    if random.random() < .5 and vivos:
        k = next(iter(vivos)); vistos[modo, k] += 1
        if T - vivos[k][0] >= 10: morre(k)
    else:
        bt = random.choice(g.NOMES)
        if on[bt]:
            dispara(bt, g.TIRO)
            if bt in g.MODOS_BOT or bt == "PROVA": modo, parou = bt, False
            elif bt in g.DISTS: dist, parou = int(bt[1:]), False
            elif bt == "LIMPAR": parou = True
            elif bt[0] == "V": vel = int(bt[1:])
            if PROVA and bt in (*g.MODOS_BOT, "PROVA", *g.DISTS, "LIMPAR"): assert placar == 0 and relogio is None, "sobrou ponto ou tempo da prova"
            assert on["VERDE_" + bt] if bt != "LIMPAR" else True
    passa(random.choice((.3, 1.1, 2, 5)));
    if random.random() < .5: passa(6); confere()
# tempo de cada velocidade
ritmo = {}
for v in g.b.VELOCIDADES:
    dispara("BALA", g.TIRO); passa(5); vel = v; dispara(f"V{v}", g.TIRO); passa(6); sai.clear(); passa(44); ritmo[v] = round(44 / sai[v], 2)
print("ok | mais ações:", acoes.most_common(2), "| volta medida (s):", ritmo, "| esperada:", {v: q[0] for v, q in g.b.VELOCIDADES.items()})
print("lugares usados:", dict(vistos))

if PROVA:  # provas inteiras, com tempos, cabeças, erros e pisadas sorteados; o placar e o tempo têm de bater com a conta feita à parte
    notas, lugares = [], collections.Counter()
    def prova(perfeita=False, larga=None):
        """Faz uma prova; larga = em que bot ela é abandonada com um tiro em PROVA."""
        certo = soma = 0
        dispara("PROVA", g.TIRO); passa(1.1)
        for i in range(5): dispara("PLACA_QUINA", g.TIRO)   # antes de valer, errar não desconta
        assert placar == 0 and not on["PV_ERROU"]
        for k in range(1, g.TOTAL + 1):
            for _ in range(120):
                passa(.1)
                if any(len(v) == 3 for v in vivos.values()): break
            bot, (nasceu, _, apareceu) = next(iter(vivos.items())); lugares[bot] += 1
            assert apareceu - nasceu >= 11, "apareceu ainda invencível"
            if k == larga: return
            d = 5 if perfeita else random.choice((3, 8, 13, 18, 23, 60))
            for _ in range(0 if perfeita else random.randint(0, 3)): dispara("PLACA_" + random.choice(g.PLACAS_ERRO)[0], g.TIRO); certo -= 1
            if not perfeita and random.random() < .2: dispara(next(f"SAIU_{w}" for w in g.LARGURAS if on[f"SAIU_{w}"]), "OnEnterEvent"); certo -= 3
            cabeca = perfeita or random.random() < .4
            passa(d / 10); morre(bot, cabeca)
            for _ in range(0 if perfeita else 3): dispara("PLACA_" + random.choice(g.PLACAS_ERRO)[0], g.TIRO)   # depois que caiu não desconta
            certo += (5 if d < 10 else 3 if d < 20 else 1) + 2 * cabeca; soma += d
        passa(8)
        assert not vivos and placar == certo and relogio == [None, soma] and not on["VERDE_PROVA"], (placar, certo, relogio, soma)
        dispara("PLACA_QUINA", g.TIRO); assert placar == certo, "contou erro depois do fim"
        notas.append(placar)
    prova(True); assert notas == [70]
    for i in range(300):
        prova(larga=random.choice((None, None, 1, 4, 10)))
        if i % 5 == 0:   # sai da prova para um exercício, no meio ou no fim, e ele tem de funcionar
            modo, parou = random.choice(g.MODOS_BOT), False; dispara(modo, g.TIRO); assert placar == 0; passa(6); confere()
            k = next(iter(vivos)); morre(k); assert placar == 1; passa(4); confere()
    print("prova ok |", len(notas), "inteiras, notas de", min(notas), "a", max(notas), "| lugares:", dict(lugares))
