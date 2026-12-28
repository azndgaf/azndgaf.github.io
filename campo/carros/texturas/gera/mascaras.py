"""Máscaras de sujeira e desgaste (item 8) e texturas finas da pintura (flocos, casca de laranja).
mascaras_a: R sujeira de rua, G poeira, B barro de caixa de roda   (1,00 x 1,00 m)
mascaras_b: R risco, G pingo de chuva seco, B marca de pano/dedo   (0,50 x 0,50 m)
mascaras_c: R ferrugem de borda, G verniz queimado, B lascado de pedrinha (0,80 x 0,80 m)
Lineares (sem sRGB). Projeção triplanar em metros; o eixo vertical da imagem é o 'para cima' do carro."""
from comum import *
import numba as nb
S=2                      # desenha em dobro e reduz: borda lisa
@nb.njit(cache=True)
def _pingos(A,ps,n):
    h,w=A.shape
    for k in range(n):
        x,y,r,al,cosa,sina,f,an,oc=ps[k]; irr=(.05 if an>.5 else .13)*(.5+.5*np.sin(f*7.7)+.35); R=int(r*max(1,al)*1.6+3)
        for j in range(-R,R+1):
            for i in range(-R,R+1):
                u=(i*cosa+j*sina)/al; v=-i*sina+j*cosa; t=np.arctan2(v,u); q=np.hypot(u,v)/(r*(1+irr*(.55*np.sin(2*t+f*3.3)+.45*np.sin(3*t+f)+.30*np.sin(4*t+2.1*f)+.22*np.sin(7*t+4.7*f))))
                if q<1.35:
                    e=1.6/r; b=1/(1+np.exp((q-1)/ (e*.35)))                 # disco
                    an_=np.exp(-((q-.90)/max(.055,e*.7))**2)                  # borda onde o pó se junta quando seca
                    val=b*(1-an)+an*min(1.,b*oc+an_*b*1.2); yy=(int(y)+j)%h; xx=(int(x)+i)%w
                    A[yy,xx]=max(A[yy,xx],val) if an<.5 else 1-(1-A[yy,xx])*(1-val*.9)
def pingos(n,px,rmin,rmax,exp,s,alonga=(1,1),ang=None,anel=0.,oco=.25,pos=None):
    r=rng(s); u=r.random(n); R=((rmin**-exp)*(1-u)+(rmax**-exp)*u)**(-1/exp); a=r.uniform(0,2*np.pi,n) if ang is None else ang+r.normal(0,.25,n)
    p=r.random((n,2))*px if pos is None else pos; al=r.uniform(*alonga,n); return np.stack([p[:,0],p[:,1],R,al,np.cos(a),np.sin(a),r.uniform(0,6.28,n),np.full(n,anel),r.uniform(oco*.4,oco*1.6,n)],-1)
def riscos(n,px,cmin,cmax,s,larg=(.4,1.2),dirs=None,curva=.4,forca=(.15,.8),tortos=0.):
    r=rng(s); A=np.zeros((px,px),np.float32); B=8
    for k in range(n):
        L=np.exp(r.uniform(np.log(cmin),np.log(cmax))); a=r.uniform(0,2*np.pi) if dirs is None else r.choice(dirs)+r.normal(0,.12); m=max(4,int(L/12)); c=r.normal(0,curva)/m; aa=a+np.cumsum(np.full(m,c)+r.normal(0,tortos,m)); st=L/m
        P=r.random(2)*px+np.cumsum(np.stack([np.cos(aa),np.sin(aa)],-1)*st,0); f=r.uniform(*forca)**1.5; lw=r.uniform(*larg)
        lo=np.floor(P.min(0)-4).astype(int); sz=(np.ceil(P.max(0)+5).astype(int)-lo); I=np.zeros((sz[1],sz[0]),np.uint8)
        cv2.polylines(I,[np.round((P-lo)*2**B).astype(np.int32)],False,255,max(1,int(round(lw))),cv2.LINE_AA,B); I=I.astype(np.float32)/255*min(1.,lw)*f
        t=((np.mgrid[0:sz[1],0:sz[0]][0]+lo[1]-P[0,1])*(P[-1,1]-P[0,1])+(np.mgrid[0:sz[1],0:sz[0]][1]+lo[0]-P[0,0])*(P[-1,0]-P[0,0]))/max(1,((P[-1]-P[0])**2).sum()); I*=np.clip(np.minimum(t,1-t)*6+.12,0,1)
        yy=(np.arange(sz[1])+lo[1])%px; xx=(np.arange(sz[0])+lo[0])%px; A[np.ix_(yy,xx)]=np.maximum(A[np.ix_(yy,xx)],I)
    return A
