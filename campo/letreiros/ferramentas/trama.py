"""Trama de roupa construída fio a fio, em centímetros de verdade, e tom de longe tirado de foto CC0.
<nome>_det.webp: R e G = relevo (normal, y para cima), B = aspereza. <nome>_cor.webp: R = claro do fio (128 = 1), G = quanto aparece do segundo fio, B = altura.
tom.webp: variação de tom em 27 cm (R jeans, G moletom mescla, B malha)."""
import numpy as np, cv2, json, os
from scipy.ndimage import gaussian_filter
A=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(A,'..','tecido','tex'); F=os.path.join(A,'..','fonte'); n=512; S=3; N=n*S; rg=np.random.default_rng(3); J={}
Y,X=np.mgrid[0:N,0:N].astype(np.float32); X=(X+.5)/N; Y=1-(Y+.5)/N
def ruido(a,b,p=1.,sx=1,sy=1):
    f=np.fft.fftfreq(N)*N; k=np.hypot(f[None]*sx,f[:,None]*sy); m=np.where((k>=a)&(k<=b),1/np.maximum(k,1)**p,0); z=np.fft.ifft2(np.fft.fft2(rg.normal(size=(N,N)))*m).real; return (z/z.std()).astype(np.float32)
def volta(i,m): return np.mod(i,m).astype(int)
def grava(nome,cm,h_mm,lum,seg,rug,**k):
    """h_mm: altura em mm; a inclinação sai da medida real"""
    d=lambda a:cv2.resize(a.astype(np.float32),(n,n),interpolation=cv2.INTER_AREA); p=cm*10/N; h=gaussian_filter(h_mm,1.2,mode='wrap'); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*p); gy=(np.roll(h,1,0)-np.roll(h,-1,0))/(2*p); f=k.pop('forca',1.); nx,ny=d(-gx*f),d(-gy*f); nz=1/np.sqrt(1+nx**2+ny**2); al=(h_mm-h_mm.min())/np.ptp(h_mm)
    b=lambda *c:np.stack([np.clip(v,0,1)*255 for v in c[::-1]],2).round().astype(np.uint8); q=[cv2.IMWRITE_WEBP_QUALITY,101]
    lum=lum/lum.mean(); det=b(nx*nz*.5+.5,ny*nz*.5+.5,d(rug)); cor=b(d(lum)*.5,d(seg),d(al)); cv2.imwrite(f'{O}/{nome}_det.webp',det,[cv2.IMWRITE_WEBP_QUALITY,94]); cv2.imwrite(f'{O}/{nome}_cor.webp',cor,[cv2.IMWRITE_WEBP_QUALITY,94]); J[nome]=dict(cm=cm,**k); print(nome,cm,'cm','inclinação média %.2f'%float(np.hypot(gx,gy).mean()),'segundo fio %.0f%%'%(100*seg.mean()))
