"""Leitura das malhas: devolve lista de triângulos em metros no eixo do jogo (X, Y, Z)."""
import gzip,struct,array,os
def ler(M,k):
    cache=f'{M}/{k}.f32'
    if os.path.exists(cache):
        a=array.array('f');a.frombytes(open(cache,'rb').read());return a
    b=gzip.decompress(open(f'{M}/{k}.bin.gz','rb').read());o=4
    def u():
        nonlocal o
        v=struct.unpack_from('<I',b,o)[0];o+=4;return v
    parts=[]
    for _ in range(u()):
        n=u();a=array.array('f');a.frombytes(b[o:o+12*n]);o+=32*n
        for _ in range(u()): l=struct.unpack_from('<III',b,o)[2];o+=12+l
        parts.append(a)
    out=array.array('f')
    for _ in range(u()):
        i=u();m=struct.unpack_from('<16f',b,o);o+=64;a=parts[i]
        for x,y,z in zip(a[0::3],a[1::3],a[2::3]):
            out.extend((m[0]*x+m[4]*y+m[8]*z+m[12],m[2]*x+m[6]*y+m[10]*z+m[14],m[1]*x+m[5]*y+m[9]*z+m[13]))
    open(cache,'wb').write(out.tobytes());return out
def caixa(a): return [(min(a[i::3]),max(a[i::3])) for i in range(3)]
