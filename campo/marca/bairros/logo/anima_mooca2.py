# Mooca animada em cima do som_mooca 2: 5 toques = 5 plaquinhas, chute, bola arromba, torcida, papel picado, o A solta
import sys,os,math,random,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageChops
E=2; OX,OY,VW,VH=-90,-62,800,392; PW,PH=VW*E,VH*E; FPS=60; T0=.40; DUR=7.1; FIM=DUR-.45
BT=[T0+x+.0 for x in(.05,.53,1.01,1.25,1.49)]; CH,BA,TO=T0+3.02,T0+3.24,T0+3.30; SO=BA+.23
cl=lambda x,a=0,b=1:max(a,min(b,x)); lin=lambda t,a,b:cl((t-a)/(b-a)); sm=lambda u:u*u*(3-2*u); mola=lambda t,t0,amp,f,k:0 if t<t0 else amp*math.sin(2*math.pi*f*(t-t0))*math.exp(-k*(t-t0))
ROT0=(.5,-.35,.22); NB=15
def camadas():
    f='cam_mooca.npz'
    if os.path.exists(f): z=np.load(f); return {k:z[k] for k in z.files}
    import mooca2 as M; from motor import Tela; import logos as LG
    r=lambda t:np.asarray(t.img().resize((620*E,260*E),Image.LANCZOS)); o={}
    for nm,lz in(('0',(0,0)),('e',(1,0)),('d',(0,.92))):
        L=M.luzcena(lz); t=Tela(); M.painel(t,L); o['p'+nm]=r(t); M.rombo(t,L,M.CX[1],M.CY+2,43); o['f'+nm]=r(t)
        for i,(ch,a) in enumerate(zip('M00CA',(-1.0,-.4,.8,-.5,0))): t=Tela(); M.placa_(t,L,i,ch,a if i<4 else 0,so='chapa'); o[f'c{i}{nm}']=r(t)
        for k,pr in enumerate(((1,1),(0,0),(1,0))):
            for i in range(5):
                if k==2 and i!=4: continue
                t=Tela(); M.placa_(t,L,i,'0',0,preso=pr,so='gancho'); o[f'g{i}{k}{nm}']=r(t)
    for i,(x,_) in enumerate(M.LAMP):
        for on in(0,1): t=Tela(); M.refletor(t,x,on*(1,.92)[i]); o[f'l{i}{on}']=r(t)
    L=M.luzcena((1,.92))
    for q in range(NB):   # bola girando ate a pose final
        u=1-q/(NB-1); t=Tela(); LG.bola(t,M.CX[1],M.CY+2,43,(ROT0[0]+u*4.4,ROT0[1]-u*1.7,ROT0[2]+u*.8)); t.c=np.clip(t.c*(.42+.72*L),0,1); o[f'b{q}']=r(t)
    np.savez(f,**o); return o
K=None; G=None
def geo():
    import mooca2 as M; return dict(CX=M.CX,CY=M.CY,Y0=M.Y0,PLH=M.PLH)
def luzes(t):
    a=[0,0]
    for i,(t0,q) in enumerate((( .10,((.0,.05),(.12,.16),(.20,9))),(.20,((.0,.04),(.10,.13),(.21,9))))):
        a[i]=1 if any(t0+x<=t<t0+y for x,y in q) else 0
    if t>BA:
        for x,y in((.02,.07),(.11,.14)):
            if BA+x<t<BA+y: a[0]=.15
        for x,y in((.02,.10),(.15,.24),(.33,.37),(1.9,1.94),(1.99,2.02)):
            if BA+x<t<BA+y: a[1]=.05
    return a
def mist(pre,a): z=K[pre+'0'].astype('f4'); e,d=K[pre+'e'].astype('f4'),K[pre+'d'].astype('f4'); q=z+a[0]*(e-z)+a[1]*(d-z); return Image.fromarray(np.clip(q,0,255).astype('u1'),'RGBA')
def afim(im,ang,pv,esc=(1,1),des=(0,0),tam=None):   # im em coordenada do letreiro -> tela. pv em unidades
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); X0,Y0=pv[0]*E,pv[1]*E; dx,dy=(pv[0]-OX+des[0])*E,(pv[1]-OY+des[1])*E
    # inversa: saida -> entrada
    a,b=c/esc[0],s/esc[0]; d,e=-s/esc[1],c/esc[1]; return im.transform((PW,PH),Image.AFFINE,(a,b,X0-a*dx-b*dy,d,e,Y0-d*dx-e*dy),Image.BICUBIC)
def tremor(t):
    x=y=r=0
    for k,b in enumerate(BT): y+=mola(t,b,.9+.12*k,8,15); r+=mola(t,b,.13*(k-2)/2,8,14)
    x+=mola(t,BA,-3.2,10,6); y+=mola(t,BA,3.6,8.5,6); r+=mola(t,BA,-.75,6,5)
    return x,y,r
