"""Base das conferências. Todas recebem: PASTA_DE_DADOS MAPA.pugc GERADOR.py [extras]"""
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
S, ARQ, GER = sys.argv[1:4]
EXTRAS = sys.argv[4:]
_argv, sys.argv = sys.argv, [GER]  # o gerador lê o número de rodadas de sys.argv
_e = importlib.util.spec_from_file_location("gerador", GER)
g = importlib.util.module_from_spec(_e)
_e.loader.exec_module(g)
sys.argv = _argv
m = g.conferir(open(ARQ, "rb").read())  # só para arquivos feitos pelos nossos geradores


def mat(o):
    """Matriz da peça nos eixos do gerador (metros, x = eixo das equipes)."""
    t, O = o["spawnTransform"], g.ORIGEM
    q = g.somar_giro((0, 0, -g.R, g.R), [t["rotation"][k] for k in "xyzw"])
    s, p, M = [t["scale3D"][k] for k in "xyz"], t["translation"], []
    for i in range(3):
        v = [0, 0, 0]
        v[i] = s[i]
        M += g.girar(q, v) + [0]
    return M + [(p["y"] - O[1]) / 100, -(p["x"] - O[0]) / 100, (p["z"] - O[2]) / 100, 1]


itens = [{"k": str(o["objectId"]), "m": mat(o), "c": [.7, .66, .58]} for o in m["objects"] if o["deviceIndex"] < 0]
disp = [(o, mat(o)[12:15], json.loads(o["devicePropertyData"])) for o in m["objects"] if o["deviceIndex"] > 0]
