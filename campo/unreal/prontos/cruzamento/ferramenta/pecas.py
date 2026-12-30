# As peças em pé: coluna de semáforo com braço, focos separados do semaforo.glb da Rua, poste da avenida, totem, grelha. python3 pecas.py
import sai,sys; from planta import *; from sai import *; from PIL import Image,ImageDraw,ImageFont; import struct
from scipy.sparse.csgraph import connected_components; from scipy.sparse import coo_matrix
PE=os.path.abspath(AQ+'/../pecas'); os.makedirs(PE,exist_ok=True); sai.S=PE; RUA=os.path.abspath(AQ+'/../../../exporta/rua'); FT='/usr/share/fonts/opentype/inter/Inter-%s.otf'; fonte=lambda p,t:ImageFont.truetype(FT%p,int(t)); r_=lambda n,m,L,e,s,o=4,**k:ruido(n,L,e,s,o,m=m,**k)
# ---------------------------------------------- texturas
CART=[((.93,.80,.10),(.05,.05,.05),['COMPRO','OURO'],'lig. 0555-0142'),((.90,.88,.80),(.60,.05,.05),['PROCURA-SE','GATO PRETO'],'atende por Sombra'),((.80,.20,.42),(.95,.90,.80),['BAILE DA','LADEIRA'],'sábado 22h'),((.86,.86,.84),(.05,.12,.35),['AULA DE','CUÍCA'],'0555-0177'),((.12,.42,.30),(.95,.92,.80),['FRETE E','MUDANÇA'],'0555-0108'),((.90,.52,.12),(.08,.06,.05),['DESENTUPO','DE NOITE'],'0555-0193')]
def cartaz(i,w,h):
    c,t,L,p=CART[i]; im=Image.new('RGB',(w,h),tuple(int(255*v) for v in c)); d=ImageDraw.Draw(im); s=h*.24
    while max(d.textlength(x,font=fonte('ExtraBold',s)) for x in L)>w*.88: s*=.95
    [d.text((w/2,h*(.26+.27*k)),x,font=fonte('ExtraBold',s),fill=tuple(int(255*v) for v in t),anchor='mm') for k,x in enumerate(L)]; d.text((w/2,h*.83),p,font=fonte('Bold',h*.085),fill=tuple(int(255*v) for v in t),anchor='mm'); return (np.asarray(im).astype(f4)/255)**2.2
