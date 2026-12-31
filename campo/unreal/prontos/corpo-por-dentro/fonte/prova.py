import numpy as np,json
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import zoom,gaussian_filter as gf
V=np.load('volume.npz')['V']; J=json.load(open('saida/corpo.json')); T=J['volume']['tecidos']; q=.003; lo=np.array(J['volume']['origem']); C=np.array([J['cor'][t][:3] for t in T])**(1/2.2)
def corte(eixo,i):
    s=V.take(i,axis=eixo); s=s.T if eixo==2 else s; return s[::-1]
def tiro(a,d,E=100):      # anda 1 mm por vez, soma o que cruza
    a=np.array(a,float); d=np.array(d,float); d/=np.linalg.norm(d); L=[]; saiu=False; dentro=False
    for k in range(900):
        w=np.round((a+d*k*.001-lo)/q).astype(int)
        if np.any(w<0) or np.any(w>=V.shape): 
            if dentro: saiu=True
            break
        t=T[V[tuple(w)]]
        if t=='fora':
            if dentro and k*.001>.02 and all(T[V[tuple(np.round((a+d*(k+j)*.001-lo)/q).astype(int))]]=='fora' for j in(5,12)): saiu=True; break
            continue
        dentro=True; E-=J['segura_por_cm'][t]*.1
        if L and L[-1][0]==t: L[-1][1]+=.1
        else: L.append([t,.1])
        if E<=0: break
    return [(t,round(c,1)) for t,c in L if c>.15],saiu,max(0,E)
S=[('peito, lado do coração',(.045,1.27,.150),(0,0,-1)),('barriga',(-.04,1.03,.150),(0,0,-1)),('coxa',(.10,.70,.150),(0,0,-1)),('testa',(.01,1.665,.150),(0,0,-1)),('ombro',(.17,1.37,.150),(0,0,-1)),('lado do tronco',(.3,1.13,-.01),(-1,0,0))]
R=[(n,a,d,*tiro(a,d)) for n,a,d in S]
for r in R: print(r[0],'| saiu' if r[4] else '| ficou','| sobra %.0f |'%r[5],' > '.join(f'{t} {c}' for t,c in r[3]))
def pinta(s): 
    k=3; z=np.repeat(np.repeat(s,k,0),k,1); im=np.zeros((*z.shape,3)); 
    for i in range(len(T)): 
        m=gf((z==i).astype(np.float32),1.3); im+=m[...,None]*C[i]
    return Image.fromarray((np.clip(im*1.08,0,1)*255).astype(np.uint8))
A=pinta(corte(2,int((.022-lo[2])/q))); B=pinta(V[int((.012-lo[0])/q)][::-1]) ; D=pinta(V[:,int((1.27-lo[1])/q)].T[::-1]); E_=pinta(V[:,int((1.03-lo[1])/q)].T[::-1]); print(A.size,B.size,D.size)
W=Image.new('RGB',(A.width+B.width+D.width+40,A.height),(0,0,0)); W.paste(A,(0,0)); W.paste(B,(A.width+10,0)); W.paste(D,(A.width+B.width+30,120)); W.paste(E_,(A.width+B.width+30,520)); W.save('/tmp/a.png'); W.convert('RGB').save('saida/foto-mapa-do-miolo.jpg',quality=88)
# altura de cada peca como fracao entre bacia e pescoco
import trimesh; j=J['juntas']; y0,y1=j['pelvis'][1],j['neck_01'][1]; s=trimesh.load('saida/orgaos.glb'); O={}
for n in s.graph.nodes_geometry: Tm,g=s.graph[n]; v=trimesh.transform_points(s.geometry[g].vertices,Tm); c=(v.min(0)+v.max(0))/2; O[n]=dict(altura_na_coluna=round((c[1]-y0)/(y1-y0),3),lado=round(float(c[0]/abs(j['upperarm_l'][0])),3),frente_m=round(float(c[2]-j['spine_03'][2]),3),tamanho_m=[round(float(x),3) for x in v.max(0)-v.min(0)])
J['orgaos_onde']=O; json.dump(J,open('saida/corpo.json','w'),ensure_ascii=False,indent=1); print(json.dumps(O,ensure_ascii=False)[:700])
