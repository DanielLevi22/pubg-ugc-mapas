"""De cada posto de treino, quais bots se veem escondido e saindo, e se algum nasce encostado em peça.

python esconde.py PASTA MAPA.pugc GERADOR.py VISTAS.json
O gerador precisa da lista BOTS = [(posto, x, y)] ou [(posto, x, y, z, (dx, dy))]; o JSON, de "olhos": {posto: [[situação, x, y, z]]}. Diz quanto do corpo aparece.
"""
from cena import *; from malha import ler
T=[]
for it in itens:
    if it['k'] in ('16058','16061','13005'): continue
    a=ler(S+'/mesh',it['k']);M=it['m'];v=[tuple(M[i]*a[j]+M[4+i]*a[j+1]+M[8+i]*a[j+2]+M[12+i] for i in range(3)) for j in range(0,len(a),3)]
    cx=[(min(p[i] for p in v),max(p[i] for p in v)) for i in range(3)]
    T.append((cx,[v[i:i+3] for i in range(0,len(v),3)]))
X=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
D=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
B=lambda a,b:(a[0]-b[0],a[1]-b[1],a[2]-b[2])
def livre(o,al):
    d=B(al,o)
    for cx,tr in T:
        t0,t1=0,1
        for i in range(3):
            if abs(d[i])<1e-9:
                if not cx[i][0]<=o[i]<=cx[i][1]: t1=-1
            else:
                p,q=sorted(((cx[i][0]-o[i])/d[i],(cx[i][1]-o[i])/d[i]));t0=max(t0,p);t1=min(t1,q)
        if t0>t1: continue
        for A,Q,C_ in tr:
            e1,e2=B(Q,A),B(C_,A);h=X(d,e2);a=D(e1,h)
            if abs(a)<1e-9: continue
            w=B(o,A);u=D(w,h)/a
            if not 0<=u<=1: continue
            q=X(w,e1);r=D(d,q)/a
            if r>=0 and u+r<=1 and 1e-4<D(e2,q)/a<.9999: return False
    return True
B5=[(*b,0,None)[:5] if len(b)==3 else b for b in g.BOTS]  # (posto, x, y[, z do piso, (dx, dy) até o esconderijo])
olhos=json.load(open(EXTRAS[0],encoding="utf-8"))["olhos"]
CORPO=[(l,z) for z in (.25,.6,.95,1.25) for l in (-.2,0,.2)]+[(l,1.45) for l in (-.2,0,.2)]+[(0,1.62),(0,1.75)]
for p,l in olhos.items():
    for n,*o in l:
        print(p,n,'| % do corpo à vista, por bot (à mostra/recolhido):',' '.join('/'.join(str(round(100*sum(livre(o,(x+u,y+v+a,b+z)) for a,z in CORPO)/len(CORPO))) for u,v in ([(0,0),d] if d else [(0,0)])) for q,x,y,b,d in B5 if q==p))
for p,l in olhos.items():  # gerador com MODOS: no modo ANDANDO, o maior pedaço visto em 5 pontos do caminho
    for n,*o in l:
        if hasattr(g,'MODOS') and 'escondido' in n:
            print(p,n,'| andando, máximo à vista:',[max(round(100*sum(livre(o,(u[0]+(w[0]-u[0])*k/4,u[1]+(w[1]-u[1])*k/4+a,u[2]+z)) for a,z in CORPO)/len(CORPO)) for k in range(5)) for b,m_ in zip(g.BOTS,g.MODOS) if b[0]==p for u,w in [m_['ANDANDO']]])
for p,l in olhos.items():  # modo PEEK: as duas pontas do vaivém (dentro/fora); na cobertura baixa as duas devem mostrar pouco
    for n,*o in l:
        if hasattr(g,'MODOS') and 'escondido' not in n:
            print(p,n,'| vaivém, dentro/fora:',' '.join('/'.join(str(round(100*sum(livre(o,(u[0],u[1]+a,u[2]+z)) for a,z in CORPO)/len(CORPO))) for u in m_['PEEK']) for b,m_ in zip(g.BOTS,g.MODOS) if b[0]==p))
for (p,n),(_,passos) in getattr(g,'VARIA',{}).items():  # modo VARIADO: cada ponto do sorteio, visto de cada posição de saída
    b=[b for b in g.BOTS if b[0]==p][n-1]
    print(p,n,'| variado:',{d:[round(100*sum(livre(o,(b[1],b[2]+d+a,b[3]+z)) for a,z in CORPO)/len(CORPO)) for m,*o in olhos[p] if 'scondido' not in m and 'agachado' not in m] for d in passos})
for q,x,y,pz in [(q,x+u,y+v,b) for q,x,y,b,d in B5 for u,v in ([(0,0),d] if d else [(0,0)])]:
    r=.35;b=sum(1 for cx,tr in T for t in tr if min(p[0] for p in t)<x+r and max(p[0] for p in t)>x-r and min(p[1] for p in t)<y+r and max(p[1] for p in t)>y-r and max(p[2] for p in t)>pz+.1 and min(p[2] for p in t)<pz+1.8)
    if b: print('ENCOSTA',q,x,y,b)
print('fim')
