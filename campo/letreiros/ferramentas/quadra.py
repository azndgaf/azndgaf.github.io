"""As 23 lojas da primeira quadra: lê a ficha e o SVG do Marca e escreve tex/quadra/<loja>.json (peças em metros, origem no centro da peça) e dois mapas para a parede atrás de cada placa:
tex/quadra_suja.webp (sombra de encosto, escorrido do parafuso e da borda) e tex/quadra_luz.webp (luz do tubo ou do LED na parede, cor em raiz)."""
import json,os,sys,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from traco import emjson,AQUI; import marca as K, neon as N
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
T=os.path.join(AQUI,'..','tex'); FL=K.fichas(); PLANO={'vinil','vinil_fosco','pintura','papel','giz','acrilico_opaco','lona_luz','caixa_acesa'}; LINHA={'tubo','led'}
hexa=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])**2.2
def poligonos(U): return [g for g in (U.geoms if hasattr(U,'geoms') else [U]) if g.geom_type=='Polygon' and g.area>1.5e-6]
def limpa(U,t): U=unary_union(poligonos(U.buffer(0))) if not U.is_empty else U; return U.simplify(t)
def ralo(l,ang=13,pas=.05):
    """linha de centro com ponto só onde curva"""
    d=np.gradient(l,axis=0); a=np.unwrap(np.arctan2(d[:,1],d[:,0])); o=[0]; 
    for i in range(1,len(l)-1):
        if abs(np.degrees(a[i]-a[o[-1]]))>ang or np.linalg.norm(l[i]-l[o[-1]])>pas: o.append(i)
    return l[o+[len(l)-1]]
sujas=[]; luzes=[]; tot=0
for id_,F in FL.items():
    CA=K.camadas(id_); o=dict(id=id_,frente=F['frente_mm']/1e3,pecas=[])
    for p in F['pecas']:
        og=p['svg']['origem']; tol=.0009 if p['largura_mm']>1800 else .0005 if p['largura_mm']>500 else .0002; cs=[]; geo=[]
        for c in p['camadas']:
            sub=CA[c['id']][0]; m=c['material']
            if m in LINHA:
                d=c['tubo_mm']/1e3; ls=[l for l in K.linhas(sub,og,sig=.004) if len(l)>6]
                if m=='tubo':
                    q,comp=N.tubo(ls,d,fundo=.032,ponta=.05,ang=15); cs.append(dict(i=c['id'],m=m,c=c['cor'],d=d,p=[v for a in q for v in a])); geo.append((c,None,ls))
                else: cs.append(dict(i=c['id'],m=m,c=c['cor'],d=d,l=[[round(float(v),4) for a in ralo(l) for v in a] for l in ls])); geo.append((c,None,ls))
            elif m=='led_ponto': # módulo de 16 linhas: acende o ponto cujo centro cai dentro da letra
                U=K.area(sub,og,.0003).buffer(.0006); w,h=p['largura_mm']/1e3,p['altura_mm']/1e3; pas=h*.90/16; nx=int(w*.96/pas); from shapely import contains_xy
                X,Y=np.meshgrid((np.arange(nx)-(nx-1)/2)*pas,(np.arange(16)-7.5)*pas); k=contains_xy(U,X,Y); cs.append(dict(i=c['id'],m=m,c=c['cor'],o=[round(float(v),4) for a in zip(X[k],Y[k]) for v in a],r=round(pas*.36,4),pas=round(pas,5),nx=nx)); geo.append((c,None,None)); print(id_,p['id'],'pontos',int(k.sum()),'de',nx*16)
            else: U=limpa(K.area(sub,og,tol*.5),tol); geo.append((c,U,None)); cs.append(dict(i=c['id'],m=m,c=c['cor']))
        # tinta sobre tinta: a de cima recorta a de baixo, para as duas ficarem no mesmo plano sem piscar
        for i,(c,U,_) in enumerate(geo):
            if U is None: continue
            if c['material'] in PLANO:
                cima=[V for (d,V,_) in geo[i+1:] if V is not None and d['material'] in PLANO]
                if cima and c['material']!='papel' or (cima and c['material']=='papel' and i>0): U=limpa(U.difference(unary_union(cima).buffer(-.0003)),tol)
            if c['material']=='madeira' and p['tipo']==12:
                q=[V for (d,V,_) in geo[i+1:] if V is not None and d['material']=='chapa']; U=limpa(U.difference(unary_union(q)),tol) if q else U
            cs[i]['g']=emjson(U) if not U.is_empty else []
            if not U.is_empty: cs[i]['b']=[round(v,4) for v in U.bounds]
        e=p['centro_mm']; q=dict(id=p['id'],t=p['tipo'],onde=p['onde'],x=e['x']/1e3,y=e['z']/1e3,w=p['largura_mm']/1e3,h=p['altura_mm']/1e3,f=p['fundo_mm']/1e3,luz=p['luz'],idade=p['idade'],def_=p['defeito'],mont={k:v for k,v in p['montagem'].items() if isinstance(v,list)},cam=cs)
        fora=p['tipo'] in(1,2,3,4,5,7,8) and ('dentro' not in p['onde']) and not any(w in p['onde'] for w in('bandeirola','portão','pendurada','cavalete','lado da porta'))
        if fora:
            S=[U for c,U,_ in geo if U is not None and c['material'] in('chapa','caixa','caixa_acesa','madeira','lona_luz','acrilico')] ; sujas.append((id_,q,unary_union(S) if S else None))
        L=[(c,U,l) for c,U,l in geo if c['material'] in('tubo',) or (p['tipo']==4 and c['material'] in('caixa','caixa_acesa'))]
        if fora and p['luz'] and L: luzes.append((id_,q,L))
        o['pecas'].append(q)
    s=json.dumps(o,separators=(',',':'),ensure_ascii=False); tot+=len(s); open(f'{T}/quadra/{id_}.json','w').write(s)