def mastro(nome,base,claro,C,sem,LI,met,rg,ferr):      # os 3 m de baixo: cola, cartaz rasgado, fita, ferrugem no pé. u em volta, v da altura (0 no chão)
    n,m=1024,4096; px,py=C/n,3./m; Y=(3-(np.arange(m)+.5)*py)[:,None]*np.ones((1,n)); r=lambda e,s,o=4,**k:r_(n,m,C,e,sem*100+s,o,**k); a,b,c,d=r(.25,1),r(.05,2),r(.010,3),r(.0025,4,2); cor=mx(A3(*base),A3(*claro),ss(.3,.75,.6*a+.4*b))*(.86+.28*d)[...,None]; h=.00025*(b-.5)+.00012*(d-.5); rug=rg+.14*(b-.5)+.08*(c-.5); me=np.full((m,n),met,f4)
    lasc=ss(.70,.74,.55*c+.45*b+.10*np.exp(-Y/.5)); cor=mx(cor,A3(.30,.29,.28) if met<.5 else A3(.40,.39,.37),lasc*.8); me=np.maximum(me,lasc*.8); h=h-.00018*lasc; fe=ss(.60,.80,.45*b+.35*c+.42*np.exp(-Y/ferr)+.08*a); cor=mx(cor,mx(A3(.14,.050,.018),A3(.26,.105,.035),c),fe*.92); rug=np.where(fe>.4,.88,rug); me=me*(1-fe); h=h+.0005*fe*(c-.3)
    esc=np.clip(r(.02,6,3,ay=30.)-.55,0,1)*2*ss(3.,.3,Y); cor=cor*(1-.45*esc)[...,None]; po=ss(.9,.0,Y)*.6+ss(.45,.8,a)*.25; cor=mx(cor,A3(.115,.098,.08),po*.55); rug=np.clip(rug+.15*po,.2,.95); R=np.random.default_rng(sem)
    for k in range(LI):      # camadas de papel: cola velha, papel rasgado, cartaz quase inteiro
        w=R.uniform(.13,.20); q=w*R.uniform(1.15,1.45); y=R.uniform(.95,2.25); x=R.uniform(0,C); g=R.normal(0,.03); wi,hi=int(w/px),int(q/py); inteiro=k>=LI-3; X0=int(x/px)-wi//2; Y0=int((3-y)/py)-hi//2; ix=(np.arange(X0,X0+wi))%n; iy=np.arange(Y0,Y0+hi); iy_=iy[:,None]; sl=np.ix_(iy,ix); arte=cv2.resize(cartaz(R.integers(len(CART)),420,540),(wi,hi),interpolation=cv2.INTER_AREA); ru=cv2.resize(ruido(256,w,.07,sem*31+k,5),(wi,hi)); fi=cv2.resize(ruido(512,w,.006,sem*37+k,3),(wi,hi)); u,v=np.meshgrid(np.linspace(0,1,wi),np.linspace(0,1,hi)); bo=np.minimum(np.minimum(u,1-u)*w,np.minimum(v,1-v)*q)
        al=ss(.50,.53,ru+.05*(fi-.5)+(.30 if inteiro else -.02)-.35*np.exp(-bo/.012)*(.5 if inteiro else 1))*(bo>.0004); ras=ss(.50,.53,ru+.05*(fi-.5)+(.22 if inteiro else -.12)); cc=mx(A3(.50,.47,.40)*np.ones((hi,wi,3)),arte*.75+.02,ras); cc=cc*(.72+.40*ru)[...,None]*(1-.35*ss(.6,.9,fi)*.6)[...,None]; cc=mx(cc,A3(.13,.11,.085),ss(.35,.75,1-ru)*.45); cola=ss(.42,.60,ru+.1*fi)*(bo>0)*(1-al)
        cor[sl]=mx(mx(cor[sl],A3(.30,.28,.24),cola*.35),cc,al); h[sl]=h[sl]*(1-al)+al*(.0003+.0002*k+.0003*(fi-.5)); rug[sl]=rug[sl]*(1-al)+al*.9; me[sl]*=1-al
    for y,w in((2.32,.048),(1.18,.048)): f=ss(w/2+.0008,w/2-.0008,np.abs(Y-y+.002*np.sin(np.arange(n)/n*2*np.pi)[None]))*ss(.25,.35,b); cor=mx(cor,A3(.40,.37,.29),f*.7); rug=np.where(f>.5,.45,rug); h=h+.0002*f
    textura(nome,cor,h,rug,me,px,py)
def chapa(nome,base,claro,sem,met,rg,fer=0.):      # 1 m, repete: o alto dos postes
    n=1024; r=lambda e,s,o=4,**k:ruido(n,1.,e,sem*100+s,o,**k); a,b,c,d=r(.3,1),r(.06,2),r(.012,3),r(.003,4,2); cor=mx(A3(*base),A3(*claro),ss(.3,.75,.5*a+.5*b))*(.88+.24*d)[...,None]; esc=np.clip(r(.03,5,3,ay=12.)-.55,0,1)*2; cor=cor*(1-.4*esc)[...,None]; fe=ss(.72,.84,.5*b+.5*c+fer); cor=mx(cor,A3(.17,.065,.022),fe*.9); textura(nome,cor,.0002*(b-.5)+.0001*(d-.5)+.0004*fe*c,np.clip(rg+.16*(b-.5)+.3*fe,.2,.95),met*(1-fe),.001,.001,emenda=True)
