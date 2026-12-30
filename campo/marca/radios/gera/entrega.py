import json,os,re,warnings;warnings.filterwarnings('ignore')
from logos import *
os.makedirs('../vetor',exist_ok=True)
NO=dict(subsolo='subsolo',zero='zero-a-cem',ultima='ultima-antena');J={}
def mm(L):
    u=unary_union([g for g,_ in L]);a,b,c,e=u.bounds;return a,b,c,e
def arq(n,L,f=None,m=.0):
    a,b,c,e=mm(L);w,h=c-a,e-b;q=max(w,h)*m;s,_,_=poe(L,q,q,h=h);open(f'../vetor/{n}.svg','w').write(doc(w+2*q,h+2*q,s,f))
def junto(id,c,a):
    s,p=peca(id,c,a);A_,B_,C_,D_=mm(s);k={'subsolo':1.,'zero':1.35,'ultima':1.12}[id];a1,b1,c1,d1=mm(p);h=(d1-b1)*k
    if id=='subsolo': h=(d1-b1)*1.
    f=h/(D_-B_);T=[(A.translate(A.scale(g,f,f,origin=(A_,B_)),-A_-(C_-A_)*f-(18 if id!='subsolo' else 10),-B_+b1-(h-(d1-b1))/2),q) for g,q in s]
    return p if id=='subsolo' else T+[(A.translate(g,-a1,0),q) for g,q in p]
for id,n in NO.items():
    c,f,a=CO[id];s,p=peca(id,c,a);m,_=peca(id,c,a,True)
    arq(n+'-simbolo',s);arq(n+'-simbolo-pequeno',m);arq(n+'-nome',p);arq(n+'-junto',junto(id,c,a));arq(n+'-uma-cor-preto',[(g,'#000') for g,_ in junto(id,c,a)])
    def pk(L): A_,B_,C_,D_=mm(L);return dict(caixa=[round(v,2) for v in(A_,B_,C_,D_)],partes=[[d(g),i] for i,(g,_) in enumerate(L)])
    J[id]=dict(simbolo=pk(s),mini=pk(m),nome=pk(p),cores=[c,f,a])
from logos2 import D2
for id,(fn,n,cr) in D2.items():
    s,m,p=fn();T=lambda L:[(g,(cr[0],cr[2])[q]) for g,q in L];S_=T(s);P_=T(p)
    A_,B_,C_,E_=mm(P_);a,b,c,e=mm(S_);f=(E_-B_)*1.05/(e-b);j=[(A.translate(A.scale(g,f,f,origin=(a,b)),A_-a-(c-a)*f-(E_-B_)*.22,(B_+E_)/2-b-(e-b)*f/2),q) for g,q in S_]+P_
    for x,L in(('simbolo',S_),('simbolo-pequeno',T(m)),('nome',P_),('junto',j),('uma-cor-preto',[(g,'#000') for g,_ in j])): arq(n+'-'+x,L)
    def pk(L): a,b,c,e=mm([(g,0) for g,_ in L]);return dict(caixa=[round(v,2) for v in(a,b,c,e)],partes=[[d(g),q] for g,q in L])
    J[id]=dict(simbolo=pk(s),mini=pk(m),nome=pk(p),cores=list(cr))
json.dump(J,open('logos.json','w'))
# cartazes A2, em mm
def grao(op): return f'<filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 .9 0 0 0 -.38"/></filter><rect width="420" height="594" filter="url(#g)" opacity="{op}"/>'
def txt(t,f,h,x,y,c,esp=0,al='e'):
    L,w=letras(t,f,h,esp);return f'<g transform="translate({x-(w if al=="d" else w/2 if al=="m" else 0):.1f} {y})">'+''.join(P(l,c) for l in L if not l.is_empty)+'</g>'
def cartaz(id):
    c,f,a=CO[id];s,p=peca(id,c,a);n=NO[id]
    if id=='subsolo':
        S=essao();b=S.bounds;k=400/(b[3]-b[1]);S=A.translate(A.scale(S,k*.86,k,origin=(0,0)),0,0);b=S.bounds;S=A.translate(S,210-(b[0]+b[2])/2,118-b[1])
        o=f'<rect width="420" height="594" fill="{f}"/><rect width="420" height="121" fill="{c}"/>'+P(S,c)+P(box(0,96,420,99),f)+txt('RUA','dela-gothic-one-400-normal',9,24,84,f)+txt('Só batida.','dela-gothic-one-400-normal',9,396,84,f,al='d')
        o+=poe([(p[0][0],a)],24,540,w=150)[0]+txt('Aqui embaixo não pega sinal.','archivo-700-normal',6.4,396,549,c,al='d')+txt('Pega grave.','archivo-700-normal',6.4,396,562,a,al='d')+grao(.22)
    elif id=='zero':
        Z=zero();b=Z.bounds;k=560/(b[3]-b[1]);Z=A.rotate(A.scale(Z,k,k,origin=(0,0)),0);b=Z.bounds;Z=A.translate(Z,250-(b[0]+b[2])/2,215-(b[1]+b[3])/2)
        o=f'<rect width="420" height="594" fill="{a}"/>'+P(Z,'#111013')+f'<rect y="462" width="420" height="132" fill="#111013"/>'+poe([(g,a) for g,_ in p],24,484,w=372)[0]+txt('Seu pneu odeia a gente.','encode-sans-expanded-700-normal',7,24,575,c)+txt('Phonk','encode-sans-expanded-700-normal',7,396,575,a,al='d')+grao(.16)
    else:
        L,z=subida();b=L.bounds;k=470/(b[3]-b[1]);tr=lambda g:A.translate(A.scale(g,k*.92,k,origin=(0,b[3])),210,594-b[3]+18);z=Point(tr(z).centroid).buffer(15);q=z.centroid
        random.seed(8);lu=''
        for _ in range(900):
            y=594-abs(random.gauss(0,70));x=random.uniform(0,420);r=random.uniform(.25,.95);lu+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{random.choice(["#FFD9A0","#FFC27A","#FFF1D6","#9FB4FF"])}" opacity="{random.uniform(.25,.95):.2f}"/>'
        for i in range(120): # a Marginal, o colar que alguém deixou cair
            t=i/119;x=-10+440*t;y=508+26*math.sin(t*5.2)+18*t;lu+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9" fill="#FFE2B0"/><circle cx="{x+1.6:.1f}" cy="{y+7:.1f}" r="1.5" fill="#FF6A55" opacity=".85"/>'
        o=f'<defs><linearGradient id="n" x2="0" y2="1"><stop stop-color="#070A18"/><stop offset=".62" stop-color="#161C40"/><stop offset="1" stop-color="#3A2B55"/></linearGradient><radialGradient id="h"><stop stop-color="{a}" stop-opacity=".75"/><stop offset=".25" stop-color="{a}" stop-opacity=".22"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient></defs><rect width="420" height="594" fill="url(#n)"/>'+lu+P(tr(L),c)+f'<circle cx="{q.x}" cy="{q.y}" r="120" fill="url(#h)"/>'+P(z,a)+poe(p,24,30,w=118)[0]+txt('Se você tá ouvindo,','jost-500-normal',7,396,38,c,al='d')+txt('já subiu.','jost-500-normal',7,396,51,c,al='d')+grao(.13)
    open(f'../vetor/cartaz-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 594" width="420mm" height="594mm">{o}</svg>');subprocess.run(['rsvg-convert','-w','1000',f'../vetor/cartaz-{n}.svg','-o',f'/tmp/c_{id}.png'],check=True)
for i in NO: cartaz(i)