def tecido_plano(nome,cm,ends,picks,over,d1,d2,torce=1.,**k):
    """over(i,j) = 1 quando o fio do comprimento passa por cima. d1, d2 = grossura em mm; fio vizinho aperta o do lado"""
    px=cm*10; vf=k.pop('vario',1.); no=k.pop('no',0.); nos=lambda k:np.clip(gaussian_filter(rg.normal(size=(k,N)),(0,N*.035),mode='wrap')*np.sqrt(N*.035*3.5),-1.2,2.6).astype(np.float32) if no else np.zeros((k,1),np.float32); N1=nos(ends); N2=nos(picks); JY=(np.arange(N)[:,None]*np.ones((1,N),int))%N1.shape[1]; JX=(np.arange(N)[None]*np.ones((N,1),int))%N2.shape[1]; amp1=rg.normal(0,vf,ends); amp2=rg.normal(0,vf,picks); u=(X+ruido(2,24,1.)*.0009)*ends; v=(Y+ruido(2,24,1.)*.0009)*picks; i=np.floor(u); j=np.floor(v); fu=u-i-.5; fv=v-j-.5; I=volta(i,ends); K=volta(j,picks); M=np.array([[over(a,b) for b in range(picks)] for a in range(ends)],np.float32); ss=lambda t:t*t*(3-2*t); s1=px/ends; s2=px/picks
    ab=ss(np.abs(fv)*2)*.5; vj=np.where(fv>0,K+1,K-1)%picks; aw=ss(np.abs(fu)*2)*.5; vi=np.where(fu>0,I+1,I-1)%ends; Z1=np.full((N,N),-9.,np.float32); Z2=Z1.copy(); W1=I.copy(); W2=K.copy()
    for q in (-1,0,1):
        a=(I+q)%ends; m=M[a,K]*(1-ab)+M[a,vj]*ab; r=d1/2*(1+.07*amp1[a]+no*N1[a,JY]); x=np.abs(fu-q)*s1; z=np.where(x<r,np.sqrt(np.clip(1-(x/r)**2,0,1))*r*.9+(m-.5)*d2*.9,-9); t=z>Z1; Z1=np.where(t,z,Z1); W1=np.where(t,a,W1)
        a=(K+q)%picks; m=(1-M[I,a])*(1-aw)+(1-M[vi,a])*aw; r=d2/2*(1+.07*amp2[a]+no*N2[a,JX]); x=np.abs(fv-q)*s2; z=np.where(x<r,np.sqrt(np.clip(1-(x/r)**2,0,1))*r*.9+(m-.5)*d1*.9-k.get('fundo',0),-9); t=z>Z2; Z2=np.where(t,z,Z2); W2=np.where(t,a,W2)
    k.pop('fundo',0); cima=Z1>=Z2; D=max(d1,d2); h=np.maximum(np.maximum(Z1,Z2),-.5*D); tw=np.where(cima,np.sin((v*s2+(u-W1)*s1*1.5*torce)*2*np.pi/.20+amp1[W1]*9),np.sin((u*s1+(v-W2)*s2*1.5)*2*np.pi/.20+amp2[W2]*9)); fib=ruido(120,700,.3); h=h+tw*.008+fib*.005
    fun=np.clip((h+.45*D)/(1.15*D),0,1); lum=(.30+.70*fun)*(1+.05*tw+.08*fib)*np.where(cima,1+.07*amp1[W1],1+.05*amp2[W2]); grava(nome,cm,h,lum,(~cima).astype(np.float32)*np.clip(fun*1.5,.2,1)*(1+.12*fib),np.clip(k.pop('rug',.78)+.05*fib+.10*(1-fun),0,1),fios_cm=[round(ends/cm,1),round(picks/cm,1)],**k)
def malha(nome,cm,wales,courses,d,rib=0,pelo=.3,**k):
    """meia-malha pelo direito: cada laçada mostra duas pernas em V, que nascem de dentro da laçada de baixo e abrem para cima"""
    px=cm*10; w=px/wales; c=px/courses; aw=rg.normal(0,1,wales); u=(X+ruido(2,20,1.)*.0011)*wales; v=(Y+ruido(2,20,1.)*.0011)*courses; i=np.floor(u); I=volta(i,wales); fu=u-i-.5; H=np.full((N,N),-9.,np.float32); Tn=np.zeros((N,N),np.float32); V=np.zeros((N,N),np.float32); r=d/2; tab=rg.normal(0,1,(wales,courses))
    for q in (-2,-1,0,1):
        j=np.floor(v)+q; t=(v-j+.25)/1.75; ok=(t>=0)&(t<=1); tt=np.clip(t,0,1); xc=.055+.275*tt**.85; am=tab[I,volta(j,courses)]
        for s in (-1,1):
            esp=np.abs(fu-s*xc)*w*np.cos(np.arctan(.275*w/(1.75*c))); ar=r*(1+.05*am)*np.clip(np.minimum(tt/.10,(1-tt)/.10),.2,1)**.4; z=np.where(ok&(esp<ar),np.sqrt(np.clip(1-(esp/ar)**2,0,1))*r+d*(.75*np.clip(np.sin(tt**.8*np.pi),0,1)**.7-.6),-9); m=z>H; H=np.where(m,z,H); Tn=np.where(m,np.sin((v*c-s*(fu-s*xc)*w*1.7)*2*np.pi/.20+am*7),Tn); V=np.where(m,am,V)
    H=np.maximum(H,-1.0*d); fun=np.clip((H+1.0*d)/(1.65*d),0,1)
    fib=ruido(90,700,.35); H=H+Tn*.008+fib*.007*pelo; lum=(.34+.66*fun)*(1+.035*Tn+.08*pelo*fib+.018*V+.025*aw[I])
    if rib: f=np.abs(fu)*2; pr=np.where(I%2==0,1-f**4*.5,f**4*.5); H=H+pr*rib; lum=lum*(.55+.45*pr)
    grava(nome,cm,H,lum,np.zeros((N,N)),np.clip(k.pop('rug',.84)+.04*fib+.08*(1-fun),0,1),fios_cm=[round(wales/cm,1),round(courses/cm,1)],**k)