def tex_totem():      # TRILHO, Linha Espigão, estação Augusta: tudo nosso
    n,m=1024,4096; W,H=.72,3.1; px,py=W/n,H/m; im=Image.new('RGB',(n,m),(38,30,58)); d=ImageDraw.Draw(im); lu=Image.new('L',(n,m),0); dl=ImageDraw.Draw(lu); cl=(244,240,228); q=lambda f:[f(d,cl),f(dl,255)]
    sy=m/H*W/n      # pixel não é quadrado: letra desenhada quadrada e esticada
    def texto(t,cx,cy,alt,peso,gira=0,cor=cl):
        f=fonte(peso,alt); b=f.getbbox(t); A=Image.new('L',(b[2]-b[0]+20,b[3]-b[1]+20)); ImageDraw.Draw(A).text((10-b[0],10-b[1]),t,font=f,fill=255); A=A.rotate(gira,expand=True); A=A.resize((A.width,int(A.height*sy)),Image.LANCZOS); p=(int(cx-A.width/2),int(cy-A.height/2)); im.paste(cor,p,A); lu.paste(255,p,A)
    c=(n//2,int(.34*m/H)); R=.215/px; Z=np.zeros((m,n),np.uint8); el=lambda k,v:cv2.ellipse(Z,c,(int(R*k),int(R*k*sy)),0,0,360,v,-1,cv2.LINE_AA); el(1,255); el(.80,0); 
    for u in(-.20,.20): cv2.line(Z,(int(c[0]+R*(u*1.9)),int(c[1]+R*.62*sy)),(int(c[0]+R*u*.75),int(c[1]-R*.62*sy)),255,int(R*.13),cv2.LINE_AA)      # dois trilhos em fuga
    for k in(-.42,-.05,.36): cv2.line(Z,(int(c[0]-R*(.30+.14*k)),int(c[1]+R*k*sy)),(int(c[0]+R*(.30+.14*k)),int(c[1]+R*k*sy)),255,int(R*.10),cv2.LINE_AA)
    im.paste((240,178,36),(0,0),Image.fromarray(Z)); lu.paste(255,(0,0),Image.fromarray(Z)); texto('TRILHO',n/2,.68*m/H,150,'ExtraBold'); d.rectangle((0,int(.80*m/H),n,int(.835*m/H)),fill=(240,178,36)); dl.rectangle((0,int(.80*m/H),n,int(.835*m/H)),fill=200); texto('Augusta',n*.47,1.62*m/H,330,'Bold',90); texto('Linha Espigão',n/2,2.52*m/H,92,'Bold',0,(240,178,36)); texto('acesso a 80 m',n/2,2.64*m/H,64,'Medium')
    cor=(np.asarray(im).astype(f4)/255)**2.2; r=lambda e,s,o=4,**k:r_(n,m,W,e,900+s,o,**k); a,b,c_,d_2=r(.25,1),r(.05,2),r(.010,3),r(.003,4,2); Y=((np.arange(m)+.5)*py)[:,None]; po=ss(2.2,3.1,Y+.5*(a-.5))*.8+.25*ss(.4,.8,b); cor=cor*(.9+.2*d_2)[...,None]; cor=mx(cor,A3(.12,.105,.085),po*.45); ri=np.zeros((m,n),np.uint8); R_=np.random.default_rng(9)
    for _ in range(60): x,y=R_.uniform(0,n),R_.uniform(m*.35,m*.95); g=R_.normal(.4,.5); l=R_.uniform(20,160); cv2.line(ri,(int(x),int(y)),(int(x+l*math.cos(g)),int(y+l*math.sin(g))),int(R_.uniform(90,220)),1,cv2.LINE_AA)
    P=[(300,2560),(420,2380),(470,2600),(520,2380),(600,2620),(700,2400),(660,2560),(780,2520)]; tag=np.zeros((m,n),np.uint8); cv2.polylines(tag,[np.array(P)],False,255,15,cv2.LINE_AA); tag=cv2.GaussianBlur(tag,(0,0),2)/255.      # rabisco de pincel, sem ler nada
    cor=mx(cor,A3(.26,.25,.27),ri/255.*.7); cor=mx(cor,A3(.62,.60,.56),tag*ss(.25,.5,c_)*.85); ad=(np.abs(np.arange(n)[None]-790)<105)&(np.abs(np.arange(m)[:,None]-3010)<120); ar=cartaz(3,210,240); y0,x0=3010-120,790-105; ro=ss(.40,.44,c_[y0:y0+240,x0:x0+210]*.4+b[y0:y0+240,x0:x0+210]*.6+.05); cor[y0:y0+240,x0:x0+210]=mx(cor[y0:y0+240,x0:x0+210],ar*.8,ro); textura('totem',cor,.00008*(d_2-.5)-.00008*ri/255.+.00012*tag,.30+.30*po+.12*(b-.5)+.2*tag,0.,px,py); jpg('T_cruz_totem_luz',u8((np.asarray(lu).astype(f4)/255*(1-.6*po)*(1-tag*.8))[...,None]*(np.asarray(im).astype(f4)/255)**2.2)**1)
# ---------------------------------------------- malha
def tubo(P,R,vs,n=28,u=1.,voltas=1.):      # P caminho, R raio, vs a coordenada v de cada anel
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); a=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([1.,0,0]); N=[]; 
    for t in T: a=a-t*(a@t); a/=np.linalg.norm(a); N.append(a.copy())
    N=np.array(N); B=np.cross(T,N); w=np.linspace(0,2*np.pi,n+1); R=np.broadcast_to(R,len(P)); V=P[:,None]+R[:,None,None]*(np.cos(w)[None,:,None]*N[:,None]+np.sin(w)[None,:,None]*B[:,None]); I=np.arange(len(P)*(n+1)).reshape(-1,n+1); return dict(P=V.reshape(-1,3),UV=np.stack(np.broadcast_arrays(w[None]/(2*np.pi)*u,np.asarray(vs,float)[:,None]),-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)[:,::1])
