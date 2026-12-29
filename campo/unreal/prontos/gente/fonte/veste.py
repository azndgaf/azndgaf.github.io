"""Acabamento da roupa simulada: python3 veste.py ela|ele pasta. Sai <n>_*.glb (metros, Y alto, origem no meio dos olhos) com a cor assada em 4K, gasto e sujeira incluídos."""
import sys,ctypes,subprocess,json,struct
n_,PX=sys.argv[1:3];T_='/home/claude/tmp/ret/';s=open(T_+'cena.py').read();s=s[:s.index('# pele\n')];sys.argv=['x',n_,'x.exr'];exec(s);s=open(T_+'roupa.py').read();s=s[:s.index('# ---- camiseta\n')].replace('sim_{n}','sim3_{n}');exec(s);s=open(T_+'roupa.py').read();i=s.index('def fora(');exec(s[i:s.index("gct=j_['t_g']")])
b3=np.load(T+f'corpo3_{n}.npz');XB,FB=b3['X'].astype(float),b3['F'];e,i=cKDTree(X).query(XB);XB=np.where((e<.3)[:,None],XB+(Q[i]-X[i])*sm(.3,0,e)[:,None],XB);k_=(XB[FB][:,:,1].min(1)>-90);FB=FB[k_]
if ELA: XB=calmo(XB,FB,sm(-27,-32,XB[:,1])*sm(-62,-54,XB[:,1])*sm(-11,-8,XB[:,2])*(np.abs(XB[:,0])<14.5),150);XB=np.where(np.isfinite(XB),XB,b3['X']);a_=np.nonzero((XB[:,1]<-26)&(XB[:,1]>-62)&(XB[:,2]>-10)&(np.abs(XB[:,0])<14.5))[0];_k=cKDTree(XB[a_]);_d,_j=_k.query(XB[a_],k=260,workers=-1);_q=np.exp(-(_d/1.5)**2);_Y=(XB[a_][_j]*_q[...,None]).sum(1)/_q.sum(1)[:,None];_w=(sm(-26,-31,XB[a_,1])*sm(-62,-56,XB[a_,1])*sm(-10,-7.5,XB[a_,2])*sm(14.5,12,np.abs(XB[a_,0])))[:,None];XB[a_]=XB[a_]*(1-_w)+(_Y-[0,0,.15])*_w      # o pano assenta no volume, não copia a pele
NB=nrm(XB,FB);KB=cKDTree(XB);PU,OM,DI,CMP=j_['PU'],j_['OM'],j_['DI'],float(j_['CMP'])
def encosta(V,Fq,K,A,Na,fo,al,it=6,ni=10):      # sai de dentro com campo liso: não amassa
    u=np.ones(len(V))
    for _ in range(it):
        D_=fora(V,K,A,Na,fo,al)[0]-V
        if np.abs(D_).max()<1e-4: break
        V=V+_cal(D_,Fq,u,ni)*1.5
    return fora(V,K,A,Na,fo*.75,al)[0]
PECAS=[]
def junta(nome,V,Fq,uv0,uv1,mat,rim=.0,ratio=1.,at=None):
    o=malha(nome,V,Fq,None,uv0[Fq]);l=o.data.uv_layers.new(name='atlas');l.data.foreach_set('uv',(uv1[Fq]).astype('f4').ravel())
    if rim: m=o.modifiers.new('g','SOLIDIFY');m.thickness=rim/100;m.offset=-1;m.use_rim=True;m.use_rim_only=True
    if ratio<1: m=o.modifiers.new('d','DECIMATE');m.ratio=ratio;m.delimit={'UV'}
    PECAS.append((o,nome,mat));return o
