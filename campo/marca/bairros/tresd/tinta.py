# a tinta do Grajau: latex preto de rolinho no reboco. So pega no alto do grao, carrega no comeco do puxao, seca no fim e escorre onde sobrou
import sys,random,math,numpy as np; sys.path.insert(0,'/home/claude/letra3')
from PIL import Image,ImageDraw,ImageFilter
from rua7 import G7
Image.MAX_IMAGE_PIXELS=None
W,H=4400,1900; r=random.Random(31); g=np.random.default_rng(5); X=0; ges=[]
for ch in 'GRAJÁU´':
    l,gs=G7[ch]; X-=(l0+70) if ch=='´' else 0
    for q in gs: ges.append([(X+a+r.uniform(-12,12),b+r.uniform(-16,16)) for a,b in q])
    l0=l; X+=l+70
tx=max(x for q in ges for x,_ in q); mn=min(x for q in ges for x,_ in q); s=min(3500/(tx-mn),1.16); ox=(W-(tx-mn)*s)/2-mn*s; oy=1560
A='/home/claude/campo-repo/campo/unreal/exporta/materiais/'
al=Image.open(A+'T_reboco_altura.jpg').convert('L'); n=1500; al=al.resize((n,n)); T=Image.new('L',(W,H)); [T.paste(al,(i*n,j*n)) for i in range(3) for j in range(2)]
alt=np.asarray(T,float); alt=(alt-np.asarray(T.filter(ImageFilter.GaussianBlur(60)),float)); alt/=alt.std()
def ruido(w,h,a,b): return np.asarray(Image.fromarray(g.random((max(2,h//b),max(2,w//a))).astype('f4')).resize((w,h),Image.BICUBIC))
carga=np.zeros((H,W),'f4'); B=88*s
for q in ges:
    P=[(ox+x*s,oy-y*s) for x,y in q]; L=[math.dist(a,b) for a,b in zip(P,P[1:])]; tot=sum(L); ac=0
    for (a,b),l in zip(zip(P,P[1:]),L):
        u=((b[0]-a[0])/l,(b[1]-a[1])/l); w=B*r.uniform(.94,1.05); e=w*.30; nx,ny=-u[1],u[0]
        x0,x1=int(max(0,min(a[0],b[0])-w)),int(min(W,max(a[0],b[0])+w)); y0,y1=int(max(0,min(a[1],b[1])-w)),int(min(H,max(a[1],b[1])+w)); yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4')
        t=(xx-a[0])*u[0]+(yy-a[1])*u[1]; v=(xx-a[0])*nx+(yy-a[1])*ny; bam=np.interp(t,np.linspace(0,l,9),g.normal(0,3.2,9)); v=v-bam
        lin=np.interp(v,np.linspace(-w,w,60),g.random(60)); cor=ruido(x1-x0,y1-y0,26,26)
        lad=np.clip((w/2-np.abs(v)+ (cor-.5)*9)/5,0,1); pon=np.clip((t+e+(cor-.5)*26)/10,0,1)*np.clip((l+e-t+(cor-.5)*26)/10,0,1)
        k=(ac+np.clip(t,0,l))/tot; ch=1.55-1.05*k**1.6-.55*(lin-.35)*np.clip(k*1.4,.15,1)+.5*np.exp(-np.abs(np.abs(v)-w/2+5)/7)
        carga[y0:y1,x0:x1]=np.maximum(carga[y0:y1,x0:x1],lad*pon*ch); ac+=l
    if r.random()<.8:   # escorrido no canto de baixo, fino, torto
        i=max(range(len(P)),key=lambda i:P[i][1]); 
        for _ in range(r.randint(1,3)):
            x=P[i][0]+r.uniform(-B*.5,B*.5); y=P[i][1]; h=r.uniform(60,290); w0=r.uniform(5,9)
            for z in range(int(h)):
                x+=r.gauss(0,.22); ww=w0*(1-.35*z/h)+(3.2 if h-z<13 else 0); yi=int(y+z)
                if yi<H: carga[yi,int(x-ww):int(x+ww)]=np.maximum(carga[yi,int(x-ww):int(x+ww)],1.5)
pega=np.clip((carga*2.3-1.35+alt*.62)*1.5,0,1); pega*=(carga>.02); nev=np.asarray(Image.fromarray((np.clip(carga,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(16)),float)/255
pin=g.random((H,W))>(1-.018*nev); pega=np.maximum(pega,np.asarray(Image.fromarray((pin*255).astype('u1')).filter(ImageFilter.MaxFilter(5)),float)/255*.9)
Image.fromarray((np.clip(pega,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(.8)).save('tinta.png'); Image.open('tinta.png').resize((1100,475)).save('t.jpg'); print('ok')
