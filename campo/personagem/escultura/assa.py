"""Escultura -> malha leve + folhas de 4096 (cor, relevo+aspereza). python3 assa.py ela|ele [lado]   lê /home/claude/tmp/<nome>.npz, grava /home/claude/tmp/<nome>_leve.npz e ../protagonistas/"""
import numpy as np,sys,os,ctypes,cv2,bpy,time
from scipy.spatial import cKDTree
from zonas import *
NOME=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 4096;ELA=NOME=='ela';A=os.path.dirname(os.path.abspath(__file__));SA=A+'/../protagonistas/';os.makedirs(SA,exist_ok=True);t0=time.time()
FICHA=dict(ela=dict(mel=.82,san=.17,lab=.74,sard=.55,oliva=.05),ele=dict(mel=.64,san=.18,lab=.50,sard=.12,oliva=.08))[NOME]
PELO=np.array([.022,.013,.0085]) if ELA else np.array([.018,.0115,.008])
R=ctypes.CDLL('/home/claude/tmp/raster.so');C_=ctypes.CDLL('/home/claude/tmp/ruido.so');pt=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def gr(p,s=1): p=np.ascontiguousarray(p,'f4');o=np.empty(len(p),'f4');C_.grad(ctypes.c_long(len(p)),pt(p),pt(o),s);return o
def cel(p,s=1): p=np.ascontiguousarray(p,'f4');o=[np.empty(len(p),'f4') for _ in range(3)];C_.cel(ctypes.c_long(len(p)),pt(p),*[pt(q) for q in o],s);return o
def raster(T,uvc,at):
    T=np.ascontiguousarray(T,'i4');uvc=np.ascontiguousarray(uvc,'f4');at=np.ascontiguousarray(at,'f4');k=at.shape[1];o=np.zeros((W*W,k),'f4');m=np.zeros(W*W,'u1');R.raster(ctypes.c_long(len(T)),pt(T),pt(uvc),pt(at),k,W,pt(o),pt(m));return o,m.astype(bool)
# as ilhas da base cabem numa folha só: rosto grande, peito e boca por dentro menores
LUG={(0,0):(.555,-.028,-.024),(0,2):(.555,.472,-.024),(0,1):(.40,-.005,.34),(0,3):(.40,.247,.34),(1,1):(.40,.475,.33),(1,3):(.40,-.02,.555),(1,0):(.40,.745,.425),(1,2):(.40,.815,.425),(3,0):(.40,.17,.42),(3,2):(.40,.37,.42)}
def empac(uv):
    t=np.floor(uv.mean(1)).astype(int);o=np.empty_like(uv)
    for k,(s,x,y) in LUG.items():
        m=(t==k).all(1);o[m]=(uv[m]-np.array(k))*s+np.array([x,y])
    return o.astype('f4')
d=np.load(f'/home/claude/tmp/{NOME}.npz');b=np.load('/home/claude/tmp/base_%s.npz'%('female' if ELA else 'male'))
nor=lambda v:v/(np.linalg.norm(v,axis=1,keepdims=True)+1e-12)
def normais(V,F):
    n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);o=np.zeros_like(V,dtype='f8')
    for i in range(3):
        for j in range(4): o[:,i]+=np.bincount(F[:,j],n[:,i],len(V))
    return nor(o)