def tampa(c,R,n=28,cima=1,uv=1.): w=np.linspace(0,2*np.pi,n,endpoint=False)*-cima; P=np.r_[[c],np.array(c)+np.stack([R*np.cos(w),0*w,R*np.sin(w)],1)]; return dict(P=P,UV=P[:,[0,2]]*uv,F=np.array([(0,i+1,(i+1)%n+1,(i+1)%n+1) for i in range(n)]))
def caixa(c,m,bis=.004,giro=0.,uv=None,seg=1):      # caixa chanfrada; uv(pontos, normal) opcional
    c=np.array(c,float); m=np.array(m,float)/2; P=[];U=[];F=[]; b=0
    for e in range(3):
        for s in(-1,1):
            i,j=(e+1)%3,(e+2)%3; q=np.array([[-1,-1],[1,-1],[1,1],[-1,1]]); q=q if s>0 else q[::-1]; V=np.zeros((4,3)); V[:,e]=s*m[e]; V[:,i]=q[:,0]*(m[i]-bis); V[:,j]=q[:,1]*(m[j]-bis); P.append(V); U.append(uv(V,e,s) if uv else V[:,[i,j]]); F.append([b,b+1,b+2,b+3]); b+=4
    V=np.concatenate(P); 
    for e in range(3):      # quinas
        i,j=(e+1)%3,(e+2)%3
        for si in(-1,1):
            for sj in(-1,1): q=np.zeros((4,3)); q[:,e]=np.array([-1,1,1,-1])*(m[e]-bis); q[:2,i]=si*m[i]; q[:2,j]=sj*(m[j]-bis); q[2:,i]=si*(m[i]-bis); q[2:,j]=sj*m[j]; q=q if si*sj<0 else q[::-1]; P.append(q); U.append(q[:,[e,i]] if not uv else np.repeat(uv(q,e,1)[:1],4,0)); F.append([b,b+1,b+2,b+3]); b+=4
    V=np.concatenate(P); F=np.array(F); n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); fora=(n*V[F].mean(1)).sum(1); F[fora<0]=F[fora<0][:,::-1]; g=giro; X=V.copy(); X[:,0]=V[:,0]*math.cos(g)+V[:,2]*math.sin(g); X[:,2]=-V[:,0]*math.sin(g)+V[:,2]*math.cos(g); return dict(P=X+c,UV=np.concatenate(U),F=F)
def parafuso(x,z,y,r=.013,h=.022,comp=.02): w=np.linspace(0,2*np.pi,7); A=tubo([(x,y,z),(x,y+h,z)],r,[0,.02],6); return [A,tampa((x,y+h,z),r,6),tubo([(x,y+h,z),(x,y+h+comp,z)],r*.5,[0,.02],8),tampa((x,y+h+comp,z),r*.5,8),tubo([(x,y,z),(x,y+.003,z)],r*1.7,[0,.01],16),tampa((x,y+.003,z),r*1.7,16)]
def vira(L,f): return [dict(g,P=f(g['P'])) for g in L]
def junta(L):
    b=0; P=[];U=[];N=[];F=[]
    for g in L: f=np.asarray(g['F']); P.append(g['P']); U.append(g['UV']); N.append(normais(g['P'],f)); F.append(f+b); b+=len(g['P'])
    return dict(P=np.concatenate(P),UV=np.concatenate(U),N=np.concatenate(N),F=np.concatenate(F))
