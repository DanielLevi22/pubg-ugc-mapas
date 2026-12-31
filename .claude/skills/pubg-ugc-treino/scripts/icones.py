"""Folha com os ícones oficiais, para escolher peças pela cor real: python icones.py PASTA SAIDA.png ID ID ...
Rode antes: baixar.py PASTA ID ID ..."""
import base64
import json
import os
import subprocess
import sys

from ver import EDGE

S, saida, ks = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3:]
P = json.load(open(S + "/data/profile.json", encoding="utf-8"))["objects"]
h = "".join(
    "<div style='display:inline-block;width:170px;height:186px;font:11px Arial;overflow:hidden;vertical-align:top'>"
    f"<img width=170 height=170 style='background:#556' src='data:image/webp;base64,{base64.b64encode(open(f'{S}/icon/{k}.webp', 'rb').read()).decode()}'>"
    f"<br><b>{k}</b> {P[k]['name'].replace('_ModHouse', '')[-22:]}</div>" for k in ks)
open(S + "/icones.html", "w", encoding="utf-8").write("<body style='margin:0;width:1700px;font-size:0'>" + h)
subprocess.run([EDGE, "--headless", "--hide-scrollbars", f"--user-data-dir={S}/edge_icones", f"--window-size=1700,{186 * -(-len(ks) // 10)}",
                "--screenshot=" + saida, "file:///" + (S + "/icones.html").replace("\\", "/")], capture_output=True, timeout=60)
