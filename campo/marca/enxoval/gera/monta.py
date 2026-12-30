# junta as faces em folhas de textura, faz as malhas e escreve glTF no formato da Quitanda. metros, Y para cima, frente para +Z
import sys,os,json,math,glob
import numpy as np
from PIL import Image,ImageFilter
import importlib
PPM=6.0
class Folha:
    def __init__(s,nome,lado,ppm): s.nome,s.L,s.ppm=nome,lado,ppm;s.itens=[];s.pos={}
    def poe(s,id,src,rug=.4,metal=0.,ppm=None): # src: arquivo ou cor hex
        im=Image.open(src).convert('RGB') if os.path.exists(src) else Image.new('RGB',(40,40),src)
        if os.path.exists(src):
            k=(ppm or s.ppm)/6.0
            if abs(k-1)>.01: im=im.resize((max(4,round(im.width*k)),max(4,round(im.height*k))),Image.LANCZOS)
        s.itens.append((id,im,rug,metal))
    def fecha(s,pasta,pre):
        L=s.L;M=4;cor=Image.new('RGB',(L,L),'#808080');rg=np.full((L,L),.5,np.float32);mt=np.zeros((L,L),np.float32);it=sorted(s.itens,key=lambda i:-i[1].height)
        # prateleira com reaproveitamento (skyline)
        sky=[(0,0,L)]
        def cabe(w,h):
            best=None
            for i,(x,y,ww) in enumerate(sky):
                if x+w>L: continue
                Y=y;r=w;j=i
                while r>0 and j<len(sky): Y=max(Y,sky[j][1]);r-=sky[j][2];j+=1
                if r<=0 and Y+h<=L and (best is None or (Y+h,x)<(best[0],best[1])): best=(Y+h,x,Y)
            return best
        for id,im,ru,me in it:
            w,h=im.width+2*M,im.height+2*M;b=cabe(w,h)
            if not b: raise SystemExit(f'{s.nome}: não coube {id}')
            _,x,y=b;n=[]
            for (a,yy,ww) in sky:
                if a+ww<=x or a>=x+w: n.append((a,yy,ww));continue
                if a<x: n.append((a,yy,x-a))
                if a+ww>x+w: n.append((x+w,yy,a+ww-x-w))
            n.append((x,y+h,w));sky=sorted(n)
            big=Image.new('RGB',(w,h));big.paste(im.resize((w,h),Image.NEAREST),(0,0));ar=np.pad(np.asarray(im),((M,M),(M,M),(0,0)),'edge');cor.paste(Image.fromarray(ar),(x,y));rg[y:y+h,x:x+w]=ru;mt[y:y+h,x:x+w]=me;s.pos[id]=((x+M)/L,(y+M)/L,im.width/L,im.height/L)
        print(s.nome,L,'cheia até',max(q[1] for q in sky)/L)
        r=np.random.default_rng(4);lo=Image.fromarray((r.random((L//32,L//32))*255).astype(np.uint8)).resize((L//2,L//2),Image.BICUBIC);rm=np.asarray(lo.resize((L,L))).astype(np.float32)/255-.5;fi=r.normal(0,1,(L,L)).astype(np.float32)
        orm=np.stack([np.ones((L,L)),np.clip(rg+rm*.12+fi*.012,.05,1),mt],-1);h=np.asarray(Image.fromarray(((fi*.12+.5).clip(0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)/255;gx=np.roll(h,1,1)-np.roll(h,-1,1);gy=np.roll(h,-1,0)-np.roll(h,1,0);n=np.stack([gx*.55,gy*.55,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
        # cor: um nada de grão, para não ser chapa de computador
        c=np.asarray(cor).astype(np.float32);c=c*(1+rm[...,None]*.035)+fi[...,None]*.9;Image.fromarray(c.clip(0,255).astype(np.uint8)).save(f'{pasta}/{pre}_{s.nome}_cor.jpg',quality=93,subsampling=0);Image.fromarray((orm*255).clip(0,255).astype(np.uint8)).resize((L//2,L//2),Image.LANCZOS).save(f'{pasta}/{pre}_{s.nome}_orm.jpg',quality=90);Image.fromarray(((n*.5+.5)*255).astype(np.uint8)).resize((L//2,L//2),Image.LANCZOS).save(f'{pasta}/{pre}_{s.nome}_normal.jpg',quality=92)
class Malha:
    def __init__(s): s.v=[];s.uv=[];s.t={}
    def grade(s,P,UV,mat,vira=False):
        """P: (n,m,3), UV: (n,m,2)"""
        n,m=P.shape[:2];b=sum(len(x) for x in s.v);s.v.append(P.reshape(-1,3));s.uv.append(UV.reshape(-1,2));I=np.arange(n*m).reshape(n,m)+b;a,b_,c,d=I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1];q=np.concatenate([np.stack([a,b_,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]);s.t.setdefault(mat,[]).append(q[:,::-1] if vira else q)
    def fim(s):
        v=np.concatenate(s.v).astype(np.float64);uv=np.concatenate(s.uv);n=np.zeros_like(v);k=np.round(v*1e6).astype(np.int64);_,ix=np.unique(k,axis=0,return_inverse=True);ix=ix.reshape(-1);N=np.zeros((ix.max()+1,3))
        for t in s.t.values():
            for q in t:
                f=np.cross(v[q[:,1]]-v[q[:,0]],v[q[:,2]]-v[q[:,0]])
                for j in range(3): np.add.at(N,ix[q[:,j]],f)
        n=N[ix];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;return v,n,uv,{m:np.concatenate(t) for m,t in s.t.items()}
def luv(r,u,v): x,y,w,h=r;return np.stack([x+u*w,y+v*h],-1)
def eixo(L,r,k=5,meio=3): # pontos que apertam na quina
    a=r*(1-np.cos(np.linspace(0,math.pi/2,k)));return np.unique(np.round(np.concatenate([a,np.linspace(r,L-r,meio+2)[1:-1],L-a[::-1]]),6))
def caixa(W,H,D,R,mat,r=.7,barriga=.35):
    """R: retângulo de cada face. quina redonda de papel cartão e a barriga de quem foi apertada"""
    m=Malha();S=np.array([W,H,D]);bo=dict(frente=((0,1,0,0),2,1),verso=((0,-1,0,0),2,-1),esq=(None,0,-1),dir=(None,0,1),topo=(None,1,1),base=(None,1,-1))
    def ponto(p):
        q=np.clip(p,-S/2+r,S/2-r);d=p-q;l=np.linalg.norm(d,axis=-1,keepdims=True);o=np.where(l>1e-9,q+d/np.maximum(l,1e-9)*np.minimum(l,r),p);return o
    for f,(a,b,cf) in dict(frente=(W,H,lambda x,y:(x-W/2,H/2-y,np.full_like(x,D/2))),verso=(W,H,lambda x,y:(W/2-x,H/2-y,np.full_like(x,-D/2))),esq=(D,H,lambda x,y:(np.full_like(x,-W/2),H/2-y,x-D/2)),dir=(D,H,lambda x,y:(np.full_like(x,W/2),H/2-y,D/2-x)),topo=(W,D,lambda x,y:(x-W/2,np.full_like(x,H/2),y-D/2)),base=(W,D,lambda x,y:(x-W/2,np.full_like(x,-H/2),D/2-y))).items():
        X,Y=np.meshgrid(eixo(a,r),eixo(b,r));P=np.stack(cf(X,Y),-1);P=ponto(P)
        if f in('frente','verso'): g=np.sin(np.pi*np.clip(X/a,0,1))*np.sin(np.pi*np.clip(Y/b,0,1));P[...,2]+=g*barriga*(1 if f=='frente' else -1)
        m.grade(P,luv(R[f],X/a,Y/b),mat,True)
    return m
def torno(perf,R,seg=72,fn=None):
    """perf: trechos (ret, material, [(r,y)...], rótulo?). fn(ângulo,y,r,trecho) devolve r"""
    m=Malha();A=np.linspace(0,2*math.pi,seg+1)
    for k,(ret,mat,pts,rot) in enumerate(perf):
        p=np.array(pts,float);y0,y1=p[:,1].max(),p[:,1].min();a,i=np.meshgrid(A,np.arange(len(p)));r=p[i,0];y=p[i,1]
        if fn: r=fn(a,y,r,k)
        P=np.stack([-r*np.sin(a),y,-r*np.cos(a)],-1) # começa atrás; a frente cai no meio do rótulo
        UV=luv(R[ret],a/(2*math.pi),(y0-y)/(y0-y1)) if rot else luv(R[ret],np.full_like(a,.5),np.full_like(a,.5));m.grade(P,UV,mat,(p[-1,1]>p[0,1]) if abs(p[-1,1]-p[0,1])>1e-6 else (p[-1,0]>p[0,0])==(k==0))
    return m
def curva(p0,p1,n=8,k=1.): # quarto de elipse de p0 (corpo) a p1 (gargalo)
    t=np.linspace(0,math.pi/2,n);return [(p1[0]+(p0[0]-p1[0])*math.cos(q)**k,p0[1]+(p1[1]-p0[1])*math.sin(q)) for q in t]
def tampa_(rc,y0,y1,R='tampa',mat='papel',r=.8): return [(R,mat,[(rc,y0),(rc,y1-r)]+curva((rc,y1-r),(rc-r,y1),5)+[(rc-r-.01,y1),(0.01,y1)],0)]
def frisa(k0,n,a_): return lambda a,y,r,k:r*(1+a_*np.cos(a*n)*(r>2)) if k in k0 else r
def redondo(p,R):
    d,h=p['med'];r=d/2;f=p['forma'];L='rotulo';M='papel'
    if f=='tubo': hh=h*.86;return torno([('corpo',M,[(.01,0),(r-1,0)]+[(r-1+math.sin(q),1-math.cos(q)) for q in np.linspace(0,1.57,4)],0),(L,M,[(r,1),(r,hh)],1),('tampa',M,[(r,hh),(r+.9,hh),(r+.9,h-1.2)]+curva((r+.9,h-1.2),(r-.3,h),5)+[(.01,h)],0)],R)
    if f=='pote': b,t=h*.05,h*.76;return torno([('corpo',M,[(.01,0),(r-2,0)]+[(r-2+2*math.sin(q),2-2*math.cos(q)) for q in np.linspace(0,1.57,5)]+[(r,b)],0),(L,M,[(r+.12,b),(r+.12,b+h*.70)],1),('corpo',M,[(r,b+h*.70)]+curva((r,b+h*.70),(r*.86,t+1.5),5)+[(r*.86,t+3)],0)]+tampa_(r*.95,t+3,h),R,90,frisa([3],60,.010))
    if f=='aerosol': b=h*.04;t=b+h*.74;return torno([('metal','metal',[(.01,1.5),(r-3,1.5),(r-1.5,0),(r+.4,.8),(r,b)],0),(L,'metal',[(r,b),(r,t)],1),('metal','metal',curva((r,t),(r*.62,t+h*.055),7)+[(r*.60,t+h*.06)],0)]+tampa_(r*.80,t+h*.045,h),R)
    if f in('frasco','garrafa','isotonico'):
        lb,lh=dict(frasco=(.07,.52),garrafa=(.12,.50),isotonico=(.17,.46))[f];b,t=h*lb,h*(lb+lh);gar=dict(frasco=.30,garrafa=.26,isotonico=.29)[f]*d;hc=h*dict(frasco=.16,garrafa=.13,isotonico=.12)[f];cm='vidro' if p.get('vidro') else ('liquido' if f=='isotonico' else M);om=h-hc-h*.02
        fn=None;seg=72;of=0
        corpo=[('corpo',cm,[(.01,1.2),(r*.72,1.2),(r-2.4,0)]+[(r-2.4+2.4*math.sin(q),2.4-2.4*math.cos(q)) for q in np.linspace(0,1.57,5)]+([(r,b*.45),(r*.955,b*.62),(r*.955,b*.78),(r,b)] if f=='isotonico' else [(r,b)]),0),(L,M,[(r+.14,b),(r+.14,t)],1),('corpo',cm,[(r,t),(r,t+h*.02)]+curva((r,t+h*.02),(gar,om-h*.02),12,.8)+[(gar,om)],0)]
        return torno(corpo+tampa_(gar+1.6,om,h),R,seg,frisa([3],48,.014))
    if f=='bisnaga':
        # em pé na tampa: o corpo vai de redondo a uma prensa reta
        m=torno(tampa_(r*.86,0.01,h*.13)[:1],R);m=Malha();T=torno([('tampa',M,[(.01,0),(r*.84,0),(r*.86,.8),(r*.86,h*.13)],0)],R,72,frisa([0],54,.012));m.v,m.uv,m.t=T.v,T.uv,T.t
        A=np.linspace(0,2*math.pi,73);Y=np.concatenate([np.linspace(h*.13,h*.16,4),np.linspace(h*.16,h*.955,18)[1:],[h*.962,h*1.0]]);a,y=np.meshgrid(A,Y);k=np.clip((y-h*.16)/(h*.80),0,1);k=k*k*(3-2*k)*.3+k*.7;rx=r*(1+k*(math.pi/2-1)*.93);rz=r*(1-k)+.35;ini=np.clip((y-h*.13)/(h*.03),0,1);rx=rx*(.86+.14*np.sin(ini*1.57));rz=rz*(.86+.14*np.sin(ini*1.57));sx=np.sin(a);X=-np.sign(sx)*np.abs(sx)**(1-k*.0)*rx;Zz=-np.cos(a)*rz;ta=np.clip(np.arcsin(np.clip(np.sin(a),-1,1))/(math.pi/2),-1,1);X=-(np.sin(a)*(1-k)+ta*k)*rx
        P=np.stack([X,y,Zz],-1);hl=h*.80;v=np.clip((h*.965-y)/hl,0,1);m.grade(P,luv(R[L],a/(2*math.pi),v),M,True);return m
    if f=='rolo': return torno([('miolo',M,[(.01,.5),(r*.20,.5),(r*.22,3),(r*.9,2)]+[(r*.9+r*.1*math.sin(q),6-4*math.cos(q)) for q in np.linspace(0,1.57,5)],0),(L,'plastico',[(r,6),(r+.6,h*.5),(r,h-6)],1),('miolo',M,[(r*.9+r*.1*math.cos(q),h-6+4*math.sin(q)) for q in np.linspace(0,1.57,5)]+[(r*.22,h-3),(r*.2,h-.5),(.01,h-.5)],0)],R,72,lambda a,y,r,k:r*(1+.006*np.sin(a*9+y*.09)+.004*np.sin(a*23+1)) if k==1 else r)
def sache(W,H,R):
    m=Malha();x=np.linspace(0,1,25);y=np.linspace(0,1,33);X,Y=np.meshgrid(x,y);e=np.clip(np.minimum(np.minimum(X*W,(1-X)*W)/7-.55,np.minimum(Y*H,(1-Y)*H)/9-.7),0,1);z=3.1*np.sin(e*1.57)**.8+.15*np.sin(X*31+Y*9)*np.sin(Y*23)*(e>0)
    m.grade(np.stack([(X-.5)*W,H-Y*H,z+.12],-1),luv(R['frente'],X,Y),'plastico',True);m.grade(np.stack([(.5-X)*W,H-Y*H,-z[:, ::-1]-.12],-1),luv(R['verso'],X,Y),'plastico',True);return m
def placa(W,H,E,ret,mat='papel',lado='lado'):
    R={'frente':ret[0],'verso':ret[1],**{k:ret[1] for k in('esq','dir','topo','base')}};return caixa(W,H,E,R,mat,min(.4,E*.45),0)
class GL:
    """escreve glTF com .bin do lado e imagem de fora"""
    def __init__(s,mats): s.b=bytearray();s.j=dict(asset=dict(version='2.0',generator='Marca, enxoval'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987)]);s.im={};s.mi={};s.mats=mats
    def tex(s,f):
        if f not in s.im: s.j['images'].append(dict(uri=f));s.j['textures'].append(dict(source=len(s.j['images'])-1,sampler=0));s.im[f]=len(s.j['textures'])-1
        return s.im[f]
    def mat(s,n):
        if n not in s.mi:
            d=s.mats[n];q=dict(name='M_'+n,doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=1,roughnessFactor=1));T=d.get('tex')
            if T: q['pbrMetallicRoughness'].update(baseColorTexture=dict(index=s.tex(T+'_cor.jpg')),metallicRoughnessTexture=dict(index=s.tex(T+'_orm.jpg')));q['occlusionTexture']=dict(index=s.tex(T+'_orm.jpg'));q['normalTexture']=dict(index=s.tex(T+'_normal.jpg'),scale=d.get('rel',1))
            q['pbrMetallicRoughness'].update(d.get('pbr',{}));q.update(d.get('mais',{}));s.j['materials'].append(q);s.mi[n]=len(s.j['materials'])-1
            ex=[k for k in q.get('extensions',{})]
            if ex: s.j['extensionsUsed']=sorted(set(s.j.get('extensionsUsed',[])+ex))
        return s.mi[n]
    def ac(s,a,tp,alvo):
        while len(s.b)%4: s.b.append(0)
        ct={'f':5126,'u':5125}[a.dtype.kind];s.j['bufferViews'].append(dict(buffer=0,byteOffset=len(s.b),byteLength=a.nbytes,target=alvo));s.b+=a.tobytes();d=dict(bufferView=len(s.j['bufferViews'])-1,componentType=ct,count=len(a) if a.ndim>1 else a.size,type=tp)
        if tp=='VEC3': d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        s.j['accessors'].append(d);return len(s.j['accessors'])-1
    def poe(s,nome,v,n,uv,T,mm=.001,pos=None,rot=None):
        pr=[]
        for m,t in T.items():
            u,ix=np.unique(t,return_inverse=True);pr.append(dict(attributes=dict(POSITION=s.ac((v[u]*mm).astype(np.float32),'VEC3',34962),NORMAL=s.ac(n[u].astype(np.float32),'VEC3',34962),TEXCOORD_0=s.ac(uv[u].astype(np.float32),'VEC2',34962)),indices=s.ac(ix.reshape(-1).astype(np.uint32),'SCALAR',34963),material=s.mat(m)))
        s.j['meshes'].append(dict(name=nome,primitives=pr));d=dict(name=nome,mesh=len(s.j['meshes'])-1)
        if pos is not None: d['translation']=[float(x) for x in pos]
        if rot is not None: d['rotation']=[float(x) for x in rot]
        s.j['nodes'].append(d);s.j['scenes'][0]['nodes'].append(len(s.j['nodes'])-1);return len(s.j['meshes'])-1
    def salva(s,arq): s.j['buffers']=[dict(uri=os.path.basename(arq)[:-5]+'.bin',byteLength=len(s.b))];open(arq[:-5]+'.bin','wb').write(bytes(s.b));json.dump(s.j,open(arq,'w'),ensure_ascii=False)
def malha_de(p,R):
    if p['forma']=='caixa': m=caixa(*p['med'],R,'papel',.45 if min(p['med'])<16 else .7,min(.5,p['med'][0]*.003));sy=p['med'][1]/2
    elif p['forma']=='sache': m=sache(*p['med'],R);sy=0
    else: m=redondo(p,R);sy=0
    v,n,uv,T=m.fim();c=np.array([0,(v[:,1].max()+v[:,1].min())/2,0]);return v-c,n,uv,T
