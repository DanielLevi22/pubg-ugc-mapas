"""O caminho de cada bot que anda está livre e tem piso? python caminho.py PASTA MAPA.pugc GERADOR.py
Liga os pares de #39 (..._1 e ..._2) e mede, de 20 em 20 cm, o corpo do bot (raio 0,35 m) contra as peças e o piso embaixo."""
from cena import *; from malha import ler
import math
nav={o["userDeviceName"]:p for o,p,_ in disp if o["objectId"]==39}
C=[]
for it in itens:
    a=ler(S+"/mesh",it["k"]);M=it["m"];v=[tuple(M[i]*a[j]+M[4+i]*a[j+1]+M[8+i]*a[j+2]+M[12+i] for i in range(3)) for j in range(0,len(a),3)]
    C.append((it["k"],[(min(p[i] for p in v),max(p[i] for p in v)) for i in range(3)]))
R=.35;ruim=0
for n,a in nav.items():
    if not n.endswith("_1"): continue
    b=nav[n[:-1]+"2"];k=math.ceil(math.dist(a,b)/.2);z=a[2]-.5;bate=set();vao=False
    for i in range(k+1):
        x,y=(a[j]+(b[j]-a[j])*i/k for j in(0,1))
        bate|={q for q,(X,Y,Z) in C if X[0]-R<x<X[1]+R and Y[0]-R<y<Y[1]+R and Z[1]>z+.15 and Z[0]<z+1.8}
        vao|=not any(X[0]<=x<=X[1] and Y[0]<=y<=Y[1] and abs(Z[1]-z)<.12 for q,(X,Y,Z) in C)
    if bate or vao: ruim+=1;print(n,"bate em",bate or "nada","| sem piso" if vao else "",[round(c,1) for c in a],[round(c,1) for c in b])
print(len(nav)//2,"caminhos,",ruim,"com problema")
