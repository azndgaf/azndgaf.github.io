# Rótulo da latinha, segunda versão: folha impressa de verdade, um painel de cor por crédito. Pixo Reto SP e Barlow Condensed (OFL).
import re,os,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=open('/home/claude/abertura/gera.py').read(); m=re.search(r"const F=(\{.*?\});\nfunction escreve",src,re.S).group(1); F={}
for k,v in re.findall(r"'?([A-ZÇÃ:])'?:\[(.*?)\]",m): p=re.findall(r"^(\d+)|'([^']*)'",v); F[k]=(int(p[0][0]),[x[1] for x in p[1:]])
S=2; L,W=1460*S,2048*S; uc=.6101; rng=np.random.default_rng(3); P=512
VERM=(182,24,21); VESC=(118,12,13); CAL=(236,231,218); PRE=(17,18,21); AMA=(232,176,38)
im=Image.new('RGB',(L,W),CAL); met=Image.new('L',(L,W),0)          # met: onde a tinta é translúcida e o metal aparece por baixo
f_=lambda n,p:ImageFont.truetype(f'BC-{n}.ttf',int(p*S))
def larg(s,e): return sum((50 if c==' ' else F[c][0]+8)*e for c in s)-8*e
def pixo(d,s,cx,y,e,esp,ey,cor):
    x=cx-larg(s,e)/2
    for c in s:
        if c==' ': x+=50*e; continue
        w,tr=F[c]
        for q in tr:
            pt=[(x+float(a)*e,y+float(b)*e*ey) for a,b in (z.split(',') for z in q.split(' '))]; d.line(pt,fill=cor,width=int(esp),joint='curve')
            for a,b in pt: d.ellipse([a-esp/2,b-esp/2,a+esp/2,b+esp/2],fill=cor)
        x+=(w+8)*e
def cidade(p,cor,base,alt,sem):        # perfil de prédios, inventado, em retícula
    g=np.random.default_rng(sem); mk=Image.new('L',p.size,0); d=ImageDraw.Draw(mk); x=0
    while x<p.width:
        w=int(g.uniform(34,96)*S); h=int(alt*g.uniform(.35,1)*S); t=g.random(); d.rectangle([x,base*S-h,x+w,base*S],fill=255)
        if t<.3: d.rectangle([x+w*.3,base*S-h-16*S,x+w*.7,base*S-h],fill=255)
        if t>.72: d.line([x+w*.5,base*S-h-g.uniform(30,70)*S,x+w*.5,base*S-h],fill=255,width=3*S)
        for yy in range(int(base*S-h+10*S),int(base*S-6*S),12*S):
            for xx in range(int(x+7*S),int(x+w-8*S),12*S):
                if g.random()<.42: d.rectangle([xx,yy,xx+5*S,yy+6*S],fill=0)
        x+=w+int(g.uniform(0,7)*S)
    a=np.array(mk,np.float32)/255; yy,xx=np.mgrid[:p.height,:p.width]; per=7*S; u=(xx+yy)/per*np.pi*1.0; v=(xx-yy)/per*np.pi; ret=(np.cos(u)*np.cos(v)+1)/2; gr=np.clip((yy/S-(base-alt))/alt,0,1); a=a*np.clip((ret-(1-(.30+.62*gr)))*5+.5,0,1)
    A=np.array(p,np.float32); return Image.fromarray((A*(1-a[...,None])+np.array(cor,np.float32)*a[...,None]).astype(np.uint8))
X0,X1=128,1336; LP=(X1-X0)*S
def painel(k,cor,metal): 
    p=Image.new('RGB',(LP,P*S),cor); return p
def cola(p,k,metal):
    y=int((((uc+k/4)%1)*2048-P/2)*S)%W
    for yy in(y,y-W): im.paste(p,(X0*S,yy)); met.paste(metal,(X0*S,yy,X0*S+LP,yy+P*S))
tx=lambda d,x,y,s,f,c,an='la':d.text((x*S,y*S),s,font=f,fill=c,anchor=an)
C=(X1-X0)/2
def rodape(d,cor,esq,dir_): d.rectangle([28*S,468*S,(X1-X0-28)*S,470*S],fill=cor); tx(d,28,478,esq,f_('Medium',24),cor); tx(d,X1-X0-28,478,dir_,f_('Medium',24),cor,'ra')
def cabe(q,lg,al): e=lg/larg(q,1); return e,al/(157*e)
def credito(k,cor,txt,cid,oque,quem,e,ey,metal,sem):
    e,ey=cabe(quem,1040,282)
    p=painel(k,cor,metal); p=cidade(p,cid,512,250,sem); d=ImageDraw.Draw(p); f=f_('SemiBold',78); w=d.textlength(oque,font=f)/S; tx(d,C,66,oque,f,txt,'mm')
    for sg in(-1,1): d.rectangle([min((C+sg*(w/2+34))*S,(C+sg*(w/2+190))*S),65*S,max((C+sg*(w/2+34))*S,(C+sg*(w/2+190))*S),69*S],fill=txt)
    pixo(d,quem,C*S,424*S,e*S,15*S,ey,txt); a_=np.array(p,np.int32); ve=((a_[...,0]-a_[...,1])>70)&(a_[...,0]<200); cola(p,k,Image.fromarray((ve*metal).astype(np.uint8)))