def meio(a): return cv2.resize(a.astype(np.float32),None,fx=1/S,fy=1/S,interpolation=cv2.INTER_AREA)
def faz():
    n=1024*S; m=(1.,1.); mm=n/1000                                  # px por mm
    # ---- A: sujeira, poeira, barro (1 m)
    nuv=ruido(n,n,.5,m,1,2.2); fino=ruido(n,n,.02,m,2,1.7); esc=ruido(n,n,.10,m,3,2.2,aniso=(.5,2.6)); g=grao(n,n,4,.8)
    suj=suave(-1.3,2.1,nuv*.95+esc*.42+fino*.40)                      # filme de rua, escorrido na vertical
    P=np.zeros((n,n),np.float32); q=pingos(9000,n,.35*mm,1.8*mm,1.9,5); _pingos(P,q,len(q)); suj=np.clip(suj*(.80+.10*g)+P*.38*suave(-1,1,nuv+fino*.4),0,1)
    po=suave(-2.2,2.4,ruido(n,n,.35,m,6,2.0)+.35*fino); ponto=n01(np.maximum(grao(n,n,7,1.0)-1.2,0),0)*.9; po=np.clip(po*(.72+.13*g)+ponto*.45,0,1)
    B=np.zeros((n,n),np.float32); ce=ruido(n,n,.35,m,8,2.4); r=rng(9); 
    def onde(k,lim,s):                                                # respingos se juntam em nuvens
        r=rng(s); c=r.random((k*8,2))*n; v=ce[c[:,1].astype(int),c[:,0].astype(int)]; c=c[r.random(len(c))<suave(lim-2.2,lim+1.6,v)]; return c[:k]
    for k,a,b,e,al,s in ((14000,.3,1.6,2.2,(1,1.6),10),(1700,1.4,5,2.4,(1,2.1),11),(150,4.5,11,2.2,(1,1.7),12)):
        c=onde(k,-.1,s); q=pingos(len(c),n,a*mm,b*mm,e,s,al,1.2,pos=c); _pingos(B,q,len(q))
    cr=ruido(n,n,.012,m,13,1.6); crosta=suave(1.0,1.5,.55*ce+.62*fino+.22*cr); B=np.clip(np.maximum(B*(.78+.12*cr),crosta*(.86+.11*cr)),0,1)
    B=np.clip(B*(1-.55*np.exp(-(celulas(n,n,2600,14,m)[1]-celulas(n,n,2600,14,m)[0])/.0009)*crosta),0,1)   # barro seco racha
    A=np.stack([meio(suj),meio(po),meio(B)],-1); sai('mascaras_a',A,m,canais=['sujeira','poeira','barro'])
    # ---- B: risco, pingo seco, pano (0,5 m)
    m=(.5,.5); mm=n/500
    R=riscos(5200,n,8*mm,60*mm,20,(.45,1.0),curva=.5,forca=(.06,.30)); R=np.maximum(R,riscos(190,n,25*mm,200*mm,21,(.9,2.2),curva=.35,forca=(.45,1),tortos=.015)); R=np.maximum(R,riscos(26,n,40*mm,260*mm,22,(2.2,4.5),curva=.25,forca=(.85,1),tortos=.03))
    D=np.zeros((n,n),np.float32); q=pingos(330,n,1.6*mm,6.5*mm,1.6,23,(1,1.18),1.57,anel=1.,oco=.30); _pingos(D,q,len(q)); q=pingos(2600,n,.35*mm,1.5*mm,2.,24,anel=1.,oco=.6); _pingos(D,q,len(q))
    D=np.clip(D*(.70+.30*n01(ruido(n,n,.03,m,25,1.6)))+.04*g,0,1)
    pn=ruido(n,n,.12,m,26,1.9,aniso=(.45,2.6)); pn2=ruido(n,n,.004,m,27,1.2,aniso=(.10,3.)); W=np.clip(suave(-.4,1.9,pn+.28*pn2)*.85,0,1)
    sai('mascaras_b',np.stack([meio(R),meio(D),meio(W)],-1),m,canais=['risco','pingo_seco','pano'])
    # ---- C: ferrugem, verniz queimado, lascado (0,8 m)
    m=(.8,.8); mm=n/800
    a=ruido(n,n,.16,m,30,2.1); b=ruido(n,n,.018,m,31,1.7); c=ruido(n,n,.004,m,32,1.3); fe=np.clip(.5+.20*a+.13*b+.05*c,0,1)   # campo contínuo: compare com 1-quantidade; a borda sai recortada
    ilha=ruido(n,n,.22,m,33,1.9); d1,d2,_=celulas(n,n,1500,34,m); lasc=ruido(n,n,.014,m,35,1.9); ve=np.clip(.5+.21*ilha+.10*lasc+.035*c-.10*np.exp(-(d2-d1)/.0012),0,1)
    L=np.zeros((n,n),np.float32); q=pingos(950,n,.3*mm,1.7*mm,2.3,36,(1,1.7)); _pingos(L,q,len(q))
    sai('mascaras_c',np.stack([meio(fe),meio(ve),meio(L)],-1),m,canais=['ferrugem_campo','verniz_campo','lascado'])
