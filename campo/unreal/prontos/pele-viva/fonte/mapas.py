"""mapas.py [res] -> os seis mapas, o relevo e as raízes de pelo. Tudo é conta sobre a posição na pele: nada é foto.
Cor ainda não existe aqui: ela nasce depois, em cor.py, de melanina + sangue."""
import numpy as np,cv2,sys,time; from ruido import *; from scipy.spatial import cKDTree
R=int(sys.argv[1]) if len(sys.argv)>1 else 4096; O='/tmp/pv/m/'; f=np.load(O+'forma.npz'); X,F,uv,N,D,JT,VP,VW=[f[k] for k in('X','F','uv','N','D','JT','VP','VW')]; l=np.load('/tmp/pv/linhas.npz')
K=['polegar','indicador','medio','anelar','minimo']; LEN=[5.4,7.0,8.0,7.5,5.9]
nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
g=lambda x,s:np.exp(-(x/s)**2)
DM,DA=nor(np.array([.95,-.25,.1])),nor(np.array([.9,.35,.15]))      # dorso da mão, face de fora do antebraço
MCP=np.array([np.load('/tmp/pv/v_mao.npz')['Q'][y,x] for x,y in((228,512),(382,655),(470,652),(560,655),(640,690))])
# ---- por vértice: em que dedo está, a quantos cm da ponta, e se olha para o dorso
n=len(X); W=np.zeros((n,5)); Tt=np.zeros((n,5)); Co=np.zeros((n,5)); Si=np.zeros((n,5)); dd=np.stack([l['d_'+k] for k in K],1); dono=dd.argmin(1)
for k in range(5):
    P=l[K[k]]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; m=np.nonzero(dd[:,k]<LEN[k]+3)[0]; Q=X[m]; best=np.full(len(m),1e9); tt=np.zeros(len(m)); cc=np.zeros((len(m),3)); ax=np.zeros((len(m),3))
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; d=b-a; u=(Q-a)@d/(d@d); u=np.clip(u,-9 if i==0 else 0,9 if i==len(P)-2 else 1); c=a+u[:,None]*d; e=np.linalg.norm(Q-c,axis=1); j=e<best; best[j]=e[j]; tt[j]=(s[i]+u*(s[i+1]-s[i]))[j]; cc[j]=c[j]; ax[j]=nor(d)
    r=Q-cc; dn=nor(D[k,2]-ax*(ax@D[k,2])[:,None]); sd=np.cross(ax,dn); y=(r*dn).sum(1); x=(r*sd).sum(1); q=np.hypot(x,y)+1e-6; Tt[m,k]=tt; Co[m,k]=y/q; Si[m,k]=x/q; W[m,k]=(dono[m]==k)*sm(LEN[k]+.5,LEN[k]-1.,dd[m,k])
import bpy; from mathutils.bvhtree import BVHTree
bv=BVHTree.FromPolygons(X.tolist(),F.tolist()); esp=np.array([ (lambda h:h[3] if h[0] is not None else 9.)(bv.ray_cast((X[i]-N[i]*.03).tolist(),(-N[i]).tolist(),9.)) for i in range(n)]).clip(.05,9)
e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]
def alisa(v,k):
    c=np.bincount(e.ravel(),minlength=n)
    for _ in range(k): v=.5*v+.5*(np.bincount(e[:,0],v[e[:,1]],n)+np.bincount(e[:,1],v[e[:,0]],n))/c
    return v
esp=alisa(esp,6); curv=alisa(-(np.stack([np.bincount(e[:,0],X[e[:,1],i]-X[e[:,0],i],n)+np.bincount(e[:,1],X[e[:,0],i]-X[e[:,1],i],n) for i in range(3)],1)*N).sum(1),4)
VT=np.c_[X,N,W,Tt,Co,Si,esp,curv].astype('f4')      # 0-2 X, 3-5 N, 6-10 W, 11-15 t, 16-20 cos, 21-25 sen, 26 espessura, 27 curva
T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]; U=np.r_[uv[:,[0,1,2]],uv[:,[0,2,3]]]; tile=np.floor(U.mean(1)).astype(int)
# ---- pelo: raízes por área, com densidade por região
rn=np.random.default_rng(7); ar=np.linalg.norm(np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]]),axis=1)/2
def dens(P_,Nn,w,tt,co):
    z_=P_[:,2]; am=sm(86.5,89,z_); da=(Nn@DA); dh=Nn@DM; r=am*(sm(-.75,.35,da)*(26-9*sm(97,88,z_))+3)*sm(119,113,z_)+(1-am)*sm(.25,.7,dh)*(w.sum(1)<.3)*(4+11*sm(-10.5,-6.5,P_[:,1]))*sm(76.5,79.5,z_)
    r+=am*sm(113,119,z_)*(4+5*sm(-.3,.5,da))
    for k in range(1,5): r+=w[:,k]*sm(.45,.85,co[:,k])*g(tt[:,k]-(JT[k,1]+1.35),.75)*(20 if k>1 else 13)
    return r
