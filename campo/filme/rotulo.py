# Rótulo da latinha: quatro faces, uma por quarto da volta. Letras de pixo: Pixo Reto SP (OFL). Miúdas: Barlow Condensed (OFL).
import re,json,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
src=open('/home/claude/abertura/gera.py').read(); m=re.search(r"const F=(\{.*?\});\nfunction escreve",src,re.S).group(1); F={}
for k,v in re.findall(r"'?([A-ZÇÃ:])'?:\[(.*?)\]",m): p=re.findall(r"^(\d+)|'([^']*)'",v); F[k]=(int(p[0][0]),[x[1] for x in p[1:]])
F['Õ']=(78,F['O'][1]+['17,-168 24,-184 46,-172 58,-172 62,-186']); 
S=2; L,W=1460*S,2048*S; uc=.6101; rng=np.random.default_rng(3)
im=Image.new('RGB',(L,W),(233,228,214)); d=ImageDraw.Draw(im); V=(176,28,24); K=(18,19,22)
d.rectangle([0,0,150*S,W],fill=V); d.rectangle([150*S,0,170*S,W],fill=K); d.rectangle([L-96*S,0,L,W],fill=V); d.rectangle([L-116*S,0,L-96*S,W],fill=K)
tinta=Image.new('L',(L,W*2),0); t=ImageDraw.Draw(tinta); cx=(170+1344)/2*S
def larg(s,e): return sum((50 if c==' ' else F[c][0]+8)*e for c in s)-8*e
def pixo(s,y,e,esp,ey):
    x=cx-larg(s,e)/2
    for c in s:
        if c==' ': x+=50*e; continue
        w,tr=F[c]
        for q in tr:
            P=[(x+float(a)*e,y+float(b)*e*ey) for a,b in (z.split(',') for z in q.split(' '))]
            t.line(P,fill=255,width=int(esp),joint='curve')
            for a,b in P: t.ellipse([a-esp/2,b-esp/2,a+esp/2,b+esp/2],fill=255)
        x+=(w+8)*e
def face(k): return (uc+k/4)%1*W
def par(Y,l1,l2,e1,e2,ey2,g2,emb=False):
    if emb: pixo(l1,Y+66*S,e2,g2,ey2); pixo(l2,Y+206*S,e1,10*S,1.0)
    else: pixo(l1,Y-74*S,e1,10*S,1.0); pixo(l2,Y+192*S,e2,g2,ey2)
par(face(1),'PRODUÇÃO:','ASEN STUDIOS',.80*S,1.14*S,1.42,15*S); par(face(2),'DIREÇÃO:','VICTOR ASEN',.80*S,1.27*S,1.30,15.5*S); par(face(4),'ASEN STUDIOS','APRESENTA',.80*S,1.14*S,1.42,15*S,True)
Y=face(3); fo=lambda n,p:ImageFont.truetype(f'BC-{n}.ttf',int(p*S)); tx=lambda x,y,s,f,c=255,an='la':t.text((x*S,Y+y*S),s,font=f,fill=c,anchor=an)
x0,x1=192,840; t.rectangle([x0*S,Y-196*S,x1*S,Y-138*S],fill=255); tx(x0+16,-167,'COMPOSIÇÃO',fo('Bold',48),0,'lm'); tx(x1-16,-167,'100% autoral',fo('Medium',36),0,'rm')
for i,r in enumerate(['Roteiro','Design','Direção de arte','Fotografia','Modelagem','Trilha sonora']):
    y=-105+i*54; f1,f2=fo('Medium',46),fo('SemiBold',46); tx(x0+4,y,r,f1,225,'lm'); tx(x1-4,y,'Victor Asen',f2,255,'rm'); p,q=x0+14+t.textlength(r,font=f1)/S,x1-14-t.textlength('Victor Asen',font=f2)/S
    for x in np.arange(p,q,11): t.ellipse([(x-1.7)*S,Y+(y+13.3)*S,(x+1.7)*S,Y+(y+16.7)*S],fill=190)
t.rectangle([x0*S,Y+196*S,x1*S,Y+199*S],fill=255)
z0,z1=884,1322; tx(z0,-190,'AGITE ANTES DE JOGAR',fo('Bold',50)); tx(z0,-134,'Cuidado: altamente viciante.',fo('Medium',38),225); tx(z0,-94,'Não recomendado para menores.',fo('Medium',34),225)
u,v=z0+62,18; t.polygon([(u*S,Y+(v-64)*S),((u+64)*S,Y+v*S),(u*S,Y+(v+64)*S),((u-64)*S,Y+v*S)],fill=255); t.polygon([(u*S,Y+(v-51)*S),((u+51)*S,Y+v*S),(u*S,Y+(v+51)*S),((u-51)*S,Y+v*S)],fill=0); tx(u,v+1,'18+',fo('Bold',46),255,'mm')
tx(z0+146,-40,'Contém 1 crime',fo('SemiBold',42)); tx(z0+146,2,'hediondo',fo('SemiBold',42)); tx(z0+146,48,'Indústria brasileira',fo('Medium',32),225)
xx=z0; g=np.random.default_rng(11)
while xx<z1-8: w=[3,3,6,9][g.integers(4)]; t.rectangle([xx*S,Y+104*S,(xx+w)*S,Y+176*S],fill=255); xx+=w+[3,4,7][g.integers(3)]
tx(z0,180,'São Paulo, SP',fo('Medium',26),225); tx(z1,180,'Asen Studios',fo('SemiBold',26),255,'ra')
T=np.array(tinta); T=np.maximum(T[:W],T[W:]); T=np.array(Image.fromarray(T).filter(ImageFilter.GaussianBlur(.8*S)),np.float32)/255
A=np.array(im,np.float32); A=A*(1-T[...,None]*.95)+np.array(K,np.float32)*T[...,None]*.95; im=Image.fromarray(A.astype(np.uint8)); d=ImageDraw.Draw(im)
# uso: respingos e escorridos perto da tampa, riscos e sujeira de leve, fora das letras
for _ in range(60):
    y=rng.integers(0,W); lim=.25 if abs(((y-face(3)+W/2)%W)-W/2)<200*S else 1; l=lim*(20+rng.random()**2*150)*S; h=(4+rng.random()*8)*S; d.rounded_rectangle([L-l-96*S*(rng.random()<.35),y,L+20,y+h],h/2,fill=(247,246,242))
for _ in range(420):
    x=L-rng.random()**2.4*L*.5; y=rng.integers(0,W); x=max(x,L-116*S) if abs(((y-face(3)+W/2)%W)-W/2)<210*S else x; r=rng.random()*3.6*S; d.ellipse([x-r,y-r,x+r,y+r],fill=(250,249,245))
o=Image.new('RGBA',im.size,(0,0,0,0)); q=ImageDraw.Draw(o)
for _ in range(500): x,y=rng.integers(0,L),rng.integers(0,W); q.line([x,y,x+rng.integers(-30,30)*S,y+rng.integers(-5,5)*S],fill=(70,60,50,int(rng.integers(10,46))),width=S)
im=Image.alpha_composite(im.convert('RGBA'),o).convert('RGB'); out=Image.fromarray(np.rot90(np.array(im),1)); out=out.resize((4096,2920),Image.LANCZOS) if out.size!=(4096,2920) else out; out.save('rotulo.png'); print(out.size); im.resize((730,1024)).save('/tmp/rot.png')