R_=random.Random(9)
LAS=[dict(a=R_.uniform(-math.pi,math.pi),v=R_.uniform(130,430),l=R_.uniform(5,19),w=R_.uniform(1,2.7),r=R_.uniform(0,360),vr=R_.uniform(-900,900),z=R_.uniform(.6,1.5),c=R_.choice(((214,170,112),(186,138,84),(60,92,80),(44,70,62),(228,190,136)))) for _ in range(46)]
PAP=[dict(x=R_.uniform(-70,690),y=R_.uniform(-190,-30),v=R_.uniform(62,112),s=R_.uniform(2.4,4.4),f=R_.uniform(.7,1.6),p=R_.uniform(0,6.28),d=R_.uniform(6,17),g=R_.uniform(1.5,3.6),c=R_.choice(((240,232,210),(240,232,210),(132,20,40))),fr=R_.random()<.45) for _ in range(64)]
def lascas(t):
    u=t-BA; o=Image.new('RGBA',(PW,PH))
    if not 0<u<1.1: return o
    d=ImageDraw.Draw(o); cx,cy=G['CX'][1],G['CY']+2
    for p in LAS:
        fr=(1-math.exp(-3.2*u))/3.2; x=cx+36*math.cos(p['a'])+p['v']*math.cos(p['a'])*fr; y=cy+36*math.sin(p['a'])+p['v']*math.sin(p['a'])*fr*.8-60*fr+430*u*u*.5; an=math.radians(p['r']+p['vr']*u); l,w=p['l']*p['z']/2,p['w']*p['z']/2; ca,sa=math.cos(an),math.sin(an); q=[(-l,-w*.3),(-l*.2,-w),(l,-w*.1),(l*.3,w),(-l*.8,w*.6)]; al=int(255*(1-lin(u,.55,1.05))); k=.75+.35*abs(math.sin(an*1.7)); P=[((x+a*ca-b*sa-OX)*E,(y+a*sa+b*ca-OY)*E) for a,b in q]; d.polygon(P,fill=tuple(int(min(255,c*k)) for c in p['c'])+(al,))
    return o
def papel(t,frente):
    u=t-TO-.12; o=Image.new('RGBA',(PW,PH))
    if u<=0: return o
    d=ImageDraw.Draw(o)
    for p in PAP:
        if p['fr']!=frente: continue
        y=p['y']+p['v']*u+3*math.sin(u*5+p['p']); x=p['x']+p['d']*math.sin(2*math.pi*p['f']*u*.6+p['p']); vi=math.cos(2*math.pi*p['g']*u*.5+p['p']); an=.7*math.sin(2*math.pi*p['f']*u*.5+p['p']*2); s=p['s']; h=s*.72*abs(vi)+.25; ca,sa=math.cos(an),math.sin(an); k=.62+.42*abs(vi); al=int(255*lin(y,-58,-40)*(1-lin(y,288,322)))
        if al<=0: continue
        d.polygon([((x+a*ca-b*sa-OX)*E,(y+a*sa+b*ca-OY)*E) for a,b in((-s,-h),(s,-h),(s,h),(-s,h))],fill=tuple(int(min(255,c*k)) for c in p['c'])+(al,))
    return o
def bola(t):
    cx,cy=G['CX'][1],G['CY']+2
    if t<CH: return None
    if t<BA:
        fr=[]
        for sub in(0,.33,.66):   # rastro curto do movimento
            u=lin(t+sub/FPS,CH,BA); e=u**.82; z=2.75-1.75*e; x=cx+215*(1-e)**1.15; y=cy+100*(1-e)-34*math.sin(math.pi*e); im=Image.fromarray(K[f'b{min(NB-1,int(u*(NB-2)))}']); fr.append(np.asarray(afim(im,0,(cx,cy),(z,z),(x-cx,y-cy)),'f4'))
        A=[f[...,3:]/255 for f in fr]; al=sum(A)/3; c=sum(f[...,:3]*a for f,a in zip(fr,A))/3/np.maximum(al,1e-3); al=al*lin(t,CH-.001,CH+.05); return Image.fromarray(np.clip(np.concatenate([c,al*255],-1),0,255).astype('u1'),'RGBA')
    z=1+mola(t,BA,-.07,7,9); return afim(Image.fromarray(K[f'b{NB-1}']),mola(t,BA,7,3.2,4.5),(cx,cy),(z,z))
def sombra(im,d,b,a):
    s=Image.new('RGBA',im.size); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(b*E)).point(lambda v:int(v*a))); o=Image.new('RGBA',im.size); o.paste(s,(int(d[0]*E),int(d[1]*E))); return o