c=VT[T].mean(1); de=dens(c[:,:3],c[:,3:6],c[:,6:11],c[:,11:16],c[:,16:21]); q=ar*de; nh=int(q.sum()); i=rn.choice(len(T),nh,p=q/q.sum()); u,v=rn.random((2,nh)); s=u+v>1; u[s],v[s]=1-u[s],1-v[s]; H=VT[T[i]]; H=H[:,0]*(1-u-v)[:,None]+H[:,1]*u[:,None]+H[:,2]*v[:,None]
HP=H[:,:3]; fino=rn.random(nh); print('pelos',nh); np.savez(O+'raiz.npz',P=HP,N=nor(H[:,3:6]),W=H[:,6:11],t=H[:,11:16],esp=fino)
kh,kv=cKDTree(HP),cKDTree(VP)
def ponto(m,q): 
    p=q/q.sum(); i=rn.choice(len(T),m,p=p); return c[i,:3]
ex=ar*np.clip(c[:,3:6]@DA*.6+.5,0,1)*(c[:,2]<118)*(c[:,2]>75); SP=ponto(230,ex); SR=rn.uniform(.045,.13,230); SA=rn.uniform(.10,.42,230); pin=ponto(5,ex); SP=np.r_[SP,pin]; SR=np.r_[SR,[.10,.13,.08,.16,.09]]; SA=np.r_[SA,[1.6,1.9,1.4,2.1,1.7]]; ks=cKDTree(SP); print('pintas',pin.round(1))
CIC=np.array([[-184.6,-9.4,82.2],[-184.9,-8.9,83.6]])      # cicatriz fina, velha, no dorso
UT=[(.62,1.60,78,-.17),(.22,1.17,75,0),(.33,1.42,75,0),(.24,1.40,75,.04),(.20,.95,78,.03)]      # unha: borda livre, cutícula, meia largura em graus, inclinação
def pinta(V):
    """V: colunas de VT nos texels -> relevo em mm e os mapas"""
    P=V[:,:3].astype('f4'); Nn=nor(V[:,3:6]); w=V[:,6:11]; tt=V[:,11:16]; co=V[:,16:21]; si=V[:,21:26]; es=V[:,26]; z_=P[:,2]; wd=w.sum(1).clip(0,1); am=sm(86.5,91,z_); da=Nn@DA; wt=np.exp(-(np.linalg.norm(P-MCP[0]-[0,.3,1.2],axis=1)/3.6)**4)*(1-am); dh=(Nn*nor(DM*(1-wt)[:,None]+D[0,2]*wt[:,None]*1.2)).sum(1)
    n1x=ruido(P,.45,3,1); cd=(w*(Nn@D[:,2].T)).sum(1)/np.maximum(w.sum(1),1e-4); do=wd*sm(-.6,.4,cd+.12*n1x)+(1-wd)*((1-am)*sm(-.55,.35,dh+.12*n1x)+am*sm(-1.5,.2,da+.10*n1x)); dor=wd*cd+(1-wd)*((1-am)*dh+am*da); palma=(1-am)*(1-do); m=len(P)
    n1,n2,n3=ruido(P,.45,3,1),ruido(P,1.7,3,5),ruido(P,6.,2,9)
    # ---- relevo miúdo: piso de plaquinhas com sulco principal e secundário
    AX=nor(np.array([-.05,.35,1.])); AF=nor(np.array([-.45,.18,1.])); wp=np.stack([ruido(P,9.,2,31+i) for i in range(3)],1)*.022
    def placas(fr,est,ax,s): q=(P+wp).astype('f4'); q=q+(est-1)*(q@ax)[:,None]*ax.astype('f4'); return celula((q*fr).astype('f4'),s)
    a1,c1=placas(10.5,1.42,AX,3); a2,c2=placas(24.,1.25,AX,4); a3,c3=placas(9.5,1.18,AF,6)
    a1=a1*(1-am)+a3*am; c1=c1*(1-am)+c3*am; lar=.5+.5*ruido(P,3.2,2,77).clip(-1,1); s1=1-sm(.0,.20+.10*lar,a1); s2=1-sm(.0,.26,a2)
    # duas famílias de linha no antebraço, a 50 graus do eixo (Corcuff 1983)
    fi=np.arctan2((P-[-189.,-5.5,90.])@np.cross(AF,DA),(P-[-189.,-5.5,90.])@DA)*4.2; lo=P@AF; nw=ruido(P,2.2,2,40)*.25
    fam=np.zeros(m,'f4')
    for sg,ss in((1,50),(-1,51)): q=np.stack([(lo*np.cos(.87)+sg*fi*np.sin(.87)+nw)*9.5,(-sg*lo*np.sin(.87)+fi*np.cos(.87))*1.1,np.full(m,ss*1.)],1).astype('f4'); fam=np.maximum(fam,1-sm(0,.16,np.abs(ruido(q,1.,1,ss))))
    fz=.55+.45*sm(-.5,.5,n2+.5*lar)
    h=do*(-(.062-.008*am)*s1*fz-.025*s2+.014*(c1-.5)-.026*fam*am*fz)
    # ondulação larga: sem ela o brilho corre liso como em plástico
    h=h+.055*ruido(P,3.1,2,60)*(.6+.4*do)+.030*ruido(P,7.5,2,61)
    # ---- dobra do nó: linhas que se abrem no meio do dedo e se fecham dos lados
    no=np.zeros(m,'f4'); ver=np.zeros(m,'f4'); un=np.zeros(m,'f4'); lua=np.zeros(m,'f4'); liv=np.zeros(m,'f4'); cut=np.zeros(m,'f4'); est=np.zeros(m,'f4'); bor=np.zeros(m,'f4')
    for k in range(5):
        i=np.nonzero(w[:,k]>.02)[0]
        if len(i)==0: continue
        t=tt[i,k]; c_=co[i,k]; x=si[i,k]; wk=w[i,k]; ang=np.arctan2(x,c_)/1.571; Dk=sm(-.10,.55,c_)
        for j,(tj,sg,pr) in enumerate(((JT[k,0],.42,.13),(JT[k,1],.66 if k else .55,.26))):
            if k==0 and j==0: continue
            u=(t-tj); u=u*(1+1.1*ang**2)+.035*n2[i]; ba=np.stack([u*7.2,ang*1.25+k*9.1,np.full(len(i),j*7.3+k)],1).astype('f4'); r1=ruido(ba,1.,2,90); ba[:,0]*=2.3; r2=ruido(ba,1.,2,91); v1=1-sm(0,.30,np.abs(r1)); v2=1-sm(0,.34,np.abs(r2)); en=g(u,sg)*Dk
            h[i]-=wk*en*pr*(v1*(.55+.45*lar[i])+.30*v2); h[i]+=wk*en*.10*ruido(ba*np.array([.5,1.6,1],'f4'),1.,2,95); no[i]=np.maximum(no[i],wk*g(t-tj,sg*1.05)*sm(.0,.75,c_)*(1. if j else .62)); est[i]+=wk*en*.6*v1
        # vinco da dobra do lado da palma
        for tj,pr in((JT[k,0]+.05,.34),(JT[k,1]-.05,.38),(JT[k,1]+.30,.26),(LEN[k]-.9,.30)):
            u=t-tj+.05*np.sin(ang*3+k)+.03*n2[i]; h[i]-=wk*sm(.25,-.35,c_)*pr*g(u,.045)*(.7+.5*lar[i]); est[i]+=.5*wk*sm(.25,-.35,c_)*g(u,.05)
        # ---- unha, direto na posição
        Q=P[i]-D[k,0]; hx=-(Q@D[k,1]); r=Q+hx[:,None]*D[k,1]; a=np.degrees(np.arctan2(r@D[k,3],r@D[k,2])); t0,t1,hw,inc=UT[k]; xx=a/hw; ok=(np.abs(xx)<1.25)&(hx<2.4)&(hx>-.1); xx=np.clip(xx,-1.25,1.25); hh=hx-inc*xx; rr=np.sqrt(np.clip(1-np.abs(xx)**2.5,0,1)); tm=t0+.55*(t1-t0); lb=tm+(t1-tm)*rr; la=t0+.16*np.abs(xx)**3
        dbo=np.minimum(np.minimum(lb-hh,hh-la),(1-np.abs(xx))*np.radians(hw)*.75); un[i]=np.maximum(un[i],ok*sm(-.012,.012,dbo)); fun=np.minimum(lb-hh,(1-np.abs(xx))*np.radians(hw)*.75)
        lm=t1-(.30 if k==0 else .19 if k<3 else .13 if k==3 else .0)+.10*(xx**2)*(k<4); lua[i]=np.maximum(lua[i],ok*sm(-.03,.03,hh-lm)*sm(0,.03,dbo)*(k<4)*(.80 if k==0 else .55)); liv[i]=np.maximum(liv[i],ok*sm(.075,.045,hh-la+.018*n3[i]-.02*xx**2)*sm(-.01,.02,dbo))
        cut[i]=np.maximum(cut[i],ok*(g(fun+.045,.040)*sm(.03,-.02,dbo)*sm(tm-.15,tm+.15,hh)))
        bor[i]=np.maximum(bor[i],ok*g(fun,.10)*(1-sm(-.012,.012,dbo))*sm(tm-.4,tm+.1,hh))
        q=np.stack([xx*hw/9.,hh*.35,np.full(len(i),k*3.)],1).astype('f4'); ri=ruido(q,1.,2,120); h[i]=h[i]*(1-un[i])+un[i]*(.012*ri+.004*n3[i]); h[i]+=-.09*ok*g(fun+.004,.016)*sm(.0,.25,hh-la)+.035*cut[i]*ruido(P[i],24.,2,140)-.06*ok*g(hh-la,.014)*un[i]
    # ---- nó da mão (a dobra larga, em rede)
    kn=np.zeros(m,'f4')
    for k in range(5): kn=np.maximum(kn,np.exp(-(np.linalg.norm(P-MCP[k],axis=1)/(.95 if k else .85))**2)*sm(.0,.6,dor)*(1-wd*.3))
    q=(P@AX)[:,None]*np.array([[5.2,0,0]])+np.stack([0*z_,P[:,1]*1.5,P[:,0]*1.5],1)+.5*n2[:,None]; r1=ruido(q.astype('f4'),1.,2,150); h-=kn*.075*(1-sm(0,.28,np.abs(r1)))
    # punho: três dobras na palma, rede fina no dorso
    for zz,pr in((85.6,.42),(86.7,.30),(84.9,.16)): h-=(1-do)*pr*g(z_-zz-.12*np.sin(P[:,1]*1.3)-.05*n2,.05)
    pd=g(z_-86.2,1.5)*do*(1-wd); q=np.stack([z_*4.6+.7*n2,P[:,1]*.8,P[:,0]*.8],1).astype('f4'); h-=pd*.05*(1-sm(0,.25,np.abs(ruido(q,1.,2,151))))
    # digital: cristas de 0,46 mm na polpa e na palma, em laço, com o poro do suor em cima
    px=palma*(1-un); q1=np.zeros(m,'f4')
    for k in range(5): i=np.nonzero(w[:,k]>.02)[0]; t=tt[i,k]; x=si[i,k]; y=t-.95; q1[i]=np.where(t<2.2,np.sqrt((x*.85)**2*(1+.4*(y>0))+(y*(1.15-.5*(y>0)))**2)+.05*n2[i],t*.96+.10*x*x+.05*n2[i])
    q1=np.where(wd>.02,q1,P@nor(np.array([.1,.75,.6]))+.35*n1); fa=.5+.5*np.sin(q1*2*np.pi/.046); h+=px*(.030*fa-.022*(1-sm(0,.10,np.abs(ruido(P,3.2,2,160))))*(wd<.3)); 
    # ---- pelo: cada raiz tem um poro com o bordo levantado
    dp,ip=kh.query(P,workers=2); gr=.7+.6*fino[ip]; h+=do*(-.050*g(dp,.0095*gr)+.012*g(dp-.024,.014)); poro=g(dp,.016*gr)
    # ---- veia
    dv,iv=kv.query(P,workers=2,distance_upper_bound=.8); fv=np.where(dv<.8,VW[np.minimum(iv,len(VW)-1)],0); veia=fv*g(np.minimum(dv,9),.19)*(.72+.28*np.clip(n2,-1,1)); 
    # ================ os mapas
    ds,isp=ks.query(P,k=3,workers=2); sar=(SA[isp]*(1-sm(.45,1.05,ds/SR[isp]+.22*n3[:,None]))).sum(1)
    sol=sm(-1.05,.85,am*da+(1-am)*(dor*.9+.15)); manga=sm(120.6,119.0,z_+.35*n2)       # acima daqui a camiseta cobriu: marca de sol
    mel=(.42+.36*sol)*(.58+.42*manga)*(1+.10*n1+.085*n2+.05*n3)+.10*no*do+.06*kn+.07*est+.05*sar*sol+.022*s1*do; mel*=1-palma*.74; mel=mel*(1-un)+un*(.16+.03*n2); mel=np.where(sar>1.2,np.maximum(mel,.62+.22*(sar-1.2)),mel)
    a=CIC[0];b=CIC[1]; q=np.clip((P-a)@(b-a)/((b-a)@(b-a)),0,1); dc=np.linalg.norm(P-a-q[:,None]*(b-a)+.02*n3[:,None],axis=1); ci=g(dc,.042); mel*=1-.50*ci; h=h*(1-.7*ci)+.05*ci
    ponta=np.zeros(m,'f4')
    for k in range(5): ponta=np.maximum(ponta,w[:,k]*sm(2.3,.7,tt[:,k]))
    moq=.5+.5*np.clip(ruido(P,2.6,3,200)*1.5,-1,1); moq2=np.clip(ruido(P,9.,2,201)*1.4,0,1)
    san=.105+.055*moq*moq+.030*moq2+.20*no*(.75+.5*moq)+.115*kn*(.6+.8*moq)+.13*ponta+.085*palma*(.6+.8*moq)+.16*bor+.05*poro*do+.03*am*sm(.0,-.8,da); san=san*(1-.45*est*(1-un))*(1-.55*ci); san=san*(1-un)+un*(.275*(1-.40*lua)*(1-.80*liv)*(.90+.20*moq)); san*=1-.45*cut
    ole=.36+.10*n1+.07*n2+.10*no+.06*kn-.16*palma-.06*am; ole=ole*(1-.22*s1*do); ole=ole*(1-un)+un*(.80-.12*n3); ole-=.24*cut+.10*ci*-1
    por=np.clip(poro*do*(1-un),0,1); cav=np.clip(.55*s1*do*fz+.9*est+.35*s2*do,0,1)
    pel=np.clip(dens(P,Nn,w,tt,co)/27,0,1)
    esf=np.clip(es/6,0,1)**.5
    return h.astype('f4'),np.stack([mel,san,esf],1).clip(0,1),np.stack([ole,por,pel],1).clip(0,1),np.stack([veia*(1-un),un,np.maximum(lua,liv*1.)*0+np.where(liv>lua,.5+.5*liv,.5*lua)],1).clip(0,1),np.stack([cav,cut,liv],1).clip(0,1)
