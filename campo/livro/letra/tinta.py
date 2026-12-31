# Passa a letra com rolo: falha no sentido do rolo, tinta que junta na borda, respingo fino e escorrido onde o rolo parou
import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,zoom
def pinta(linhas,px,ent,cor,saida,sem=3,marg=90,falha=.5,esc=1.):
    r=np.random.default_rng(sem); f=ImageFont.truetype('empena-rolo.otf',px); L=[f.getbbox(t) for t in linhas]; w=max(b[2] for b in L)+2*marg; h=int(ent*(len(linhas)-1)+px*1.12)+2*marg+int(px*.25)
    im=Image.new('L',(w,h)); d=ImageDraw.Draw(im); [d.text((marg,marg+i*ent),t,font=f,fill=255) for i,t in enumerate(linhas)]; M=np.asarray(im).astype(np.float32)/255
    # tremor da mao
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); from scipy.ndimage import map_coordinates
    n=lambda s,sy=None:(lambda q:q/q.std())(gf(r.normal(0,1,(h//2+1,w//2+1)),(( sy or s)/2,s/2)).repeat(2,0).repeat(2,1)[:h,:w]); M=map_coordinates(M,[yy+n(60)*px*.004+n(9)*px*.0012,xx+n(60)*px*.004+n(9)*px*.0012],order=1)
    D=edt(M>.5); fio=n(1.6,46)*.6+n(4.5,90)*.8; grao=n(1.3); nuv=n(120); seco=1/(1+np.exp(-(fio*.9+nuv*.9-1.75+falha)*3.2)); A=np.clip(M,0,1)*(1-seco*np.clip(D/(px*.018),0,1)*(.55+.45*(grao>-.2)))
    bord=np.exp(-((D-px*.006)/(px*.006))**2)*(M>.5); A=np.maximum(A,bord*.96*(M>.4)); C=np.ones((h,w,3),np.float32)*np.array(cor)/255; C*=(1+.05*nuv-.05*grao+.05*bord)[...,None]
    S=np.zeros((h,w),np.float32); ba=(M>.5)&~np.roll(M>.5,-3,0); ys,xs=np.nonzero(ba)      # escorrido: nasce embaixo da haste
    for k in r.choice(len(ys),int(26*esc)):
        y,x=int(ys[k]),int(xs[k]); c=int(r.gamma(1.6,px*.10)+px*.03); e=r.uniform(.006,.012)*px
        for t in range(c):
            q=e*(1-.35*t/c) if t<c-e*1.6 else e*1.25; x0,x1=int(x-q),int(x+q)+1
            if y+t<h-2: S[y+t,max(0,x0):x1]=1
        yb=min(h-20,y+c); rb=int(e*1.35)+2; gy,gx=np.mgrid[-rb:rb+1,-rb:rb+1]; bl=(gy/1.35)**2+gx**2<=(e*1.15)**2; ya,xa=yb-rb,x-rb
        if ya>0 and xa>0 and yb+rb+1<h and x+rb+1<w: S[ya:yb+rb+1,xa:x+rb+1]=np.maximum(S[ya:yb+rb+1,xa:x+rb+1],bl)
    S=gf(S,1.1); A=np.maximum(A,np.clip(S*1.3,0,1)*.97)
    for _ in range(int(900*esc)):      # respingo de rolo
        k=r.integers(len(ys)); y,x=int(ys[k]+r.normal(0,px*.12)),int(xs[k]+r.normal(0,px*.09)); q=r.gamma(1.2,1.1)
        if 14<y<h-14 and 14<x<w-14 and q>.4: a=int(q)+2; gy,gx=np.mgrid[-a:a+1,-a:a+1]; b_=np.clip(q+.6-np.hypot(gy*r.uniform(.7,1.),gx),0,1)*.88; A[y-a:y+a+1,x-a:x+a+1]=np.maximum(A[y-a:y+a+1,x-a:x+a+1],b_)
    o=np.dstack([np.clip(C,0,1),np.clip(A,0,1)]); Image.fromarray((o*255).astype(np.uint8),'RGBA').save(saida); print(saida,(w,h))
if __name__=='__main__':
    pinta(['Cr1mE','Hed1oNdo'],560,520,(238,235,226),'titulo-branco.png',sem=5,falha=.15,esc=1.)
    pinta(['Cr1mE Hed1oNdo'],520,500,(17,17,19),'titulo-preto.png',sem=8,falha=.0,esc=1.6)