# ---------- malha leve: colapso guiado, com olho, boca, nariz e orelha poupados
Q=d['baixo'].astype(float);X=b['X'];F=b['F'];U=empac(b['uv']);NQ=normais(Q,F);bpy.ops.wm.read_factory_settings(use_empty=True)
k=(X[F][:,:,1].min(1)>-29.5);F1=F[k];U1=U[k];us=np.unique(F1);nv=np.full(len(X),-1);nv[us]=np.arange(len(us))
me=bpy.data.meshes.new('l');me.vertices.add(len(us));me.vertices.foreach_set('co',Q[us].astype('f4').ravel());me.loops.add(len(F1)*4);me.loops.foreach_set('vertex_index',nv[F1].astype('i4').ravel());me.polygons.add(len(F1));me.polygons.foreach_set('loop_start',np.arange(0,len(F1)*4,4,dtype='i4'));me.update();u=me.uv_layers.new(name='u');u.data.foreach_set('uv',U1.ravel())
a=me.attributes.new('ref','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',X[us].astype('f4').ravel())
ob=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(ob);x,y,z=X[us].T;ax=np.abs(x)
g=lambda cx,cy,rx,ry:np.exp(-(((ax-cx)/rx)**2+((y-cy)/ry)**2))*(z>-2)
imp=np.clip(1.0*g(3.35,0,1.9,.95)+.8*g(0,-7.0,3.2,1.5)+.7*g(0,-3.6,2.2,1.4)+.55*((ax>6.9)&(z<-5.5)&(z>-11)&(y>-5.8)&(y<1.4))+.30*((z>-1)&(y>-11.5)&(y<4)),0,1)
vg=ob.vertex_groups.new(name='w')
for q in range(0,11): 
    i=np.nonzero(np.round((1-imp)*10)==q)[0]
    if len(i): vg.add(i.tolist(),max(q/10,.02),'REPLACE')
m=ob.modifiers.new('t','TRIANGULATE');m=ob.modifiers.new('d','DECIMATE');m.ratio=62000/(len(F1)*2);m.vertex_group='w';m.vertex_group_factor=6.;m.use_collapse_triangulate=True
e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);VL=np.empty(n*3,'f4');e.vertices.foreach_get('co',VL);VL=VL.reshape(-1,3);TL=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',TL);TL=TL.reshape(-1,3);UL=np.empty(len(e.loops)*2,'f4');e.uv_layers[0].data.foreach_get('uv',UL);UL=UL.reshape(-1,3,2)
rl=np.empty(n*3,'f4');e.attributes['ref'].data.foreach_get('vector',rl);rl=rl.reshape(-1,3)
gn=np.cross(VL[TL[:,1]]-VL[TL[:,0]],VL[TL[:,2]]-VL[TL[:,0]]).astype(float);gv=np.zeros((n,3))
for a_ in range(3):
    for b_ in range(3): gv[:,a_]+=np.bincount(TL[:,b_],gn[:,a_],n)
