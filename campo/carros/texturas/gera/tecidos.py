"""Seis revestimentos de banco: veludo cinza (anos 80), xadrez (anos 80), pontilhado (anos 2000), malha preta (atual), couro liso, couro perfurado."""
from comum import *
SS=2; n=1024*SS
def eixos(): x=(np.arange(n)+.5)/n; return np.broadcast_to(x[None],(n,n)),np.broadcast_to(x[:,None],(n,n))
def red(a): return cv2.resize(np.asarray(a,np.float32),None,fx=1/SS,fy=1/SS,interpolation=cv2.INTER_AREA)
def fecha(nome,m,cor,H,rug,forca=1.,ao_r=(.0003,.001,.003),ao_f=1.,**k):
    N=normal(H.astype(np.float32),m,forca); N=np.stack([red(N[...,i]) for i in range(3)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); ao=red(oclusao(H,m,ao_r,ao_f)); cor=red(cor)*(.45+.55*ao)[...,None]; salva(nome,m,cor=cor,N=N,rug=np.clip(red(rug),0,1),ao=ao,**k)
def rampa_ab(ov,axis,q):   # quanto o fio está por cima, suavizado na passagem para o vizinho
    a=ov; b=np.where(q<.5,np.roll(ov,1,axis)[...],np.roll(ov,-1,axis)); return a,b
def trama(nx,ny,over,raio=1.,onda=.55,torce=2.2,s=0):
    """tecido plano fio a fio. over(i,j)->True quando o urdume (vertical) passa por cima. devolve altura (em diâmetros), quem está em cima, índices, posição no fio e fibra"""
    X,Y=eixos(); r=rng(s); wob=ruido(n,n,.08,(1,1),s+1,2.2)*.10; x=X*nx+wob; y=Y*ny+np.roll(wob,n//3,0); i=np.floor(x).astype(int); j=np.floor(y).astype(int); p=x-i; q=y-j; i%=nx; j%=ny
    o=lambda a,b:over(a%nx,b%ny).astype(np.float32); k=lambda t:suave(.0,.5,np.minimum(t,1-t))*.5+.5
    c=o(i,j); vj=np.where(q<.5,o(i,j-1),o(i,j+1)); vi=np.where(p<.5,o(i-1,j),o(i+1,j)); wq,wp=k(q),k(p); uw=c*wq+vj*(1-wq); uf=(1-c)*wp+(1-vi)*(1-wp)
    lw=.94; pa=np.sqrt(np.clip(1-((p-.5)*2/lw)**2,0,1)); pb=np.sqrt(np.clip(1-((q-.5)*2/lw)**2,0,1)); hw=np.where(np.abs(p-.5)<lw/2,onda*(uw-.5)+.5*raio*pa,-1); hf=np.where(np.abs(q-.5)<lw/2,onda*(uf-.5)+.5*raio*pb,-1)
    t=hw>=hf; h=np.maximum(np.maximum(hw,hf),-.55); f1=np.cos(2*np.pi*(torce*p+y*1.0+r.random(nx)[i])); f2=np.cos(2*np.pi*(torce*q+x*1.0+r.random(ny)[j])); return h,t,i,j,np.where(t,f1,f2)
def xadrez():
    m=(.12,.12); N_=128; h,t,i,j,fb=trama(N_,N_,lambda a,b:((a+b)%4)<2,s=3); d=m[0]/N_
    def faixa(k): k=k%64; o=np.zeros(64,int); o[:]=0; o[6:10]=1; o[12:22]=1; o[24:28]=1; o[42:44]=2; o[50:51]=3; return o[k]
    P=np.array([[.030,.031,.034],[.150,.150,.146],[.330,.030,.026],[.060,.120,.260]]); fi=np.where(t,faixa(i),faixa(j)); r=rng(5); br=np.where(t,(1+.10*r.standard_normal(N_))[i],(1+.10*r.standard_normal(N_))[j]); g=grao(n,n,6,.9); mel=ruido(n,n,.0006,m,8,1.2,aniso=(1,1))
    cor=P[fi]*(br*(1+.16*fb+.13*g+.12*mel))[...,None]; H=h*d*.62+fb*d*.035+g*d*.02; fecha('tecido/xadrez',m,np.clip(cor,0,1),H,.86+.05*g+.03*fb,.95,sheen=[.25,.6])
def veludo():
    m=(.22,.22); g=grao(n,n,1,.85); f=ruido(n,n,.0009,m,2,2.4); pel=ruido(n,n,.0020,m,3,2.2,aniso=(1.7,.8)); am=ruido(n,n,.045,m,4,2.6); am2=ruido(n,n,.014,m,5,2.4,aniso=(1.3,.7)); esc=suave(-.9,1.0,am+.35*am2)   # onde a mão deitou o pelo
    H=(f*.55+pel*.65+g*.28)*.000085+borra(esc,6)*.00016; mel=ruido(n,n,.0007,m,7,1.); lu=(.84+.22*esc)*(1+.10*f+.11*pel+.10*g+.08*mel); cor=np.array([.158,.156,.158])*lu[...,None]*(1+.02*np.stack([am2,0*am2,-am2],-1)); fecha('tecido/veludo',m,np.clip(cor,0,1),H,.93+.03*f-.05*esc,1.,ao_f=.7,sheen=[.9,.45])
def malha_v(nx,ny,s):   # ponto de meia: duas pernas em V por ponto
    X,Y=eixos(); w=ruido(n,n,.1,(1,1),s,2.2)*.07; x=X*nx+w; y=-Y*ny+np.roll(w,n//4,1); i=np.floor(x).astype(int); a=(x-i)*2-1; h=np.full((n,n),-.6,np.float32); J=np.zeros((n,n),int); L=np.zeros((n,n),np.float32); f0=np.floor(y).astype(int); b0=y-f0
    for k in (0,1):                                    # o ponto de baixo entra na laçada do de cima
        b=b0+k*1.; jj=f0-k; t=b/1.55; mk=t<1.; c=.16+.42*np.sin(np.clip(t,0,1)*1.75); d=(np.abs(a)-c)/.40; z=np.sqrt(np.clip(1-d*d,0,1))*.5+.42*np.sin(np.pi*np.clip(t,0,1))-.30*t; z=np.where(mk&(np.abs(d)<1),z,-.6); u=z>h; h=np.where(u,z,h); J=np.where(u,jj,J); L=np.where(u,np.cos(2*np.pi*(d*1.4+t*2.2)),L)
    return h.astype(np.float32),i%nx,np.mod(J,ny),L
def pontilhado():
    m=(.096,.096); nx,ny=96,128; h,i,j,fb=malha_v(nx,ny,11); d=m[0]/nx; g=grao(n,n,12,.9); r=rng(13)
    P=np.array([[.031,.033,.038],[.215,.225,.24],[.045,.105,.235]]); a=i%8; b=j%16; ce=((a>=1)&(a<=2)&(b>=2)&(b<=4)); ce2=((a>=5)&(a<=6)&(b>=10)&(b<=12)); k=np.where(ce,1,np.where(ce2,np.where((i//8+j//16)%2==0,2,1),0)); lin_=((b%16)==15)&False
    cor=P[k]*((1+.09*r.standard_normal((ny,nx)))[j,i]*(1+.13*fb+.12*g))[...,None]; H=h*d*.42+(k>0)*d*.10+fb*d*.03+g*d*.018; fecha('tecido/pontilhado',m,np.clip(cor,0,1),H,.88+.04*g,1.,sheen=[.2,.6])
def malha():
    m=(.06,.0623538); X,Y=eixos(); nx,ny=20,12; p=m[0]/nx; pts=np.array([((a+.5*(b%2)+.25)*p,(b/2+.25)*m[1]/ny) for b in range(2*ny) for a in range(nx)]); pts=pts[:]; ex=1.32
    from scipy.spatial import cKDTree
    w1=ruido(n,n,.012,m,20,2.2)*.00006; w2=np.roll(w1,n//3,0); xx=np.mod(X*m[0]+w1,m[0]); yy=np.mod(Y*m[1]+w2,m[1]); T=cKDTree(np.mod(pts,m),boxsize=m); d,ix=T.query(np.stack([xx,yy],-1).reshape(-1,2),k=1); ix=ix.reshape(n,n); c=np.mod(pts,m)[ix]; dx=(xx-c[...,0]+m[0]/2)%m[0]-m[0]/2; dy=(yy-c[...,1]+m[1]/2)%m[1]-m[1]/2; rr=np.hypot(dx*1.08,dy/1.22); an=np.arctan2(dy,dx)
    R=.00074; fora=suave(R-.00006,R+.00010,rr); bor=np.exp(-((rr-R-.00022)/.00024)**2)
    # fios da face contornam o furo; embaixo, fios esticados
    fio=np.cos(2*np.pi*(rr/.00021+.35*np.sin(an*2)))*fora; tor=np.cos(2*np.pi*(an*9/np.pi+rr/.0005)); g=grao(n,n,21,.9); pil=.5+.5*np.cos(2*np.pi*(X*210+.4*np.sin(2*np.pi*Y*24)))
    H=fora*.00050+bor*.00022+fio*.000040+tor*fora*.000014+(1-fora)*pil*.00004+g*.000008; cor=np.array([.0185,.0185,.0200])*(1+.22*fio+.12*g+.08*tor*fora)[...,None]*(.28+.72*fora+.25*(1-fora)*pil)[...,None]; fecha('tecido/malha_preta',m,np.clip(cor,0,1),H,.80+.06*g+.08*(1-fora),1.,ao_r=(.0003,.0008),sheen=[.18,.55],qn=88)
def grao_couro(m,s,esc=1.):
    a1,a2,i=celulas(n,n,int(m[0]*m[1]/(.00125*esc)**2),s,m,1.); wx,wy=(ruido(n,n,.004,m,s+1,2.4)*.55*mm for mm in (n*.0004/m[0],n*.0004/m[1])); e=a2-a1; e=desloca(e,wx,wy); q=np.random.default_rng(s+2).normal(0,1,i.max()+1)[i]; q=desloca(q,wx,wy)
    b1,b2,_=celulas(n,n,int(m[0]*m[1]/(.0045*esc)**2),s+3,m,1.); f=desloca(b2-b1,wx*2.4,wy*2.4); fund=.55+.45*suave(-1,1,ruido(n,n,.02,m,s+4)); vale=np.exp(-e/(.00016*esc))*fund; ruga=np.exp(-f/(.00026*esc))*suave(-.4,1.2,ruido(n,n,.03,m,s+5)); poro=np.maximum(-ruido(n,n,.0005,m,s+6,2.)-1.7,0); fino=ruido(n,n,.0006,m,s+7,1.8)
    dom=suave(0,.0005*esc,e)
    H=(-.85*vale-1.0*ruga+.38*dom+.05*q-.30*poro+.05*fino)*.000085*esc; return H.astype(np.float32),vale,ruga,fino,q
def couro(perf=False):
    m=(.13,.13) if perf else (.24,.24); H,v,rg,f,q=grao_couro(m,31 if not perf else 41,.92); X,Y=eixos(); am=ruido(n,n,.05,m,37,2.4); g=grao(n,n,38,.9); esc=np.array([.0225,.0215,.0215]); cor=esc*(1+.035*am+.05*q-.35*v-.30*rg+.03*g)[...,None]; rug=.47+.018*am+.10*v+.08*rg+.035*f-.02*q; nome='couro_liso'
    if perf:
        nome='couro_perfurado'; k=26; p=m[0]/k; d=np.full((n,n),9.,np.float32)
        for o in (0,.5): x=((X*k+o+.25)%1-.5)*p; y=((Y*k/1+o+.25)%1-.5)*p; d=np.minimum(d,np.hypot(x,y))
        R=.00046; fu=suave(R+.00005,R-.00006,d); lab=np.exp(-np.maximum(d-R,0)/.00035)*(1-fu); H=H*(1-fu)-lab*.00012-fu*.00075; cor=cor*(1-.90*fu)[...,None]; rug=rug*(1-fu)+.95*fu
    fecha('tecido/'+nome,m,np.clip(cor,0,1),H,rug,1.15,ao_f=.8,sheen=[.0,.5])
if __name__=='__main__': 
    for f in (veludo,xadrez,pontilhado,malha,couro,lambda:couro(True)): f()