certo=lambda g:g      # orientação conferida no fim por volume
def vol(g): P,F=g['P'],np.asarray(g['F']); return float(np.einsum('ij,ij->i',P[F[:,0]],np.cross(P[F[:,1]],P[F[:,2]])).sum()+np.einsum('ij,ij->i',P[F[:,0]],np.cross(P[F[:,2]],P[F[:,3]])).sum())/6
TB=lambda *a,**k:(lambda g:g if vol(g)>0 or True else g)(tubo(*a,**k))
def coluna():      # 6,2 m, braço de 4,6 m para -X; frente do foco em +Z
    y=np.r_[np.linspace(0,3,13)]; rb=lambda y:.092-.0052*y; B=[tubo(np.stack([0*y,y,0*y],1),rb(y),1-y/3,36)]; w=np.linspace(0,np.pi/2,14); R=1.15; cur=np.concatenate([np.stack([0*np.linspace(3,4.85,8),np.linspace(3,4.85,8),0*np.linspace(3,4.85,8)],1),np.stack([-R+R*np.cos(w),4.85+R*np.sin(w),0*w],1)[1:],np.stack([np.linspace(-1.35,-4.6,14),6.0+.16*np.sin(np.linspace(0,np.pi/2,14)),np.zeros(14)],1)]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(cur,axis=0),axis=1))]; A=[tubo(cur,.0764-.0046*s,3+s,32,.5)]; ym=6.16
    A+=[tampa((0,0,0),.01),tubo([(-4.6,ym,0),(-4.606,ym,0)],[.041,.001],[0,.04],32),tubo([(-4.45,ym+.09,0),(-4.45,ym-1.02,0)],.030,[0,1.1],20,.2),tampa((-4.45,ym+.09,0),.030,20),tampa((-4.45,ym-1.02,0),.030,20,-1)]; A+=[caixa((-4.45,ym,0),(.12,.13,.13),.006)]; B2=[caixa((0,.010,0),(.40,.020,.40),.003)]
    for i in range(4): g=i*np.pi/2; c,t=math.cos(g),math.sin(g); q=np.array([[.085,.02],[.185,.02],[.185,.045],[.088,.20]]); Pf=[np.stack([q[:,0]*c-o*t,q[:,1],q[:,0]*t+o*c],1) for o in(-.004,.004)]; P=np.concatenate(Pf); F=[[0,1,2,3],[7,6,5,4]]+[[a,a+4,(a+1)%4+4,(a+1)%4] for a in range(4)]; P=P; g_=dict(P=P,UV=P[:,[0,1]],F=np.array(F)); g_=g_ if vol(g_)>0 else dict(g_,F=g_['F'][:,::-1]); B2.append(g_)
    Bz=[]; [Bz.extend(parafuso(a*.155,b*.155,.020)) for a in(-1,1) for b in(-1,1)]; w=np.linspace(-.42,.42,13); po=[(o,yy) for yy in(.52,.525,.905,.91) for o in(0,)]; ry=lambda yy,o:rb(yy)+o; pr=[(.52,.000),(.523,.005),(.907,.005),(.91,.000)]; P=np.array([[(ry(yy,o)*math.sin(a),yy,ry(yy,o)*math.cos(a)) for a in w] for yy,o in pr]); I=np.arange(P.shape[0]*P.shape[1]).reshape(P.shape[:2]); B2.append(dict(P=P.reshape(-1,3),UV=np.stack([P[...,0],P[...,1]],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4))); In=[tubo([(0,yy,0),(0,yy+.019,0)],rb(yy)+.0018,[0,.02],36) for yy in(2.03,2.10,2.62,2.69)]+[tubo([(-4.45,yy,0),(-4.45,yy+.016,0)],.0325,[0,.02],24) for yy in(ym-.88,ym-.30)]
    t=np.linspace(0,1,16); cb=np.stack([-4.32-.10*t+.06*np.sin(np.pi*t),ym-.03-.42*t-.10*np.sin(np.pi*t),.045+.07*np.sin(np.pi*t)],1); Bo=[tubo(cb,.007,t*.6,8)]; t=np.linspace(0,1,18); cb=np.stack([.04+.05*np.sin(np.pi*t),2.98-.42*t,.075+.085*np.sin(np.pi*t*.9)],1); Bo+=[tubo(cb,.007,t*.6,8)]; return dict(mastro=junta(B),aco=junta(A+B2),galva=junta(Bz+In),borracha=junta(Bo))
