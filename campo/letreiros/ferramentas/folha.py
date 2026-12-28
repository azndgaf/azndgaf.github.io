"""Atlas de ramo com folha fotografada (ambientCG Leaf001, CC0), mesmo recorte de quadros do atlas da Obra: 1024, quatro espécies de 512, 1 m por quadro.
folhas_cor.webp: refletância da face que aparece (sRGB). folhas_alfa.webp: recorte. folhas_det.webp: R,G inclinação da folha (128 = plana), B quanto a luz atravessa (nervura e folha dobrada escurecem)."""
import cv2, numpy as np, os
A=os.path.dirname(os.path.abspath(__file__)); F=A+'/../fonte/'; O=A+'/../folha/'; R=np.random.default_rng(11); S=2; Q=512*S
lin=lambda a:(a.astype(np.float32)/255)**2.2
cor=lin(cv2.imread(F+'folha_larga_cor.webp')); al=cv2.imread(F+'folha_larga_alfa.webp',0)
def estica(x0,x1):
    """abre a folha da foto num retângulo: comprimento na vertical, largura de borda a borda; assim ela veste qualquer contorno"""
    a=al[:,x0:x1]>128; c=cor[:,x0:x1]; lg=a.sum(1); ys=np.where(lg>26)[0]; y0,y1=ys.min(),ys.max(); mx=np.zeros((512,256),np.float32); my=mx.copy()
    for i in range(512):
        y=y1-(i+.5)/512*(y1-y0); xs=np.where(a[int(y)])[0]; l,r=xs.min()+3,xs.max()-3; mx[i]=np.linspace(l,r,256); my[i]=y
    return cv2.remap(c,mx,my,cv2.INTER_LINEAR)
esq,dir_=estica(0,512),estica(512,1024); print('claro esq/dir',esq.mean((0,1))[::-1].round(3),dir_.mean((0,1))[::-1].round(3))
# a da direita é a face de cima (lisa, nervura afundada); a da esquerda é o verso (nervura saltada). Nível levado à refletância de folha adulta de rua
def nivel(f,alvo,sat): l=f@np.array([.07,.72,.21],np.float32); l=l/l.mean(); l=1+(l-cv2.GaussianBlur(l,(0,0),60))*1.15; t=np.array(alvo,np.float32); c=f/f.mean((0,1)); return np.clip(l[...,None]*t*(1+(c/np.maximum(c.mean(2,keepdims=True),.05)-1)*sat),0,1)
cima=nivel(dir_,(.024,.082,.043),.35); verso=nivel(esq,(.070,.140,.098),.25); lv=esq@np.array([.07,.72,.21],np.float32); nerv=np.clip((lv/cv2.GaussianBlur(lv,(0,0),9)-1)*3.2,0,1)
t=(np.arange(512)+.5)/512
ESP=[dict(L=36,W=12,f=lambda t:np.sin(np.pi*t**.80)**.75,modo='penada',n=5,N=2.0),dict(L=50,W=17,f=lambda t:np.sin(np.pi*t**.72)**.80*(1-.25*t),modo='alterna',n=7,N=1.7),dict(L=15,W=4.6,f=lambda t:np.sin(np.pi*t**.9)**.45,modo='penada',n=11,N=3.0),dict(L=66,W=8.5,f=lambda t:np.sin(np.pi*t**.82)**.85,modo='alterna',n=6,N=2.2)]
def selo(e,L,W,curva,vira,tor):
    """uma folha pronta para colar: cor, alfa, inclinação, passagem de luz. Deitada para +x, base em (m,m)"""
    L*=S;W*=S; h=int(W*2+abs(curva)*L+8); w=int(L+8); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx-3)/L; m=h/2; ec=curva*L*(np.clip(u,0,1)**2-.5*np.clip(u,0,1)); hw=W*np.interp(u,t,e['f'](t),left=0,right=0); v=(yy-m-ec)/np.maximum(hw,1e-3); a=np.clip((1-np.abs(v))*np.maximum(hw,0)+.5,0,1)*((u>0)&(u<1)); mx,my=(np.clip(v,-1,1)*.5+.5)*255,np.clip(u,0,1)*511
    sm=max(.1,512/max(L,1)/2.2); f=lambda I:cv2.remap(cv2.GaussianBlur(I,(0,0),sm),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); c=f(verso if vira else cima); n=f(nerv); c=c*(1+.10*np.clip(v,-1,1)*tor)[...,None]; talo=(np.abs(v)*hw<.55*S)&(u<.9); c[talo]=c[talo]*.75+np.array([.05,.16,.11])*.25*(1.2 if vira else 1)
    # dobra em V suave e curva para baixo na ponta
    ny=np.clip(v,-1,1)*.45*(-1 if vira else 1); nx=(u-.35)*.55; return c,a.astype(np.float32),np.stack([nx,ny],2).astype(np.float32),np.clip(.92-.55*n-.25*talo,0,1).astype(np.float32),m
