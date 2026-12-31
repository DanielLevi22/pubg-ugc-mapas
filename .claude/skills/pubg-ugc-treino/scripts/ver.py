"""Desenha malhas numa página WebGL e fotografa com o Edge sem janela. Usado por vista.py e icones.py."""
import json,base64,array,subprocess,os
from malha import ler,caixa
EDGE=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
JS=r'''
const cv=document.createElement('canvas');cv.width=Q.w;cv.height=Q.h;const g=cv.getContext('webgl2',{antialias:true,preserveDrawingBuffer:true});
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))document.title=g.getShaderInfoLog(o);return o};
const P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,`#version 300 es
in vec3 p;uniform mat4 V,M;out vec3 w;void main(){vec4 q=M*vec4(p,1.);w=q.xyz;gl_Position=V*q;}`));
g.attachShader(P,sh(g.FRAGMENT_SHADER,`#version 300 es
precision highp float;in vec3 w;uniform vec3 c;uniform float z;uniform vec3 e;out vec4 o;void main(){if(w.z>z)discard;vec3 n=normalize(cross(dFdx(w),dFdy(w)));if(dot(n,e-w)<0.)n=-n;float l=.45+.4*max(0.,dot(n,normalize(vec3(-.4,-.6,.8))))+.15*n.z;o=vec4(c*l,1.);}`));
g.linkProgram(P);g.useProgram(P);const U=n=>g.getUniformLocation(P,n);g.enable(g.DEPTH_TEST);
const B={};for(const k in D){const s=atob(D[k]),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,u,g.STATIC_DRAW);B[k]=[b,u.length/12]}
const S=(a,b)=>a.map((v,i)=>v-b[i]),N=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)},X=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],T=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
for(const q of Q.q){g.viewport(0,0,Q.w,Q.h);g.clearColor(.75,.83,.9,1);g.clear(16640);const f=N(S(q.tgt,q.eye)),r=N(X(q.up||[0,0,1],f)),u=X(f,r),a=Q.w/Q.h,F=q.orto?1/q.orto:1/Math.tan(q.fov*Math.PI/360);
let V;const rx=T(r,q.eye),uy=T(u,q.eye),fz=T(f,q.eye),n=.1,m=600;
if(q.orto)V=[F/a*r[0],F*u[0],f[0]*2/m,0,F/a*r[1],F*u[1],f[1]*2/m,0,F/a*r[2],F*u[2],f[2]*2/m,0,-F/a*rx,-F*uy,-fz*2/m-1,1];
else{const A=(m+n)/(m-n),C=-2*m*n/(m-n);V=[F/a*r[0],F*u[0],A*f[0],f[0],F/a*r[1],F*u[1],A*f[1],f[1],F/a*r[2],F*u[2],A*f[2],f[2],-F/a*rx,-F*uy,-A*fz+C,-fz]}
g.uniformMatrix4fv(U('V'),false,V);g.uniform1f(U('z'),q.corte??1e9);g.uniform3fv(U('e'),q.eye);
for(const i of q.itens){g.bindBuffer(g.ARRAY_BUFFER,B[i.k][0]);g.enableVertexAttribArray(0);g.bindAttribLocation(P,0,'p');g.vertexAttribPointer(g.getAttribLocation(P,'p'),3,g.FLOAT,false,0,0);g.uniformMatrix4fv(U('M'),false,i.m);g.uniform3fv(U('c'),i.c);g.drawArrays(g.TRIANGLES,0,B[i.k][1])}
const d=document.createElement('div');d.style='display:inline-block;position:relative;font:bold 15px Arial;vertical-align:top';const im=new Image();im.src=cv.toDataURL('image/jpeg',.9);const s=document.createElement('span');s.textContent=q.t;s.style='position:absolute;left:4px;top:3px;background:#fffc';d.append(im,s);document.body.append(d)}
'''
def render(M,quadros,w,h,cols,saida,tmp):
    ks={i['k'] for q in quadros for i in q['itens']}
    D={k:base64.b64encode(ler(M,k).tobytes()).decode() for k in ks}
    f=tmp+'/v.html';open(f,'w',encoding='utf-8').write(f"<meta charset=utf-8><body style='margin:0;font-size:0;width:{w*cols}px'><script>const Q={json.dumps(dict(w=w,h=h,q=quadros))},D={json.dumps(D)};{JS}</script>")
    subprocess.run([EDGE,'--headless','--use-angle=swiftshader','--enable-unsafe-swiftshader','--hide-scrollbars','--user-data-dir='+tmp+'/edge2',f'--window-size={w*cols},{h*-(-len(quadros)//cols)}','--virtual-time-budget=20000','--screenshot='+saida,'file:///'+f.replace('\\','/')],capture_output=True,timeout=100)
I=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]
