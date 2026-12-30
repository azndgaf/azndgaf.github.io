"""O carro do trem da linha 9, por dentro. Zero no piso acabado, no meio do carro; trilho em z=-1.335. +X para o norte, +Y para a esquerda de quem vai para o norte.
Peças desenhadas por vão, em coordenada do carro inteiro (portas em x = -7.65, -2.55, 2.55, 7.65); LIM corta o pedaço que se quer."""
import os,sys; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(AQ,'..','..','carros','comum')]
from forma import *
import arte as A
LIM=[1.0,7.0]; PORTAS=(-7.65,-2.55,2.55,7.65); PASSO=5.10; VAO=1.30; SEMENTE=np.random.default_rng(9)
# ---------- a parede: x ao longo, v sobe do rodapé pela parede, faz a curva e chega no meio do teto
_pf=[(1.300,0.),(1.322,.004),(1.352,.020),(1.366,.048),(1.370,.085),(1.372,.30),(1.374,.60),(1.374,.92),(1.366,1.25),(1.345,1.60),(1.322,1.86),(1.290,1.97),(1.215,2.07),(1.08,2.135),(.90,2.165),(.60,2.185),(.30,2.195),(0.,2.198)]
PF=suave(_pf,10); PS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PF,axis=0),axis=1))]
vz=lambda z:float(np.interp(z,PF[:125,1],PS[:125])); vy=lambda y:float(np.interp(-y,-PF[100:,0],PS[100:]))
def Sup(s,rec=0.):
    def S(x,v): x=np.asarray(x,float); v=np.asarray(v,float); return np.stack([np.broadcast_to(x,np.broadcast(x,v).shape),s*np.broadcast_to(np.interp(v,PS,PF[:,0]),np.broadcast(x,v).shape),np.broadcast_to(np.interp(v,PS,PF[:,1]),np.broadcast(x,v).shape)],-1)
    return S
def noparede(s,x,z,fora=0.):
    """quadro encostado na parede, olhando para dentro do carro"""
    v=vz(z); S=Sup(s); p=S(x,v); t=norm(S(x,v+.01)-S(x,v-.01)); w=np.cross([1,0,0],t)*s; return Quadro(p+w*fora,w)
rx=lambda x0,x1,v0,v1:box(x0,v0,x1,v1)
corta=lambda g:g.intersection(box(LIM[0],-9,LIM[1],9))
dentro=lambda x0,x1:x1>LIM[0]+.02 and x0<LIM[1]-.02
def arco(p,r,n=5):
    """linha quebrada com os cantos em arco"""
    p=np.asarray(p,float); o=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        u,v=norm(a-b),norm(c-b); d=min(r,np.linalg.norm(a-b)*.49,np.linalg.norm(c-b)*.49); A_,C_=b+u*d,b+v*d
        for t in np.linspace(0,1,n+1): o.append((1-t)**2*A_+2*t*(1-t)*b+t*t*C_)
    o.append(p[-1]); o=np.array(o); return o[np.r_[True,np.linalg.norm(np.diff(o,axis=0),axis=1)>1e-5]]
def tubo(o,p,r,mat='inox',cima=(0,0,1),n=14,raio=.05,na=5): p=arco(p,raio,na); return o.varre(p,oval(r,r,n),mat,cima=cima if abs(norm(p[1]-p[0])@np.array(cima))<.95 else (0,1,0))
def flange(o,Q,r,mat='inox'):
    """sapata do cano com três parafusos"""
    o.torno(Q,[(r*2.1,-.001),(r*2.1,.004),(r*2.0,.006),(r*1.35,.0075),(r*1.15,.010),(r*1.0,.012)],mat,n=28); [parafuso(o,Q.em(r*1.68*math.cos(a),r*1.68*math.sin(a),.0066),.0042) for a in np.arange(3)*TAU/3+.4]
def parafuso(o,Q,r=.0045,mat='inox'):
    o.torno(Q,[(r,-.0008),(r*.98,.0006),(r*.7,.0015),(r*.52,.0017)],mat,n=12); a=np.arange(6)/6*TAU+SEMENTE.uniform(0,1); P=np.array([Q(r*.52*np.cos(a),r*.52*np.sin(a),np.full(6,h)) for h in (.0017,.0004)]); o.pele(P,'preto',fecha=True,fora=Q(0,0,0)-P); o.tampa(P[-1],'preto',Q.w)
def arte(o,Q,nome,larg,a=0.,b=0.,c=.0006,mat='M_arte',curva=None,gira=0.):
    """folha impressa: canto da folha no atlas; curva(a,b) levanta o papel"""
    q=Q.em(a,b,0,gira=gira); u0,v0,u1,v1,pr=A.casa(nome); alt=larg*pr; n=2 if curva is None else 13; m=2 if curva is None else 7; X,Y=np.meshgrid(np.linspace(-.5,.5,n),np.linspace(-.5,.5,m)); h=np.full(X.shape,c)+(curva(X,Y) if curva else 0); P=q(X*larg,Y*alt,h); uv=np.stack([u0+(u1-u0)*(X+.5),v0+(v1-v0)*(Y+.5)],-1); i=np.arange(m-1)[:,None]*n+np.arange(n-1)[None]; F=np.vstack([np.stack([i,i+1,i+n+1],-1).reshape(-1,3),np.stack([i,i+n+1,i+n],-1).reshape(-1,3)]); o.poe(P,F,mat,N=np.broadcast_to(q.w,(n*m,3)),uv=uv); return alt
