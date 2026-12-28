"""Materiais feitos de FOTO ESCANEADA CC0 (ambientCG e Poly Haven; origem de cada um em fonte/ORIGEM.json). O código só muda cor de base, escala, contraste e junta desgaste.
Roda depois de superficies.py e tecidos.py e troca os conjuntos de mesmo nome. Escala marcada 'medida' vem do site; 'estimada' foi acertada pelo tamanho do grão."""
from comum import *
from comum import _grava
from PIL import Image
FO=os.path.join(RAIZ,'fonte'); OR=json.load(open(f'{FO}/ORIGEM.json')); n=1024; _c={}
def foto(q):
    if q not in _c:
        a=lambda s:np.asarray(Image.open(f'{FO}/{q}_{s}.webp').convert('RGB'),np.float32)/255
        N=a('normal')*2-1; N/=np.linalg.norm(N,axis=-1,keepdims=True); d=a('dados'); _c[q]=dict(cor=lin(a('cor')).astype(np.float32),N=N,rug=d[...,0],alt=d[...,1],ao=d[...,2])
    return {k:v.copy() for k,v in _c[q].items()}
def amostra(a,w,h,mundo,lado):  # a foto repetida cobrindo um retângulo de 'mundo' metros, em w x h pixels; número inteiro de repetições em x
    rx=max(1,round(mundo[0]/lado)); ry=mundo[1]/lado; X=(np.arange(w)+.5)/w*rx*a.shape[1]%a.shape[1]; Y=(np.arange(h)+.5)/h*ry*a.shape[0]%a.shape[0]; e=min(1,1/max(rx*a.shape[1]/w,1e-6)); b=gaussian_filter(a,[.5*max(0,1/e-1)]*2+[0]*(a.ndim-2),mode='wrap') if e<.8 else a
    return cv2.remap(np.concatenate([b,b[:,:2]],1).astype(np.float32),np.tile(X.astype(np.float32),(h,1)),np.tile(Y.astype(np.float32)[:,None],(1,w)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def tinge(c,alvo,contr=1.,croma=0.):
    l=c@np.array([.2126,.7152,.0722]); r=(l/l.mean())**contr; k=c/np.maximum(l,1e-4)[...,None]; return np.clip(np.array(alvo)*r[...,None]*(1+(k-1)*croma),0,1)
def curva_rug(r,media,vari): return np.clip((r-r.mean())/max(r.std(),1e-3)*vari+media,.03,1)
def forca(N,f): N=N*[f,f,1]; return N/np.linalg.norm(N,axis=-1,keepdims=True)
def sai(nome,q,lado,cor,N,rug,ao,metal=None,**k):
    o=OR[q] if isinstance(q,str) else OR[q[0]]; ids=[q] if isinstance(q,str) else q; N=N/np.maximum(N[...,2:],.05); N[...,:2]-=N[...,:2].mean((0,1)); N/=np.linalg.norm(N,axis=-1,keepdims=True); salva(nome,(lado,lado) if np.ndim(lado)==0 else lado,cor=np.clip(cor*(.55+.45*ao)[...,None],0,1).astype(np.float32),N=N.astype(np.float32),rug=np.clip(rug,0,1),ao=ao,metal=metal,qc=88,qn=86,qo=82,foto=[f"{OR[i]['origem']}:{OR[i]['id']}" for i in ids],escala='medida' if o['lado_m'] and abs((lado if np.ndim(lado)==0 else 0)-o['lado_m'])<.01 else 'estimada',**k)
def tecidos():
    f=foto('veludo'); sai('tecido/veludo','veludo',OR['veludo']['lado_m'],tinge(f['cor'],[.150,.149,.153],1.5),forca(f['N'],1.2),curva_rug(f['rug'],.90,.05),f['ao'],sheen=[.9,.45])
    f=foto('xadrez'); c=tinge(f['cor'],[.092,.092,.095],1.05,.55); sai('tecido/xadrez','xadrez',OR['xadrez']['lado_m'],c,forca(f['N'],1.),curva_rug(f['rug'],.90,.04),f['ao'],sheen=[.3,.6])
    f=foto('malha_061'); c=tinge(f['cor'],[.030,.032,.037],1.25); m=.2; k=20; y,x=(np.mgrid[0:n,0:n]+.5)/n*k; l=f['cor']@np.array([.2126,.7152,.0722]); r=l/l.mean()
    for i,(ox,oy,al) in enumerate(((.25,.25,(.20,.21,.225)),(.75,.75,(.050,.110,.240)))): d=np.maximum(np.abs((x+ox)%1-.5),np.abs((y+oy)%1-.5)*1.1); p=suave(.125,.095,d+.03*(r-1)); c=mistura(c,np.clip(np.array(al)*(r**1.3)[...,None],0,1),p)
    sai('tecido/pontilhado','malha_061',m,c,forca(f['N'],1.15),curva_rug(f['rug'],.88,.05),f['ao'],sheen=[.25,.6])
    f=foto('malha_070'); sai('tecido/malha_preta','malha_070',.085,tinge(f['cor'],[.0195,.0195,.021],2.0),forca(f['N'],1.25),curva_rug(f['rug'],.80,.06),f['ao'],sheen=[.22,.55])
    f=foto('couro_037'); s=foto('couro_026'); s_r=s['rug']; g=tinge(f['cor'],[.0225,.0215,.0215],1.6); ru=curva_rug(f['rug'],.46,.05)+.04*(s_r-s_r.mean())/s_r.std(); sai('tecido/couro_liso',['couro_037','couro_026'],.20,g,forca(f['N'],1.35),ru,f['ao'],sheen=[.0,.5])
    m=.13; F=[amostra(f[k] if f[k].ndim==3 else f[k][...,None],n,n,(m,m),.13).reshape(n,n,-1) for k in ('N','rug','ao')]; kk=26; p=m/kk; d=np.full((n,n),9.,np.float32); Y,X=(np.mgrid[0:n,0:n]+.5)/n
    for o in (0,.5): d=np.minimum(d,np.hypot(((X*kk+o+.25)%1-.5)*p,((Y*kk+o+.25)%1-.5)*p))
    fu=suave(.00054,.00042,d); H=-np.exp(-np.maximum(d-.00046,0)/.00035)*(1-fu)*.00012-fu*.0007; Nh=normal(H.astype(np.float32),(m,m)); N=f['N']*[1.35,1.35,1]; N=np.stack([N[...,0]/N[...,2]+Nh[...,0]/Nh[...,2],N[...,1]/N[...,2]+Nh[...,1]/Nh[...,2],np.ones((n,n))],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); sai('tecido/couro_perfurado','couro_037',m,g*(1-.9*fu)[...,None],N,ru*(1-fu)+.95*fu,f['ao']*(1-.6*fu),sheen=[.0,.5])
    f=foto('carpete'); sai('tecido/carpete','carpete',.22,tinge(f['cor'],[.030,.030,.032],1.15),f['N'],curva_rug(f['rug'],.94,.03),f['ao'])
    f=foto('forro'); sai('tecido/forro','forro',.16,tinge(f['cor'],[.44,.425,.395],1.1),f['N'],curva_rug(f['rug'],.93,.03),f['ao'])
def plasticos():
    f=foto('plastico_004'); po=suave(.3,2.2,ruido(n,n,.05,(.16,.16),6,2.2)); sai('plastico/painel_couro','plastico_004',.16,tinge(f['cor'],[.031,.031,.033],1.5),forca(f['N'],1.35),curva_rug(f['rug'],.56,.05)+.05*po,f['ao'])
    r={k:np.rot90(v).copy() for k,v in f.items()}; N=r['N'].copy(); N=np.stack([-N[...,1],N[...,0],N[...,2]],-1); sai('plastico/painel_areia','plastico_004',.075,tinge(r['cor'],[.036,.036,.038],1.2),forca(N,.95),curva_rug(r['rug'],.63,.04),r['ao'])
    f=foto('plastico_011'); sai('plastico/soft_touch','plastico_011',.30,tinge(f['cor'],[.024,.024,.0255],.7),forca(f['N'],1.),curva_rug(f['rug'],.68,.05),f['ao'])
    f=foto('plastico_003'); r=f['rug']; r=(r-np.percentile(r,2))/(np.percentile(r,99)-np.percentile(r,2)); sai('plastico/preto_brilhante','plastico_003',.40,tinge(f['cor'],[.0075,.0075,.008],.5),forca(f['N'],.6),.055+.17*np.clip(r,0,1.3)**1.6,f['ao'])
    f=foto('plastico_012a'); sai('plastico/parachoque_novo','plastico_012a',.25,tinge(f['cor'],[.0215,.0215,.0225],1.2),forca(f['N'],2.6),curva_rug(f['rug'],.58,.05),f['ao'])
    f=foto('plastico_018b'); g=foto('plastico_012a'); l=(f['cor']@np.array([.2126,.7152,.0722])); t=np.clip((l-np.percentile(l,2))/(np.percentile(l,98)-np.percentile(l,2)),0,1); G=amostra(g['N'],n,n,(.75,.75),.25); N=np.stack([f['N'][...,0]+G[...,0]*2.4,f['N'][...,1]+G[...,1]*2.4,np.ones((n,n))],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); sai('plastico/parachoque_desbotado',['plastico_018b','plastico_012a'],.75,mistura(np.array([.052,.052,.053]),np.array([.132,.130,.124]),t),N,.70+.16*t,f['ao'])
    f=foto('borracha'); sai('plastico/borracha','borracha',.30,tinge(f['cor'],[.0170,.0168,.0168],.8),f['N'],curva_rug(f['rug'],.64,.05),f['ao'])
def ferro_foto(q='ferrugem_006',lum=.045,contr=1.2): f=foto(q); l=f['cor']@np.array([.2126,.7152,.0722]); c=f['cor']/l[...,None]*(lum*(l/l.mean())**contr)[...,None]; return f,np.clip(mistura(c,np.repeat((lum*(l/l.mean())**contr)[...,None],3,-1),np.full(l.shape,.18)),0,1)   # cor da própria foto, só na luz certa e um pouco menos viva
def metais():
    e=foto('escovado'); le=e['cor']@np.array([.2126,.7152,.0722]); le=le/le.mean(); W,Hh=2048,512; m=(np.pi*.18,.056); v=np.broadcast_to(1-(np.arange(Hh)+.5)[:,None]/Hh,(Hh,W)); ris=np.tile(le[:Hh],(1,2)); fe=foto('ferrugem_006'); cf=np.tile(ferro_foto('ferrugem_006',.044,1.3)[1][256:256+Hh],(1,2,1)); Nf=np.tile(fe['N'][256:256+Hh],(1,2,1)); G=ruido(Hh,W,.004,m,83,1.8,aniso=(260,1)); g=ruido(Hh,W,.0006,m,82,1.2,aniso=(260,1)); H=((g*.55+G*.9)*.0000085).astype(np.float32); Nr=normal(H,m)
    pista=suave(.05,.075,v)*suave(.965,.94,v); o=ruido(Hh,W,.006,m,86,1.8); lab=np.clip((1-pista)*(.70+.30*suave(-1.,.6,o)),0,1)
    def mix(fr): N=mistura(Nr,Nf,fr); return N/np.linalg.norm(N,axis=-1,keepdims=True)
    um=np.ones((Hh,W)); aco=np.array([.50,.487,.472])*(ris**1.6*(1+.10*G+.06*g))[...,None]; sai('metal/disco_riscado',['escovado','ferrugem_006'],m,mistura(aco,cf,lab),mix(lab),np.clip(.30+.10*(ris-1)*3+.03*g+lab*.52,0,1),um,1-lab*.95,longe=1024)
    a=ruido(Hh,W,.03,m,88,1.9); b=ruido(Hh,W,.0025,m,89,1.5); past=suave(.14,.20,v+.012*a)*suave(.90,.84,v+.012*a); fr=np.clip(1-past*(.80+.10*G)+past*suave(.5,1.5,a+.5*b)*.40,0,1); sai('metal/disco_enferrujado',['escovado','ferrugem_006'],m,mistura(aco*.80,cf*1.25,fr),mix(fr),np.clip(.36+.05*g*(1-fr)+fr*.50,0,1),um,1-fr*.97,longe=1024)
    f=foto('fundido'); l=(f['cor']@np.array([.2126,.7152,.0722])); esc=suave(.55,.25,l/l.mean()); fc=ferro_foto(); po=suave(.2,1.6,ruido(n,n,.02,(.18,.18),103,2.)); sai('metal/fundido',['fundido','ferrugem_006'],.18,mistura(tinge(f['cor'],[.105,.101,.098],.9),fc[1],po*.55),forca(mistura(f['N'],fc[0]['N'],po*.6),1.5),np.clip(curva_rug(f['rug'],.58,.08)+.25*po,0,1),f['ao'],np.clip(.80-.75*po-.5*esc,0,1))
    f=foto('aco_ferrugem'); c=f['cor']; sat=(c.max(-1)-c.min(-1))/np.maximum(c.max(-1),1e-3); fr=suave(.25,.5,sat); l=c@np.array([.2126,.7152,.0722]); tin=np.array([.40,.405,.41])*(l/np.median(l[fr<.2]))[...,None]**.8; po=suave(-.2,2.2,ruido(n,n,.09,(.45,.45),116,2.)); cor=mistura(mistura(tin,c*np.array([.55,.50,.45]),fr),np.array([.12,.105,.088]),po*.30*(1-fr)); sai('metal/roda_aco','aco_ferrugem',.45,cor,forca(f['N'],1.6),np.clip(curva_rug(f['rug'],.42,.07)+fr*.38+po*.16,0,1),f['ao'],np.clip(.80*(1-fr)*(1-po*.35),0,1))
    f=foto('aluminio'); po=suave(.1,2.6,ruido(n,n,.07,(.4,.4),124,2.)); sai('metal/liga','aluminio',.40,mistura(tinge(f['cor'],[.50,.505,.515],1.6),np.array([.17,.15,.13]),po*.25),forca(f['N'],.7),np.clip(curva_rug(f['rug'],.33,.045)+po*.10,0,1),f['ao'],np.clip(.86-po*.2,0,1))
    L=.46; y,x=(np.mgrid[0:n*2,0:n*2]+.5)/(2*n)-.5; R=np.hypot(x,y)*L; A=np.arctan2(y,x)/(2*np.pi)%1; bo=lambda a:cv2.remap(a.astype(np.float32),(A*3*1024%1024).astype(np.float32),(R/.20*1024%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); q=bo(le); s=bo(e['rug']); h=lambda a:cv2.resize(np.asarray(a,np.float32),(n,n),interpolation=cv2.INTER_AREA); passo=np.sin(2*np.pi*R/.00055)*.35+(q-1)*6; t=.026*passo; N=np.stack([h(t*np.cos(A*2*np.pi)),h(-t*np.sin(A*2*np.pi)),np.ones((n,n))],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); sai('metal/liga_usinada','escovado',L,np.clip(np.array([.66,.665,.67])*h(q**1.3)[...,None],0,1),N,np.clip(.25+.10*(h(s)-e['rug'].mean()),0,1),np.ones((n,n)),np.ones((n,n)),repete=False)
    f,c=ferro_foto('ferrugem_006',.062,1.2); sai('metal/ferrugem','ferrugem_006',.35,c,forca(f['N'],1.4),curva_rug(f['rug'],.90,.04),f['ao'])
def rua():
    f=foto('asfalto'); l=f['cor']; f['cor']=l*(l.mean((0,1))/np.stack([borra(l[...,k],70) for k in range(3)],-1)); f['rug']=f['rug']-borra(f['rug'],70)+f['rug'].mean()  # tira as manchas grandes, que entregam a repetição
    g=foto('asfalto_031'); G=amostra(g['N'],n,n,(2.,2.),.5); C=amostra(g['cor'],n,n,(2.,2.),.5)@np.array([.2126,.7152,.0722]); N=np.stack([f['N'][...,0]+G[...,0]*.8,f['N'][...,1]+G[...,1]*.8,np.ones((n,n))],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); sai('rua/asfalto',['asfalto','asfalto_031'],2.,tinge(f['cor'],[.072,.071,.070],1.1,.4)*np.clip(.55+.45*C/C.mean(),.3,1.8)[...,None],N,curva_rug(f['rug'],.86,.05),f['ao'])
if __name__=='__main__':
    q=sys.argv[1:]
    for f in (tecidos,plasticos,metais,rua):
        if not q or f.__name__ in q: f()