def poste():      # avenida: 10,4 m, dois braços em Z
    y=np.linspace(0,3,16); rb=lambda y:.150-.0082*y; G=[tubo(np.stack([0*y,y+.10,0*y],1),rb(y),1-y/3,48)]; y=np.linspace(3,10.0,22); A=[tubo(np.stack([0*y,y+.10,0*y],1),rb(y),y,40),tampa((0,10.1,0),rb(10.),40)]
    for s in(-1,1): t=np.linspace(0,1,20); c=np.stack([0*t,9.55+.88*np.sin(t*np.pi/2)**.9,s*(1.18*(1-np.cos(t*np.pi/2)))],1); A.append(tubo(c,.036-.004*t,t*1.6,20,.25)); A.append(caixa((0,10.44,s*1.38),(.28,.075,.56),.016)); [A.append(caixa((k*.032-.112,10.49,s*1.34),(.007,.035,.36),.001)) for k in range(8)]; A.append(tubo([(0,9.47,0),(0,9.66,0)],rb(9.55)+.012,[0,.2],36))
    A.append(caixa((0,.112,0),(.56,.028,.56),.004)); Bz=[]; [Bz.extend(parafuso(.225*math.cos(a),.225*math.sin(a),.126,.018,.030,.035)) for a in np.arange(4)*np.pi/2+np.pi/4]; Le=[caixa((0,10.401,s*1.40),(.20,.006,.42),.001) for s in(-1,1)]; w=np.linspace(-.36,.36,13); pr=[(.55,.0),(.553,.006),(1.047,.006),(1.05,.0)]; P=np.array([[((rb(yy)+o)*math.sin(a),yy+.1,(rb(yy)+o)*math.cos(a)) for a in w] for yy,o in pr]); I=np.arange(52).reshape(4,13); A.append(dict(P=P.reshape(-1,3),UV=P[...,:2].reshape(-1,2),F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4))); In=[tubo([(0,yy,0),(0,yy+.019,0)],rb(yy-.1)+.0025,[0,.02],48) for yy in(2.40,2.95)]
    w=np.linspace(0,2*np.pi,49); q=.40+.012*np.sin(w*5); pr=[(1.02,-.25),(1.,.085),(.965,.10),(0,.10)]; P=np.array([[(k*a*math.cos(b),yy,k*a*math.sin(b)) for a,b in zip(q,-w)] for k,yy in pr]); I=np.arange(4*49).reshape(4,49); Co=dict(P=P.reshape(-1,3),UV=np.stack([P[...,0]+P[...,1]*.5,P[...,2]+P[...,1]],-1).reshape(-1,2)/2,F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)); return dict(galva_baixo=junta(G),galva=junta(A+Bz+In),led=junta(Le),concreto=junta([Co]))
def totem():
    uv=lambda V,e,s:np.stack([.5+s*V[:,0]/.72*.995,.5-V[:,1]/3.1*.998],1) if e==2 else np.stack([V[:,0]*0+.02,.5-V[:,1]/3.1*.99],1); C=caixa((0,1.62,0),(.72,3.1,.16),.006,0,uv); f=C['F']; al=[caixa((s*.366,1.62,0),(.022,3.12,.185),.004) for s in(-1,1)]+[caixa((0,3.185,0),(.76,.03,.20),.006),caixa((0,.055,0),(.80,.03,.30),.004)]; bz=[]; [bz.extend(parafuso(a*.35,b*.11,.07,.010,.016,.014)) for a in(-1,1) for b in(-1,1)]; return dict(totem=junta([C]),galva=junta(al+bz))
