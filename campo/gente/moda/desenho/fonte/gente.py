from atitude import *
from lapis import *
W_,H_,CH=1200,2150,2040
PELE={'ele':dict(b='#d9a07c',s='#a8674a',ss='#6d3c2e',l='#f0c3a0',labio='#a9584d',cab=('#2a1a14','#4a2e20','#7b5136','#b98a5e')),
      'ela':dict(b='#bd7f57',s='#87502f',ss='#54301f',l='#dea77c',labio='#8f4440',cab=('#0f0d10','#1f1b20','#3d3740','#7a7280'))}
class Pessoa:
    def __init__(p,k,cx=600):
        p.k=k;p.w,P=POSES[k];p.cx=cx
        o,f,b,jj,nm=atitude(p.w,P);p.M=dict(atitude.M);p.o,p.f,p.b,p.nm=o,f,b,nm
        p.J={n:p.px(q) for n,q in jj.items()}
        g=np.zeros(len(nm),int)
        for i,n in enumerate(nm):
            if n in('hand_l','lowerarm_l','upperarm_l'):g[i]=1
            if n in('hand_r','lowerarm_r','upperarm_r'):g[i]=2
        gv=g[b];fg=gv[f].max(1)*0+np.median(gv[f],1).astype(int);p.R={}
        for q in(0,1,2):p.R[q]=rende(o,f[fg==q],b,W=W_,H=H_,cx=cx,chao=CH)
        p.R['t']=rende(o,f,b,W=W_,H=H_,cx=cx,chao=CH)
    def px(p,q):return np.array([p.cx+1000*q[0],CH-1000*q[2],100*q[1]])
    def cab(p,pts):
        """pontos da cabeca neutra em cm -> px"""
        M=p.M['head'];return np.array([p.px((M@np.r_[np.array(q)/100,1])[:3]) for q in pts])
    def camada(p,F,q,sil=True,corte=None,tinta=4):
        z,O,I=p.R[q];m=I>=0
        if corte is not None:m=m&corte
        c=PELE[p.w];L=cv2.GaussianBlur((O@np.array([-.5,-.62,.6])).astype(np.float32),(0,0),2.2)
        cs=contornos(m,.5,60)
        if not cs:return
        F.k+=1;id=f'c{F.k}';F.defs.append(f'<clipPath id="{id}"><path d="{"".join(dd(x) for x in cs)}" clip-rule="evenodd"/></clipPath>')
        F.add(f'<g clip-path="url(#{id})">')
        for x in cs:F.poly(x,c['b'])
        for lim,cor,op,s in((.42,c['s'],.55,-1),(.14,c['s'],.75,-1),(-.12,c['ss'],.6,-1),(.93,c['l'],.75,1)):
            mm=(L<lim if s<0 else L>lim)&m
            t=''.join(dd(x) for x in contornos(mm,.7,50))
            if t:F.add(f'<path d="{t}" fill="{cor}" fill-rule="evenodd" opacity="{op}" filter="url(#b1)"/>')
        F.add('</g>')
        if q=='t':
            zz=np.where(m,z,-1e3).astype(np.float32);k3=np.ones((3,3))
            d=((np.where(m,z,1e3).astype(np.float32)-cv2.erode(np.where(m,z,1e3).astype(np.float32),k3))>1.6)&m
            d&=~(cv2.dilate((~m).astype(np.uint8),np.ones((5,5)))>0)
            t=''.join(dd(x) for x in contornos(cv2.dilate(d.astype(np.uint8),k3),.6,14))
            if t:F.add(f'<path d="{t}" fill="#2a1613" fill-rule="evenodd"/>')
        for x in cs:F.contorno(np.vstack([x]) if len(x)<4 else dens(x),tinta,'#2a1613')
        if sil:F.sil+=cs
    def rosto(p,F,olhar=(0,0)):
        h=p.w=='ele';c=PELE[p.w]
        z=169.45 if h else 157.05
        D=lambda x,zz:frente(p.w,x,zz)
        q=lambda L:p.cab([D(x,zz) for x,zz in L])[:,:2]
        for s in(-1,1):
            ex=3.25
            olho=[(s*1.95,z-.25),(s*2.6,z+.4),(s*3.5,z+.62),(s*4.4,z+.2),(s*4.75,z-.1),(s*4.1,z-.5),(s*3.1,z-.6)]
            pp=curva(q(olho),True,6);F.poly(pp,'#efe6df');F.k+=1;id=f'c{F.k}';F.defs.append(f'<clipPath id="{id}"><path d="{dd(pp)}"/></clipPath>')
            ce=q([(s*ex+olhar[0],z+.05+olhar[1])])[0]
            F.add(f'<g clip-path="url(#{id})"><circle cx="{ce[0]:.1f}" cy="{ce[1]:.1f}" r="7" fill="{"#4b3322" if h else "#2b1a14"}"/><circle cx="{ce[0]:.1f}" cy="{ce[1]:.1f}" r="3.4" fill="#0c0808"/><circle cx="{ce[0]-2.2:.1f}" cy="{ce[1]-2.6:.1f}" r="1.5" fill="#fff"/><path d="{dd(q([(s*1.7,z+1),(s*1.9,z+.1),(s*3.2,z+.42),(s*4.8,z+.05),(s*5,z+1)]))}" fill="#3a1c14" opacity=".45"/></g>')
            F.linha(q([(s*1.9,z-.2),(s*2.6,z+.45),(s*3.5,z+.68),(s*4.4,z+.25),(s*(5.15 if not h else 4.9),z+(.18 if not h else -.1))]),5.2 if not h else 4.2,'#160d0c')
            F.linha(q([(s*2.7,z-.62),(s*3.6,z-.62),(s*4.5,z-.25)]),1.6,'#4a2419',.8)
            F.linha(q([(s*2.1,z+.75),(s*3.4,z+1.15),(s*4.8,z+.6)]),1.5,'#4a2419',.6)
            sb=z+(1.75 if h else 2.0)
            F.linha(q([(s*1.35,sb-.35),(s*2.4,sb+.05),(s*3.8,sb+.42),(s*5.6,sb-.35)]),9 if h else 6.2,c['cab'][0],.92,'dobra' if 0 else 'meio')
        zb=162.35 if h else 150.25;lb=2.75 if h else 2.45
        a=.75 if h else 1.05;b2=.95 if h else 1.25
        F.add(f'<path d="{dd(curva(cant(q([(-lb,zb),(-1.2,zb+a*.85),(-.45,zb+a),(0,zb+a*.82),(.45,zb+a),(1.2,zb+a*.85),(lb,zb),(1.3,zb-b2*.8),(0,zb-b2),(-1.3,zb-b2*.8)]),(0,6)),True))}" fill="{c["labio"]}" opacity="{.55 if h else .85}"/>')
        F.linha(q([(-lb-.15,zb-.1),(-1.2,zb+.08),(0,zb-.03),(1.2,zb+.08),(lb+.15,zb-.1)]),3.4,'#33130f')
        F.linha(q([(-.9,zb-b2*.55),(0,zb-b2*.62),(.7,zb-b2*.55)]),3,'#f3c6b2',.55)
        zn=165.3 if h else 153.2
        for s in(-1,1):F.linha(q([(s*.45,zn-.05),(s*.95,zn+.25),(s*1.35,zn-.02)]),3.6,'#3a1712',.9)
        F.linha(q([(1.75,zn+.95),(1.95,zn+.4),(1.6,zn-.05)]),2.2,'#4a2018',.8)
        if h: # barba curta
            r=np.random.default_rng(3)
            for _ in range(900):
                x=r.uniform(-6.4,6.4);zz=r.uniform(158.2,167)
                lim=158.3+max(0,abs(x)-1.5)**2*.13
                if zz<lim:continue
                if zz>162.0+max(0,abs(x)-3.2)*1.6 and not(163.4<zz<164.7 and abs(x)<2.9):continue
                if zz>161 and abs(x)<2.9 and zz<163.3:continue
                pt=D(x,zz)
                if pt is None:continue
                a,b=p.cab([pt,(pt[0]*1.02,pt[1]+.05,pt[2]-.45)]);
                if not p.visivel(a):continue
                F.add(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="#2b1913" stroke-width="1.3" opacity=".55"/>')
    def visivel(p,a,t=1.2):
        x,y=int(a[0]),int(a[1])
        if not(0<=x<W_ and 0<=y<H_):return True
        return a[2]<=p.R[0][0][y,x]+t
    def cabelo(p,F,fase):
        c=PELE[p.w]['cab'];M=mechas(p.w);r=np.random.default_rng(5)
        if fase=='tras':
            for m in M:
                q=p.cab(m['p']);pp=fita(q[:,:2],m['l']*1.25,perfil='mecha');F.poly(pp,c[0]);F.sil.append(pp)
            return
        S=[]
        for m in M:
            q=p.cab(m['p']);v=np.array([p.visivel(a) for a in q]);i=0
            while i<len(q):
                if not v[i]:i+=1;continue
                j=i
                while j<len(q) and v[j]:j+=1
                if j-i>3:S.append((q[i:j,2].mean(),q[i:j,:2],m,i==0,j==len(q)))
                i=j
        S.sort(key=lambda t:-t[0])
        for zz,q,m,i0,i1 in S:
            pp=fita(q,m['l']*1.15,perfil='mecha');F.poly(pp,c[0]);F.sil.append(pp)
        for zz,q,m,i0,i1 in S:
            for k in range(m.get('n',3)):
                d=r.uniform(-.38,.38)*m['l'];g=np.gradient(q,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
                L=q+np.c_[-g[:,1],g[:,0]]*d*np.linspace(1,.35,len(q))[:,None]
                lado=(q[:,0].mean()-p.J['head'][0])
                i=1 if r.random()<.62 else 2
                if lado>25 and r.random()<.7:i=1
                F.poly(fita(L,m['l']*r.uniform(.12,.26),perfil='meio'),c[i],.9)
            if r.random()<.42 and (q[:,0].mean()<p.J['head'][0]+30 or r.random()<.3):
                n=len(q);a=int(n*.12);b=int(n*.55)
                if b-a>3:F.poly(fita(q[a:b],m['l']*.16,perfil='meio'),c[3],.75)
def cant(q,ks):return [tuple(a)+((1,) if i in ks else ()) for i,a in enumerate(q)]
def dens(x,passo=4):
    x=np.vstack([x,x[:1]]);o=[]
    for a,b in zip(x[:-1],x[1:]):
        n=max(1,int(np.hypot(*(b-a))/passo));o.append(a+(b-a)*np.linspace(0,1,n,endpoint=False)[:,None])
    return np.concatenate(o)
_fr={}
def frente(w,x,z):
    """ponto da cara na cabeca neutra (cm) olhando de frente"""
    if w not in _fr:
        o,f,b,jj,nm=posa(w,{});_fr[w]=cv2.GaussianBlur(cv2.erode(rende(o,f,b,S=20,W=800,H=1200,cx=400,chao=3700)[0],np.ones((11,11))),(0,0),2)
    Z=_fr[w];i,j=int(3700-z*20),int(400+x*20)
    return (x,float(Z[i,j]) if Z[i,j]<1e8 else 5.,z)
def mechas(w):
    r=np.random.default_rng(11);M=[]
    if w=='ele':cx,cy,cz=0,8.2,171.8;rx,ry,rz=7.9,10.4,9.0;part=1.0;fim=lambda y:160.5-min(max(y-2,0),9)*.75;onda=.35
    else:cx,cy,cz=0,8.0,158.6;rx,ry,rz=7.8,10.2,9.2;part=-3.0;fim=lambda y:142.5-min(max(y-2,0),9)*.35;onda=1.15
    def sc(y,e=2.4):t=min(abs((y-cy)/(ry+.9)),.999);return (1-t**e)**(1/e)
    for camada,(folga,N) in enumerate(((.5,46),(1.5,40),(2.1,22))):
      for i in range(N):
        s=1 if i%2 else -1
        y=-2.2+(20.2)*((i+.5)/N)+r.uniform(-.5,.5);k=folga+r.uniform(-.25,.35)
        fr=max(0,(2-y)/4.2) # 0 atras..1 testa
        e=sc(y);x0=part*(1-.3*max(0,(y-6)/12));ph=r.uniform(0,6.3);P=[]
        top=cz+(rz+k)*max(e,.55 if y>5 else .80)
        ex=(rx+k*(.75 if w=='ele' else 1.0))*max(e,.80 if y<5 else .45)
        amx=100 if s*part<=0 or w=='ele' else 100
        for a in np.linspace(0,amx,16):
            A=np.radians(a);x=x0*(1-np.sin(A))+s*ex*np.sin(A)
            z=cz+(top-cz)*np.cos(A) if a<=90 else cz+(top-cz)*np.cos(A)
            yy=y+(1.2*np.sin(A) if y<4 else .4*np.sin(A))-(.6 if w=='ele' else .3)*fr*np.sin(np.pi*min(a,90)/90)
            P.append((x,yy,z))
        jf=r.uniform(.1,1.4);x,yy,z=P[-1];zf=fim(y)+r.uniform(-1.8,1.6)
        if w=='ele':
            zf=(163.6-max(0,min(y-7,7))*1.05 if y>2 else 165.5+fr*2)+(0,2.2,5.5)[camada]+r.uniform(-1.4,1.8)
        zf=min(zf,z-4)
        for t in np.linspace(0,1,16)[1:]:
            zz=z+(zf-z)*t
            fl=(1.5 if w=='ele' else .8)*t**2.4*jf-.9*np.sin(np.pi*t)*(.6 if w=='ele' else .2)
            on=onda*np.sin(t*7+ph)*t
            P.append((x+s*(fl+on),yy+.5*on+(.8*t if y>4 else .3*t),zz))
        M.append(dict(p=P,l=(26 if camada<2 else 17)*(1 if y<16 else .8),n=4 if camada else 2))
    if w=='ela': # franja lateral varrida
        for i in range(16):
            t0=i/15;P=[];k=r.uniform(.5,1.1)
            for t in np.linspace(0,1,22):
                x=-3.2+t*(10.6);zt=167.2-t0*2.5;z=zt-(t**1.5)*(9.5+3.5*(1-t0)+r.uniform(-.1,.1))
                yf=cy-(ry+k+.6)*np.sqrt(max(0,1-min(.97,(abs(x)/(rx+1.6))**2.4)))*(1-.0*t)
                u=np.clip((z-cz)/(rz+1),0,1);yf=cy+(yf-cy)*np.sqrt(1-u**2.2)
                P.append((x,yf,z))
            x,yy,z=P[-1]
            for t in np.linspace(0,1,10)[1:]:P.append((x+.5*np.sin(5*t)*t+.4*t,yy+.8*t,z-t*r.uniform(8,12)))
            M.append(dict(p=P,l=22,n=4))
    else: # mecha caida na testa
        for i in range(5):
            P=[(1.0-.2*i,-.6+.3*i,180.3-.2*i)]
            for t in np.linspace(0,1,18)[1:]:P.append((1-.2*i-(5.4+.35*i)*t**.8,-2.6-1.0*np.sin(np.pi*t)+1.2*t,180.3-.2*i-(10.6-.5*i)*t**1.7))
            M.append(dict(p=P,l=15,n=3))
    return M
def guia(p,F,arq,caixa=None,esc=1):
    import subprocess
    x0,y0,x1,y1=caixa or(0,0,W_,H_)
    g=''.join(f'<path d="M{x} 0V{H_}" stroke="#d00" stroke-width="{1.2 if x%100==0 else .5}" opacity="{.6 if x%100==0 else .3}"/>'+(f'<text x="{x+2}" y="{y0+14}" font-size="16" fill="#d00">{x}</text>' if x%100==0 else '') for x in range(0,W_,50))
    g+=''.join(f'<path d="M0 {y}H{W_}" stroke="#00d" stroke-width="{1.2 if y%100==0 else .5}" opacity="{.6 if y%100==0 else .3}"/>'+(f'<text x="{x0+2}" y="{y-2}" font-size="16" fill="#00d">{y}</text>' if y%100==0 else '') for y in range(0,H_,50))
    s=F.svg('<rect width="100%" height="100%" fill="#fff"/>',F.o+[g]).replace(f'viewBox="0 0 {W_} {H_}"',f'viewBox="{x0} {y0} {x1-x0} {y1-y0}"',1).replace(f'width="{W_}" height="{H_}"',f'width="{(x1-x0)*esc}" height="{(y1-y0)*esc}"',1)
    open('_g.svg','w').write(s);subprocess.run(['rsvg-convert','--unlimited','_g.svg','-o',arq],check=True)
if __name__=='__main__':
    from PIL import Image
    ims=[];cs=[]
    for k in POSES:
        p=Pessoa(k);F=Folha();p.cabelo(F,'tras');p.camada(F,0);p.rosto(F);p.cabelo(F,'frente');p.camada(F,1);p.camada(F,2)
        guia(p,F,f'g_{k}.png');ims.append(Image.open(f'g_{k}.png').convert('RGB'))
        h=p.J['head'];guia(p,F,'_h.png',(int(h[0])-180,int(h[1])-240,int(h[0])+180,int(h[1])+180),2);cs.append(Image.open('_h.png').convert('RGB'))
        print(k,{n:tuple(int(v) for v in q[:2]) for n,q in p.J.items()})
    a=Image.new('RGB',(2160,1680));[a.paste(c,(720*(i%3),840*(i//3))) for i,c in enumerate(cs)];a.save('heads.png')
