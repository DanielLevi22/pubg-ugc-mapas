"""Simula as rodadas 1 a 30: cada equipe tem de nascer só de um lado e trocar a cada rodada."""
from cena import *

nm = {(o["objectId"], o["deviceIndex"]): (o, p, d) for o, p, d in disp}
est = {k: v[2]["activationRoundPhase"] != "None" for k, v in nm.items() if k[0] == 2}
ok = 0
for rod in range(1, 31):
    for e in m["deviceEventList"]:
        k = tuple(e["eventId"]["deviceInstanceId"].values())
        if k[0] == 9 and nm[k][2]["applyRoundScope"] == {"roundConditionScope": "SpecificRound", "specificRound": rod}:
            for r in e["relationEventId"]:
                d = tuple(r["deviceInstanceId"].values())
                if d[0] == 2:
                    est[d] = r["eventName"] == "ActivateDevice"
    s = {(nm[k][2]["applyTarget"]["teamId"], "A" if nm[k][1][0] < 0 else "B") for k, v in est.items() if v}
    ok += s == ({(1, "A"), (2, "B")} if rod % 2 else {(1, "B"), (2, "A")})
print("rodadas com lado certo", ok, "de 30; rodadas do mapa:", m["roundRuleData"]["roundGameCount"])