def chapa(t,i,a):
    """volta (imagem, encostada?) ou None"""
    b=BT[i]; cx,top=G['CX'][i],G['Y0']+7; u=(t-(b-.10))/.10
    if u<0: return None
    im=mist(f'c{i}',a)
    if u<1: z=1+.42*(1-u)**1.4; q=afim(im,(-6 if i%2 else 6)*(1-u),(cx,top),(z,z),(0,-26*(1-u)**1.2)); return Image.fromarray(np.dstack([np.asarray(q)[...,:3],(np.asarray(q)[...,3]*cl(.2+u*1.1)).astype('u1')]),'RGBA')
    if i==1 and t>=BA:   # o zero voa
        v=t-BA
        if v>.72: return None
        z=1+1.05*v; q=afim(im,-250*v,(cx,G['CY']),(z*max(.12,abs(math.cos(5.2*v))),z),(-95*v-20*v*v,-120*v+560*v*v)); return Image.fromarray(np.dstack([np.asarray(q)[...,:3],(np.asarray(q)[...,3]*(1-lin(v,.45,.72))).astype('u1')]),'RGBA')
    bal=abs(mola(t,b,.13,3.1,4.2))+abs(mola(t,BA,.17,3.0,3.0)); ang=mola(t,b,(1.5 if i%2 else -1.5),2.6,3.4)+mola(t,BA,(-3.0,0,3.4,2.6,1.6)[i],2.3,2.2); k=1-bal*.55
    if i==4 and t>=SO: v=t-SO; ang=11.5*(1-math.cos(2*math.pi*1.45*v)*math.exp(-2.3*v)); return afim(im,ang,(cx-27,top-2),(1,1))
    return afim(im,ang*.6,(cx,top),(1,k))
def quadro(t):
    global K,G
    if K is None: K,G=camadas(),geo()
    a=luzes(t); tr=tremor(t); ent=lin(t,0,.26); im=Image.new('RGBA',(PW,PH)); im.alpha_composite(papel(t,False))
    corpo=Image.new('RGBA',(PW,PH)); pv=(310,150)
    for i,x in enumerate((175,445)):
        s=1 if x<310 else -1; on=a[i]; l0,l1=K[f'l{i}0'].astype('f4'),K[f'l{i}1'].astype('f4'); q=Image.fromarray(np.clip(l0+(l1-l0)*on,0,255).astype('u1'),'RGBA'); corpo.alpha_composite(afim(q,mola(t,BA,(5,-6.5)[i],2.7,2.3)+sum(mola(t,b,.5*s,5,9) for b in BT),(x-s*34,G['Y0']-15)))
    ab=t>=BA; corpo.alpha_composite(afim(mist('f' if ab else 'p',a),0,pv))
    b=bola(t)
    ordem=[]
    if ab: corpo.alpha_composite(sombra(b,(1.5,3),3,.5)); 
    for i in(0,2,3,4):
        c=chapa(t,i,a)
        if c is not None: corpo.alpha_composite(c)
    if ab: corpo.alpha_composite(b)
    elif (c:=chapa(t,1,a)) is not None: corpo.alpha_composite(c)
    for i in range(5):
        if i==1 and ab: continue
        k=0 if t>=BT[i] else 1
        if i==4 and t>=SO: k=2
        corpo.alpha_composite(afim(mist(f'g{i}{k}',a),0,pv))
    e=1-(1-ent)**2.5; corpo=gira(corpo,tr[2],((310-OX)*E,(150-OY)*E),(tr[0]*E,(tr[1]-30*(1-e))*E))
    im.alpha_composite(corpo)
    if ab:
        im.alpha_composite(lascas(t))
        c=chapa(t,1,a)
        if c is not None: im.alpha_composite(sombra(c,(3,8),6,.35)); im.alpha_composite(c)
    elif b is not None: im.alpha_composite(sombra(b,(8,14),9,.4)); im.alpha_composite(b)
    im.alpha_composite(papel(t,True)); f=sm(ent)*(1-sm(lin(t,FIM,DUR-.03)))
    if f<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*f)))
    return im
def gira(im,ang,pv,des):
    if abs(ang)<1e-3 and abs(des[0])+abs(des[1])<.02: return im
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x0,y0=pv; dx,dy=des; return im.transform(im.size,Image.AFFINE,(c,s,x0-c*(x0+dx)-s*(y0+dy),-s,c,y0+s*(x0+dx)-c*(y0+dy)),Image.BICUBIC)
def fundo(im): g=np.linspace(0,1,im.height)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(im.height,im.width,3)).astype('u1').copy()); n.paste(im,(0,0),im); return n
if __name__=='__main__':
    if sys.argv[1]=='ver':
        ts=[float(x) for x in sys.argv[2:]]; w,h=PW//2,PH//2; c=3; S=Image.new('RGB',(w*c,h*math.ceil(len(ts)/c)))
        for i,t in enumerate(ts): S.paste(fundo(quadro(t)).resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
        S.save('folha.jpg',quality=88)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('moo_q',exist_ok=True)
        for f in range(a,int(DUR*FPS),b): quadro(f/FPS).save(f'moo_q/{f:03d}.png',compress_level=1)