credito(1,VERM,CAL,VESC,'Produção','ASEN STUDIOS',1.42,1.86,205,5)
credito(2,CAL,PRE,(206,197,178),'Direção','VICTOR ASEN',1.52,1.86,0,9)
# ---- 3: composição, no lugar do modo de usar
p=painel(3,PRE,0); d=ImageDraw.Draw(p); x0,x1=36,694; d.rectangle([x0*S,34*S,x1*S,92*S],fill=AMA); tx(d,x0+16,63,'Composição',f_('Bold',50),PRE,'lm'); tx(d,x1-16,63,'100% autoral',f_('SemiBold',36),PRE,'rm')
for i,r in enumerate(['Roteiro','Design','Direção de arte','Fotografia','Modelagem','Trilha sonora']):
    y=126+i*57; f1,f2=f_('Medium',47),f_('SemiBold',47); tx(d,x0+2,y,r,f1,(214,208,194),'lm'); tx(d,x1-2,y,'Victor Asen',f2,CAL,'rm'); q0,q1=x0+14+d.textlength(r,font=f1)/S,x1-14-d.textlength('Victor Asen',font=f2)/S
    for x in np.arange(q0,q1,11): d.ellipse([(x-1.6)*S,(y+12.5)*S,(x+1.6)*S,(y+15.7)*S],fill=(150,145,134))
z0,z1=748,1172; tx(d,z0,30,'Agite antes de jogar',f_('Bold',58),AMA); tx(d,z0,98,'Mantenha longe de crianças.',f_('Medium',36),CAL); tx(d,z0,136,'Não perfure, não incinere.',f_('Medium',36),CAL)
def losango(cx,cy,r,fun):
    d.polygon([(cx*S,(cy-r)*S),((cx+r)*S,cy*S),(cx*S,(cy+r)*S),((cx-r)*S,cy*S)],fill=VERM); r2=r-8; d.polygon([(cx*S,(cy-r2)*S),((cx+r2)*S,cy*S),(cx*S,(cy+r2)*S),((cx-r2)*S,cy*S)],fill=CAL); fun(cx,cy)
def chama(cx,cy):
    q=[(0,-34),(10,-18),(20,-6),(23,10),(14,24),(0,28),(-14,24),(-22,10),(-18,-4),(-9,4),(-10,-14)]; d.polygon([((cx+a)*S,(cy+b)*S) for a,b in q],fill=PRE); d.polygon([((cx+a*.42)*S,(cy+12+b*.42)*S) for a,b in q],fill=CAL); d.rectangle([(cx-22)*S,(cy+31)*S,(cx+22)*S,(cy+35)*S],fill=PRE)
def dezoito(cx,cy): tx(d,cx,cy+1,'18+',f_('Bold',50),PRE,'mm')
def gas(cx,cy):
    d.rounded_rectangle([(cx-10)*S,(cy-20)*S,(cx+10)*S,(cy+30)*S],6*S,fill=PRE); d.rectangle([(cx-4)*S,(cy-28)*S,(cx+4)*S,(cy-20)*S],fill=PRE)
