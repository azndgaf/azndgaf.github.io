# 4,8 s: as lanternas acendem, o nome surge da luz delas; petala; UM corte; nada; a metade escorrega. Papel de pedido no vento e yakissoba fumegando
import logos as L, motor as Mo, numpy as np, math, os, shutil, sys, io, cairosvg
from PIL import Image, ImageDraw, ImageFilter
E=2; OY=70; w,h=620*E,400*E; FPS=30; N=144; Y,X=np.mgrid[0:h,0:w].astype('f4'); X/=E; Y/=E
def red(t): i=Image.new('RGBA',(w,h)); i.paste(t.img().resize((w,260*E),Image.LANCZOS),(0,OY*E)); return i
def rec(t,b): i=t.img().crop([int(v*4) for v in b]); return i.resize((int((b[2]-b[0])*E),int((b[3]-b[1])*E)),Image.LANCZOS)
I,B,C=[red(L.liberdade(k)) for k in('inteiro','baixo','cima')]; K=L.CAM; f0=K['f']; ux,uy=K['u']; fc=lambda x:f0(x)+OY
PO=[red(L.portal(v)) for v in(-1,1)]; LA1,LA0=[rec(L.lanterna(k),(280,50,340,112)) for k in(1,0)]; CO=[(222,48,56),(250,204,66),(72,154,116),(244,240,226),(116,88,176),(238,124,166)]; TI=[rec(L.tira(k,CO[k%6]),(290,94,330,146)) for k in range(6)]; YA=rec(L.yakissoba(),(255,85,375,207))
al=lambda im,a:(im if a>=1 else (lambda o:(o.putalpha(o.getchannel('A').point(lambda v:int(v*max(0,a)))),o)[1])(im.copy()))
def cola(d,s,x,y):
    x,y=int(round(x)),int(round(y))
    if -s.width<x<d.width and -s.height<y<d.height: d.alpha_composite(s,(max(0,x),max(0,y)),(max(0,-x),max(0,-y)))
def gira(im,cx,cy,rot,esc=1):   # gira em torno de um ponto do proprio recorte
    if esc!=1: im=im.resize((max(1,int(im.width*esc)),max(1,int(im.height*esc))),Image.LANCZOS)
    cx*=esc*E; cy*=esc*E; q=Image.new('RGBA',(im.width*2,im.height*2)); q.paste(im,(int(im.width-cx),int(im.height-cy))); return q.rotate(rot,Image.BICUBIC,center=(im.width,im.height)),im.width,im.height
def mex(im,dx,dy,a=1,c=(310,205),s=1):
    px,py=(c[0]+dx)*E,(c[1]+dy)*E; o=im.transform((w,h),Image.AFFINE,(1/s,0,c[0]*E-px/s,0,1/s,c[1]*E-py/s),Image.BICUBIC); return al(o,a)