print('fichas',len(FL),tot//1024,'KB','sujas',len(sujas),'luzes',[(a,q['id']) for a,q,_ in luzes])
class Folha:
    """guarda retângulo por prateleira num quadro de 2048"""
    def __init__(s,W,H,c): s.I=np.zeros((H,W,c),np.float32); s.x=s.y=s.h=0; s.W,s.H=W,H
    def poe(s,a):
        h,w=a.shape[:2]
        if s.x+w>s.W: s.x=0; s.y+=s.h; s.h=0
        assert s.y+h<=s.H,'folha cheia'; s.I[s.y:s.y+h,s.x:s.x+w]=a; r=[s.x/s.W,1-(s.y+h)/s.H,(s.x+w)/s.W,1-s.y/s.H]; s.x+=w; s.h=max(s.h,h); return r
def mascara(U,x0,y1,px,w,h):
    I=np.zeros((h,w),np.uint8)
    for g in poligonos(U):
        f=lambda c:np.round(np.array([[(x-x0)*px,(y1-y)*px] for x,y in c.coords])*16).astype(np.int32); cv2.fillPoly(I,[f(g.exterior)],255,cv2.LINE_AA,4)
        for i in g.interiors: cv2.fillPoly(I,[f(i)],0,cv2.LINE_AA,4)
    return I.astype(np.float32)/255
R=np.random.default_rng(4); A=Folha(2048,2048,1); B=Folha(1536,1024,3); idx={}
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),max(.3,s))
for id_,q,U in sorted(sujas,key=lambda a:-a[1]['h']):
    px=150; m=.12; baixo=.62; x0,x1,y0,y1=-q['w']/2-m,q['w']/2+m,-q['h']/2-baixo,q['h']/2+m; w,h=int((x1-x0)*px),int((y1-y0)*px); I=np.zeros((h,w),np.float32); k=.35+.65*q['idade']
    if U is not None:
        L=mascara(U,x0,y1,px,w,h); d=max(.012,q['f']*.6); I=np.clip(.55*bl(L,d*px*.6)+.40*bl(np.roll(L,int(d*px),0),d*px*1.3),0,1)*.62
        base=[(px_,y0_) for g in poligonos(U) for px_,y0_ in [(R.uniform(g.bounds[0],g.bounds[2]),g.bounds[1]) for _ in range(max(1,int((g.bounds[2]-g.bounds[0])/.045)))]]
        for X,Y in base+[(a/1e3,b/1e3) for a,b in q['mont'].get('parafusos',[])+q['mont'].get('pinos',[])]:
            n=int(R.uniform(.05,.42)*k*px*(1+(R.random()<.1))); f=R.uniform(.12,.55)*k; g=R.uniform(.004,.011)*px; cx=(X-x0)*px; yy=int((y1-Y)*px); xs=np.arange(max(0,int(cx-20)),min(w,int(cx+20)))
            for i in range(n):
                if 0<=yy+i<h: I[yy+i,xs]=np.maximum(I[yy+i,xs],f*np.exp(-((xs-cx-np.sin(i*.09+X*9)*.9)/(g*(1+.5*i/n)))**2)*(1-i/n)**.8)
    bd=6; I[:bd]*=np.linspace(0,1,bd)[:,None]; I[-bd:]*=np.linspace(1,0,bd)[:,None]; I[:,:bd]*=np.linspace(0,1,bd); I[:,-bd:]*=np.linspace(1,0,bd)
    idx.setdefault(id_+'/'+q['id'],{})['suja']=dict(uv=A.poe(I[...,None]),r=[x0,y0,x1,y1])