for j,fn in enumerate((chama,gas,dezoito)): losango(z0+66+j*146,258,64,fn)
xx=z0; g=np.random.default_rng(11); d.rectangle([(z0-6)*S,346*S,(z1-140)*S,452*S],fill=CAL)
while xx<z1-154: w=[3,3,6,9][g.integers(4)]; d.rectangle([xx*S,358*S,(xx+w)*S,422*S],fill=PRE); xx+=w+[3,4,7][g.integers(3)]
tx(d,(z0+z1-146)/2,425,'0 11 2026 1228 7',f_('Medium',20),PRE,'ma'); tx(d,z1,356,'400 ml',f_('Bold',46),CAL,'ra'); tx(d,z1,404,'250 g',f_('Medium',36),CAL,'ra')
tx(d,x0,478,'Indústria brasileira. São Paulo, SP',f_('Medium',26),(170,164,150)); tx(d,z1,478,'Lote 011   Val. indeterminada',f_('Medium',26),(170,164,150),'ra'); cola(p,3,0)
# ---- 4: frente da lata
p=painel(4,CAL,0); p=cidade(p,(196,62,52),512,236,21); d=ImageDraw.Draw(p); e,ey=cabe('ASEN STUDIOS',1040,268); pixo(d,'ASEN STUDIOS',C*S,318*S,e*S,15*S,ey,PRE); f=f_('SemiBold',84); w=d.textlength('apresenta',font=f)/S; d.rounded_rectangle([(C-w/2-40)*S,352*S,(C+w/2+40)*S,460*S],8*S,fill=VERM); tx(d,C,405,'apresenta',f,CAL,'mm'); cola(p,4,0)
# ---- cintas de cima e de baixo, a lata toda
d=ImageDraw.Draw(im); dm=ImageDraw.Draw(met)
d.rectangle([0,0,112*S,W],fill=PRE); d.rectangle([112*S,0,120*S,W],fill=CAL); dm.rectangle([112*S,0,128*S,W],fill=255); d.rectangle([120*S,0,128*S,W],fill=VERM)
d.rectangle([X1*S,0,L,W],fill=VERM); dm.rectangle([X1*S,0,L,W],fill=205); d.rectangle([X1*S,0,(X1+8)*S,W],fill=CAL); dm.rectangle([X1*S,0,(X1+8)*S,W],fill=255)
def deitado(s,f,cor,x,y):              # letra em volta da lata
    b=Image.new('L',(int(d.textlength(s,font=f))+8*S,int(f.size*1.3)),0); ImageDraw.Draw(b).text((4*S,0),s,font=f,fill=255); b=b.rotate(90,expand=True)
    for yy in(y,y-1): im.paste(Image.new('RGB',b.size,cor),(int(x*S),int(yy*W+W*0)),b)
for j in range(4): deitado('Tinta spray  ·  uso geral',f_('Medium',40),(196,190,176),30,(uc+j/4+.142)%1-.0)
A=np.array(im,np.float32); M=np.array(met,np.float32)
# ---- uso: tinta branca escorrida do bico, dedo, risco até o metal, amassado leve no brilho
o=Image.new('L',(L,W),0); q=ImageDraw.Draw(o); f3=((uc+.75)%1)*W
for _ in range(70):
    y=int(rng.integers(0,W)); perto=abs((y-f3+W/2)%W-W/2)<230*S; l=((14 if perto else 30)+rng.random()**2.4*(60 if perto else 210))*S; h=(3+rng.random()*7)*S; q.rounded_rectangle([L-l,y,L+20,y+h],h/2,fill=255); q.ellipse([L-l-h*.3,y-h*.18,L-l+h*1.1,y+h*1.18],fill=255)
for _ in range(900):
    x=L-rng.random()**3*L*.55; y=rng.integers(0,W); r=rng.random()**2*3.2*S+.5; q.ellipse([x-r,y-r,x+r,y+r],fill=255)
B=np.array(o.filter(ImageFilter.GaussianBlur(.6*S)),np.float32)[...,None]/255; A=A*(1-B)+np.array((246,245,240),np.float32)*B; M*=1-B[...,0]
o=Image.new('L',(L,W),0); q=ImageDraw.Draw(o)
for _ in range(260):
    x,y=rng.integers(0,L),rng.integers(0,W); a=rng.normal(0,.5); l=rng.exponential(26)*S; q.line([x,y,x+l*np.sin(a),y+l*np.cos(a)],fill=int(rng.integers(60,220)),width=int(rng.integers(1,3)))
for x in(4*S,L-5*S):                   # quinas roídas
    for _ in range(420): y=rng.integers(0,W); r=rng.random()**3*9*S+1; q.ellipse([x-r*.7,y-r,x+r*.7,y+r],fill=255)
R=np.array(o,np.float32)/255; A=A*(1-R[...,None]*.85)+np.array((150,150,152),np.float32)*R[...,None]*.85; M=np.maximum(M,R*235)
gr=rng.normal(0,1,(W//8,L//8)).astype(np.float32); gr=np.array(Image.fromarray(gr).resize((L,W),Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))) if False else np.array(Image.fromarray(((gr-gr.min())/(np.ptp(gr))*255).astype(np.uint8)).resize((L,W),Image.BICUBIC).filter(ImageFilter.GaussianBlur(10*S)),np.float32); gr=(gr-gr.mean())/gr.std(); A*= (1+.009*gr)[...,None]
def sai(a,n,t=(4096,2920)): x=Image.fromarray(np.rot90(np.clip(a,0,255).astype(np.uint8),1).copy()).resize(t,Image.LANCZOS); x.save(n) if n.endswith('png') else x.save(n,quality=93,subsampling=0)
sai(A,'rotulo.jpg'); sai(M,'rotulo-metal.png',(2048,1460)); sai(np.clip(92+26*gr-0*B[...,0]+R*50,20,230),'rotulo-aspero.png',(2048,1460))
Image.fromarray(A.clip(0,255).astype(np.uint8)).resize((1095,1536),Image.LANCZOS).save('/tmp/rot.jpg',quality=90)
