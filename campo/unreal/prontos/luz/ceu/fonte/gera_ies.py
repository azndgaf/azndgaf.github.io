"""Fachos em IES (LM-63-2002, tipo C). Desenhados por nos, por formula; nenhum arquivo de fabricante.
   V=0 e o rumo do facho. H=0 e para a frente (rua, nos postes; cima, nos farois), H=90 a direita, 270 a esquerda."""
import os,sys,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); S=AQ+'/../ies/'; os.makedirs(S,exist_ok=True)
g=lambda x,m,s:np.exp(-.5*((x-m)/s)**2); r=np.radians
def corta(v,a,s): return 1/(1+np.exp((v-a)/s))
def led(V,H):      # fileira de lentes: duas asas ao longo da rua, pouca luz para tras, corte em 78
    c=np.clip(V/22,0,1); lado=np.abs(np.sin(r(H)))*c; fr=np.cos(r(H))*c; asa=g(V,64,11)*lado**2.2*(1+.35*fr)*1.0; meio=(.42+.10*fr)*np.cos(r(np.minimum(V,90)))**.6; frente=g(V,48,16)*np.maximum(fr,0)**1.6*.62
    return (asa+meio+frente)*np.where(fr<0,1-.62*np.maximum(-fr,0)**.8*np.clip(V/40,0,1),1)*corta(V,77,1.6)*(1+.03*np.cos(r(V*22)))
def sodio(V,H):    # refletor batido e vidro sujo: miolo largo, borrao, um lado mais fraco, sombra da base em cima
    c=np.clip(V/25,0,1); lado=np.abs(np.sin(r(H)))*c; b=np.cos(r(np.minimum(V,90)))**.35*.62+g(V,55,17)*(.45+.55*lado**1.5)*.75; mancha=1+c*.10*np.sin(r(H*2+40))*np.sin(r(V*3))+c*.06*np.sin(r(H*5+10))*np.sin(r(V*7+30))-.22*g(H,205,38)*np.clip(V/30,0,1)
    return b*mancha*corta(V,84,5)+.035*corta(V,105,6)
def tubo(V,H):     # tubo de 1,2 m: no comprido cai com o seno; de lado espalha. H=0/180 ao longo do tubo
    c=np.sin(r(V))*np.cos(r(H)); return np.sqrt(np.maximum(0,1-c*c))**1.15*(np.where(V<=90,1,.82+.18*np.cos(r(V-90))))*(1-.55*g(V,180,28))
def globo(V,H):    # vidro leitoso: quase igual para todo lado, sombra da base embaixo do bocal (V=180 = bocal)
    return (.94+.06*np.cos(r(V)))*(1-.93*corta(-V,-157,3.5))
def xy(V,H): a=r(V); return np.degrees(np.arctan(np.tan(np.minimum(a,1.4))*np.sin(r(H)))),np.degrees(np.arctan(np.tan(np.minimum(a,1.4))*np.cos(r(H))))       # graus para a direita, graus para cima
def baixo(V,H):    # corte reto a esquerda (0,57 grau abaixo), sobe 15 graus a direita: mao direita, como no Brasil
    x,y=xy(V,H); lin=-.57+np.where(x>0,np.minimum(x*np.tan(r(15)),1.6),0); ab=1/(1+np.exp((y-lin)/.16)); q=g(x,2.0,5.5)*g(y,-1.5,1.5)*1.0+g(x,0,17)*g(y,-3.0,2.6)*.36+g(x,0,30)*g(y,-7,5)*.075
    return np.where(V<80,q*ab+.0035*g(x,0,20)*g(y,2,3)*(1-ab),0)
def alto(V,H): x,y=xy(V,H); return np.where(V<80,g(x,0,3.2)*g(y,-.1,1.7)+g(x,0,10)*g(y,-.6,3.0)*.30+g(x,0,24)*g(y,-3,5)*.05,0)
ang=np.unique(np.concatenate([np.arange(0,12,.25),np.arange(12,30,.5),np.arange(30,91,2.)])); T={
 'poste_led':(led,12000,4000,np.arange(0,91,2.5),10,'poste LED de avenida, 100 W, lente tipo II'),
 'poste_sodio_velho':(sodio,9000,2000,np.arange(0,126,3.),10,'sodio 150 W, vidro sujo, refletor cansado (novo daria 14.000)'),
 'tubo':(tubo,1800,4000,np.arange(0,181,5.),10,'tubo de 1,2 m, sem calha'),
 'globo':(globo,900,2700,np.arange(0,181,3.),45,'globo leitoso de 25 cm'),
 'farol_baixo':(baixo,900,5000,ang,5,'um farol, corte para mao direita'),
 'farol_alto':(alto,1300,5000,ang,5,'um farol')}