def tubos(nome,mat,ra):
    global PT
    if not PT: return
    P=np.concatenate(PT)[:,::2];PT=[];tn=nor(P[:,2]-P[:,0]);u1=nor(np.cross(tn,[.31,.2,.93]));u2=np.cross(tn,u1);an=np.arange(3)*2*np.pi/3;d_=u1[:,None]*np.cos(an)[None,:,None]+u2[:,None]*np.sin(an)[None,:,None];q=P[:,:,None]+d_[:,None]*ra*np.array([.7,1,.7])[None,:,None,None];t_=[]
    for r in range(2):
        for s_ in range(3): v0,v1=r*3+s_,r*3+(s_+1)%3;t_+=[(v0,v1,v1+3,v0+3)]
    Fq=(np.array(t_)[None]+np.arange(len(P))[:,None,None]*9).reshape(-1,4);V=q.reshape(-1,3);z=np.zeros((len(V),2));junta(nome,V,Fq,z,z,mat);print(nome,len(P),'pontos')
# ---- camiseta dela
if ELA:
    TV=j_['t_v'].astype(float);Ft=j_['t_f'];gct=j_['t_g'];TV=calmo(TV,Ft,np.exp(-(np.maximum(0,-gct-.6)/1.2)**2)*.95+.05,14);TV=calmo(TV,Ft,sm(-28,-32,TV[:,1])*sm(-50,-43,TV[:,1])*sm(-11,-8,TV[:,2]),40);NTv=nrm(TV,Ft);costa=sm(-9,-13,TV[:,2])*sm(-20,-26,TV[:,1]);_,d,e=fora(TV,KB,XB,NB,0,3.);TV=TV-NTv*(np.clip(d-.55,0,3)*.75*costa*(e<3))[:,None];lm_=sm(6.5,3,np.abs(TV[:,0]))*sm(-36,-41,TV[:,1])*(TV[:,2]<-11)*(gct<-3);TV=calmo(TV,Ft,lm_,260);TV=encosta(TV,Ft,KB,XB,NB,.14,2.);TV=calmo(TV,Ft,lm_,60)
    V,FF_,r=refina(TV,Ft,dict(r=j_['t_r'],c=np.stack([gct,j_['t_b'],j_['t_br']*1.],1)),2);rp=r['r'];gc,gb,br=r['c'].T;Nn=nrm(V,FF_);uv=np.stack([rp[:,0],rp[:,1]-np.abs(rp[:,2]+10.5)*sm(-24,-19,rp[:,1])],1);mk=np.ones(len(V),bool)
    lo_=max(linhas(V,Nn,FF_,gc,-.05,mk),key=lambda q:len(q[0]))[0];s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(lo_,axis=0),axis=1))];q=np.linspace(0,s_[-1],720,endpoint=False);L0_=np.stack([np.interp(q,s_,lo_[:,c]) for c in range(3)],1);from scipy.ndimage import gaussian_filter1d as gf1
    DL=gf1(L0_,14,axis=0,mode='wrap')-L0_;e,i=cKDTree(L0_).query(V,k=6,workers=2);w=1/(e+.1);w/=w.sum(1,keepdims=True);V=V+(DL[i]*w[...,None]).sum(1)*np.exp(-(e[:,0]/2.2)**2)[:,None];Nn=nrm(V,FF_);_,d_,e_=fora(V,KB,XB,NB,0,2.);V=V-Nn*(np.clip(d_-.07,0,.8)*np.exp(-(gc/1.1)**2)*(e_<2))[:,None]
    omb=np.exp(-((rp[:,2]+10.2+.12*(np.abs(rp[:,0])-8))/.10)**2)*(rp[:,1]>-24)*(gc<-.1);bai=.05*sm(-.10,.0,gb+2.0)*(gb<.2);V=V+Nn*(.045*omb+bai)[:,None]
    V=calmo(V,FF_,sm(6,3,np.abs(rp[:,0]))*sm(-38,-42,rp[:,1])*sm(-61,-58,rp[:,1])*(rp[:,2]<-11),500);V=calmo(V,FF_,sm(-31,-35,rp[:,1])*sm(-49,-45,rp[:,1])*sm(-9,-6,rp[:,2])*sm(14,12,np.abs(rp[:,0])),900)
    # o pano faz ponte entre os dois lados do busto e não copia nada do corpo
    a_=np.nonzero((rp[:,1]<-29)&(rp[:,1]>-55)&(rp[:,2]>-9.5)&(np.abs(rp[:,0])<14))[0];_s=a_[::9];_k=cKDTree(V[_s]);_d,_j=_k.query(V[a_],k=420,workers=-1);_q=np.exp(-(_d/2.1)**2);_Y=(V[_s][_j]*_q[...,None]).sum(1)/_q.sum(1)[:,None];_w=(sm(-29,-33,rp[a_,1])*sm(-55,-49,rp[a_,1])*sm(-9.5,-6.5,rp[a_,2])*sm(14,11,np.abs(rp[a_,0])))[:,None];_c=np.exp(-(V[a_,0]/3.6)**2)*np.exp(-((V[a_,1]+38.5)/6.)**2);V[a_]=V[a_]*(1-_w)+(_Y+np.stack([0*_c,0*_c,.25+.95*_c],1))*_w
    for _ in range(2): V=fora(V,KB,XB,NB,.06,2.)[0]
    Nn=nrm(V,FF_);mede('camiseta x corpo',V,KB,XB,NB,1.5);VT,NT=V.copy(),Nn.copy();KT2=cKDTree(VT)
    ponto(linhas(V,Nn,FF_,gc,-.10,mk),.17,.07,.011)
    for d_ in(-1.95,-1.50): ponto(linhas(V,Nn,FF_,gb,d_,mk),.17,.07,.011)
    # viés de 1,1 cm deitado na pele, pesponto duplo de 5 mm
    s=open(T+'roupa.py').read();a=s.index('# ribana: aro grosso canelado');c=s.index('RW=np.stack(RW)');s=s[a:c].replace('KT_=cKDTree(Q)','KT_=KB').replace('N[i]','NB[i]').replace('Q[i]','XB[i]').replace('KQ_,Q,N,','KB,XB,NB,');exec(s);RW=np.stack(RW);nl=len(RW);I,J=[v_.ravel() for v_ in np.meshgrid(np.arange(nl-1),np.arange(nr),indexing='ij')];fr_=np.stack([I*nr+J,I*nr+(J+1)%nr,(I+1)*nr+(J+1)%nr,(I+1)*nr+J],1);uvr=np.stack([np.tile(q,nl),np.repeat(np.arange(nl)*.3,nr)],1)
    for a_ in(.18,.68): j=int(np.argmin([abs(a-a_) for a,_ in pr]));G_=RW[j];G_=np.concatenate([G_,G_[:1]]);_,i=KB.query(G_);nn=nor(NB[i]);ponto([(G_+nn*.012,nn)],.17,.07,.011)
    at=lambda u:np.stack([.5+u[:,0]/110,.5+(u[:,1]+42)/110],1);junta('camiseta',V,FF_,uv/10,at(uv),'camiseta',.06,.22);junta('vies',RW.reshape(-1,3),fr_,uvr/10,np.stack([uvr[:,0]/110,.02+uvr[:,1]/110],1),'camiseta');tubos('camiseta_ponto','linha_t',.011)
    # etiqueta por dentro, atrás
    c_=RW[2][np.argmin(RW[2][:,2])];P=np.array([c_+[a*1.1,-.1-b*2.2,.10+.10*b] for a,b in((-1,0),(1,0),(1,1),(-1,1))]);junta('etiqueta',P,np.array([[0,1,2,3]]),np.zeros((4,2)),np.zeros((4,2)),'etiqueta')