def sai(nome,A,m,**k):
    q=lambda a:np.round(np.clip(a,0,1)*40)/40                   # sem perda (com perda, um canal vaza no outro); 40 degraus bastam
    _grava(f'{RAIZ}/mascara/{nome}.webp',q(A),100,False); _grava(f'{RAIZ}/512/mascara/{nome}.webp',q(reduz(A,512)),100,False); anota('mascara/'+nome,m,['']); print(nome,flush=True)
from comum import _grava
def finos():
    # flocos: R,G = inclinação do floco (−1..1), B = sorteio (cor/brilho). 0,08 m; floco médio ~0,28 mm
    n=1024; m=(.08,.08); d1,d2,i=celulas(n,n,60000,40,m); k=i.max()+1; r=rng(41); t=np.abs(r.normal(0,.20,k)).clip(0,.75); a=r.uniform(0,2*np.pi,k); z=r.random(k)
    e=suave(0,.00003,d2-d1); A=np.stack([t[i]*np.cos(a[i])*.5*e+.5,t[i]*np.sin(a[i])*.5*e+.5,z[i]],-1).astype(np.float32); _grava(f'{RAIZ}/pintura/flocos.webp',A,93); _grava(f'{RAIZ}/512/pintura/flocos.webp',reduz(A,512),92); anota('pintura/flocos',m,[''])
    # casca de laranja: onda curta (0,8 a 2 mm) e longa (4 a 10 mm) do verniz, inclinação real de fração de grau
    n=1024; m=(.25,.25); H=ruido(n,n,.009,m,42,4.5,passa=.0022)*1.0+ruido(n,n,.0026,m,43,4.,passa=.0009)*.16; N=normal(H,m,1.); s=np.hypot(N[...,0],N[...,1]).std(); H=H/s*.30; N=normal(H,m); _grava(f'{RAIZ}/pintura/casca.webp',N*.5+.5,94); _grava(f'{RAIZ}/512/pintura/casca.webp',reduz(N,512)*.5+.5,92); anota('pintura/casca',m,[''],nota='normal exagerada; o shader usa força 0,02 a 0,05')
    print('finos')
if __name__=='__main__': faz(); finos()