def grelha():      # quatro painéis de 1 m sobre um poço escuro; um deles está solto
    L=[];Q=[];PO=[]; W=.60; x0=-2.
    for k in range(4):
        cx=x0+.5+k; inc=(lambda P,cx=cx:P+np.stack([0*P[:,0],np.where(P[:,2]<0,0,1)*0+.020*(P[:,2]+W)/(2*W)+.012*(P[:,0]-cx),0*P[:,0]],1)) if k==2 else (lambda P:P); M=[]
        for z in np.arange(-W+.02,W-.01,.030): M.append(caixa((cx,-.0175,z),(.955,.035,.0045),.0006))
        for x in np.arange(cx-.45,cx+.46,.10): M.append(caixa((x,-.004,0),(.007,.007,1.17),.001))
        for s in(-1,1): M+=[caixa((cx,-.018,s*(W-.004)),(.985,.040,.006),.001),caixa((cx+s*.489,-.018,0),(.006,.040,1.19),.001)]
        L+=vira(M,inc)
    Q=[caixa((0,-.022,s*(W+.018)),(4.10,.048,.030),.002) for s in(-1,1)]+[caixa((s*2.028,-.022,0),(.030,.048,1.20),.002) for s in(-1,1)]+[caixa((x,-.075,0),(.05,.06,1.2),.002) for x in(-1.,0.,1.)]
    a,b,h=2.03,.62,1.6; V=np.array([(-a,-.04,-b),(a,-.04,-b),(a,-.04,b),(-a,-.04,b),(-a,-h,-b),(a,-h,-b),(a,-h,b),(-a,-h,b)]); 
    for q in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)): P=V[list(q)]; n=np.cross(P[2]-P[0],P[3]-P[1]); q_=[0,1,2,3] if n@(np.array([0,-.8,0])-P.mean(0))>0 else [3,2,1,0]; PO.append(dict(P=P,UV=np.array([(0,0),(np.linalg.norm(P[1]-P[0])/2,0),(np.linalg.norm(P[1]-P[0])/2,np.linalg.norm(P[2]-P[1])/2),(0,np.linalg.norm(P[2]-P[1])/2)]),F=np.array([q_])))
    r=np.random.default_rng(5); X=[]
    for _ in range(46):      # lixo no fundo: papel, copo amassado, folha
        x,z=r.uniform(-1.9,1.9),r.uniform(-.55,.55); s=r.uniform(.03,.10); n=5; U,Vv=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); g=r.random()*6; y=-h+.015+.35*s*r.random((n,n)); X.append(dict(P=np.stack([x+s*(U*math.cos(g)-Vv*.7*math.sin(g)),y,z+s*(U*math.sin(g)+Vv*.7*math.cos(g))],-1).reshape(-1,3),UV=np.stack([.5+0*U,.5+0*U],-1).reshape(-1,2)*0+np.array([(r.choice([4,8,9,11,12,13,14])%8+.5)/8,(r.choice([0,1])+.5)/8]),F=np.stack([(I:=np.arange(25).reshape(5,5))[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)))
    return dict(grade=junta(L),galva=junta(Q),poco=junta(PO),miudo=junta(X))
# ---------------------------------------------- focos: mesmos triângulos e materiais do semaforo.glb da Rua, separados por peça
def separa():
    b=open(RUA+'/semaforo.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bb=b[28+n:]
    def ac(i): a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; return np.frombuffer(bb,{5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']],a['count']*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']],v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']])
    from cores import D as CO
    for m in j['materials']:      # cor, rugosidade e metal que faltavam no arquivo da Rua; um pouco da sujeira já misturada
        q=CO['semaforo'].get(m['name']); g=.16*q['sujeira'] if q else 0
        if q: m['pbrMetallicRoughness']=dict(baseColorFactor=[round(a*(1-g)+b_*g,4) for a,b_ in zip(q['cor'],q['cor_da_sujeira'])]+[1],roughnessFactor=round(min(1,q['rugosidade']+.12*q['sujeira']),3),metallicFactor=q['metal'])
        if m['name'].startswith(('lente_','ped_')): m['emissiveFactor']=[0,0,0]; m.get('extensions',{}).pop('KHR_materials_emissive_strength',None)      # apagadas: quem acende é o jogo
    S_={k:[] for k in('foco_carro','foco_pedestre','coluna_pedestre')}
    for p in j['meshes'][0]['primitives']:
        P=ac(p['attributes']['POSITION']); I=ac(p['indices']).reshape(-1,3).astype(int); k=np.unique(P.round(5),axis=0,return_inverse=True)[1].ravel(); J=k[I]; N=k.max()+1; _,l=connected_components(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(N,N)),False); L=l[J[:,0]]; lo=np.full((l.max()+1,3),9.); hi=-lo; np.minimum.at(lo,L,P[I].min(1)); np.maximum.at(hi,L,P[I].max(1)); q=np.where((lo[:,1]>1.80)&(lo[:,0]>.005)&(hi[:,0]>.15)|(lo[:,1]>1.95)&(lo[:,0]>.055),1,np.where(lo[:,1]>1.80,0,2)); 
        mt=j['materials'][p['material']]['name']; q=np.where((mt=='borracha')&(lo[:,1]<1.95)&(lo[:,1]>1.7),1,q) if mt=='borracha' else q
        for t,nm in enumerate(S_): m=q[L]==t; S_[nm].append((p,I[m])) if m.any() else None
    at_=lambda p:[(('COLOR_0' if k=='COLOR_1' else k),i) for k,i in p['attributes'].items() if not(k=='COLOR_0' and 'COLOR_1' in p['attributes'])]      # a sujeira sobe para o canal que a Unreal lê
    for nm,G in S_.items():
        B=bytearray();V=[];A=[];pr=[];tot=0
        def poe(a,tipo,comp,nz=False,mm=False):
            while len(B)%4: B.append(0)
            V.append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes)); B.extend(a.tobytes()); d=dict(bufferView=len(V)-1,componentType=comp,count=a.size if tipo=='SCALAR' else len(a),type=tipo); d.update(normalized=True) if nz else 0
            if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
            A.append(d); return len(A)-1
        for p,I in G: us,inv=np.unique(I,return_inverse=True); pr.append(dict(attributes={k:poe(np.ascontiguousarray(ac(i)[us]),j['accessors'][i]['type'],j['accessors'][i]['componentType'],j['accessors'][i].get('normalized',False),k=='POSITION') for k,i in at_(p)},indices=poe(inv.astype('<u4').ravel(),'SCALAR',5125),material=p['material'])); tot+=len(I)
        o=dict(asset=dict(version='2.0',generator='Cr1me Hed1ondo, Rua e Materiais'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=nm,mesh=0)],meshes=[dict(name=nm,primitives=pr)],materials=j['materials'],accessors=A,bufferViews=V,buffers=[dict(uri=nm+'.bin',byteLength=len(B))],extensionsUsed=['KHR_materials_clearcoat']); open(f'{PE}/{nm}.bin','wb').write(B); json.dump(o,open(f'{PE}/{nm}.gltf','w'),ensure_ascii=False); P=np.concatenate([ac(p['attributes']['POSITION'])[I.ravel()] for p,I in G]); print(nm,tot,'tri',P.min(0).round(2),P.max(0).round(2),round(len(B)/1e6,1),'MB')
