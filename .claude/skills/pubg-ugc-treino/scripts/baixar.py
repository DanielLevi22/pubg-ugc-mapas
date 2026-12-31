"""Baixa só dados (catálogo, malhas e ícones das peças) para uma pasta temporária. Não executa nada de fora.

python baixar.py PASTA 10439 12073 13001 ...     (sem números: só o catálogo)
Fontes públicas: github.com/PlzDntKilMeh/pugc-editor e github.com/dokerrrrr/pugcthreejs. Apague a pasta no fim.
"""
import io
import json
import os
import sys
import time
import urllib.request
import zipfile

ED = "https://raw.githubusercontent.com/PlzDntKilMeh/pugc-editor/HEAD/"
TJ = "https://raw.githubusercontent.com/dokerrrrr/pugcthreejs/HEAD/"
ZIP = "https://media.githubusercontent.com/media/dokerrrrr/pugcthreejs/HEAD/assets/ugc_meshes_all.zip"


def pega(url, faixa=None):
    cab = {"User-Agent": "python", **({"Range": f"bytes={faixa[0]}-{faixa[1]}"} if faixa else {})}
    for t in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=60)
            return r.read(), r.headers
        except Exception:
            if t == 3:
                raise
            time.sleep(1 + t)


class Remoto(io.RawIOBase):
    """Lê só os pedaços necessários do zip de malhas, que tem centenas de MB."""
    def __init__(self):
        self.n, self.p = int(pega(ZIP, (0, 0))[1]["Content-Range"].split("/")[1]), 0

    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.p

    def seek(self, o, w=0):
        self.p = [o, self.p + o, self.n + o][w]
        return self.p

    def readinto(self, b):
        fim = min(self.n, self.p + len(b))
        if fim <= self.p:
            return 0
        d = pega(ZIP, (self.p, fim - 1))[0]
        b[:len(d)] = d
        self.p += len(d)
        return len(d)


def salva(caminho, url):
    if not os.path.exists(caminho):
        d = pega(url)[0]
        open(caminho, "wb").write(d)


if __name__ == "__main__":
    S, ids = sys.argv[1], sys.argv[2:]
    for d in ("data", "mesh", "icon"):
        os.makedirs(f"{S}/{d}", exist_ok=True)
    for n in ("devices", "enums", "items", "objects", "rules"):
        salva(f"{S}/data/{n}.json", f"{ED}data/catalog/{n}.json")
    salva(f"{S}/data/profile.json", TJ + "catalog/placement_profile.json")
    P = json.load(open(f"{S}/data/profile.json", encoding="utf-8"))["objects"]
    faltam = [k for k in ids if not os.path.exists(f"{S}/mesh/{k}.json")]
    if faltam:
        z = zipfile.ZipFile(io.BufferedReader(Remoto(), 1 << 18))
        tem = set(z.namelist())
        for k in faltam:
            for x in (".bin.gz", ".json"):
                if f"bp-mesh/{k}{x}" in tem:
                    open(f"{S}/mesh/{k}{x}", "wb").write(z.read(f"bp-mesh/{k}{x}"))
                else:
                    print("sem malha", k)
    for k in ids:
        salva(f"{S}/icon/{k}.webp", f"{ED}dump/{P[k]['thumbnail']}")