for id_,q,L in luzes:
    px=170; m=.42; x0,x1,y0,y1=-q['w']/2-m,q['w']/2+m,-q['h']/2-m,q['h']/2+m; w,h=int((x1-x0)*px),int((y1-y0)*px); I=np.zeros((h,w,3),np.float32); d=.030 if q['t']==4 else .050; r=int(m*px); yy,xx=np.mgrid[-r:r+1,-r:r+1]/px; ker=(d*d/(xx**2+yy**2+d*d)**2/px).astype(np.float32)
    for c,U,ls in L:
        M=np.zeros((h,w),np.uint8); f=lambda a:np.round(np.c_[(a[:,0]-x0)*px,(y1-a[:,1])*px]*16).astype(np.int32)
        if ls is not None: [cv2.polylines(M,[f(l)],False,255,1,cv2.LINE_AA,4) for l in ls]
        elif c['material']=='caixa' and not (q['luz'].get('tipo')=='halo'): continue
        else:
            for g in poligonos(U): [cv2.polylines(M,[f(np.array(a.coords))],True,255,1,cv2.LINE_AA,4) for a in [g.exterior,*g.interiors]]
        cor=hexa(q['luz']['cor'] if q['t']==4 else c['cor']); E=cv2.filter2D(M.astype(np.float32)/255,-1,ker,borderType=cv2.BORDER_CONSTANT); I+=E[...,None]*cor*(.35 if c['material']=='caixa_acesa' else 1)
    b=np.minimum(np.minimum(np.arange(w),np.arange(w)[::-1])[None],np.minimum(np.arange(h),np.arange(h)[::-1])[:,None])/px; I*=np.clip(b/.30,0,1)[...,None]**1.5; I=np.maximum(I,0); pico=float(I.max()); idx.setdefault(id_+'/'+q['id'],{})['luz']=dict(uv=B.poe(np.sqrt(I/pico)),r=[x0,y0,x1,y1],pico=round(pico,3))
cv2.imwrite(T+'/quadra_suja.webp',(np.repeat(A.I,3,2)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]); cv2.imwrite(T+'/quadra_luz.webp',(B.I[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88]); json.dump(idx,open(T+'/quadra/_parede.json','w'),separators=(',',':')); print('folhas até',A.y+A.h,B.y+B.h,{k:os.path.getsize(T+'/'+k)//1024 for k in('quadra_suja.webp','quadra_luz.webp')})