else: VT,NT,KT2=XB,NB,KB
# ---- jaqueta
VJ=j_['j_v'].astype(float);Fj=j_['j_f'];VJ=calmo(VJ,Fj,np.where(j_['j_gl'][:,0]>0,.45,1.),46);fo=.45 if ELA else .75;VJ=encosta(VJ,Fj,KT2,VT,NT,fo,3.5,10,16);VJ=encosta(VJ,Fj,KB,XB,NB,fo,2.5,4,10);VJ=calmo(VJ,Fj,sm(5,2,np.abs(VJ[:,0]))*sm(-38,-43,VJ[:,1])*(VJ[:,2]<-12),90)
gl=j_['j_gl'];jn=int(j_['j_nj']);V,FF_,r=refina(VJ,Fj,dict(r=j_['j_r'],c=np.stack([j_['j_gf'],j_['j_gg'],j_['j_b']],1),g=np.concatenate([gl,(gl[:,:1]>0)*1.],1),t=np.stack([j_['j_br']*1.,j_['j_t'],0*j_['j_t']],1)),2);rp=r['r'];df,gg,hb=-r['c'][:,0],-r['c'][:,1],-r['c'][:,2];br=r['t'][:,0]>.5;tb=r['t'][:,1];Nn=nrm(V,FF_);col=r['g'][:,2]>.5;x_,y_,z_=rp.T;ax_=np.abs(x_);fren=z_>-10.3;cp_=~col;CX_=13.0 if ELA else 15.0
arm=np.where(y_>-33,ax_-(CX_+.17*np.clip(-18-y_,0,20)),np.where(br,3.,-3.));ma=cp_&(arm>0);tor=cp_&(arm<=0);TB=CMP+1.2-tb;CS=[];ALT=4.2 if ELA else 4.6
CS.append((df,tor&fren&(df<8),(.30,3.5),None));CS.append((df-3.8,tor&fren&(df>.5)&(df<8)&(hb>ALT),(),1));CS.append((-(y_+27.8+.10*ax_),tor&fren&(df>3.7),(-.22,-.85),-1));CS.append((-(y_+27.0),tor&~fren,(-.22,-.85),-1));CS.append((z_+9.6,tor&(y_>-22)&(gg>.2),(-.22,-.80),-1));CS.append((arm,cp_&(y_>-32.5)&(np.abs(arm)<3),(-.22,-.85),-1));CS.append((ax_-(8.9+.05*(y_+28)),tor&fren&(y_<-28.9-.10*ax_)&(hb>ALT),(.22,.85),1));CS.append((gg,cp_&(gg<2)&(df>0),(.30,),None))
CS.append((hb-ALT,tor&(hb<ALT+2.5),(.25,-.25),-1));CS.append((TB-(3.6 if ELA else 5.2),ma&(TB<9),(.25,),None if ELA else -1))
q3=np.stack([ax_,y_,z_],1)-OM;pe=q3-(q3@DI)[:,None]*DI;an_=np.arctan2(pe[:,2],pe[:,0]*DI[1]*-1+pe[:,1]*DI[0]);CS.append(((an_+1.2)*5.2,ma&(TB>.1)&(np.abs(an_+1.2)<.5),(),1));UM=np.where(tb<-3,an_*5.4*sm(-11,-4,tb)+pe[:,2]*1.05*sm(-4,-11,tb),an_*5.4)
lc=jn-1-r['g'][:,0];cpg=46.;pg=np.minimum(r['g'][:,1],1-r['g'][:,1])*cpg;edg=np.minimum(lc*.72,pg);CS.append((np.where(col&(r['g'][:,0]>6.5),edg,-9),col&(r['g'][:,0]>6.5),(.55,),None))
rel=np.zeros(len(V));gas=np.zeros(len(V));fz1=rd(rp,2.3,61);fz2=rd(rp,4.4,62);fz3=rd(rp,.8,64)
for f_,m_,pts_,la_ in CS:
    if la_ is not None: t_=f_*la_ if la_>0 else -f_;rel+=m_*.085*sm(-.06,.06,t_)*sm(1.25,1.10,t_)
    c0=np.mean(pts_) if pts_ else .3;pk=np.exp(-((f_-c0)/.75)**2)*m_;rel+=pk*(.035*fz1+.018*fz2);gas=np.maximum(gas,pk*np.clip(.42+.7*fz1+.3*fz2,0,1)*.6)