def arte_parede(o,s,nome,larg,xc,vc,c=.0040,solta=0.):
    """papel que acompanha a curva da parede; solta: o canto que desgrudou"""
    S=Sup(s); u0,v0,u1,v1,pr=A.casa(nome); alt=larg*pr; X,Y=np.meshgrid(np.linspace(-.5,.5,13),np.linspace(-.5,.5,9)); x=xc+s*X*larg; v=vc+Y*alt; P=S(x,v); t=norm(S(x,v+.004)-S(x,v-.004)); w=np.cross([1.,0,0],t)*s; P=P+w*(c+solta*np.maximum(X-.30,0)/.2*(.5+Y))[...,None]; i=np.arange(8)[:,None]*13+np.arange(12)[None]; F=np.vstack([np.stack([i,i+1,i+14],-1).reshape(-1,3),np.stack([i,i+14,i+13],-1).reshape(-1,3)]); o.poe(P,F,'M_arte',N=w,uv=np.stack([u0+(u1-u0)*(X+.5),v0+(v1-v0)*(Y+.5)],-1))
def tunel(o,S,s,pol,prof,mat,borda=.02,n=2,ate=None):
    """parede do vão, da superfície para fora do carro"""
    for g in o.partes(pol):
        k=passo_(shapely.geometry.polygon.orient(g,1.).exterior,borda); P=S(k[:,0],k[:,1]); L=[]
        for t in np.linspace(0,1,n): q=P.copy(); q[:,1]=q[:,1]+(s*ate-q[:,1])*t if ate else q[:,1]+s*prof*t; L.append(q)
        L=np.array(L); o.pele(L,mat,fecha=True,fora=P.mean(0)-L)
def piso(o):
    o.no='piso'; f=lambda a,b:np.stack([np.asarray(a,float),np.asarray(b,float),0*np.asarray(a,float)],-1); g=rx(LIM[0],LIM[1],-1.302,1.302); alc=[ret(.62,.46,.02,x,y) for x,y in ((4.55,.18),(-.55,-.2),(-5.6,.15)) if dentro(x-.3,x+.3)]
    for d in PORTAS: g=g.difference(unary_union([rx(d-VAO/2-.02,d+VAO/2+.02,s*1.215 if s>0 else -1.4,1.4 if s>0 else s*1.215) for s in (1,-1)]))
    o.chapa(f,g.difference(unary_union([k.buffer(.010) for k in alc])) if alc else g,'piso',dobra=.0004,aba=.004,passo=.16,borda=.10,sinal=1.)
    for k in alc:                                           # alçapão de inspeção: moldura de alumínio, tampa com o mesmo piso, seis parafusos e o puxador embutido
        c=k.centroid; Q=Quadro((c.x,c.y,0),(0,0,1),cima=(0,1,0)); L=ret(.62,.46,.02); o.placa(Q,L.buffer(.0095).difference(L.buffer(-.014)),'aluminio',alto=.0012,lado=.006,dobra=.0008,passo=.1,borda=.04); o.placa(Q,L.buffer(-.016),'piso',alto=.0002,lado=.006,dobra=.001,passo=.1,borda=.05); [parafuso(o,Q.em(a,b,.0012),.0048) for a in (-.295,0,.295) for b in (-.223,.223)]; g=circ(.026,.22,0,8); o.placa(Q,g.buffer(.006).difference(g),'aluminio',alto=.0016,lado=.004,dobra=.0006,passo=.05,borda=.008); o.poco(Q,g,.010,'aluminio',alto=.001)
def soleira(o,s,d):
    Q=Quadro((d,s*1.355,-.001),(0,0,1),cima=(0,s,0)); o.no='soleira_%s'%('e' if s>0 else 'd'); L=VAO+.038; o.placa(Q,box(-L/2,-.052,L/2,.145),'aluminio',alto=0,lado=.02,dobra=.002,passo=.2,borda=.08)
    for b in np.arange(-.044,.050,.0125): o.placa(Q,ret(L-.03,.0055,.0012,0,b),'aluminio',alto=.0028,lado=.003,dobra=.0012,passo=.3,borda=.16,nd=2)
    o.placa(Q,box(-L/2,.060,L/2,.074),'preto',alto=.0004,lado=.002,dobra=.0003,passo=.3,borda=.2)      # trilho de baixo da porta
    for b in (-.1175,-.0775): o.placa(Q,ret(L-.012,.036,.002,0,b),'faixa_amarela',alto=.0022,lado=.004,dobra=.0008,passo=.12,borda=.06)