gv=nor(gv);e_,i=cKDTree(Q).query(VL,k=16);nota=(NQ[i]*gv[:,None]).sum(-1)-e_*2.5;i=i[np.arange(n),nota.argmax(1)];NL=NQ[i].astype('f4')          # do mesmo lado: lábio de cima não pega normal do de baixo;print('leve',n,'v',len(TL),'tri %.0fs'%(time.time()-t0))
# ---------- quadro da malha leve no UV
e1=VL[TL[:,1]]-VL[TL[:,0]];e2=VL[TL[:,2]]-VL[TL[:,0]];s1=UL[:,1]-UL[:,0];s2=UL[:,2]-UL[:,0];de=(s1[:,0]*s2[:,1]-s1[:,1]*s2[:,0]);de=np.where(np.abs(de)<1e-12,1e-12,de)[:,None]
Pu=(e1*s2[:,1:]-e2*s1[:,1:])/de;Pv=(e2*s1[:,:1]-e1*s2[:,:1])/de;tt=np.repeat(np.arange(len(TL)),3).reshape(-1,3)
nf=nor(np.cross(e1,e2));Gu=nor(np.cross(Pv,nf));Gu*=np.sign((Gu*Pu).sum(1,keepdims=True));Gv=nor(np.cross(nf,Pu));Gv*=np.sign((Gv*Pv).sum(1,keepdims=True))
nl,ml=raster(TL,UL,NL);tb,_=raster(np.arange(len(TL)*3).reshape(-1,3),UL,np.repeat(np.concatenate([Gu,Gv],1),3,0));print('leve no UV %.0fs'%(time.time()-t0))
# ---------- escultura no UV
F2=d['F'];U2=empac(d['uv']);V=d['V'].astype(float);NV=normais(V,F2).astype('f4');at=np.concatenate([NV,d['ref'],d['H'][:,None],V],1).astype('f4');del V
T=np.concatenate([F2[:,[0,1,2]],F2[:,[0,2,3]]]);uc=np.concatenate([U2[:,[0,1,2]],U2[:,[0,2,3]]]);o,mk=raster(T,uc,at);del T,uc,at;mk&=ml;ix=np.nonzero(mk)[0];print('escultura no UV %.0fs, cobre %.0f%%'%(time.time()-t0,mk.mean()*100))
nh=nor(o[ix,:3]);r=o[ix,3:6];hh=o[ix,6];pp=o[ix,7:10];n0=nor(nl[ix]);Tn=tb[ix,:3];Bn=tb[ix,3:]
Tn=nor(Tn-n0*(Tn*n0).sum(1,keepdims=True));Bn=nor(Bn-n0*(Bn*n0).sum(1,keepdims=True));q=nh/np.maximum((nh*n0).sum(1,keepdims=True),.25)-n0
c_=(Tn*Bn).sum(1);a_=(q*Tn).sum(1);b_=(q*Bn).sum(1);dt=np.maximum(1-c_*c_,.05);al=(a_-c_*b_)/dt;be=(b_-c_*a_)/dt;rx=-al;ry=be           # q = -T rx + B ry
# ---------- cavidade: o quanto o ponto está abaixo da vizinhança
def cheio(v,vazio=0.): im=np.full(W*W,vazio,'f4');im[ix]=v;return im.reshape(W,W)
def borra(v,s): w=cheio(np.ones(len(ix),'f4'));return (cv2.GaussianBlur(cheio(v),(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)).ravel()[ix]
esc=W/4096;cav=np.clip((hh-borra(hh,7*esc))/.008,-1.6,1.)
# ---------- cor: melanina e sangue por ponto
x,y,z=r.T;ax=np.abs(x);G=lambda cx,cy,cz,rx,ry,rz:np.exp(-(((ax-cx)/rx)**2+((y-cy)/ry)**2+((z-cz)/rz)**2));dy=0 if ELA else -.35
n1=gr(r*.55,1);n2=gr(r*1.7,2);n3=gr(r*5.2,3);n4=gr(r*15,4);n5=gr(r*.9+7,5)
mel=FICHA['mel']*(1+.16*n1+.13*n2+.13*n3+.11*n4);san=FICHA['san']*(1+.55*n5+.45*gr(r*2.6,6)+.40*gr(r*8,7))
san+=.62*(.36*G(4.6,-2.9+dy,0,2.0,1.7,3)*(1+.5*n2)+.46*G(0,-3.1+dy,4,1.3,1.2,2)+.40*G(1.75,-3.9+dy,2,.35,.7,1.2)+.22*G(0,-9.8,2,1.6,1.1,2)+.50*((ax>7.1)*sm(-5.4,-6.2,z)*sm(-11.5,-10.4,z)*sm(-6.4,-5.4,y)*sm(1.6,.8,y))+.16*G(0,-4.9+dy,3,1.2,.6,1.5))
palp=G(3.35,.55,1,2.0,.75,2);oli=G(2.7,-1.15,1,1.5,.55,2);mel+=FICHA['mel']*(.44*palp+.24*oli+.14*G(0,-6.9+dy,3,3.4,1.9,3)-.05*G(0,4,1,4,2,4));san+=.10*palp+.04*oli-.07*G(0,4.5,1,4,2,4);mel+=.05*palp
marg=np.exp(-((np.hypot((ax-3.32)/1.55,(y+.02)/.60)-1)/.10)**2)*(z>-.6);                                                            # beira da pálpebra
# raiz dos cílios: faixa fina e escura na beira de cima, mais leve embaixo
for ev in(d['eL'],d['eR']):
    ce=ev.mean(0);Re=np.linalg.norm(ev-ce,axis=1).mean();qe=pp-ce;de_=np.linalg.norm(qe,axis=1)-Re;pt_=(de_<.2)&(qe[:,2]>.1)&(np.abs(qe[:,0])<1.3)&(nh[:,2]>.35);ub=np.clip(((qe[:,0]+1.3)/2.6*52).astype(int),0,51)
    for cima in(1,-1):          # beira = o ponto mais baixo (ou mais alto) da pele que olha para a frente, em cada coluna
        k=np.nonzero(pt_&(qe[:,1]*cima>-.05))[0];m_=np.full(52,9.);np.minimum.at(m_,ub[k],qe[k,1]*cima);m_=np.convolve(np.pad(m_,2,'edge'),np.ones(5)/5,'valid');f_=qe[k,1]*cima-m_[ub[k]];mel[k]+=sm(.075,.02,f_)*(1.3 if cima>0 else .4)*(1 if ELA else .7)
# sarda, pinta, mancha de sol
f1,f2,i_=cel(r*3.1,21);sa=np.exp(-(f1/.20)**2)*(i_>.52)*(sm(6.5,3.5,ax)*sm(-6.2,-3.2,y)*sm(.9,-.8,y)*(z>-3)+.25);mel+=FICHA['sard']*sa*(.35+.65*i_)*.55
f1,f2,i_=cel(r*7.3,22);mel+=FICHA['sard']*np.exp(-(f1/.22)**2)*(i_>.70)*sm(6,3.5,ax)*sm(-5,-2.8,y)*sm(.9,-.6,y)*(z>-3)*.40
for px,py,pr in(((2.9,-5.35,.075),(-5.6,-4.3,.06),(-3.1,-12.9,.09),(5.9,1.0,.05)) if ELA else ((-4.9,-3.4,.08),(1.6,3.6,.055),(4.2,-12.5,.10))): mel+=1.5*np.exp(-((np.hypot(x-px,y-py)+.02*n4)/pr)**4)*(z>-6)
s_,t_,on=labio(NOME,x,y,z);wob=.035*gr(r*3.,31)+.02*n4;lab=sm(-.13,.15,s_+wob)*sm(-.13,.15,t_+wob)*on;mel=mel*(1-lab)+lab*(FICHA['mel']*(1.22 if ELA else .95)+.10*n3+.30*sm(.25,.75,np.minimum(s_,0*s_+9)*0+np.where(y>np.interp(ax,[0,3],[-6.72 if ELA else -7.12]*2),s_,t_))+.16*gr(r*np.array([13,2.2,3]),73));san=san*(1-lab)+lab*(FICHA['lab']*(1+.18*n2+.14*n4))
veia=np.exp(-(gr(r*.62,41)/.045)**2)*sm(4.2,5.6,ax)*sm(6.5,4.,y)*sm(.6,1.6,y)+.8*np.exp(-(gr(r*np.array([.55,.22,.55]),42)/.04)**2)*sm(-11.5,-13,y)
P0=np.array([.700,.545,.435]);cor=P0*np.exp(-np.maximum(mel,.02)[:,None]*np.array([1.02,1.33,1.62])-np.maximum(san,0)[:,None]*np.array([.055,.72,.60]))
cor*=np.array([.99,1.015,.96]);cor*=1+veia[:,None]*np.array([-.07,-.015,.02])
cor*=1+np.clip(cav,-1.5,.4)[:,None]*np.array([.20,.24,.25])
def fio(ang,fa,fl,s):            # traço de pelo pintado na pele, na direção ang
    ca,sa_=np.cos(ang),np.sin(ang);u_=x*ca+y*sa_;v_=-x*sa_+y*ca;return gr(np.stack([u_*fl,v_*fa,z*fl*.6],1),s)
# vasinho na asa do nariz e olheira
vn_=np.exp(-(gr(r*np.array([3.2,2.2,2.6]),75)/.05)**2)*G(1.55,-3.7+dy,2,.75,.9,2);cor*=1-vn_[:,None]*np.array([.03,.16,.13])
ol_=G(2.6,-1.25,1,1.2,.42,2);cor*=1-ol_[:,None]*np.array([.13,.12,.05])
# sobrancelha: sombra na pele (os fios vêm em malha)
w,_,rr=sobr(NOME,x,y,z);w=w*(1-(np.exp(-((x+.35*(y-1.6)-FALHA[0])/FALHA[1])**4) if ELA else 0));w=w*(.60 if ELA else .62)*(.7+.6*np.clip(n4+.3,0,1));cor=cor*(1-w[:,None])+(PELO*.6+cor*.05)*w[:,None]
# couro cabeludo: raiz escura que rareia na borda
h=linha(NOME,x,y,z);bor=h+.55*gr(r*2.2,51)+.35*gr(r*6,52);f1,f2,i_=cel(r*13,53);pon=np.exp(-(f1/.33)**2)
if ELA: bor=bor+.45*fio(np.radians(np.interp(ax,[0,3,5,7],[90,105,140,165]))*1.,9,1.1,55);w=(1-.50*risca(x,y,z))*sm(-.25,1.25,bor)*np.clip(.45+.55*pon+.55*sm(.2,1.2,bor),0,1)*.99
else: tr_=np.clip(fio(np.radians(-105),25,5,56)*1.9+.35,0,1);w=np.where(z>-2.5,sm(-.2,2.6,bor)*(.35+.65*pon),sm(-.35,3.0,bor)*(.35+.65*np.maximum(tr_,sm(1.5,4,bor))))*.985
cor=cor*(1-w[:,None])+(PELO*(np.array([.74,.60,.50]) if ELA else np.array([.60,.56,.55]))+cor*(.05 if ELA else .03))*w[:,None]
if not ELA:                      # barba de três dias: ponto a ponto e sombra fria por baixo
    bb=barba(x,y,z)*(.75+.5*np.clip(gr(r*1.1,61)+.4,0,1))*(1-lab);p1=np.clip(fio(np.radians(np.where(y>-6.4,np.where(x>0,-52,-128),-90)),24,5.5,62)*2.6-.35,0,1);p2=np.clip(fio(np.radians(-80),29,7,63)*2.6-.45,0,1);w=np.clip(bb*(.62*p1+.42*p2),0,.70);cor=cor*(1-w[:,None])+(PELO*1.2+cor*.10)*w[:,None]
cor=np.clip(cor,.002,1)
asp=.66+.05*n2+.03*n4-.20*(G(0,-2.6+dy,3,1.6,1.8,3)+.8*G(0,4.2,2,3.2,1.6,4)+.4*G(0,-9.8,2,1.4,1,2))-.17*np.clip(cav,-1.3,.6)+.07*gr(r*24,71)+.05*gr(r*9,72);asp=asp*(1-lab)+lab*(.46+.05*n3-.16*np.exp(-((y-(-6.72 if ELA else -7.12))/.22)**2));asp-=.12*marg
tons=np.where(cor<=.0031308,cor*12.92,1.055*np.power(cor,1/2.4)-.055)
def grava(nome,ch,q):
    im=np.zeros((W*W,3),'f4');im[ix]=ch;im=im.reshape(W,W,3);w=mk.reshape(W,W).astype('f4')
    for _ in range(10):          # folga nas costuras
        s=cv2.blur(im*w[...,None],(3,3));c=cv2.blur(w,(3,3));v=(w<.5)&(c>1e-3);im[v]=s[v]/c[v][:,None];w[v]=1
    v=w<.5;im[v]=ch.mean(0);cv2.imwrite(SA+nome,(np.clip(im,0,1)*255+.5).astype('u1')[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q])
grava(f'{NOME}_cabeca_cor.webp',tons,92);grava(f'{NOME}_cabeca_det.webp',np.stack([np.clip(rx,-1,1)*.5+.5,np.clip(ry,-1,1)*.5+.5,np.clip(asp,.05,1)],1),94)
np.savez(f'/home/claude/tmp/{NOME}_leve.npz',V=VL,T=TL,U=UL,N=NL,ref=rl);print('pronto %.0fs'%(time.time()-t0),'cor média sRGB do rosto',(tons[(z>0)&(y<3)&(y>-9)].mean(0)*255).round(),'inclinação p99',np.percentile(np.abs(rx),99).round(2),os.path.getsize(SA+f'{NOME}_cabeca_cor.webp')>>10,'KB',os.path.getsize(SA+f'{NOME}_cabeca_det.webp')>>10,'KB')
