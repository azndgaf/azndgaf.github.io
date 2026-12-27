import json,math,re,numpy as np
D=json.load(open('/home/claude/azndgaf.github.io/paulista/data/osm_avenida.json'))
lat0,lon0=-23.5614,-46.6559; k=111320*math.cos(math.radians(lat0))
xy=lambda p:np.array([(p[1]-lon0)*k,(p[0]-lat0)*110574*1.0017])
# predios antigos do osm.js com pontos para casar
old=open('/home/claude/paulista/js/osm.js').read(); old=old[old.index('`')+1:old.rindex('`')]
O=[]
for rec in old.split(';'):
    n,fl,h,pts=rec.strip().split('|'); P=[tuple(map(float,t.split(','))) for t in pts.split()]; O.append((n,h,np.array([(-a,b) for a,b in P])))
def cen(P):
    P=np.array(P); x,y=P[:,0],P[:,1]; x2,y2=np.roll(x,-1),np.roll(y,-1); c=x*y2-x2*y; A=c.sum()/2
    return np.array([((x+x2)*c).sum()/(6*A),((y+y2)*c).sum()/(6*A)]),abs(A)
N=[]
for b in D['predios']:
    G=[xy(p) for p in b['geo'][:-1]]
    if len(G)<3: continue
    try: c,A=cen(G)
    except Exception: continue
    N.append((b,c,A,len(G)))
# casa por numero de vertices e area

# transformacao rigida: escala 1, giro; acha com MASP e a linha da avenida, depois refina casando centros proximos
mv=[x for x in N if x[0]['nome_edificio'] and 'Museu de Arte' in x[0]['nome_edificio']]; mo=[P for n,h,P in O if n.startswith('Museu de Arte')]
PV=[xy(p) for r in D['ruas'] if r['nome']=='Avenida Paulista' for p in r['geo']]; PV=np.array(PV); c0=PV.mean(0); u=np.linalg.svd(PV-c0)[2][0]
best=None; OC=[(cen(P)) for n,h,P in O]; OC=[c for c in OC if c[1]>150]; oc=np.array([c[0] for c in OC]); oa=np.array([c[1] for c in OC])
from scipy.spatial import cKDTree
nc=np.array([x[1] for x in N]); na=np.array([x[2] for x in N])
masp=mv[0][1] if mv else None; print('MASP',len(mv),len(mo))
cmo=cen(mo[0])[0] if mo else np.array([0,32.])
for sg in (1,-1):
  for fl in (1,-1):
    for dg in np.arange(-3,3.01,.25):
      a=math.radians(dg); d=sg*np.array([u[0]*math.cos(a)-u[1]*math.sin(a),u[0]*math.sin(a)+u[1]*math.cos(a)]); n=fl*np.array([-d[1],d[0]])
      A=np.c_[d,n]; q=(nc-masp)@A+cmo; t=cKDTree(q); dist,j=t.query(oc); ok=(dist<6)&(abs(na[j]-oa)/oa<.12)
      if best is None or ok.sum()>best[0]: best=(ok.sum(),A,sg,fl,dg)
print('casados',best[0],'de',len(oc),best[2:])
A=best[1]; t0=cmo-masp@A
for _ in range(6):
    q=nc@A+t0; dist,j=cKDTree(q).query(oc); ok=(dist<4)&(abs(na[j]-oa)/oa<.1); a=nc[j[ok]]; b=oc[ok]; ca,cb=a.mean(0),b.mean(0); U,S,Vt=np.linalg.svd((a-ca).T@(b-cb)); A=U@Vt; t0=cb-ca@A
e=np.linalg.norm(a@A+t0-b,axis=1); print('refinado',ok.sum(),'erro medio',e.mean().round(2),'max',e.max().round(2))
def T(p): return xy(p)@A+t0

import subprocess
Q=json.loads(subprocess.run(['node','--input-type=module','-e',"import('../js/quadras_leste.js').then(m=>console.log(JSON.stringify(m.QUADRAS_LESTE)))"],capture_output=True,text=True,cwd='/home/claude/leste').stdout)
cx=[(300,0),(420,4.5),(571,8.5),(667,10),(826,12.5),(1200,12.5)]
cz=lambda x: float(np.interp(x,[a for a,_ in cx],[b for _,b in cx]))
RUAS=[(401,5.5,1),(433.5,6,-1),(571,7.5,0),(695,7,0),(825,7.5,0),(958,15,0)]
corp=[]
for q in Q:
    for c in (q['corpos'] or [{'x0':q['x0'],'x1':q['x1'],'prof':20}]):
        f=q['frente']+c.get('recuo',0); corp.append((c['x0'],c['x1'],q['lado']*f,q['lado']*(f+c.get('prof',30))))
out=[]; sk={'frente':0,'rua':0,'corpo':0,'peq':0}; dup=set()
for b in D['predios']:
    P=np.array([T(p) for p in b['geo'][:-1]]); x0,x1=P[:,0].min(),P[:,0].max()
    if x1<348 or x0>1085 or x0<340: continue
    m=(x0+x1)/2; P[:,1]-=cz(m); z0,z1=P[:,1].min(),P[:,1].max(); side=1 if z0+z1>0 else -1; near=min(abs(z0),abs(z1)); far=max(abs(z0),abs(z1)); c_,Ar=cen(P)
    if near<21 and x0<975 or z0*z1<0: sk['frente']+=1; continue
    if near>165: continue
    h=b['altura']; h=float(str(h).split()[0].replace(',','.')) if h else None; n=b['andares']; 
    est=0
    if h is None and n and n.replace('.','').isdigit() and float(n)>0: h=float(n)*3.3
    if h is None: h=34 if Ar>500 else 9; est=1
    if h<7 or Ar<80: sk['peq']+=1; continue
    r=math.sqrt(min(1,Ar/((x1-x0)*(z1-z0)))); w=(x1-x0)*r; d=(z1-z0)*r; zc=(z0+z1)/2; a,b2=m-w/2,m+w/2; c0,c1=zc-d/2,zc+d/2
    if any(a<rx+hw-1 and b2>rx-hw+1 and (sd==0 or sd==side) for rx,hw,sd in RUAS): sk['rua']+=1; continue
    ov=max((max(0,min(b2,q[1])-max(a,q[0]))*max(0,min(c1,max(q[2],q[3]))-max(c0,min(q[2],q[3]))) for q in corp),default=0)
    if ov>.12*w*d: sk['corpo']+=1; continue
    ch=(round(m/4),round(zc/4)); 
    if ch in dup: continue
    dup.add(ch); out.append([round(a,1),round(b2,1),round(c0,1),round(c1,1),round(h),est])
out.sort(); print(len(out),sk,'estimados',sum(o[5] for o in out))
s="// Prédios de trás do trecho novo (segunda fileira em diante, até 165 m do eixo): retângulos equivalentes aos contornos do OpenStreetMap (© colaboradores, ODbL), alinhados ao eixo do jogo.\n// [x0, x1, z0, z1, altura em m, 1 = altura estimada (o mapa não traz)]. Gerado por tools/osm_leste.py; provisório: corpo simples, com os mesmos materiais dos prédios da frente.\nexport const FUNDOS_LESTE = "+json.dumps(out,separators=(',',':')).replace('],[','],\n[')+";\n"
open('/home/claude/leste/osm_leste.js','w').write(s); print(len(s))
