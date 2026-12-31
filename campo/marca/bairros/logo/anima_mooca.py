# 4 s a 30 q/s: letras caem uma a uma costuradas, a bola vem chutada de longe, crava no vao, o feltro sente. Sai em PNG transparente (jogo) e mp4 (para ver)
import logos as L, motor as Mo, numpy as np, math, os, subprocess, shutil
from PIL import Image
E=2; OY=70; w,h=620*E,400*E
def red(t): i=Image.new('RGBA',(w,h)); i.paste(t.img().resize((w,260*E),Image.LANCZOS),(0,OY*E)); return i
aro=red(L.mooca('aro',False)); let=[red(L.mooca(i,False)) for i in range(4)]; C=L.CAM; C['hy']+=OY; C['by']+=OY; bc,hy,R=C['bc'],C['hy'],C['R']
def afim(im,cx,cy,sx,sy,rot,dx,dy,al=1):   # escala e gira em torno de (cx,cy) e desloca
    if al<=0: return None
    c,s=math.cos(-rot),math.sin(-rot); px,py=(cx+dx)*E,(cy+dy)*E; a,b,d,e=c/sx,-s/sx,s/sy,c/sy; o=im.transform((w,h),Image.AFFINE,(a,b,cx*E-a*px-b*py,d,e,cy*E-d*px-e*py),Image.BICUBIC)
    if al<1: q=o.getchannel('A').point(lambda v:int(v*al)); o.putalpha(q)
    return o
S0=Mo.S; 
def bola(r,rot):   # a bola de verdade, calculada em cada giro
    n=int(r*2*E+8); Mo_W,Mo_H=L.W,L.H; k=2; q=n*k; L.S=E*k; L.W=L.H=q; Mo.W=Mo.H=q; Mo.S=E*k; Y,X=np.mgrid[0:q,0:q].astype('f4'); L.X,L.Y=X,Y; t=L.Tela.__new__(L.Tela); t.c=np.zeros((3,q,q),'f4'); t.a=np.zeros((q,q),'f4'); L.bola(t,n/E/2,n/E/2,r,rot); L.W,L.H,L.S=Mo_W,Mo_H,S0; Mo.W,Mo.H,Mo.S=Mo_W,Mo_H,S0; return t.img().resize((n,n),Image.LANCZOS)
el=lambda t,z=.38,f=11:1-math.exp(-t*f)*math.cos(t*f*1.9) if t>0 else 0
FI=(.5,-.35,.22); FPS=30; N=120; CR=1.30; q=[]; shutil.rmtree('mooca_q',ignore_errors=True); os.makedirs('mooca_q')
for f in range(N):
    t=f/FPS; im=Image.new('RGBA',(w,h)); im.alpha_composite(Image.new('RGBA',(w,h))); sai=np.clip((t-3.72)/.24,0,1); dt=t-CR
    # tranco: cada letra foge da bola conforme a distancia, e volta como pano
    tr=lambda x:(math.exp(-max(dt-abs(x-bc)/2600,0)*8)*math.sin(max(dt-abs(x-bc)/2600,0)*34)*(1/(1+abs(x-bc)/170))) if dt>0 else 0
    a=np.clip((t-.62)/.16,0,1); 
    if a>0: s=.5+.5*el(t-.62)+ .07*tr(bc); o=afim(aro,bc,hy,s,s,0,0,0,a); im.alpha_composite(o)
    for i,g in enumerate(let):
        t0=.10+[0,.16,.28,.40][i]; u=t-t0
        if u<=0: continue
        k=el(u,f=10); cx=C['cx'][i]; v=tr(cx); lado=-1 if cx<bc else 1
        im.alpha_composite(afim(g,cx,C['by'],1.28-.28*k+.02*v,1.28-.28*k-.05*abs(v),(1-k)*.16*(-1)**i+v*.075*lado,v*9*lado,-34*(1-k)-abs(v)*3,min(1,u/.10)))
    if t>CR-.46:   # a bola
        z=np.clip((t-(CR-.46))/.46,0,1); r=R*(1+2.5*(1-z)**1.5); x=bc+470*(1-z)**1.15; y=hy+120*(1-z)-95*math.sin(math.pi*z)*(1-z*.35); g=(1-z)*7.2
        if dt>0: b=math.exp(-dt*7)*math.cos(dt*30); r=R*(1-.10*b); x=bc; y=hy; g=.55*math.exp(-dt*3.2)*(1)
        n=3 if z<1 else 1; ac=None
        for m_ in range(n):   # rastro curto do chute
            zz=max(0,z-m_*.022) if z<1 else z; rr=R*(1+2.5*(1-zz)**1.5) if z<1 else r; xx=bc+470*(1-zz)**1.15 if z<1 else x; yy=hy+120*(1-zz)-95*math.sin(math.pi*zz)*(1-zz*.35) if z<1 else y
            b=bola(min(rr,150),(FI[0]+g*.9,FI[1]-g*1.15,FI[2]+g*.35)); 
            if m_: b.putalpha(b.getchannel('A').point(lambda v:int(v*.30/m_)))
            im.alpha_composite(b,(max(0,int(xx*E-b.width/2)),max(0,int(yy*E-b.height/2))),(max(0,int(b.width/2-xx*E)),max(0,int(b.height/2-yy*E)))) if xx*E-b.width/2<w and yy*E-b.height/2<h else None
    if 0<=dt<.42:   # po do couro
        rg=np.random.default_rng(3); p=np.zeros((h,w),'f4')
        for _ in range(46):
            an=rg.uniform(0,2*math.pi); v=rg.uniform(40,150); rr=R+4+v*dt*(1-dt); px=int((bc+math.cos(an)*rr)*E); py=int((hy+math.sin(an)*rr*.9+60*dt*dt)*E); q_=int(rg.uniform(1,4)*E*.6)
            if 0<px<w-6 and 0<py<h-6: p[max(0,py-q_):py+q_,max(0,px-q_):px+q_]=max(0,.75-dt*1.8)
        p=Mo.suave(p,1.1*E); im.alpha_composite(Image.fromarray(np.dstack([np.full((h,w),v,'u1') for v in(226,206,168)]+[(np.clip(p,0,1)*255).astype('u1')]),'RGBA'))
    # reflexo do poste passando no couro e no feltro
    if 2.1<t<2.9:
        A=np.asarray(im).copy(); X=np.arange(w)[None,:]; Y=np.arange(h)[:,None]; c=(t-2.1)/.8*(w+300)-150; g=np.exp(-((X+Y*.5-c-60)/70.)**2)*.20; A[...,:3]=np.clip(A[...,:3]+(255-A[...,:3])*g[...,None],0,255); im=Image.fromarray(A,'RGBA')
    if sai>0: im=afim(im,310,200,1+.05*sai,1+.05*sai,0,0,-4*sai,1-sai)or Image.new('RGBA',(w,h))
    im.save(f'mooca_q/{f:03d}.png')