sarja=lambda a,b:0 if (a-b)%4==0 else 1
com=lambda **k:k
tecido_plano('jeans',2.,48,32,sarja,.50,.44,fundo=.05,vario=.7,peso='14,5 oz',tom='jeans',tom_cm=27.1,forca=.75,rug=.76,sheen=.10,segundo='#d8d0bd',nota='sarja 3x1: três fios azuis por cima de um cru')
tecido_plano('popeline',1.,48,28,lambda a,b:(a+b)%2,.21,.32,vario=.15,peso='115 g/m2',tom=None,forca=.8,rug=.70,sheen=.12,segundo=None,nota='camisa de algodão, tela 1x1')
tecido_plano('linho',3.,54,48,lambda a,b:(a+b)%2,.42,.44,no=.13,vario=.22,peso='190 g/m2',tom=None,forca=.75,rug=.82,sheen=.10,segundo=None,nota='tela aberta, fio irregular com nó')
malha('malha',2.,28,38,.30,peso='160 g/m2',tom='malha',tom_cm=26.4,forca=.85,rug=.84,sheen=.22,segundo=None,nota='camiseta, meia-malha, lado direito')
malha('moletom',3.,33,42,.40,pelo=1.,peso='320 g/m2',tom='moletom',tom_cm=27.3,forca=.8,rug=.90,sheen=.38,segundo=None,nota='lado de fora')
malha('ribana',2.,24,32,.36,rib=.40,pelo=.6,peso='300 g/m2',tom='malha',tom_cm=26.4,forca=.55,rug=.86,sheen=.26,segundo=None,nota='punho, barra e gola: uma coluna alta, uma baixa')
# avesso do moletom: flanelado, fibra solta em todas as direções
H=np.zeros((N,N),np.float32); L=np.zeros((N,N),np.float32)
for e in range(5200):
    x,y,a=rg.random()*N,rg.random()*N,rg.random()*6.283; cur=rg.normal(0,.05); P=[]
    for _ in range(26): P.append((x,y)); x+=np.cos(a)*S*2.6; y+=np.sin(a)*S*2.6; a+=cur+rg.normal(0,.10)
    P=np.array(P); g=float(rg.random()); z=e/5200
    for ox in (-N,0,N):
        for oy in (-N,0,N):
            Q=P+[ox,oy]
            if (Q.max(0)<0).any() or (Q.min(0)>N).any(): continue
            q=[np.round(Q*16).astype(np.int32)]; cv2.polylines(H,q,False,.25+.75*z,int(S*1.4),cv2.LINE_AA,4); cv2.polylines(L,q,False,.75+.5*g,int(S*1.4),cv2.LINE_AA,4)
H=gaussian_filter(H,1.5,mode='wrap')*.55+ruido(4,40,1.)*.10; grava('flanelado',4.,H,np.clip(L,.4,2)*(.6+.5*H/np.ptp(H)+.3),np.zeros((N,N)),np.full((N,N),.95),fios_cm=None,peso='avesso do moletom',tom=None,forca=.55,sheen=.55,segundo=None,nota='lado de dentro: capuz, barra virada')
# couro sintético: grão da foto; a medida vem do tamanho da pedrinha (2 a 3 mm), estimada
c=cv2.imread(f'{F}/roupa_couro_normal.webp').astype(np.float32); d=cv2.imread(f'{F}/roupa_couro_dados.webp').astype(np.float32); r=lambda a:cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA); c,d=r(c),r(d); alt=d[...,1]/255; alt=(alt-alt.min())/np.ptp(alt); det=np.stack([np.clip(.27+.34*(1-alt),0,1)*255,c[...,1],c[...,2]],2); cor=np.stack([alt*255,alt*0,np.clip(.40+.14*alt,0,1)*255],2)
cv2.imwrite(f'{O}/couro_det.webp',det.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,94]); cv2.imwrite(f'{O}/couro_cor.webp',cor.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,94]); J['couro']=dict(cm=8.,fios_cm=None,peso='PU sobre malha',tom=None,forca=2.4,rug=.36,sheen=0.,segundo=None,nota='jaqueta e bolsa; escala estimada pelo grão')
# tom de longe
def tom(f,sig=0): a=cv2.resize(cv2.imread(f'{F}/{f}_cor.webp'),(n,n),interpolation=cv2.INTER_AREA).astype(np.float32).mean(2); a=(a/255)**2.2; a=gaussian_filter(a,.8,mode='wrap'); return np.clip(a/a.mean()*.5,0,1)*255
cv2.imwrite(f'{O}/tom.webp',np.stack([tom('roupa_malha'),tom('roupa_moletom'),tom('roupa_jeans')],2).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
json.dump(J,open(f'{O}/tramas.json','w'),indent=1,ensure_ascii=False); print(sum(os.path.getsize(f'{O}/{f}') for f in os.listdir(O))//1024,'KB')