C=np.zeros((2*Q,2*Q,3),np.float32); AL=np.zeros((2*Q,2*Q),np.float32); I=np.zeros((2*Q,2*Q,2),np.float32); T=np.zeros((2*Q,2*Q),np.float32)
def cola(q,e,x,y,ang,L,W,claro):
    qx,qy=(q%2)*Q,(q//2)*Q; vira=R.random()<.16; vel=R.random(); c,a,i,p,m=selo(e,L,W,(R.random()-.5)*.35,vira,(R.random()-.5)*2); enc=.55+.45*abs(np.cos(R.random()*2.6)); co,si=np.cos(ang),np.sin(ang); M=np.array([[co,-si*enc,0],[si,co*enc,0]],np.float32); r=int(L*S*1.15+6); X,Y=int(x),int(y); x0,x1,y0,y1=max(X-r,qx+2),min(X+r,qx+Q-2),max(Y-r,qy+2),min(Y+r,qy+Q-2)
    if x1-x0<4 or y1-y0<4:return
    M[:,2]=[x-x0-(M[0,0]*3+M[0,1]*m),y-y0-(M[1,0]*3+M[1,1]*m)]; wa=lambda z:cv2.warpAffine(z,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); a2=wa(a); 
    if a2.max()<.3:return
    s=slice(y0,y1),slice(x0,x1); b=cv2.GaussianBlur(a2,(0,0),2.2*S)*.42; C[s]*=(1-b)[...,None]; T[s]*=(1-.62*a2) # a de cima sombreia e a de baixo passa menos luz
    k=claro*(.80+.40*R.random()); tint=np.array([1,1,1],np.float32)
    if vel<.045: tint=np.array([.75,1.75,2.7],np.float32) # folha velha, amarelada
    elif vel<.16: tint=np.array([1.05,1.28,1.45],np.float32) # broto novo, mais claro
    w=a2[...,None]; C[s]=C[s]*(1-w)+wa(c)*k*tint*w; i2=wa(i); rot=np.stack([i2[...,0]*co-i2[...,1]*si,i2[...,0]*si+i2[...,1]*co],2)+(R.random(2)-.5)*.9; I[s]=I[s]*(1-w)+rot.astype(np.float32)*w; sob=AL[s]; T[s]=T[s]*(1-a2)+wa(p)*a2*(1-.45*sob); AL[s]=np.maximum(AL[s],a2)
def galho(P,w,q):
    p=np.round(np.array(P)*16).astype(np.int32); m=np.zeros((2*Q,2*Q),np.uint8); cv2.polylines(m,[p],False,255,max(1,round(w*S)),cv2.LINE_AA,4); k=m>127; k[:, :(q%2)*Q+4]=0; k[:, (q%2+1)*Q-4:]=0; k[:(q//2)*Q+4]=0; k[(q//2+1)*Q-4:]=0; C[k]=[.022,.034,.046]; AL[k]=1; T[k]=0; I[k]=0
velho=cv2.imread(A+'/../../obra/tex/folhas_alfa.webp',0)
for q,e in enumerate(ESP):
    X,Y=(q%2)*Q+Q/2,(q//2)*Q+Q/2; lob=[(R.random()*6.283,.06+R.random()*.1) for _ in range(5)]; raio=lambda a:222*S*(.86+sum(k*np.sin(a*(i+2)+f) for i,(f,k) in enumerate(lob))); G=[]
    for b in range(9):
        a=b/9*6.283+R.random()*.5; l=min(raio(a),236*S)*(.8+.2*R.random()); cv=(R.random()-.5)*.9; P=lambda t,a=a,l=l,cv=cv:(X+np.cos(a+cv*(1-t))*l*t,Y+np.sin(a+cv*(1-t))*l*t,a+cv*(1-t)); G.append((P,l,1.6))
        for s in range(4): t0=.25+.18*s; x0,y0,k0=P(t0); k1=k0+(1 if s%2 else -1)*(.5+.4*R.random()); l1=l*(.5-.09*s); G.append((lambda t,x0=x0,y0=y0,k1=k1,l1=l1:(x0+np.cos(k1)*l1*t,y0+np.sin(k1)*l1*t,k1),l1,1.))
    alvo=(velho[(q//2)*512:(q//2+1)*512,(q%2)*512:(q%2+1)*512]>110).mean(); sq=(slice((q//2)*Q,(q//2+1)*Q),slice((q%2)*Q,(q%2+1)*Q))
    for cam,(cl,fr) in enumerate([(.60,.62),(.84,.90),(1.06,1.)]):
        if cam==1: [galho([P(z)[:2] for z in np.linspace(0,1,12)],w,q) for P,l,w in G]
        for _ in range(4000):
            if (AL[sq]>.4).mean()>=alvo*fr*(1.12 if e['modo']=='penada' else 1) and _>([6,8,14] if e['modo']=='penada' else [50,60,110])[cam]: break
            P,l,w=G[R.integers(len(G))]; tt=min(1,.03+.98*R.random()**.85); x,y,k=P(tt)
            if e['modo']=='penada':
                d=k+(1 if R.random()<.5 else -1)*(.4+R.random()*.8); n=e['n']; ps=e['L']*S*(.42 if e['L']<20 else .5); E=[]; 
                for j in range(n+1): E.append((x,y)); x+=np.cos(d)*ps; y+=np.sin(d)*ps; d+=(R.random()-.5)*.10
                if cam: galho(E,.5,q)
                for j,(a_,b_) in enumerate(E[1:]):
                    for sd in(-1,1): z=1-.35*abs(j/n-.45); cola(q,e,a_,b_,d+sd*(1.05-.35*j/n),e['L']*z*(.9+.2*R.random()),e['W']*z,cl)
                cola(q,e,*E[-1],d,e['L']*.8,e['W']*.8,cl)
            else:
                g=.7+.55*R.random(); cola(q,e,x+(R.random()-.5)*10,y+(R.random()-.5)*10,k+(1 if R.random()<.5 else -1)*(.4+R.random()*.8),e['L']*g,e['W']*g,cl)
    print(q,'cobertura',round(float((AL[sq]>.4).mean()),3),'antes',round(float(alvo),3))
z=lambda a:cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA); al2=z(AL); w=(al2>.5).astype(np.float32)[...,None]; vaza=lambda c:np.where(w>0,c,cv2.blur(c*w,(61,61))/np.maximum(cv2.blur(w,(61,61)),1e-3)[...,None]); c=vaza(z(C)/np.maximum(al2,.3)[...,None]); d=vaza(np.dstack([z(I)*.5+.5,z(T)])); d[cv2.blur(w,(61,61))<.002]=(.5,.5,.3)
q=lambda v:[cv2.IMWRITE_WEBP_QUALITY,v]; u8=lambda a:np.clip(a*255+.5,0,255).astype(np.uint8); cv2.imwrite(O+'folhas_cor.webp',u8(np.clip(c,0,1)**(1/2.2)),q(90)); cv2.imwrite(O+'folhas_alfa.webp',u8(al2),q(88)); cv2.imwrite(O+'folhas_det.webp',u8(d[...,::-1]),q(88))
m=al2>.5; print('refletância média',c[m].mean(0)[::-1].round(3),'passa',float(d[...,2][m].mean().round(2)))