def parede(o,s):
    S=Sup(s); lado='e' if s>0 else 'd'; o.no='parede_'+lado; vr=vz(.100); ch=lambda g,m,**k:[o.chapa(S,q,m,sinal=float(s),**{**dict(vao=.0012,dobra=.0022,aba=.010,passo=.20,borda=.06),**k}) for q in o.partes(corta(g))]
    fim=[-10.2]+[x for d in PORTAS for x in (d-VAO/2-.030,d+VAO/2+.030)]+[10.2]
    for x0,x1 in zip(fim[::2],fim[1::2]):
        if not dentro(x0,x1): continue
        ch(rx(x0,x1,0,vr),'inox',vao=.0004,passo=.3); jn=[(x0+.13,x0+1.79),(x1-1.79,x1-.13)] if x1-x0>3 else [(x0+.13,x1-.13)]; meio=(x0+x1)/2
        for a,b in ((x0,meio),(meio,x1)) if x1-x0>3 else ((x0,x1),): ch(rx(a,b,vr,vz(.900)),'grp'); 
        J=[quina(rx(a,b,vz(.955),vz(1.800)),.075,6) for a,b in jn]
        for (a,b),(p,q) in zip(((x0,meio),(meio,x1)) if x1-x0>3 else ((x0,x1),),jn): ch(rx(a,b,vz(.900),vz(1.865)).difference(unary_union(J)),'grp',dobra=.006,passo=.12,borda=.035,aba=.02)
        for i,(a,b) in enumerate(jn): janela(o,S,s,a,b,lado)
        for a,b in ((x0,meio),(meio,x1)) if x1-x0>3 else ((x0,x1),): ch(rx(a,b,vz(1.865),vy(.62)),'grp',passo=.045)
        [parafuso(o,noparede(s,x,z,.0003),.005) for x in (x0+.045,meio-.045,meio+.045,x1-.045) if LIM[0]<x<LIM[1] for z in (.15,.50,.86)]
        quadros(o,s,x0,x1)
    for d in PORTAS:
        if dentro(d-.6,d+.6): portal(o,S,s,d,lado)
def janela(o,S,s,a,b,lado):
    """vão com borracha em volta, vidro fixo riscado e bandeira que tomba para dentro"""
    if not dentro(a,b): return
    g=quina(rx(a,b,vz(.955),vz(1.800)),.075,6); no=o.no; tunel(o,S,s,corta(g.buffer(-.0005)),0,'grp',ate=1.470,n=3)
    f=lambda k:(lambda x,v:S(x,v)+np.array([0,s*k,0])); C=lambda q,m,k,**kw:[o.chapa(f(k),p,m,sinal=float(s),**{**dict(dobra=.0035,aba=.012,passo=.25,borda=.025),**kw}) for p in o.partes(corta(q))]
    C(g.buffer(-.001).difference(quina(g.buffer(-.022),.056,6)),'borracha',.048); C(quina(g.buffer(-.020),.058,6).difference(quina(g.buffer(-.036),.044,6)),'aluminio',.052,dobra=.0018); vt=vz(1.500); C(quina(g.buffer(-.030),.05).intersection(rx(a,b,vt-.017,vt+.017)),'aluminio',.050,dobra=.003)
    vid=quina(g.buffer(-.034),.046,6); i=(int(round((a+20)*7))+(2 if s<0 else 0)+(1 if a>4 else 0))%4; o.no='janela_%s_%d'%(lado,round((a+b)*50)); vidro(o,f(.062),s,vid.intersection(rx(a,b,0,vt)),i)
    o.no='bandeira_%s_%d'%(lado,round((a+b)*50)); p=S((max(a,LIM[0])+min(b,LIM[1]))/2,vt+.014)+[0,s*.052,0]; o.piv[o.no]=dict(pivo=p,eixo=[float(s),0,0],de=0,ate=24,unidade='graus'); up=quina(g.buffer(-.038),.040,6).intersection(rx(a,b,vt+.018,9)); C(up.difference(quina(up.buffer(-.022),.022)),'aluminio',.046,dobra=.003,aba=.018); vidro(o,f(.058),s,quina(up.buffer(-.020),.024),(i+1)%4)
    x=(a+b)/2; 
    if LIM[0]<x<LIM[1]: q=noparede(s,x,1.775,-.046); o.placa(q,ret(.090,.020,.006),'aluminio',alto=.006,lado=.006,dobra=.002,passo=.03,borda=.006); tubo(o,[q(-.030,0,.004),q(-.030,0,.024),q(.030,0,.024),q(.030,0,.004)],.0048,'preto_fosco',cima=q.v,n=10,raio=.012); 
    o.no=no