def fluxo(f,V):
    v=np.linspace(0,V[-1],721); h=np.arange(0,360,1.); VV,HH=np.meshgrid(v,h,indexing='ij'); return float((f(VV,HH)*np.sin(r(VV))).sum()*r(v[1]-v[0])*r(1))
def grava(n):
    f,lm,K,V,dh,desc=T[n]; Hz=np.arange(0,361,dh); k=lm/fluxo(f,V); C=np.array([k*f(V.astype(float),np.full_like(V,h%360,dtype=float)) for h in Hz]); ln=lambda a,p:'\n'.join(' '.join(p%x for x in a[i:i+12]) for i in range(0,len(a),12))
    t=f"IESNA:LM-63-2002\n[TEST] desenho por formula, sem medida de laboratorio\n[MANUFAC] Cr1me Hed1ondo\n[LUMINAIRE] {desc}\n[LAMP] {K} K\nTILT=NONE\n1 {lm} 1 {len(V)} {len(Hz)} 1 2 0 0 0\n1 1 0\n"+ln(V,'%.2f')+'\n'+ln(Hz,'%.1f')+'\n'+'\n'.join(ln(c,'%.1f') for c in C)+'\n'
    open(S+f'IES_{n}.ies','w',newline='\r\n').write(t); return C.max(),V,Hz,C
def le(n):       # le de volta o arquivo gravado, como a Unreal faria
    a=open(S+f'IES_{n}.ies').read().split('TILT=NONE')[1].split(); nv,nh=int(a[3]),int(a[4]); x=np.array(a[13:],float); return x[:nv],x[nv:nv+nh],x[nv+nh:].reshape(nh,nv),float(a[1])
if __name__=='__main__':
    import cv2; from scipy.interpolate import RegularGridInterpolator as RI; L=[]
    for n in T:
        pk=grava(n)[0]; V,Hz,C,lm=le(n); assert C.shape==(len(Hz),len(V)) and C.min()>=0; I=RI((V,Hz),C.T,bounds_error=False,fill_value=0); vv=np.linspace(0,V[-1],1500); q=I(np.stack(np.meshgrid(vv,np.arange(0,360,2.),indexing='ij'),-1)); fl=(q*np.sin(r(vv))[:,None]).sum()*r(vv[1])*r(2)
        W,HH=560,300
        if n.startswith('farol'):   # parede a 10 m, 65 cm do chao, e o chao na frente
            x,y=np.meshgrid(np.linspace(-6,6,W),np.linspace(1.6,-1.6,HH)); d=np.stack([x,y,np.full_like(x,10)],-1); R=np.linalg.norm(d,axis=-1); v=np.degrees(np.arccos(10/R)); h=np.degrees(np.arctan2(x,y))%360; E=I(np.stack([v,h],-1))/R**2*(10/R)
        elif n.startswith('poste'): # chao, 9 m de altura, vista de cima; frente (rua) para cima
            x,y=np.meshgrid(np.linspace(-26,26,W),np.linspace(20,-8,HH)); R=np.sqrt(x*x+y*y+81); v=np.degrees(np.arccos(9/R)); h=np.degrees(np.arctan2(x,y))%360; E=I(np.stack([v,h],-1))/R**2*(9/R)
        else:                       # parede a 40 cm
            x,y=np.meshgrid(np.linspace(-1.4,1.4,W),np.linspace(.75,-.75,HH)); R=np.sqrt(x*x+y*y+.16); v=np.degrees(np.arccos(-y/R)); h=np.degrees(np.arctan2(.4,x))%360; E=I(np.stack([v,h],-1))/R**2*(.4/R)
        print(f'{n:18} {lm:6.0f} lm, soma do arquivo {fl:6.0f}, pico {pk:7.0f} cd, maior lux na figura {E.max():.0f}'); im=(np.clip(E/np.percentile(E,99.7),0,1)**.45*235).astype(np.uint8); cor=dict(poste_sodio_velho=(.38,.72,1),globo=(.62,.86,1),tubo=(.95,1,.96)).get(n,(1,.98,.95)); im=(im[...,None]*np.array(cor)).astype(np.uint8); cv2.putText(im,n.replace('_',' '),(12,26),0,.62,(235,235,235),1,cv2.LINE_AA); L.append(im)
    cv2.imwrite(AQ+'/../fotos/ies-fachos.jpg',np.vstack([np.hstack(L[i:i+2]) for i in(0,2,4)]),[1,90])
