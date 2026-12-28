"""Moedas: relevo, cor e aspereza de cada face, 512 px. R relevo, G aspereza, B oclusão."""
import numpy as np,cv2,math,sys,os; import nota as N,figuras as F; import cairocffi as cairo; from PIL import Image
K=1024; O=os.environ.get('SAI','/home/claude/repo/campo/marca/dinheiro')
MO={5:('bronze',18.5,F.beta,(-.06,-.18,1.04,1.1),'CINCO'),10:('bronze',20.5,F.pombo,(-.16,-.14,.80,.72),'DEZ'),25:('niquel',22.5,F.galinha,(-.10,-.06,.62,.98),'VINTE E CINCO'),50:('niquel',25,F.gato,(.46,-.14,1.10,.94),'CINQUENTA'),100:('latao',27,F.caramelo,(.05,-.05,.98,.52),'UM REAL')}
COR=dict(bronze=(128,96,76),niquel=(150,147,140),latao=(148,131,94))
def tela(): s=cairo.ImageSurface(cairo.FORMAT_A8,K,K); c=cairo.Context(s); c.scale(K/100,K/100); return s,c
def le(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(K,s.get_stride())[:,:K].astype(np.float32)/255.
def arco(c,t,f,h,r,meio,esp,baixo=False):
    w=[N.mede(q,f,h,0) for q in t]; tot=sum(w)+esp*h*(len(t)-1); a=meio-(tot/2/r)*(-1 if baixo else 1)
    for q,x in zip(t,w):
        d=(x/2)/r*(-1 if baixo else 1); a+=d; c.save(); c.translate(50+r*math.cos(a),50+r*math.sin(a)); c.rotate(a+(-math.pi/2 if baixo else math.pi/2)); N.letra(c,q,f,h,0,0 if not baixo else h*.70,'m',0); c.restore(); a+=d+esp*h/r*(-1 if baixo else 1)
def macio(m,a): d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); return np.clip(d/a,0,1)**.6
def face(v,cara,sem):
    metal,dm,bic,cx,nome=MO[v]; r=np.random.RandomState(sem); yy,xx=(np.mgrid[0:K,0:K].astype(np.float32)-K/2)/K*100; R=np.hypot(xx,yy); H=np.zeros((K,K),np.float32)
    aro=np.clip((R-45.6)/.8,0,1)*np.clip((49.6-R)/1.2,0,1); H+=aro*.95; s,c=tela()
    for i in range(96): a=i*2*math.pi/96; c.arc(50+44.1*math.cos(a),50+44.1*math.sin(a),.62,0,7); c.fill()
    per=le(s); H=np.maximum(H,macio(per,6)*.55); s,c=tela()
    if cara:
        num=str(v) if v<100 else '1'; h=dict([(1,38),(2,34)])[len(num)]; N.letra(c,num,N.NUM,h,50,50+h*.36,'m',-.01); g=le(s); H=np.maximum(H,macio(g,20)*.85); s,c=tela(); arco(c,'TESOURO DA GAROA',N.CAP,5.4,34.6,-math.pi/2,.16); arco(c,'CENTAVOS' if v<100 else 'REAL',N.CAP,5.4,38.4,math.pi/2,.22,True)
    else:
        x0,y0,x1,y1=cx; L,M,th=bic(40); hh,ww=L.shape; p=int(max(hh,ww)*.3); L,M=[cv2.copyMakeBorder(np.ascontiguousarray(a).astype(np.float32),p,p,p,p,cv2.BORDER_CONSTANT,value=0) for a in(L,M)]; a=[p+int(y0*hh),p+int(y1*hh),p+int(x0*ww),p+int(x1*ww)]; L,M=L[a[0]:a[1],a[2]:a[3]],M[a[0]:a[1],a[2]:a[3]]; q=min(K*.56/L.shape[0],K*.62/L.shape[1]); L,M=[cv2.resize(z,None,fx=q,fy=q,interpolation=cv2.INTER_AREA) for z in(L,M)]; h,w=L.shape
        # recorte redondo: o bicho morre dentro do campo da moeda
        Y,X=int(K*.505-h/2),int(K*.5-w/2); LL=np.zeros((K,K),np.float32);MM=LL.copy(); LL[Y:Y+h,X:X+w]=L; MM[Y:Y+h,X:X+w]=M; MM*=np.clip((32.5-R)/1.2,0,1); d=macio(MM,85); det=cv2.GaussianBlur(LL,(0,0),2.2)-cv2.GaussianBlur(LL,(0,0),30); H=np.maximum(H,np.clip(d*.62+det*(1.15 if v==100 else .8)*np.clip(d*2,0,1)+.05*(MM>.5),0,1.1)); arco(c,'MOEDA DE JOGO',N.CAP,5.0,35.2,-math.pi/2,.18); arco(c,'SEM VALOR',N.CAP,5.0,38.8,math.pi/2,.20,True)
    H=np.maximum(H,macio(le(s),5)*.55); H=cv2.GaussianBlur(H,(0,0),1.3); B=H-cv2.GaussianBlur(H,(0,0),16); oc=np.clip(1+1.7*np.minimum(cv2.GaussianBlur(H,(0,0),1)-cv2.GaussianBlur(H,(0,0),9),0),.25,1)
    # uso: risco fino em toda direção, pancada na borda, pátina no fundo, brilho no alto
    ri=np.zeros((K,K),np.uint8)
    for i in range(420): x,y=r.uniform(0,K,2); a=r.uniform(0,6.3); l=r.gamma(1.3,42); cv2.line(ri,(int(x),int(y)),(int(x+l*math.cos(a)),int(y+l*math.sin(a))),int(r.uniform(40,170)),1,cv2.LINE_AA)
    ri=ri/255.; ru=sum(cv2.resize(r.randn(K//e+2,K//e+2).astype(np.float32),(K,K),interpolation=cv2.INTER_CUBIC)*q for e,q in((150,.5),(40,.3),(9,.2)))
    alto=np.clip(cv2.GaussianBlur(H,(0,0),2)*1.3,0,1); pat=np.clip((1-alto)*.62+.10*ru+(1-oc)*.9,0,1); C=np.array(COR[metal],np.float32)/255.; esc=C*np.array([.36,.33,.30]) if metal!='niquel' else C*np.array([.46,.45,.43]); cor=C[None,None]*(1.10-.0*alto[...,None])*(1-pat[...,None]*.72)+esc[None,None]*pat[...,None]*.72
    if metal=='bronze': z=np.clip(ru*.8-.75,0,1)*(1-alto); cor=cor*(1-z[...,None]*.5)+np.array([.26,.40,.33])*z[...,None]*.5
    H=H*.86-ri*.05*(.4+alto)+.012*ru; asp=np.clip(.30+.36*pat-.06*alto+.05*ru+.10*ri,.16,.95); A=np.clip((49.7-R)*K/100*.6+.5,0,1); q=lambda a:cv2.resize(a.astype(np.float32),(512,512),interpolation=cv2.INTER_AREA)
    n=f'{O}/moeda-{v}-{"valor" if cara else "bicho"}'; Image.fromarray((np.dstack([q(np.clip(cor,0,1)),q(A)])*255).astype(np.uint8),'RGBA').save(n+'.webp',quality=88,method=6); Image.fromarray((np.dstack([q(np.clip(H*.8+.08,0,1)),q(asp),q(oc)])*255).astype(np.uint8)).save(n+'-dados.webp',quality=90,method=6)
if __name__=='__main__':
    for v in MO: face(v,1,v); face(v,0,v+1)