def pet(m):
    g='<defs><linearGradient id="a" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#fff2f4"/><stop offset=".6" stop-color="#f7bccb"/><stop offset="1" stop-color="#e07a98"/></linearGradient><clipPath id="c"><path d="%s"/></clipPath></defs><g clip-path="url(#c)"><path d="M50 92C22 76 12 44 26 20C33 9 43 8 49 18C55 7 66 8 74 20C88 44 78 76 50 92Z" fill="url(#a)"/><path d="M50 90Q47 54 49 22M49 86Q36 62 33 32M51 86Q64 62 67 32" stroke="#d9708f" stroke-width="1.1" opacity=".5" fill="none"/></g>'%{0:'M0 0H100V100H0Z',1:'M0 0H100V38L0 62Z',2:'M0 62L100 38V100H0Z'}[m]
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="200" height="200">{g}</svg>'.encode()))).convert('RGBA')
PE=[pet(k) for k in range(3)]
def petala(im,k,x,y,tam,rot,vira,a=1):
    p=al(PE[k].resize((max(2,int(tam*E*max(.12,abs(vira)))),int(tam*E)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True),a); so=Image.new('RGBA',p.size); so.putalpha(p.getchannel('A').point(lambda v:int(v*.30))); cola(im,so,x*E-p.width/2+4,y*E-p.height/2+8); cola(im,p,x*E-p.width/2,y*E-p.height/2)
COR=1.62; ES=2.20; FIM=4.36; rg=np.random.default_rng(12)
GA=[(L.esp(x,v),v,i) for v in(-1,1) for i,x in enumerate(L.LX)]; T0={(-1,0):.34,(-1,1):.44,(-1,2):.55,(1,2):.66,(1,1):.74,(1,0):.84}
def acesa(t,k):
    u=t-T0[k[1:]]
    if u<0: return 0
    o=1 if u>.20 else (0.9,.15,.7,.1,1,.55,1)[int(u*FPS)%7]
    d=t-COR
    if .0<=d<.13: o=0
    elif .13<=d<.62: o=(1,.2,.85,.35,1,.6,1,.9)[int((d-.13)*FPS*.55+k[2]*1.7)%8]
    s=t-FIM-.05*(k[2]+(3 if k[1]>0 else 0)); return o*(1 if s<0 else max(0,(.6 if int(s*FPS)%2 else 1)-s*7))
def vento(t): d=t-COR; return .8*math.sin(t*2.1)+(14*math.exp(-d*1.7)*math.sin(d*7.5+.25) if d>0 else 0)
al0=np.asarray(I,'f4')[...,3]/255; LS=[dict(x=rg.uniform(104,516),v=(rg.uniform(-60,-5),rg.uniform(-70,10)),t=rg.uniform(0,.16),s=rg.uniform(1.2,3.8),w=rg.uniform(-14,14),o=rg.random()<.45,r=rg.uniform(0,6)) for _ in range(76)]; LS=[x for x in LS if al0[int(fc(x['x'])*E),int(x['x']*E)]>.4]
PV=[dict(y=rg.uniform(30,300),v=rg.uniform(190,330),t=rg.uniform(0,.9),s=rg.uniform(11,20),r=rg.uniform(0,360),w=rg.uniform(-260,260),f=rg.uniform(0,6)) for _ in range(17)]
BR=np.asarray(I,'f4')/255; A2=[np.asarray(k,'f4')/255 for k in(B,C)]; IG=[np.exp(-(np.hypot(X-x,(Y-OY-62)*.8)/125)**2) for x,_,_ in GA]
def quadro(t):
    im=Image.new('RGBA',(w,h)); dc=t-COR; de=t-ES; sa=np.clip((t-FIM)/.40,0,1); ent=np.clip(t/.30,0,1); ent=1-(1-ent)**3; on=[acesa(t,k) for k in GA]; vt=vento(t); tranco=2.2*math.exp(-dc*9)*math.sin(dc*60) if dc>0 else 0
    # luz derramada atras de tudo
    hl=np.zeros((h//4,w//4),'f4'); yy,xx=np.mgrid[0:h//4,0:w//4]*(4/E)
    for (x,v,i),o in zip(GA,on): r=np.hypot(xx-x,yy-(OY+66)); hl=hl+o*(.40*np.exp(-(r/26)**2)+.17*np.exp(-(r/62)**2))
    hl=Image.fromarray((np.clip(hl,0,.85)*255).astype('u1')).resize((w,h),Image.BICUBIC); g=Image.new('RGBA',(w,h),(255,168,78,0)); g.putalpha(hl); im.alpha_composite(al(g,1-sa))
    for k,p in enumerate(PO): im.alpha_composite(mex(p,tranco*(.6 if k else .4),14*(1-ent),ent*(1-sa)))
    ilum=np.zeros((h,w),'f4')
    for g_,o in zip(IG,on): ilum+=g_*o
    ge=np.clip((t-.78)/.5,0,1); ge=ge*ge*(3-2*ge); lz=np.clip(ilum*.75+ge*.80,0,1.12) if dc<0 or dc>.62 else np.clip(ilum*.45+.62,0,1.12)
    ap=np.clip(ilum*1.6+ge,0,1)
    def pinta(a): a=a.copy(); a[...,:3]=np.clip(a[...,:3]*(.10+.92*lz)[...,None]*np.array([1.03,1,.97]),0,1); a[...,3]*=ap; return Image.fromarray((a*255).astype('u1'),'RGBA')
    if de<0: im.alpha_composite(mex(pinta(BR),0,0,1,s=1.03-.03*min(1,t/COR)))
    else:
        q=min(1,de/.20); q=q*q*(1.6-.6*q) if q<1 else 1; tr=math.exp(-max(0,de-.20)*13)*math.sin(max(0,de-.20)*46)*1.5 if de>.2 else 0; s2=sa*sa
        im.alpha_composite(mex(pinta(A2[0]),6*q+80*s2*ux,(6*uy+1.4)*q+80*s2*uy+tr*.3,1-s2)); im.alpha_composite(mex(pinta(A2[1]),-12*q*ux-80*s2*ux+tr*ux,-12*q*uy-2*q-80*s2*uy+tr*.5,1-s2))
    fo=ent*(1-sa); dy=14*(1-ent)
    for j,(x,k) in enumerate([(L.esp(a,v),(i+(3 if v>0 else 0))%6) for v in(-1,1) for i,a in enumerate((126,172,212))]):   # papeis de pedido
        r=vt*2.3*(1+.25*math.sin(j*2.1))+3.2*math.sin(t*3.1+j*1.3); q,ax,ay=gira(TI[k],20,6,r,1.16-.12*(j%3==2)); cola(im,al(q,fo),(x+tranco*.5)*E-ax,(OY+36+dy)*E-ay)
    for (x,v,i),o in zip(GA,on):
        r=vt*(.8+.13*i)+.9*math.sin(t*1.9+i+v); s=LA0 if o<=0 else (LA1 if o>=1 else Image.blend(LA0,LA1,o)); q,ax,ay=gira(s,30,7.5,r); cola(im,al(q,fo),(x+tranco*.5)*E-ax,(OY+L.LY+dy)*E-ay)
    # yakissoba: chega por ultimo, pula quando a metade do nome bate
    u=t-1.02
    if u>0:
        k=1-math.exp(-u*11)*math.cos(u*20); pu=-5*math.exp(-max(0,de-.16)*8)*abs(math.sin(max(0,de-.16)*18)) if de>.16 else 0; q,ax,ay=gira(YA,55,115,(1-k)*-14+pu*.5,1.0*max(.02,k)); bx,by=519,OY+250
        fu=Image.new('L',(w//2,h//2)); d=ImageDraw.Draw(fu)
        for m in range(5):
            P=[]
            for z in range(26): zz=z/25; P.append(((bx-14+m*6+math.sin(zz*5.5+t*2.3+m*1.7)*(2+9*zz))*E/2,(by-74-zz*78)*E/2))
            for a_,b_,z in zip(P,P[1:],range(25)): d.line([a_,b_],fill=int(150*math.sin(math.pi*min(1,(z+1)/25))**1.2*(.55+.45*math.sin(t*1.7+m*2+z*.25))),width=int(2+z*.30))
        fu=fu.filter(ImageFilter.GaussianBlur(3.6)).resize((w,h),Image.BICUBIC); g=Image.new('RGBA',(w,h),(255,246,232,0)); g.putalpha(fu.point(lambda v:int(min(255,v*1.7)*min(1,u*1.4)*(1-sa)))); cola(im,al(q,min(1,u/.08)*(1-sa)),bx*E-ax,(by+pu)*E-ay); im.alpha_composite(g)
    # petalas do vento do corte, e a petala do corte
    for p in PV:
        g=dc-.10-p['t']*.8
        if 0<g<2.4: x=640-p['v']*g*(1.35-.16*g); petala(im,0,x,p['y']+38*g+10*math.sin(g*3+p['f']),p['s'],p['r']+p['w']*g,math.cos(g*4+p['f']),min(1,g/.12)*(1-sa))
    PX=352; tp=max(0,(t-.30)/(COR-.30)); px=lambda q:PX+30*math.sin((q-COR)*2.6); wr=lambda q:28*math.sin(q*3.1)+14; vi=lambda q:math.cos((q-COR)*3.7+.35)
    if dc<.045:
        if t>.30: petala(im,0,px(t),18+(fc(PX)-18)*min(1,tp)**1.12,33,wr(t),vi(t),min(1,(t-.30)/.25))
    else:
        g=max(0,dc-.10); y0=fc(PX); a=1-np.clip((t-3.7)/.5,0,1); k=min(1,(dc-.045)/.1); petala(im,1,PX-15*g-13*math.sin(g*2.4),y0-5*k+17*g*g+10*g,33,wr(COR)+60*g,math.cos(.35+g*2.4),a); petala(im,2,PX+17*g+11*math.sin(g*2.1),y0+4*k+26*g*g+20*g,33,wr(COR)-85*g,math.cos(.35-g*2.9),a)
    if 0<=dc<.60:
        hd=np.clip(dc/.075,0,1)*860-110; ta=np.clip((dc-.05)/.34,0,1)*900-160; ds=np.abs((Y-fc(X))/math.hypot(1,uy/ux)); es=2.2*math.exp(-dc*7)+.42; ca=np.clip((hd-X)/24,0,1)*np.clip((X-ta)/150,0,1); z=np.clip(np.exp(-(ds/es)**2)*ca+np.exp(-ds/(9*math.exp(-dc*6)+.8))*ca*.5*math.exp(-dc*7),0,1); im.alpha_composite(Image.fromarray(np.dstack([np.full((h,w),v,'u1') for v in(255,250,238)]+[(z*255).astype('u1')]),'RGBA'))
    if .033<=dc<.115: a=np.asarray(im,'f4').copy(); g=a[...,:3].mean(-1); g=np.where(g>92,255,12); a[...,:3]=g[...,None]; im=Image.fromarray(a.astype('u1'),'RGBA')
    if de>0:
        dr=ImageDraw.Draw(im)
        for x in LS:
            g=de-x['t']
            if g<0 or g>1.5: continue
            cx=x['x']+x['v'][0]*g; cy=fc(x['x'])+x['v'][1]*g+330*g*g; s=x['s']*(1-g/1.9); an=x['r']+x['w']*g; v_=abs(math.cos(an*1.7)); P=[((cx+s*(math.cos(an)*p*v_-math.sin(an)*q))*E,(cy+s*(math.sin(an)*p*v_+math.cos(an)*q))*E) for p,q in((-1,-.5),(.8,-.7),(1.1,.4),(-.6,.7))]; dr.polygon(P,fill=tuple(int(c*(.55+.45*v_)) for c in((250,214,128) if x['o'] else (208,26,32)))+(int(255*min(1,(1.5-g)*2)),))
    return im
if __name__=='__main__':
    if len(sys.argv)>1:
        T=[float(v) for v in sys.argv[1:]]; W2,H2=930,600; n=Image.new('RGB',(W2*2,H2*-(-len(T)//2)),(54,50,60))
        for i,t in enumerate(T): a=quadro(t).resize((W2,H2),Image.LANCZOS); n.paste(a,(i%2*W2,i//2*H2),a)
        n.save('q.jpg',quality=88)
    else:
        shutil.rmtree('liberdade_q',ignore_errors=True); os.makedirs('liberdade_q'); [quadro(f/FPS).save(f'liberdade_q/{f:03d}.png') for f in range(N)]