gas=np.maximum(gas,np.maximum(np.exp(-(df/.22)**2)*(cp_&fren),np.exp(-(edg/.25)**2)*(col&(r['g'][:,0]>6.5))));gas=np.maximum(gas,np.exp(-(hb/.25)**2)*tor);avs=np.zeros(len(V))
if ELA: vir=ma&(TB<3.6);rel+=.26*sm(3.68,3.52,TB)*ma;avs=vir*1.      # punho dobrado: aparece o avesso
# cotovelo: o lado de fora do meio do braço, onde a mesa come o pano
cot=14.2 if ELA else 15.;tr=np.clip(-Nn[:,2]*.95+.25*Nn[:,0]*np.sign(x_),0,1);EL=np.exp(-((tb-cot)/(3.6 if ELA else 5.0))**2)*sm(.25,.85,tr)*ma;PN=np.exp(-(np.clip(TB,0,9)/(.35 if ELA else .75))**2)*ma+.55*np.exp(-((TB-(3.6 if ELA else 0.))/.3)**2)*ma;OB=.35*np.exp(-((arm+1.)/2.)**2)*sm(.55,.95,Nn[:,1])*cp_;f_=(.55 if ELA else 1.);gas=np.clip(np.maximum(gas*(.8 if ELA else .75),np.maximum(f_*EL*(1+.35*fz3+.25*fz1),np.maximum(PN*(1+.3*fz1),OB*(1+.6*fz3)))),0,1)
suj=np.clip((0 if ELA else 1)*(.65*np.exp(-(np.clip(TB-.6,0,9)/2.6)**2)*ma+.45*np.exp(-(hb/3.)**2)*tor*fren+.40*np.exp(-((df-2.)/2.4)**2)*tor*fren*sm(-44,-54,y_)+.35*(col&(r['g'][:,0]<6))+.3*EL)*np.clip(.6+.5*fz3+.35*fz1,0,1.3)+(.14 if ELA else 0)*np.exp(-(TB/3)**2)*ma,0,1)
rel+=.030*rd(rp,1.2,63)*(1-.5*EL)+.05*EL*rd(rp*[1,1,1],1.5,65)-(.03*EL if not ELA else 0)
V=V+Nn*rel[:,None];V=calmo(V,FF_,sm(4,1.5,np.abs(x_))*sm(-40,-44,y_)*(z_<-12)*(hb>5.5),260);V=encosta(V,FF_,KT2,VT,NT,.30 if ELA else .5,2.,5,12);V=encosta(V,FF_,KB,XB,NB,.30,2.,3,10);Nn=nrm(V,FF_);mede('jaqueta x camiseta' if ELA else 'jaqueta x corpo',V-Nn*.16,KT2,VT,NT,1.5);mede('jaqueta x corpo',V-Nn*.16,KB,XB,NB,1.5)
uv=np.where(col[:,None],np.stack([r['g'][:,1]*cpg,r['g'][:,0]*.72],1),np.where(ma[:,None],np.stack([UM,tb],1),np.stack([x_,y_-np.abs(z_+10.)],1)))
for f_,m_,pts_,la_ in CS:
    for d_ in pts_: ponto(linhas(V,Nn,FF_,f_,d_,m_),.28 if ELA else .24,.11 if ELA else .09,.032 if ELA else .024)