if __name__=='__main__':
    t0=time.time()
    for nome,til,r in(('mao',(2,2),R),('ante',(3,2),R),('bra0',(0,3),R//4),('bra1',(1,3),R//4)):
        k=(tile==til).all(1); Tk=T[k]; Uk=U[k]-np.array(til); Up=np.stack([Uk[...,0]*r-.5,(1-Uk[...,1])*r-.5],-1); ti=np.full((r,r),-1,np.int32); ba=np.zeros((r,r,2),np.float32); raster(Tk,Up,r,ti,ba); yy,xx=np.nonzero(ti>=0); H=np.zeros((r,r),'f4'); M=[np.zeros((r,r,3),'u1') for _ in range(4)]
        for i in range(0,len(yy),1500000):
            y,x=yy[i:i+1500000],xx[i:i+1500000]; b=ba[y,x]; q=Tk[ti[y,x]]; V=VT[q[:,0]]*b[:,:1]+VT[q[:,1]]*b[:,1:]+VT[q[:,2]]*(1-b.sum(1))[:,None]; o=pinta(V); H[y,x]=o[0]
            for a,v in zip(M,o[1:]): a[y,x]=(v*255+.5).astype('u1')
        ma=(ti>=0).astype('u1'); print(nome,len(yy),'relevo mm',H[ma>0].min().round(3),H[ma>0].max().round(3),round(time.time()-t0)); ke=np.ones((3,3),'u1')
        for _ in range(12):      # borda: estica a cor para fora da ilha, senão a emenda aparece
            nm=cv2.dilate(ma,ke); no=(nm>0)&(ma==0); s=cv2.blur(ma.astype('f4'),(3,3)); hh=cv2.blur(H*ma,(3,3)); H[no]=hh[no]/s[no]
            for a in M: aa=cv2.blur(a.astype('f4')*ma[...,None],(3,3)); a[no]=(aa[no]/s[no][:,None]).clip(0,255)
            ma=nm
        cv2.imwrite(O+nome+'_relevo.png',((H+1)/2*65535).clip(0,65535).astype('u2'))      # 0,5 = pele lisa; 1 unidade = 2 mm
        for a,s in zip(M,('mse','opp','vul','ccl')): cv2.imwrite(f'{O}{nome}_{s}.png',cv2.resize(a,(4096,4096),interpolation=cv2.INTER_AREA)[...,::-1] if r>4096 else a[...,::-1])
