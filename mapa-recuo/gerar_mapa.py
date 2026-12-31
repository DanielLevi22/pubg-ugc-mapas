"""Gera o mapa de treino de recuo (recuo-v2.pugc).

python gerar_mapa.py          mapa de treino
python gerar_mapa.py --alvos  mostruário com todos os modelos de alvo

Só usa a biblioteca padrão do Python e o programa openssl (vem com o Git).
Medidas em metros: frente = direção do tiro, lado = direita (+) ou esquerda (-).
O tiro aponta para +Y do jogo (sul), para o sol iluminar as paredes dos alvos.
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
PISO = 13001  # bloco nativo: X 0..1000, Y -1000..0, Z 0..20 cm
R = math.sqrt(0.5)
DEITADO, FRENTE, LATERAL = (0, 0, 0, 1), (0, R, 0, R), (R, 0, 0, R)
GIRO_90 = (0, 0, R, R)  # +X vira +Y
MOSTRUARIO = "--alvos" in sys.argv

objetos, ligacoes, chaves = [], {}, {}


def mundo(frente, lado, altura=0.0):
    return [ORIGEM[0] - lado * 100, ORIGEM[1] + frente * 100, ORIGEM[2] + altura * 100]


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


def objeto(oid, indice, pos, rot=DEITADO, escala=(1, 1, 1), nome="", props=None):
    o = {"objectId": oid, "deviceIndex": indice, "userDeviceName": nome,
         "spawnTransform": {"rotation": {k: round(v, 8) for k, v in zip("xyzw", somar_giro(GIRO_90, rot))},
                            "translation": {k: round(v, 3) for k, v in zip("xyz", pos)},
                            "scale3D": dict(zip("xyz", escala))},
         "spawnWeight": 1, "groupId": -1}
    if props is not None:
        o["devicePropertyData"] = json.dumps(props, separators=(",", ":"))
    objetos.append(o)


def bloco(frente, lado, altura, rot, ex, ey):
    """Bloco com o canto mínimo em (frente, lado, altura); ex/ey = escala dos lados de 10 m."""
    cantos = [girar(rot, (x*ex, y*ey, z)) for x in (0, 1000) for y in (-1000, 0) for z in (0, 20)]
    canto = (frente, lado, altura)
    objeto(PISO, -1, mundo(*(canto[i] - min(c[i] for c in cantos) / 100 for i in range(3))), rot, (ex, ey, 1))


def parede(frente, lado_centro, largura, alto, base=0.0):
    bloco(frente, lado_centro - largura / 2, base, FRENTE, alto / 10, largura / 10)


def dispositivo(nome, oid, frente, lado, altura, rot=DEITADO, **props):
    indice = 1 + sum(k[0] == oid for k in chaves.values())
    chaves[nome] = (oid, indice)
    objeto(oid, indice, mundo(frente, lado, altura), rot, nome=nome,
           props={"activationRoundPhase": "DeviceCreation", **props})


def ligar(origem, gatilho, destino, acao):
    ref = lambda n, e: {"deviceInstanceId": dict(zip(("objectId", "deviceIndex"), chaves[n])), "eventName": e}
    ligacoes.setdefault((origem, gatilho), {"eventId": ref(origem, gatilho), "relationEventId": []})[
        "relationEventId"].append(ref(destino, acao))


def alvo(tipo, equipe=1):
    return {"targetType": tipo, "teamId": equipe, "squadMemberId": 1, "targetPlayerTag": ""}


item = lambda i: {"itemId": i, "itemCount": 1}
AC = "Item_Attach_Weapon_"

# ---------------------------------------------------------------- cenário
for i in range(12):
    for j in range(3):
        bloco(-10 + 10*i, -15 + 10*j, -0.2, DEITADO, 1, 1)
    for lado in (-15.2, 15):
        bloco(-10 + 10*i, lado, -0.2, LATERAL, 1, 0.35)
for lado in (-10, 0, 10):
    parede(-10.2, lado, 10, 3.5, -0.2)
    parede(110, lado, 10, 5, -0.2)
RAIAS = () if MOSTRUARIO else ((-10, 25), (-5, 50), (0, 75), (5, 100), (10, 50))
for lado, dist in RAIAS:
    parede(0, lado, 4.2, 1)
    parede(dist + 2, lado, 4.4, 3)
bloco(-6.5, 4.3, 0.7, DEITADO, 0.1, 0.84)  # tampo da mesa, topo a 0,9 m
parede(-6.1, 4.8, 1, 1, -0.2)  # pés da mesa, topo a 0,8 m
parede(-6.1, 12.2, 1, 1, -0.2)

# ---------------------------------------------------------------- dispositivos
dispositivo("SPAWN", 2, -2.5, 0, 1, applyTarget=alvo("AllPlayers"), bBaseSpawner=True, enemyDetectionSize=0)

ARMAS = (
    ("BERYL", "Item_Weapon_BerylM762_C", -10, ("Upper_DotSight_01_C", "Muzzle_Compensator_Large_C",
     "Lower_Foregrip_C", "Magazine_ExtendedQuickDraw_Large_C")),
    ("AUG", "Item_Weapon_AUG_C", -7, ("Upper_DotSight_01_C", "Muzzle_Compensator_Large_C",
     "Lower_Foregrip_C", "Magazine_ExtendedQuickDraw_Large_C")),
    ("MK12", "Item_Weapon_Mk12_C", -4, ("Upper_Scope3x_C", "Muzzle_Compensator_SniperRifle_C",
     "Lower_Foregrip_C", "Magazine_ExtendedQuickDraw_SniperRifle_C")),
    ("DRAGUNOV", "Item_Weapon_Dragunov_C", -1, ("Upper_Scope3x_C", "Muzzle_Compensator_SniperRifle_C",
     "Magazine_ExtendedQuickDraw_SniperRifle_C")),
)
MESAS = "/Game/Assets/World/"
CONTROLE = MESAS + "Tutorial/IndoorRange/Props/Meshes/SM_IndoorRange_Controller_01.SM_IndoorRange_Controller_01"
VASO = MESAS + "Common/Exterior/DihorOtok/Common/SM_DO_Stone_plant_pot_02.SM_DO_Stone_plant_pot_02"
ALVO_TIRO = MESAS + "Baltic/Props/OldProps/Baltic_Range_Target_01.Baltic_Range_Target_01"

for nome, arma, lado, acessorios in ARMAS:
    parede(-6.1, lado, 1, 1)  # pedestal de 1 m
    dispositivo("KIT_" + nome, 12, -8.5, lado, 0.5, recipientType=alvo("ActivatingPlayer"),
                receivePosition="PlayerInventory", inventoryAction="AllClear", fulledBackpackAction="DropItem",
                itemInfo={"backpackId": item("Item_Back_C_02_Lv3_C"),
                          "primaryWeapon1": {"weaponItem": item(arma),
                                             "attachmentIDs": [item(AC + a) for a in acessorios],
                                             "bInfiniteAmmo": True, "bReloadWithoutAnyAmmo": True,
                                             "bReloadedWhenProvide": True}})
    dispositivo("BT_" + nome, 18, -6, lado, 1, allowTarget=alvo("AllPlayers"), interactDuration=0,
                bRestrictWhileInteract=False, meshName=CONTROLE)
parede(-6.1, 3, 1, 1)
dispositivo("BT_BOT", 18, -6, 3, 1, allowTarget=alvo("AllPlayers"), interactDuration=0,
            bRestrictWhileInteract=False, meshName=CONTROLE)
dispositivo("BT_ZERAR", 18, -6, 1.2, 0, allowTarget=alvo("AllPlayers"), interactDuration=0,
            bRestrictWhileInteract=False, meshName=VASO)

MODELOS = [MESAS + m for m in (
    *(f"Baltic/Props/OldProps/Baltic_Range_Target_0{n}.Baltic_Range_Target_0{n}" for n in range(1, 6)),
    "Buildings/Unique/ShootingRange/Range_Target_06.Range_Target_06",
    "Common/Exterior/Range/range_target_02/range_target_02a.range_target_02a",
    "Arcade/Boardwalk/Props/Common/Boardwalk_Ball_01/SM_Boardwalk_Ball_01.SM_Boardwalk_Ball_01",
    "Baltic/Props/OldProps/Baltic_BarrierSand01.Baltic_BarrierSand01")]
if MOSTRUARIO:
    ALVOS = [(f"MODELO_{i + 1}", -12 + 3 * i, 12, m) for i, m in enumerate(MODELOS)]
else:
    ALVOS = [(f"ALVO_{dist}", lado, dist, ALVO_TIRO) for lado, dist in RAIAS[:4]]
for nome, lado, dist, modelo in ALVOS:
    dispositivo(nome, 19, dist, lado, 0, GIRO_90, allowDamageTargetInfo=alvo("AllPlayers"),
                allowDamageTypes=["Damage_Gun"], bTakePointDamage=True, bTakeRadialDamage=False,
                maxDamageAmount=1000000, maxDamageCount=1000000, meshName=modelo)
dispositivo("PONTOS", 1, -8.5, 4, 0.5, applyTarget=alvo("ActivatingParty"), point=1, targetPoint=9999,
            maxPointClamp=9999, minPointClamp=0, condition={"bLimitActivateCount": False, "maxActivateCount": 1})
dispositivo("INICIO", 9, -8.5, 6, 0.5, applyRoundScope={"roundConditionScope": "AllRounds", "specificRound": 1},
            sendRoundEvent={"roundEventCondition": "RoundStart_AfterSpawn", "delayedRoundStartEventSecond": 1})
dispositivo("ABATE", 3, -8.5, 8, 0.5, applyTarget=alvo("AllPlayers"), bSendOnEnemyKilled=True)
dispositivo("VOLTA", 10, -8.5, 10, 0.5, intervalSecond=1, repeatCount=1, bShowWidget=False, bPlayEndSound=False,
            endWarningSoundPlayCount=0, timeFormat="Sec", widgetLoc="Center")
dispositivo("BOT_50", 34, 50, 10, 1, actionOption="Nothing", bMoveAtDeviceTransform=True,
            bTeleportToFirstNavDevice=False, maxSpawnCount=90, stanceOption="Stand", teamId=2)
PUNHOS = ("Foregrip", "HalfGrip", "LightweightForeGrip", "ThumbGrip", "TiltedGrip", "LaserPointer")
for i, p in enumerate(PUNHOS):
    dispositivo("PUNHO_" + p, 11, -6, 5 + 1.4*i, 1, modItemList=[item(f"{AC}Lower_{p}_C")], firstSpawnTime=0,
                respawnTime=1, spawnType="Sequential", bRandomExclusive=False, bVisibleDevice=False,
                bInfiniteAmmo=False, bReloadWithoutAnyAmmo=False, bReloadedWhenProvide=False)

# ---------------------------------------------------------------- ligações
ligar("SPAWN", "TriggerPlayerSpawnInDevice", "KIT_BERYL", "ActionProvideItem")
for nome, *_ in ARMAS:
    ligar("BT_" + nome, "OnFinishInteract", "KIT_" + nome, "ActionProvideItem")
ligar("BT_ZERAR", "OnFinishInteract", "PONTOS", "ResetPointEvent")
for nome, *_ in ALVOS:
    ligar(nome, "OnDamaged", "PONTOS", "ChangePointEvent")
ligar("BT_BOT", "OnFinishInteract", "BOT_50", "ActionDummySpawn")
ligar("INICIO", "TriggerEventOnCondition", "BOT_50", "ActionDummySpawn")
ligar("ABATE", "TriggerEvent", "VOLTA", "StartTimer")
ligar("VOLTA", "TriggerTime", "BOT_50", "ActionDummySpawn")

NOME = "Teste de Alvos" if MOSTRUARIO else "Treino de Recuo"
mapa = {
    "name": NOME, "dataVersion": 3, "buildVersion": VERSAO_JOGO,
    "editFileData": {"createAccountId": "", "createTime": 0, "lastModifierAccountId": "", "lastModifiedTime": 0,
                     "editPlayers": [], "lastHostPlayerData": None},
    "creatorData": {"name": NOME, "description": "Recuo a 25, 50, 75 e 100 m",
                    "mainTagId": "MainTag_None", "subTagIds": [], "versionMajor": 1, "versionMinor": 0,
                    "ownerAccountId": "", "ownerNickName": ""},
    "objects": objetos, "deviceEventList": list(ligacoes.values()),
    "userSelectableData": {"modUserSelectPlayType": "NONE"},
    "roundRuleData": {"roundGameCount": 1, "goalScore": 9999, "timeLimit": 3600, "warmupTime": 5,
                      "roundWarmupTime": 1, "goalRoundCount": 0, "bSaveInventoryWhenRoundEnded": False,
                      "bSaveInventoryWhenDied": False},
    "characterRuleData": {"characterHP": 100},
    "gameRuleData": {"teamDistributionMethod": "Sequential", "teamSize": 2, "squadMinSize": 0, "squadSize": 4,
                     "perTeamRules": [], "teamKillDamageModifier": 0, "enableDBNO": False,
                     "cameraViewBehaviour": "FpsAndTps", "useRespawn": True, "respawnPeriod": 1,
                     "respawnBuffEnabled": False, "respawnInvincibleDuration": 1, "enableLootBox": False,
                     "lootBoxLifeTime": 0, "showKillFeedSquadNumber": True, "useScoreLeaderboard": True},
}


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
    saida = Path(__file__).with_name("teste-alvos.pugc" if MOSTRUARIO else "recuo-v2.pugc")
    arquivo = empacotar(mapa)
    assert conferir(arquivo) == mapa
    saida.write_bytes(arquivo)
    print(f"{saida}: {len(arquivo)} bytes, {len(objetos)} objetos, {len(chaves)} dispositivos, "
          f"{sum(len(r['relationEventId']) for r in ligacoes.values())} ligações")