# folha própria (136 cm de lado): corpo aberto pela frente, duas mangas, gola
TH=np.arctan2(x_,z_+10.)%(2*np.pi);A1=np.where(col[:,None],np.stack([2+r['g'][:,1]*cpg,70+r['g'][:,0]*.72],1),np.where(ma[:,None],np.stack([114+UM*.92,np.where(x_>0,19+tb,80+tb)],1),np.stack([1+TH*14.5,-y_-12+.0*z_],1)));ATL=136.
jp=[]      # face que cruza a emenda da folha: vai inteira para um lado
FA=A1[FF_].copy();U0=uv[FF_].copy()
for c_,lim in((0,40.),):
    d=np.ptp(FA[...,0],axis=1)>25;same=(ma[FF_].all(1)|(~ma[FF_]).all(1));m=d&tor[FF_].all(1);FA[m,:,0]=np.where(FA[m,:,0]>46,FA[m,:,0],FA[m,:,0]+91.1)
    m=d&ma[FF_].all(1);w_=FA[m,:,0];FA[m,:,0]=np.where(w_<114,w_+.92*5.4*2*np.pi,w_);w0=U0[m,:,0];U0[m,:,0]=np.where(w0<0,w0+5.4*2*np.pi,w0)
mis=~(ma[FF_].all(1)|tor[FF_].all(1)|col[FF_].all(1));k1=np.argmax(ma[FF_],1);FA[mis]=np.take_along_axis(FA[mis],np.argmax(tor[FF_[mis]]|col[FF_[mis]],1)[:,None,None],1);U0[mis]=np.take_along_axis(U0[mis],np.argmax(tor[FF_[mis]]|col[FF_[mis]],1)[:,None,None],1)+(V[FF_[mis]]-V[FF_[mis]][:,:1])[:,:,:2]
C_='''#include <math.h>
void ras(int nt,const float*p,const float*a,int k,int W,float*o,unsigned char*m){for(int t=0;t<nt;t++){const float*q=p+6*t;float x0=q[0],y0=q[1],x1=q[2],y1=q[3],x2=q[4],y2=q[5],D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0);if(fabsf(D)<1e-9)continue;int a0=floorf(fminf(x0,fminf(x1,x2))),a1=ceilf(fmaxf(x0,fmaxf(x1,x2))),b0=floorf(fminf(y0,fminf(y1,y2))),b1=ceilf(fmaxf(y0,fmaxf(y1,y2)));if(a1-a0>600||b1-b0>600)continue;for(int y=b0<0?0:b0;y<=b1&&y<W;y++)for(int x=a0<0?0:a0;x<=a1&&x<W;x++){float X=x+.5f,Y=y+.5f,u=((X-x0)*(y2-y0)-(x2-x0)*(Y-y0))/D,v=((x1-x0)*(Y-y0)-(X-x0)*(y1-y0))/D;if(u<-.02f||v<-.02f||u+v>1.02f)continue;float*r=o+(long)(y*(long)W+x)*k;for(int c=0;c<k;c++)r[c]=a[(3*t)*k+c]*(1-u-v)+a[(3*t+1)*k+c]*u+a[(3*t+2)*k+c]*v;m[y*(long)W+x]=1;}}}'''
open('/tmp/ras.c','w').write(C_);subprocess.run('gcc -O2 -shared -fPIC /tmp/ras.c -o /tmp/ras.so -lm',shell=True,check=True);LB=ctypes.CDLL('/tmp/ras.so');WT=4096
AT=np.concatenate([U0,np.stack([gas,suj,avs],1)[FF_]],2).astype('f4');tri=lambda a:np.concatenate([a[:,[0,1,2]],a[:,[0,2,3]]]);p_=np.ascontiguousarray((tri(FA)/ATL*WT).astype('f4'));a_=np.ascontiguousarray(tri(AT));O=np.zeros((WT,WT,5),'f4');Mk=np.zeros((WT,WT),'u1');fp=lambda a,t:a.ctypes.data_as(ctypes.POINTER(t));LB.ras(len(p_),fp(p_,ctypes.c_float),fp(a_,ctypes.c_float),5,WT,fp(O,ctypes.c_float),fp(Mk,ctypes.c_ubyte))
_,lb=cv2.distanceTransformWithLabels(1-Mk,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.nonzero(Mk);vy=np.zeros(lb.max()+1,'i4');vx=vy.copy();vy[lb[yy,xx]]=yy;vx[lb[yy,xx]]=xx;O=O[vy[lb],vx[lb]]
TX=T+'tx/';tec='jeans' if ELA else 'cotele';LD=10. if ELA else 9.9;ti=cv2.imread(TX+f'{tec}_cor.jpg').astype('f4')/255;ti=np.where(ti<=.04045,ti/12.92,((ti+.055)/1.055)**2.4);ti=cv2.resize(ti,(512,512),interpolation=cv2.INTER_AREA);H_=ti.shape[0];cor=ti[(np.floor(O[...,1]/LD*H_).astype(int))%H_,(np.floor(O[...,0]/LD*H_).astype(int))%H_][...,::-1]
rn=np.random.default_rng(4);nz=lambda s,sd:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(np.random.default_rng(sd).normal(size=(WT,WT)).astype('f4'),(0,0),s));n1,n2,n3=nz(3,1),nz(11,2),nz(45,3);g_=np.clip(O[...,2]*(1+.35*n1+.25*n2),0,1)[...,None];sj=np.clip(O[...,3]*(1+.35*n2+.30*n3),0,1)[...,None];lum=cor.mean(-1,keepdims=True);ml=lum.mean()
if ELA: w_=np.array([.40,.47,.56])*(.72+.55*lum/ml*.5);cor=cor*(1+.10*n3[...,None]);av=np.array([.33,.38,.44])*(.75+.35*np.clip(.5+.25*n1[...,None],0,1));cor=cor*(1-O[...,4:])+av*O[...,4:];cor=cor*(1-g_*.80)+w_*g_*.80
else: w_=np.array([.215,.178,.118])*(.80+.20*lum/ml);cor=cor*(1+.12*n3[...,None]);cor=cor*(1-g_*.88)+w_*g_*.88;fio_=np.clip((O[...,2]*1.25+.22*n1-.98)*3,0,1)[...,None];cor=cor*(1-fio_*.6)+np.array([.34,.30,.23])*fio_*.6
cor=cor*(1-sj*.62)+np.array([.010,.008,.006])*sj*.62;im=np.where(cor<=.0031308,cor*12.92,1.055*np.maximum(cor,1e-9)**(1/2.4)-.055);cv2.imwrite(f'{PX}/{n}_jaqueta_cor.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[1,88]);cv2.imwrite(f'{PX}/{n}_jaqueta_gasto_sujo.png',cv2.resize((np.dstack([0*sj[...,0],sj[...,0],g_[...,0]])*255).astype('u1'),(1024,1024),interpolation=cv2.INTER_AREA))
o=malha('jaqueta',V,FF_,None,U0/LD*[1,-1]);l=o.data.uv_layers.new(name='atlas');q=FA/ATL;l.data.foreach_set('uv',q.astype('f4').ravel());m=o.modifiers.new('g','SOLIDIFY');m.thickness=(.16 if ELA else .20)/100;m.offset=-1;m.use_rim=True;m.use_rim_only=True;m=o.modifiers.new('d','DECIMATE');m.ratio=.14;PECAS.append((o,'jaqueta','jaqueta'));tubos('jaqueta_ponto','linha_j',.032 if ELA else .024)
s=open(T+'roupa.py').read();a=s.index("KV=cKDTree(rp);la_=1");c=s.index("if MOL:\n    c=V[FF_].mean(1)");s=s[a:c].replace('&fren&cor_p','&fren&tor').replace("malha('botao'","junta('botao'").replace("bpy.data.materials['botao'])","np.zeros((len(P),2)),np.zeros((len(P),2)),'botao')").replace("P,np.stack([I*56+J,I*56+(J+1)%56,(I+1)*56+(J+1)%56,(I+1)*56+J],1),np.zeros","P,np.stack([I*56+J,I*56+(J+1)%56,(I+1)*56+(J+1)%56,(I+1)*56+J],1),np.zeros");s=s.replace("(-25.6,-33.4,-41.5)","(-26.5,-34.5,-42.5,-50.5,-55.2)" if ELA else "(-25.6,-34.,-42.5,-51.,-59.5,-64.8)").replace("[-60,-40,-22],[7.6,6.6,5.0] if ELA","[-60,-40,-22],[7.4,6.9,6.4] if ELA");exec(s)
# ---- GLB
def grava(arq,nomes):
    buf=bytearray();gj=dict(asset=dict(version='2.0',generator='gente/veste.py'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],textures=[],images=[],samplers=[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)]);MI={}
    def vista(b,alvo):
        while len(buf)%4: buf.append(0)
        gj['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b),target=alvo));buf.extend(b);return len(gj['bufferViews'])-1
    def ace(a,tp,alvo):
        d=dict(bufferView=vista(a.tobytes(),alvo),componentType=5125 if a.dtype==np.uint32 else 5126,count=len(a) if a.ndim>1 else a.size,type=tp)
        if tp=='VEC3': d['min'],d['max']=a.min(0).tolist(),a.max(0).tolist()
        gj['accessors'].append(d);return len(gj['accessors'])-1
    def tex(u): gj['images'].append(dict(uri=u));gj['textures'].append(dict(sampler=0,source=len(gj['images'])-1));return len(gj['textures'])-1
    LI=dict(linha_t=(.50,.47,.42),linha_j=(.46,.235,.055) if ELA else (.12,.092,.045),etiqueta=(.62,.60,.55),botao=(.42,.20,.10) if ELA else (.045,.03,.02))
    def mt(m):
        if m in MI: return MI[m]
        p=dict(metallicFactor=1. if m=='botao' and ELA else 0.,roughnessFactor=.4 if m=='botao' else .9);d=dict(name=f'{n}_{m}',doubleSided=True,pbrMetallicRoughness=p)
        if m=='jaqueta': p.update(baseColorTexture=dict(index=tex(f'{n}_jaqueta_cor.jpg'),texCoord=1),metallicRoughnessTexture=dict(index=tex(f'{tec}_orm.jpg')),roughnessFactor=1.);d['normalTexture']=dict(index=tex(f'{tec}_normal.jpg'))
        elif m=='camiseta': p.update(baseColorTexture=dict(index=tex('malha_ela_cor.jpg')),metallicRoughnessTexture=dict(index=tex('malha_orm.jpg')),roughnessFactor=1.);d['normalTexture']=dict(index=tex('malha_normal.jpg'))
        else: p['baseColorFactor']=[*LI[m],1]
        gj['materials'].append(d);MI[m]=len(gj['materials'])-1;return MI[m]
    tt=0
    for o,nm,m in PECAS:
        if nm.split('_')[0] not in nomes: continue
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();nt=len(e.loop_triangles);I=np.empty(nt*3,'i4');e.loop_triangles.foreach_get('vertices',I);IL=np.empty(nt*3,'i4');e.loop_triangles.foreach_get('loops',IL);P=np.empty(len(e.vertices)*3,'f4');e.vertices.foreach_get('co',P);P=P.reshape(-1,3);Nv=np.empty(len(e.vertices)*3,'f4');e.vertices.foreach_get('normal',Nv);Nv=Nv.reshape(-1,3);cv=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1);uvs=[]
        for l in list(e.uv_layers)[:2]: a=np.empty(len(e.loops)*2,'f4');l.data.foreach_get('uv',a);uvs.append(a.reshape(-1,2)[IL])
        ch=np.round(np.c_[I,uvs[0]*4e3,uvs[1]*4e4] if m in('jaqueta','camiseta') else I[:,None]).astype('i8');_,ix,inv=np.unique(ch,axis=0,return_index=True,return_inverse=True);vi=I[ix];pr_=dict(attributes=dict(POSITION=ace(cv(P)[vi].astype('f4'),'VEC3',34962),NORMAL=ace(nor(cv(Nv)[vi]).astype('f4'),'VEC3',34962)),indices=ace(inv.ravel().astype('u4'),'SCALAR',34963),material=mt(m))
        if m in('jaqueta','camiseta'): pr_['attributes']['TEXCOORD_0']=ace(uvs[0][ix].astype('f4'),'VEC2',34962);pr_['attributes']['TEXCOORD_1']=ace(uvs[1][ix].astype('f4'),'VEC2',34962)
        gj['meshes'].append(dict(name=f'{n}_{nm}',primitives=[pr_]));gj['nodes'].append(dict(name=f'{n}_{o.name.replace(".","_")}',mesh=len(gj['meshes'])-1));gj['scenes'][0]['nodes'].append(len(gj['nodes'])-1);tt+=nt;o.to_mesh_clear()
    while len(buf)%4: buf.append(0)
    if not gj['images']: [gj.pop(k) for k in('images','textures')]
    gj['buffers']=[dict(byteLength=len(buf))];js=json.dumps(gj,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(f'{PX}/{arq}','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(buf))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(buf),0x004E4942)+buf);print(arq,tt,'triângulos %.1f MB'%((28+len(js)+len(buf))/1e6))
import shutil
for f in((f'{tec}_normal.jpg',f'{tec}_orm.jpg')+(('malha_ela_cor.jpg',) if ELA else ())): shutil.copy(TX+f,PX)
if ELA: shutil.copy(TX+'malha_ela_normal.jpg',PX+'/malha_normal.jpg');shutil.copy(TX+'malha_ela_orm.jpg',PX+'/malha_orm.jpg');grava('ela_camiseta.glb',('camiseta','vies','etiqueta'))
grava(f'{n}_jaqueta.glb',('jaqueta','botao'))
