"""Textura piscando: faces retas de peças diferentes a menos de 3 cm no mesmo plano. Extras: ids a testar.
Enterradas ou com menos de 0,2 m2 podem ficar."""
from cena import *;from malha import ler,caixa;import math,collections
TOL=.03
RETAS=EXTRAS or ['13001','13002','13004','13005','13010','12016','12017','12042','12059']  # peças de face reta
cx={}
def faces(it,n):
    k=it['k']
    if k not in cx: cx[k]=caixa(ler(S+'/mesh',k))
    b=cx[k];M=it['m'];out=[]
    f=lambda p:[M[0]*p[0]+M[4]*p[1]+M[8]*p[2]+M[12],M[1]*p[0]+M[5]*p[1]+M[9]*p[2]+M[13],M[2]*p[0]+M[6]*p[1]+M[10]*p[2]+M[14]]
    for e in range(3):
        v=[M[e*4+i] for i in range(3)];l=math.hypot(*v);v=[c/l for c in v]
        a=max(range(3),key=lambda i:abs(v[i]))
        if abs(v[a])<.999: continue   # só faces retas (paredes, mesas, pisos)
        for s in(0,1):
            q=[]
            for i in(0,1):
                for j in(0,1):
                    p=[0,0,0];p[e]=b[e][s];o=[x for x in range(3) if x!=e];p[o[0]]=b[o[0]][i];p[o[1]]=b[o[1]][j];q.append(f(p))
            o=[x for x in range(3) if x!=a]
            sinal=(1 if v[a]>0 else -1)*(1 if s else -1)
            out.append((a,sinal,q[0][a],[(min(c[x] for c in q),max(c[x] for c in q)) for x in o],n,k))
    return out
if __name__=='__main__':
    G=collections.defaultdict(list)
    for n,it in enumerate(itens):
        if it['k'] in RETAS:
            for f in faces(it,n): G[f[0],f[1]].append(f)
    R=[]
    for F in G.values():
        F.sort(key=lambda f:f[2])
        for i,f in enumerate(F):
            for h in F[i+1:]:
                if h[2]-f[2]>TOL: break
                w=[min(f[3][x][1],h[3][x][1])-max(f[3][x][0],h[3][x][0]) for x in(0,1)]
                if min(w)>.02 and not(f[1]==-1 and f[0]==2): R.append((w[0]*w[1],'xyz'[f[0]],f[1],round(f[2],3),round(h[2],3),[tuple(round(z,2) for z in (max(f[3][x][0],h[3][x][0]),min(f[3][x][1],h[3][x][1]))) for x in(0,1)],f[4],h[4]))
    R.sort(reverse=True);print('faces brigando',len(R),'area m2',round(sum(r[0] for r in R),1))
    for r in R[:45]: print(round(r[0],2),*r[1:])