def vidro(o,f,s,pol,i):
    """duas faces de vidro com 6 mm; a UV cai numa das quatro casas dos riscos"""
    for g in o.partes(corta(pol)):
        x0,y0,x1,y1=g.bounds; k=len(o.p); o.chapa(f,g,'M_vidro_trem',dobra=.0004,aba=.0055,passo=.5,borda=.05,sinal=float(s))
        for p in o.p[k:]: u=p['uv']; p['uv']=np.stack([(((u[:,0]-x0) if s>0 else (x1-u[:,0]))/1.7*.96+.02+i%2)/2,(np.clip((u[:,1]-y0)/.85,0,1)*.96+.02+i//2)/2],-1)
def portal(o,S,s,d,lado):
    """vão da porta: batentes de inox, tampa do mecanismo com o mapa em cima, borracha e lâmpada de aviso"""
    o.no='portal_'+lado; H=1.925
    for k in (-1,1):
        x=d+k*(VAO/2+.0008); z=np.linspace(.0,H+.02,14); y=np.interp(z,PF[:,1],PF[:,0]); y[:3]=1.374; sec=[(0.,0.),(k*.0285,0.),(k*.0285,-.004)]
        L=[]; 
        for a,b in [(k*.0290,.002),(k*.0290,-.0035),(k*.0262,-.0060),(k*.0040,-.0060),(k*.0008,-.0044),(0,-.0010),(0,.02),(0,1)]: yy=(y+b if b<.5 else np.full(len(z),1.420)); L.append(np.stack([np.full(len(z),x+a),s*yy,z],-1))
        L=np.array(L); o.pele(L,'inox',fora=np.broadcast_to(np.array([-k*.7,-s*1.,0]),L.shape)); [parafuso(o,Quadro((x+k*.015,s*(np.interp(q,z,y)-.0060),q),(0,-s,0)),.0045) for q in (.12,.65,1.2,1.75)]
        o.varre(np.stack([np.full(6,d+k*(VAO/2-.004)),np.full(6,s*1.414),np.linspace(.004,H,6)],-1),oval(.0065,.005,10),'borracha')
    P=np.array([[(d-VAO/2-.03,s*y_,z_),(d+VAO/2+.03,s*y_,z_)] for y_,z_ in ((1.318,H+.030),(1.318,H+.004),(1.322,H),(1.420,H))]); o.pele(P,'inox',fora=np.broadcast_to(np.array([0,-s*.5,-1.]),P.shape))
    g=rx(d-VAO/2-.030,d+VAO/2+.030,vz(H+.004),vy(.62)); o.chapa(S,g,'grp',vao=.0012,dobra=.003,aba=.012,passo=.045,borda=.05,sinal=float(s)); [parafuso(o,noparede(s,d+k,1.95),.005) for k in (-.62,.62)]
    # o mapa, atrás de um acrílico com moldura
    q=mapa_q(s,d); alt=1.16*A.casa('mapa')[4]; o.placa(q,ret(1.196,alt+.036,.008).difference(ret(1.166,alt+.006,.003)),'aluminio',alto=.0070,lado=.012,dobra=.002,passo=.2,borda=.05); arte(o,q,'mapa',1.166,c=.0030); [parafuso(o,q.em(a,b,.0070),.0032) for a in (-.590,0,.590) for b in (-(alt+.021)/2,(alt+.021)/2)]
    for k in (-1,1):                                        # lâmpada de porta fechando
        c=noparede(s,d+k*.44,1.962) if 0 else q.em(k*.632,0,0)
        if k<0: o.torno(c,[(.017,-.002),(.017,.004),(.0155,.0055),(.0135,.0055)],'aluminio',n=28); o.torno(c,[(.0137,.004),(.0125,.0085),(.008,.0118),(.003,.0128),(1e-5,.013)],'M_aceso_porta',n=24)
    o.no=o.no
def mapa_q(s,d): p=Sup(s)(d,vz(2.035)); t=norm(Sup(s)(d,vz(2.035)+.05)-Sup(s)(d,vz(2.035)-.05)); w=np.cross([1,0,0],t)*s; return Quadro(p+w*.0085,w)
def porta(o,s,d):
    """duas folhas de correr, 34 mm, com vidro, borracha de encontro e chapa de pé; cada uma no seu nó"""
    lado='e' if s>0 else 'd'; n=PORTAS.index(d)+1
    for k in (-1,1):
        o.no='porta_%s_%d_%s'%(lado,n,'n' if k>0 else 's'); c=np.array([d+k*.3265,s*1.424,0.]); o.piv[o.no]=dict(pivo=[d+k*.3265,s*1.441,0.],eixo=[float(k),0,0],de=0,ate=.615,unidade='metros')
        for face,w in ((0,-s),(1,s)):
            Q=Quadro((c[0],s*(1.424 if face==0 else 1.458),.966),(0,w,0)); u=1 if Q.u[0]>0 else -1; folha=quina(ret(.640,1.915,.004,-u*k*0.,0),.004); jan=quina(ret(.392,.900,.07,0,.335),.07,7); o.placa(Q,folha.difference(jan),'grp' if face==0 else 'inox',alto=0,lado=.017,dobra=.0025,passo=.16,borda=.05)
            r=jan.buffer(-.0006); o.placa(Q,r.difference(quina(jan.buffer(-.020),.052,6)),'borracha',alto=.0035,lado=.014,dobra=.0035,passo=.1,borda=.020); 
            if face==0:
                pe=ret(.592,.250,.008,0,-.815); o.placa(Q,pe,'inox',alto=.0016,lado=.002,dobra=.0008,passo=.12,borda=.05); [parafuso(o,Q.em(a,b,.0016),.0036) for a in (-.28,0,.28) for b in (-.925,-.705)]
                x0,y0,x1,y1=jan.bounds; vd=quina(jan.buffer(-.018),.054,6); j=len(o.p); o.placa(Q.em(0,0,-.012),vd,'M_vidro_trem',alto=0,lado=.005,dobra=.0003,passo=.5,borda=.05); i=(n+k+s)%4
                for p in o.p[j:]: uv=p['uv']; p['uv']=np.stack([((uv[:,0]-x0)/1.7*.96+.02+i%2+.3*.96)/2,(np.clip((uv[:,1]-y0)/.92,0,1)*.96+.02+i//2)/2],-1)
                arte(o,Q,'nao_encoste',.150,0,-.245,c=.0005,mat='M_adesivo',gira=.012*k*s)
        x=d+k*.0055; z=np.linspace(.012,1.920,5)            # borracha do encontro das folhas: gomo oco com dois lábios
        o.varre(np.stack([np.full(5,x),np.full(5,s*1.441),z],-1),np.roll(oval(.0055,.017,16,2.8),0,0),'borracha',cima=(1,0,0)); [o.varre(np.stack([np.full(5,d+k*.0125),np.full(5,s*(1.441+j*.0135)),z],-1),oval(.004,.003,8),'borracha',cima=(1,0,0)) for j in (-1,1)]
def teto(o):
    o.no='teto'; f=lambda a,b:np.stack([np.asarray(a,float),np.asarray(b,float),np.interp(np.abs(np.asarray(b,float)),PF[::-1,0],PF[::-1,1])],-1); ch=lambda g,m,**k:[o.chapa(f,q,m,sinal=-1.,**{**dict(vao=.0012,dobra=.0022,aba=.010,passo=.20,borda=.08),**k}) for q in o.partes(corta(g))]; jun=np.arange(-10.2,10.21,PASSO/3)
    for x0,x1 in zip(jun[:-1],jun[1:]):
        if not dentro(x0,x1): continue
        ch(rx(x0,x1,-.335,.335).difference(unary_union([quina(rx(x0+.10,x1-.10,s*.175-.058,s*.175+.058),.03,6) for s in (1,-1)])),'grp')
        for s in (1,-1):                                    # grelha do ar: moldura e lâminas de verdade, fundo preto
            g=quina(rx(x0+.10,x1-.10,s*.175-.058,s*.175+.058),.03,6); ch(g.buffer(-.001).difference(quina(g.buffer(-.012),.02)),'aluminio',dobra=.002,passo=.4); ch(g.buffer(.004),'M_preto',fundo=.040,dobra=0,aba=.0001,passo=.5)
            for b in np.arange(-.040,.041,.0133): 
                a0,a1=max(x0+.112,LIM[0]),min(x1-.112,LIM[1])
                if a1>a0+.05: L=oval(.0012,.010,8,3); c=math.cos(.45*s); q=math.sin(.45*s); sec=np.stack([L[:,0]*c-L[:,1]*q,L[:,0]*q+L[:,1]*c],-1); z=2.196+.006; P=np.array([[(x,s*.175+b+u,z+w) for u,w in sec] for x in (a0,a1)]); o.pele(P,'aluminio',fecha=True,fora=P-P.mean(1,keepdims=True))
        for s in (1,-1): ch(rx(x0,x1,min(s*.335,s*.375),max(s*.335,s*.375)),'aluminio',vao=.0004,dobra=.0015,passo=.5); ch(rx(x0,x1,min(s*.555,s*.62),max(s*.555,s*.62)),'aluminio',vao=.0004,dobra=.0015,passo=.5); g=rx(x0+.004,x1-.004,min(s*.376,s*.554),max(s*.376,s*.554)); o.no='luz_%s_%d'%('e' if s>0 else 'd',round(x0*100)); ch(g,'M_aceso_luz',fundo=.006,dobra=.004,passo=.3); o.no='teto'
        [parafuso(o,Quadro((x,y,f(x,y)[2]),(0,0,-1),cima=(0,1,0)),.0045) for x in (x0+.04,x1-.04) if LIM[0]<x<LIM[1] for y in (-.30,.30,0)]
    for x in (4.62,-.5,-5.6):                                # câmera e alto-falante
        if dentro(x-.1,x+.1): Q=Quadro((x+.42,0,2.198),(0,0,-1),cima=(0,1,0)); o.torno(Q,[(.058,-.001),(.058,.006),(.054,.010),(.047,.011),(.0455,.009)],'grp',n=36); o.torno(Q,[(.0455,.009),(.0445,.016),(.040,.027),(.031,.036),(.018,.042),(1e-5,.044)],'piano',n=32)
def bancos(o,s,x0,x1,n=7):
    """bancada de sete conchas em balanço, caixa por baixo, almofada lisa por cima; duas amarelas na ponta"""
    lado='e' if s>0 else 'd'; o.no='bancos_'+lado; pf=suave([(.902,.408),(.905,.428),(.935,.441),(1.00,.434),(1.10,.421),(1.19,.418),(1.245,.436),(1.275,.485),(1.292,.58),(1.308,.70),(1.322,.80),(1.330,.862),(1.342,.878)],8); ps=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pf,axis=0),axis=1))]; W=.465; xs=(x0+x1)/2-n*W/2
    for i in range(n):
        if not dentro(xs+i*W,xs+i*W+W): continue
        def B(a,v,h=0.,xc=xs+i*W+W/2):
            a=np.asarray(a,float); v=np.asarray(v,float); y=np.interp(v,ps,pf[:,0]); z=np.interp(v,ps,pf[:,1]); y2=np.interp(v+.004,ps,pf[:,0]); z2=np.interp(v+.004,ps,pf[:,1]); y1=np.interp(v-.004,ps,pf[:,0]); z1=np.interp(v-.004,ps,pf[:,1]); t=np.stack([y2-y1,z2-z1],-1); t/=np.linalg.norm(t,axis=-1,keepdims=True); u=np.abs(a-xc)/(W/2); lev=.020*u**3.2*ss(.0,.10,v)*ss(ps[-1],ps[-1]-.10,v)+h; return np.stack([np.broadcast_to(a,y.shape),s*(y-t[...,1]*lev),z+t[...,0]*lev],-1)
        am=(i<2 if s>0 else i>4) if n==7 else False; g=quina(rx(xs+i*W+.0015,xs+i*W+W-.0015,.002,ps[-1]-.002),.030,6); m='concha_amarela' if am else 'concha'; o.chapa(B,g,m,dobra=.005,aba=.012,passo=.035,borda=.022,sinal=float(s))
        for v0,v1 in ((.050,.300),(.415,ps[-1]-.050)): p=quina(rx(xs+i*W+.045,xs+i*W+W-.045,v0,v1),.045,6); o.chapa(lambda a,v,B=B:B(a,v,.0012),p,m+'_fosca',dobra=.0012,aba=.002,passo=.04,borda=.025,sinal=float(s))
    a,b=max(xs,LIM[0]),min(xs+n*W,LIM[1]); P=np.array([[(x,s*y,z) for x in np.linspace(a,b,8)] for y,z in ((.930,.424),(.926,.405),(.935,.392),(1.30,.375))]); o.pele(P,'inox',fora=np.broadcast_to(np.array([0,-s*.4,-1.]),P.shape))
    P=np.array([[(x,s*y,z) for x in np.linspace(a,b,10)] for y,z in ((1.36,.372),(1.150,.360),(1.128,.350),(1.120,.330),(1.120,.128),(1.126,.112),(1.140,.104),(1.36,.100))]); o.pele(P,'grp',fora=np.broadcast_to(np.array([0,-s*1.,0]),P.shape)); [o.tampa(P[:,j],'grp',(k,0,0)) for j,k in ((0,-1),(-1,1))]
    for x in np.arange(xs+.9,b-.3,1.2): Q=Quadro((x,s*1.1195,.235),(0,-s,0)); [o.placa(Q,ret(.34,.0065,.003,0,k*.018),'preto',alto=.0006,lado=.001,dobra=.0004,passo=.2,borda=.03) for k in range(-3,4)]
    for x in np.arange(xs+W,b,W*2): o.placa(Quadro((x,s*1.02,.383),(1,0,0)),Polygon([(-.09*s,.008),(.12*s,.008),(.12*s,-.16),(.09*s,-.16),(-.06*s,-.02)]).buffer(.004),'inox',alto=.003,lado=.006,dobra=.001,passo=.1,borda=.02)
    return xs,xs+n*W
def anteparo(o,s,x,k):
    """divisória ao lado da porta: vidro, cano de inox do piso ao teto. k: lado do banco"""
    o.no='anteparo_%s_%d'%('e' if s>0 else 'd',round(x*100)); y=.885; h=float(np.interp(y,PF[::-1,0],PF[::-1,1])); r=.0165; tubo(o,[(x,s*y,.0),(x,s*y,h)],r,na=1); flange(o,Quadro((x,s*y,0),(0,0,1),cima=(0,1,0)),r); flange(o,Quadro((x,s*y,h),(0,0,-1),cima=(0,1,0)),r); W_=lambda z:s*(float(np.interp(z,PF[:,1],PF[:,0])) if z>.1 else 1.37)
    for z in (.300,1.720): tubo(o,[(x,s*y,z),(x,W_(z),z)],.0125,n=12,na=1); flange(o,Quadro((x,W_(z),z),(0,-s,0)),.0125)
    Q=Quadro((x,s*1.122,1.010),(k,0,0)); u=1 if Q.u[1]*s>0 else -1; pl=quina(Polygon([(-.205*u,-.680),(.228*u,-.680),(.224*u,.10),(.205*u,.680),(-.205*u,.680)]),.018); fr=pl.intersection(box(-1,-1,1,-.16)); vd=pl.intersection(box(-1,-.162,1,1))
    for q in (Q,Quadro(Q.o,-Q.w)): g=fr if q is Q else affinity.scale(fr,-1,1,origin=(0,0)); o.placa(q,g,'grp',alto=.008,lado=.008,dobra=.002,passo=.1,borda=.05); g2=box(-.21,-.178,.232,-.146) if q is Q else box(-.232,-.178,.21,-.146); o.placa(q,g2 if u>0 else affinity.scale(g2,-1,1,origin=(0,0)),'aluminio',alto=.011,lado=.011,dobra=.002,passo=.1,borda=.05)
    j=len(o.p); o.placa(Q,vd.buffer(-.002),'M_vidro_trem',alto=.003,lado=.006,dobra=.0006,passo=.3,borda=.04)
    for p in o.p[j:]: uv=p['uv']; p['uv']=np.stack([(uv[:,0]*.9+.5+(1 if s>0 else 0))/2,(np.clip((uv[:,1]+.2)/.95,0,1)*.96+.02)/2],-1)
    for z in (.55,1.28,1.60): o.placa(Quadro((x,s*(y+.022),z),(k,0,0)),ret(.050,.036,.006),'inox',alto=.0135,lado=.027,dobra=.002,passo=.05,borda=.01)
def barras(o,s,x0,x1):
    """corrimão alto com suportes e alças de mão que balançam; dois canos do banco ao teto"""
    lado='e' if s>0 else 'd'; o.no='barras_'+lado; y=.690; z=1.905; h=float(np.interp(y,PF[::-1,0],PF[::-1,1])); r=.0165; a,b=max(x0+.10,LIM[0]-.02),min(x1-.10,LIM[1]+.02); pts=[(a,s*y,z),(b,s*y,z)]
    if x0+.10>LIM[0]: pts=[(a,s*y,h),(a,s*y,z)]+pts[1:]
    if x1-.10<LIM[1]: pts=pts+[(b,s*y,h)]
    tubo(o,pts,r,raio=.10,na=8,cima=(0,1,0)); [flange(o,Quadro((x,s*y,h),(0,0,-1),cima=(0,1,0)),r) for x,ok in ((a,x0+.10>LIM[0]),(b,x1-.10<LIM[1])) if ok]
    for x in np.arange(x0+1.3,x1-.8,1.2):
        if LIM[0]<x<LIM[1]: tubo(o,[(x,s*y,z+.010),(x,s*y,h)],.0095,n=10,na=1); o.torno(Quadro((x-.019,s*y,z),(1,0,0)),[(r+.0008,0),(r+.0042,.001),(r+.0045,.006),(r+.0045,.032),(r+.0042,.037),(r+.0008,.038)],'inox',n=24); flange(o,Quadro((x,s*y,h),(0,0,-1),cima=(0,1,0)),.0105)
    n=0
    for x in np.arange(x0+.55,x1-.4,.42):
        if LIM[0]+.05<x<LIM[1]-.05 and min(abs(x-q) for q in np.arange(x0+1.3,x1-.8,1.2))>.05: n+=1; alca(o,s,x,y,z,r,lado,n)
def alca(o,s,x,y,z,r,lado,n):
    no=o.no; o.no='alca_%s_%d'%(lado,round(x*100)); o.piv[o.no]=dict(pivo=[x,s*y,z],eixo=[1.,0,0],de=-25,ate=25,unidade='graus'); Q=Quadro((x,s*y,z),(1,0,0)); L=.150; t=np.linspace(-PI*.5-1.15+PI,PI*.5+1.15,2)
    # cinta: dá a volta no cano e desce dupla, com fivela
    a=np.linspace(-.35,PI+.35,15); R=r+.0022; b=np.linspace(PI,TAU,7); pts=np.vstack([[(.0100,-L+.0035)],np.stack([R*np.cos(a),R*np.sin(a)],-1),[(-.0100,-L+.0035)],np.stack([.0100*np.cos(b[1:-1]),-L+.0035+.0100*np.sin(b[1:-1])],-1),[(.0100,-L+.0036)]]); k=np.array([Q(p[0],p[1],0.) for p in pts]); nn=norm(np.gradient(k,axis=0)); nn=norm(np.cross(nn,Q.w)); se=[(-.0125,-.0012),(-.0115,-.0016),(.0115,-.0016),(.0125,-.0012),(.0125,.0012),(.0115,.0016),(-.0115,.0016),(-.0125,.0012)]; P=np.array([[c+Q.w*q[0]+m*q[1] for q in se] for c,m in zip(k,nn)]); o.pele(P,'cinta',fecha=True,fora=P-k[:,None]); o.placa(Quadro(Q(0,-.055,0),Q.u),ret(.030,.018,.003),'plastico_preto',alto=.0150,lado=.030,dobra=.002,passo=.02,borda=.005)
    c=Q(0,-L+.0035,0); w=.056; H_=.098; p=arco([c+Q.w*-.022,c+Q.w*.022,c+Q.w*w+Q.v*-H_,c-Q.w*w+Q.v*-H_,c-Q.w*.022],.026,6); p=passo(p,.012); o.varre(p,oval(.0078,.0062,12),'plastico_alca',cima=Q.u,fecha=True); o.no=no
def mastro(o,x):
    """o cano do meio, na frente da porta: abre em três na altura da mão"""
    o.no='mastro_%d'%round(x*100); r=.019; h=2.198; tubo(o,[(x,0,0),(x,0,.80)],r,n=18,na=1); tubo(o,[(x,0,1.70),(x,0,h)],r,n=18,na=1); flange(o,Quadro((x,0,0),(0,0,1),cima=(0,1,0)),r); flange(o,Quadro((x,0,h),(0,0,-1),cima=(0,1,0)),r)
    for a in np.arange(3)*TAU/3+.5: d=np.array([math.cos(a),math.sin(a),0]); z=np.linspace(.775,1.725,17); q=np.array([x,0,0])+d*(.0085+.058*ss(0,.20,(z-.775)/.95)*ss(1,.80,(z-.775)/.95))[:,None]+np.array([0,0,1])*z[:,None]; o.varre(q,oval(.0145,.0145,14),'inox',cima=(0,1,0))
    for z in (.79,1.71): o.torno(Quadro((x,0,z),(0,0,1),cima=(0,1,0)),[(.0195,-.034),(.0235,-.030),(.0265,-.012),(.0270,.0),(.0265,.012),(.0235,.030),(.0195,.034)],'inox',n=28)
def quadros(o,s,x0,x1):
    """cartaz na curva do teto, com moldura de encaixe"""
    if x1-x0<3: return
    no=o.no; o.no='cartazes_'+('e' if s>0 else 'd'); nomes=['ad_tabuada','ad_acai','ad_curso','ad_farmacia','ad_vazio','ad_igreja']; S=Sup(s)
    for i,x in enumerate(np.arange(x0+.58,x1-.3,.885)):
        if not (LIM[0]+.4<x<LIM[1]-.4): continue
        nm=nomes[(i+(0 if s>0 else 3))%6]; alt=.80*A.casa('ad_acai')[4]; vc=vz(2.035)
        for k in (-1,1): v=vc+k*(alt/2+.003); o.chapa(S,ret(.84,.015,.003,x,v),'aluminio',dobra=.0015,aba=.006,fundo=-.0055,passo=.3,borda=.05,sinal=float(s))
        if nm!='ad_vazio': arte_parede(o,s,nm,.80,x,vc,solta=SEMENTE.uniform(.004,.014))
    o.no=no
def miudos(o):
    """o que fica junto da porta: alavanca de emergência, interfone, adesivos; e o letreiro"""
    for d in PORTAS:
        for s in (1,-1):
            x=d+s*(VAO/2+.30) if 0 else d+(VAO/2+.090)
            if not (LIM[0]+.06<x<LIM[1]-.06): continue
            o.no='miudos'; q=noparede(s,x,1.335,.0005); o.placa(q,ret(.098,.150,.008),'vermelho',alto=.024,lado=.024,dobra=.003,passo=.05,borda=.01); g=ret(.070,.092,.006,0,-.016); o.placa(q,ret(.078,.100,.008,0,-.016).difference(g),'plastico_preto',alto=.0262,lado=.003,dobra=.001,passo=.05,borda=.01); tubo(o,[q(-.024,-.004,.024),q(-.024,-.004,.040),q(.024,-.004,.040),q(.024,-.004,.024)],.0055,'inox',cima=q.v,n=10,raio=.014); o.placa(q.em(0,-.004,.040),ret(.040,.018,.004),'risco',alto=.007,lado=.012,dobra=.002,passo=.02,borda=.004); arte(o,q,'emergencia',.074,0,.0535,c=.0246,mat='M_adesivo'); o.varre([q(.018,-.050,.0262),q(.028,-.058,.031),q(.0345,-.050,.0268)],oval(.0009,.0009,6),'inox',cima=q.w)
            if s>0: q=noparede(s,x,1.085,.0005); o.placa(q,ret(.098,.190,.006),'inox',alto=.0030,lado=.004,dobra=.001,passo=.05,borda=.012); [parafuso(o,q.em(a,b,.003),.0034) for a in (-.041,.041) for b in (-.086,.086)]; [o.placa(q,ret(.0022,.0022,.0008,a,b),'preto',alto=.0034,lado=.001,dobra=.0002,passo=.1,borda=.002,nd=1) for a in np.arange(-.021,.0211,.006) for b in np.arange(.030,.067,.006)]; o.torno(q.em(0,-.018,.003),[(.0185,0),(.0185,.0040),(.017,.0055),(.0142,.0055),(.0140,.002)],'aluminio',n=28); o.torno(q.em(0,-.018,.003),[(.0138,.001),(.0138,.0046),(.0125,.0056),(.006,.0050),(1e-5,.0048)],'vermelho',n=24); arte(o,q,'interfone',.080,0,-.063,c=.0034,mat='M_adesivo')
            else: arte(o,noparede(s,x,1.10,.0005),'preferencial',.10,0,0,mat='M_adesivo')
            [arte(o,noparede(s,d-VAO/2-.115,z,.0005),n_,w,0,0,mat='M_adesivo',gira=g) for z,n_,w,g in ((1.36,'vao',.125,-.015),(1.10,'proibido',.13,.01)) if LIM[0]+.07<d-VAO/2-.115]
    for x in (6.55,-3.7):
        if dentro(x-.1,x+.1):                                # letreiro pendurado no teto, olhando para os dois lados
            o.no='letreiro'; c=quina(box(-.055,2.02,.055,2.20),.012); P=[]; k=passo_(shapely.geometry.polygon.orient(c,1.).exterior,.02); L=np.array([[(x+a,y,b) for a,b in k] for y in (-.475,-.470,.470,.475)]); o.pele(L,'plastico_preto',fecha=True,fora=L-L.mean(1,keepdims=True)); [o.tampa(L[j],'plastico_preto',(0,t,0)) for j,t in ((0,-1),(-1,1))]
            for w in (-1,1): q=Quadro((x+w*.0552,0,2.108),(w,0,0)); u0,v0,u1,v1=0,0,1,1; o.poe(q(np.array([-1,1,1,-1])*.435,np.array([-1,-1,1,1])*.056,np.full(4,.0004)),[[0,1,2],[0,2,3]],'M_letreiro',N=np.tile(q.w,(4,1)),uv=[(0,0),(1,0),(1,1),(0,1)])
def historia(o):
    """alguém dormiu e desceu correndo: o bolo da vó Cida ficou no banco amarelo"""
    from historia import poe_tudo; poe_tudo(o)
def faz(partes=None,lim=None):
    if lim: LIM[:]=lim
    o=Obra(); piso(o); teto(o)
    fim=[-10.2]+[x for d in PORTAS for x in (d-VAO/2-.030,d+VAO/2+.030)]+[10.2]
    for s in (1,-1):
        parede(o,s)
        for d in PORTAS:
            if dentro(d-.6,d+.6): soleira(o,s,d); porta(o,s,d)
        for x0,x1 in zip(fim[::2],fim[1::2]):
            if not dentro(x0+.1,x1-.1) or x1-x0<3: continue
            bancos(o,s,x0,x1); barras(o,s,x0,x1); [anteparo(o,s,x,k) for x,k in ((x0+.045,1),(x1-.045,-1)) if LIM[0]<x-.06 and x+.06<LIM[1]]
    [mastro(o,d) for d in PORTAS if LIM[0]<d<LIM[1]]; miudos(o)
    try: historia(o)
    except ImportError as e: print('sem história',e)
    return o
if __name__=='__main__':
    import collections; o=faz(); c=collections.Counter(); [c.update({p['no']:len(p['F'])}) for p in o.p]; print(sum(c.values())); [print(*k) for k in c.most_common(40)]
