# Folha inteira pintada no próprio corpo dela: 0 jiboia, 1 jiboia rajada, 2 gerânio, 3 couve. python3 folhas.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
S='/tmp/pf/fi/'; pinta.TMP=S; n=1024; C=[];Ns=[];O=[]; T=Tela(n,n,.12,.12); r=T.ru; v1,v2,v3,v4=r(.05,1,4),r(.014,2,4),r(.004,3,4),r(.0012,4,3); u=(np.arange(n)+.5)/n*2-1; U,Vv=np.meshgrid(u,1-(np.arange(n)+.5)/n); g=np.random.default_rng(7)   # Vv: 0 no cabo, 1 na ponta
cel=r(.0011,9,1,.5)
def poe(cor,H,rug): C.append(l2s(np.clip(cor,0,1))); Ns.append(T.normal(H,1.)); O.append(np.stack([np.ones_like(H),np.clip(rug,.18,.95),0*H],-1))
for k in range(4):
    if k!=2:   # uma nervura no meio, as outras saem em arco para a ponta
        nv={0:9,1:9,3:7}[k]; s=np.abs(U); t=Vv-s*.42+.10*s*s+.012*np.sin(s*9+k); q=(t*nv)%1-.5; q=np.where((t>-.05)&(t<.95),q,.5); esp={3:.075}.get(k,.030)*(1.1-s); ner=np.exp(-(q/np.maximum(esp,.008))**2)*ss(1.05,.75,s); mei=np.exp(-(U/(.022 if k<3 else .045)/(1.15-Vv*.85))**2); gomo=np.cos(q*2*np.pi)*-.5+.5
    else:   # gerânio: sete nervuras do centro, anel escuro
        ro=np.hypot(U,Vv*2-1); a=np.arctan2(Vv*2-1,U); q=((a*7/(2*np.pi)+.5*0+.25)%1)-.5; ner=np.exp(-(q*ro/.040)**2)*ss(1.05,.6,ro); q2=((a*21/(2*np.pi)+.25)%1)-.5; ner=np.maximum(ner,.6*np.exp(-(q2*ro/.030)**2)*ss(.35,.5,ro)); mei=np.exp(-(ro/.05)**2); gomo=np.clip(np.abs(q)*2,0,1)*ss(.1,.5,ro)
    base=[lin('4f7230'),lin('56762f'),lin('5b7a42'),lin('51695a')][k]; cor=base*(.74+.40*v1[...,None])*(.92+.16*cel[...,None])*(1+.16*(gomo-.5))[...,None]; vei=[lin('8fa45a'),lin('9db062'),lin('86a062'),lin('b3bda5')][k]; cor=mx(cor,vei,np.clip(ner*.85+mei*.95,0,1)*(.85 if k<3 else .95))
    if k==1: raj=ss(.60,.66,r(.05,21,4,.6,.35,1.6)+.05*(v2-.5)); cor=mx(cor,lin('b9b782')*(.85+.25*v2[...,None]),raj*.85*(1-mei))
    if k==2: cor*=(1-.42*np.exp(-((ro-.58-.05*(v2-.5))/.13)**2))[...,None]
    H=(gomo-.5)*(.0011 if k!=3 else .0022)*(1-.2*Vv)-ner*.0004-mei*.0008+(v2-.5)*.0009+(cel-.5)*.00005; cor*=(1-.22*np.clip(T.borra(ner.astype(f4),.0008)-ner,0,1))[...,None]*(.90+.2*v3[...,None]); rug={0:.27,1:.27,2:.74,3:.62}[k]+.10*(v2-.5)+.14*ner*.4
    bo=np.abs(U) if k!=2 else ro; sec=ss(.56,.72,.62*ss(.72,1.05,bo)+.55*(ss(.80,1.,Vv) if k!=2 else 0)+.34*v2*ss(.55,.95,bo)); cor=mx(cor,lin('8d6b3a')*(.6+.6*v3[...,None]),sec*.9); hal=np.clip(T.borra(sec.astype(f4),.0025)-sec,0,1); cor=mx(cor,lin('b0a24e'),hal*.8); rug+=sec*.3
    pi_=np.zeros((n,n),np.uint8); [cv2.circle(pi_,(int(g.uniform(80,944)),int(g.uniform(80,944))),int(g.gamma(2.,1.8)+1),int(g.uniform(110,240)),-1,cv2.LINE_AA) for _ in range(26)]; pi_=pi_.astype(f4)/255; cor=mx(cor,lin('6b4c2a'),pi_*.6); po=ss(.50,.74,v1+.3*(v3-.5))*.26; cor=mx(cor,lin('9a907a'),po); rug+=po*.9; poe(cor,H,rug)
gr=lambda A:np.vstack([np.hstack(A[:2]),np.hstack(A[2:])]); salva(gr(C),'T_pf_folhaj_cor.jpg',None,92); salva_n(gr(Ns),'T_pf_folhaj_normal.jpg',None,92); salva(gr(O),'T_pf_folhaj_orm.jpg',(1024,1024),90); print('ok folhas')