if __name__=='__main__':
    if 'malha' not in sys.argv:
        mastro('mastro',(.022,.024,.026),(.040,.042,.044),.53,3,9,.05,.46,.22); mastro('galva_baixo',(.24,.245,.25),(.36,.365,.37),.90,4,12,.72,.48,.16); chapa('aco',(.022,.024,.026),(.042,.044,.046),5,.05,.46); chapa('galva',(.22,.225,.23),(.34,.345,.35),6,.75,.47); chapa('grade',(.11,.105,.10),(.24,.235,.225),7,.7,.52,.05); tex_totem()
    separa(); C='../T_cruz_concreto'; MA={'mastro':{},'aco':{},'galva':{},'galva_baixo':{},'grade':{},'borracha':dict(tex=None,cor=[.018,.018,.018,1],metal=0,rug=.75),'led':dict(tex=None,cor=[.9,.92,.95,1],metal=0,rug=.3,brilho=[1,1,1],forca=30),'concreto':dict(tex=C),'poco':dict(tex=C,cor=[.16,.14,.12,1]),'miudo':dict(tex='../T_cruz_miudo'),'totem':dict(luz='T_cruz_totem_luz.jpg')}
    for nome,fn in(('coluna_carro',coluna),('poste_avenida',poste),('totem',totem),('grelha',grelha)): g=fn(); print({k:round(vol(v)*1e3,2) for k,v in g.items()}); gltf(nome,[dict(nome=nome,mat=k,**v) for k,v in g.items()],{k:MA[k] for k in g})
