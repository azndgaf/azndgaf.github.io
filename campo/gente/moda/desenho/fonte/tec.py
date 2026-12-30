from lapis import curva,dd,fita
import numpy as np,subprocess
K=8.
V='#b3292a';FT='font-family="DejaVu Sans Condensed,Liberation Sans Narrow,Arial Narrow,sans-serif"'
class Vista:
    def __init__(s,ox,oy):s.x,s.y,s.o=ox,oy,[]
    def t(s,p):return np.array([[s.x+q[0]*K,s.y+q[1]*K] for q in p])
    def L(s,p,w=1.5,tr=None,fecha=False,fill='none',cor='#1b1a1c',reta=False,op=1):
        P=[tuple(a)+tuple(q[2:]) for a,q in zip(s.t(p),p)];c=np.array([q[:2] for q in P]) if reta else curva(P,fecha,8)
        s.o.append(f'<path d="{dd(c,fecha)}" fill="{fill}" stroke="{cor}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{tr}"' if tr else '')+(f' opacity="{op}"' if op<1 else '')+'/>')
    def E(s,p,**k):s.L(p,**k);s.L([(-q[0],)+tuple(q[1:]) for q in p],**k)
    def corpo(s,p,fill='#fff',w=3):s.L(list(p)+[(-q[0],)+tuple(q[1:]) for q in reversed(p)],w=w,fecha=True,fill=fill)
    def P(s,p,**k):s.L(p,w=1.1,tr='4 3',cor='#5a5458',**k)
    def PE(s,p,**k):s.P(p,**k);s.P([(-q[0],)+tuple(q[1:]) for q in p],**k)
    def bola(s,x,y,r=.55,fill='#fff'):a=s.t([(x,y)])[0];s.o.append(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r*K:.1f}" fill="{fill}" stroke="#1b1a1c" stroke-width="1.3"/>')
    def ziper(s,p):
        c=curva([tuple(a) for a in s.t(p)]);s.o.append(f'<path d="{dd(c,False)}" fill="none" stroke="#1b1a1c" stroke-width="7"/><path d="{dd(c,False)}" fill="none" stroke="#fff" stroke-width="4.4" stroke-dasharray="2.4 2"/>')
    def ribana(s,a,b,n):
        A,B=[ream(curva([tuple(q) for q in s.t(z)],False,20),200) for z in(a,b)]
        for t in np.linspace(0,1,n):i=int(t*(len(A)-1));j=int(t*(len(B)-1));s.o.append(f'<path d="M{A[i][0]:.1f} {A[i][1]:.1f}L{B[j][0]:.1f} {B[j][1]:.1f}" stroke="#3a3639" stroke-width="1"/>')
    def cota(s,a,b,txt,d=0,nx=None,lado=0,tam=17):
        """cota vermelha entre a e b; deslocada d cm na normal; linhas de chamada finas"""
        A,B=s.t([a,b]);u=(B-A)/np.hypot(*(B-A));n=np.array([-u[1],u[0]]);C,D=A+n*d*K,B+n*d*K
        for P0,P1 in((A,C),(B,D)):
            if d:s.o.append(f'<path d="M{P0[0]:.1f} {P0[1]:.1f}L{P1[0]:.1f} {P1[1]:.1f}" stroke="{V}" stroke-width=".8" opacity=".55"/>')
        s.o.append(f'<path d="M{C[0]:.1f} {C[1]:.1f}L{D[0]:.1f} {D[1]:.1f}" stroke="{V}" stroke-width="1.5"/>')
        for P0,q in((C,1),(D,-1)):
            e=P0+u*q*9;s.o.append(f'<path d="M{P0[0]:.1f} {P0[1]:.1f}L{(e+n*3.4)[0]:.1f} {(e+n*3.4)[1]:.1f}L{(e-n*3.4)[0]:.1f} {(e-n*3.4)[1]:.1f}Z" fill="{V}"/>')
        m=(C+D)/2;an=np.degrees(np.arctan2(u[1],u[0]))
        if an>90:an-=180
        if an<=-90:an+=180
        s.txt(m,txt,an,tam)
    def txt(s,m,t,an=0,tam=17,cor=V,anc='middle'):
        import re;t=re.sub(r'(\d)\.(\d)',r'\1,\2',t)
        s.o.append(f'<text x="{m[0]:.1f}" y="{m[1]-4:.1f}" transform="rotate({an:.1f} {m[0]:.1f} {m[1]:.1f})" {FT} font-size="{tam}" font-weight="700" fill="{cor}" text-anchor="{anc}" stroke="#fbf9f4" stroke-width="5" paint-order="stroke">{t}</text>')
    def nota(s,p,q,t,anc='start'):
        A,B=s.t([p,q]);s.o.append(f'<path d="M{A[0]:.1f} {A[1]:.1f}L{B[0]:.1f} {B[1]:.1f}" stroke="#1b1a1c" stroke-width="1"/><circle cx="{A[0]:.1f}" cy="{A[1]:.1f}" r="3" fill="#1b1a1c"/>');s.txt(B+[(6 if anc=='start' else -6),9],t,0,16,'#1b1a1c',anc)
    def nome(s,y,t):a=s.t([(0,y)])[0];s.txt(a,t,0,17,'#77706f')
def ream(c,n):
    c=np.asarray(c);s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];u=np.linspace(0,s[-1],n);return np.c_[np.interp(u,s,c[:,0]),np.interp(u,s,c[:,1])]
def rot(v,g):a=np.radians(g);return np.array([v[0]*np.cos(a)-v[1]*np.sin(a),v[0]*np.sin(a)+v[1]*np.cos(a)])
def manga(m,costas=False,ang=26):
    """manga dada no lado direito da folha; duas partes no cotovelo. devolve contorno e pontos uteis"""
    O=np.array([m['ombro']/2,m['caida']]);A=np.array([m['peito']/2,m['caida']+m['cava']])
    d1=rot(np.array([0,1.]),-ang);d2=rot(d1,m.get('curva',7));L=m['manga'];l1=L*.54;l2=L-l1
    n1=np.array([d1[1],-d1[0]]);n2=np.array([d2[1],-d2[0]])
    E=O+d1*l1;P=E+d2*l2;b=m['boca'];e=m.get('cot',m['biceps']*.86)
    Ei=E-n1*e;Pi=P-n2*b
    return dict(O=O,A=A,E=E,P=P,Ei=Ei,Pi=Pi,d2=d2,n2=n2,cont=[tuple(O)+(1,),tuple(O+d1*l1*.3+n1*.9),tuple(E+n1*.5),tuple(P)+(1,),tuple(Pi)+(1,),tuple(Ei),tuple(A)+(1,)],d1=d1,n1=n1)
def curta(m,ang=52):
    O=np.array([m['ombro']/2,m['caida']]);A=np.array([m['peito']/2,m['caida']+m['cava']]);d=rot(np.array([0,1.]),-ang);n=np.array([d[1],-d[0]]);P=O+d*m['manga'];Pi=P-n*m['boca'];return dict(O=O,A=A,P=P,Pi=Pi,cont=[tuple(O)+(1,),tuple(P)+(1,),tuple(Pi)+(1,),tuple(A)+(1,)],d2=d,n2=n)
def metade(m,costas):
    dc=m['dc'] if costas else m['df'];h=m['dec']/2;yb=m['comp']
    return [(0,dc),(h*.62,dc*(.80 if not costas else .85)),(h,0,1),(m['ombro']/2,m['caida'],1),(m['ombro']/2-m.get('cavado',1.6),m['caida']+m['cava']*.55),(m['peito']/2,m['caida']+m['cava'],1),(m['cint']/2,m['caida']+m['cava']+(yb-m['caida']-m['cava'])*.52),(m['barra']/2,yb-m.get('sobe',0),1),(0,yb+m.get('ponta',.6))]
def perfil(m,prof,manga_l=True,frente_cai=1.0,gola=None):
    """vista de lado: contorno do corpo visto de perfil, frente para a esquerda da folha"""
    c=m['caida'];ya=c+m['cava'];yb=m['comp'];p=prof
    return [(-3.2,.4,1),(-p*.40,ya*.45),(-p*.52,ya*.95),(-p*.47,ya+(yb-ya)*.5),(-p*.46*m.get('bl',1),yb+frente_cai,1),(p*.44*m.get('bl',1),yb,1),(p*.42,ya+(yb-ya)*.55),(p*.50,ya*.8),(p*.36,ya*.3),(3.4,-1.2,1)]
def manga_lado(m,ov=1.):
    """manga de perfil, cotovelo pre-curvado para a frente (esquerda)"""
    L=m['manga'];b=m['biceps'];w=m['boca'];y=m['caida'];cv=m.get('curva',7)/7
    return dict(cont=[(-1,y-1.2,1),(-b*.50,y+7),(-b*.50,y+m['cava']*.9),(-b*.50-.5*cv,y+L*.5),(-w*.62-6.5*cv,y+L-1.2,1),(w*.38-6.5*cv,y+L+1.0,1),(b*.36+.2*cv,y+L*.56),(b*.50,y+m['cava']*.8),(b*.48,y+7),(1.5,y-1.2)],yb=y+L,x0=-w*.62-6.5*cv,x1=w*.38-6.5*cv)
def cotas_cima(v,m,costas=False,mg=None):
    yb=m['comp'];pe=m['peito']/2;ya=m['caida']+m['cava']
    if not costas:
        v.cota((-pe,ya+1.2),(pe,ya+1.2),f"peito {m['peito']:g}");v.cota((-m['cint']/2,ya+(yb-ya)*.52),(m['cint']/2,ya+(yb-ya)*.52),f"cintura {m['cint']:g}") if m.get('mostra_c',1) else None
        v.cota((-m['barra']/2,yb),(m['barra']/2,yb),f"barra {m['barra']:g}",d=4)
        v.cota((-m['dec']/2,0),(m['dec']/2,0),f"decote {m['dec']:g}",d=-m.get('alto',4)-2)
    else:
        v.cota((-m['ombro']/2,m['caida']),(m['ombro']/2,m['caida']),f"ombro a ombro {m['ombro']:g}",d=-m.get('alto',4)-m['caida']-2)
        x=m['peito']/2;v.cota((m['dec']/2,0),(m['dec']/2,yb),f"comprimento {m['comp']:g}",d=m['dec']/2-1.5)
        if mg is not None:
            v.cota(tuple(mg['O']),tuple(mg['P']),f"manga {m['manga']:g}",d=-3)
            v.cota(tuple(mg['Pi']),tuple(mg['P']),f"boca {m['boca']:g}",d=3.4)
        if m['cava']:v.cota((-m['ombro']/2,m['caida']),(-m['ombro']/2,ya),f"cava {m['cava']:g}",d=-3 if 0 else 2.2)
# ------------------------------------------------ pecas de cima
def jaqueta_couro(ox,oy,m,passo):
    out=[]
    for i,vw in enumerate(('frente','costas','lado')):
        v=Vista(ox+passo[i],oy);cz='#f1efeb'
        if vw!='lado':
            c=vw=='costas';g=manga(m);mm=metade(m,c)
            if not c: # frente aberta: abas caem para fora, forro aparece
                v.corpo(metade(m,True),fill='#e2cfc9')
            for s in(1,-1):v.L([(s*q[0],)+tuple(q[1:]) for q in g['cont']],w=3,fecha=True,fill='#fff')
            if c:v.corpo(mm)
            else:
                yb=m['comp'];h=m['dec']/2
                P=[(h,0,1),(m['ombro']/2,m['caida'],1),(m['ombro']/2-1.6,m['caida']+m['cava']*.55),(m['peito']/2,m['caida']+m['cava'],1),(m['cint']/2,m['caida']+m['cava']+16),(m['barra']/2,yb,1),(7.5,yb+1.2,1),(5.2,yb*.62),(5.6,yb*.35),(6.6,9.5,1),(h*.98,4)]
                for s in(1,-1):v.L([(s*q[0],)+tuple(q[1:]) for q in P],w=3,fecha=True,fill='#fff')
                for s in(1,-1):v.ziper([(s*6.7,10),(s*5.7,yb*.35),(s*5.3,yb*.62),(s*7.4,yb)])
            for s in(1,-1):
                f=lambda L:[(s*q[0],q[1]) for q in L]
                E,Ei,P,Pi=g['E'],g['Ei'],g['P'],g['Pi'];n2,d2=g['n2'],g['d2']
                a=g['O']*.45+g['A']*.55
                v.L(f([a+[1.2,0],(E*.42+Ei*.58),(P*.45+Pi*.55)]),w=1.5)                    # costura da manga de duas partes
                q1,q2=P-d2*5,Pi-d2*5;v.L(f([q1,q2]),w=1.3);v.P(f([q1-d2*.6,q2-d2*.6]))
                if c:v.ziper(f([P-n2*2-d2*.3,P-n2*2-d2*11]));v.L(f([P-n2*2-d2*11,P-n2*4.4-d2*8,P-n2*4.4]),w=1.1)
                else:
                    for k in range(3):y0=E+d2*(-3+3*k);v.L(f([y0-g['n1']*.6,y0-g['n1']*m['biceps']*.55+d2*1.2]),w=1)
                if c:
                    v.L(f([(0,m['pala']),(12,m['pala']+.4),(m['ombro']/2-2.0,m['pala']-.6)]),w=1.6);v.P(f([(0,m['pala']+.8),(12,m['pala']+1.2),(m['ombro']/2-2.0,m['pala']+.2)]))
                    v.L(f([(14.5,m['pala']+.4),(13.2,34),(14.2,m['comp']-4.5)]),w=1.5);v.P(f([(15.2,m['pala']+.6),(13.9,34),(14.9,m['comp']-4.5)]))
                    v.L(f([(m['ombro']/2-2.6,m['pala']),(m['ombro']/2-4.6,m['pala']+9),(m['ombro']/2-4.8,m['caida']+m['cava']+3)]),w=1.2)
                    v.L(f([(m['barra']/2-7,m['comp']-4.6),(m['barra']/2-.2,m['comp']-4.4)]),w=1.3)
                    v.ribana(f([(m['barra']/2-7,m['comp']-4.6),(m['barra']/2-.2,m['comp']-4.4)]),f([(m['barra']/2-7,m['comp']-.2),(m['barra']/2-.2,m['comp']-.4)]),8)
                else:
                    v.L(f([(6.9,11.5),(14,12.4),(m['ombro']/2-1.9,11.4)]),w=1.6);v.P(f([(6.9,12.3),(14,13.2),(m['ombro']/2-1.9,12.2)]))
                    v.L(f([(15.8,12.4),(14.4,33),(16,m['comp']-4.5)]),w=1.5);v.P(f([(16.5,12.4),(15.1,33),(16.7,m['comp']-4.5)]))
                    v.ziper(f([(10.4,32),(13.4,45)]));v.L(f([(9.6,31.6),(9.4,32.6),(12.4,45.8),(14.4,45.4),(11.2,31.2),(9.6,31.6)]),w=1)
                v.L(f([(7.4 if not c else 0,m['comp']-4.6),(m['barra']/2-.3,m['comp']-4.8)]),w=1.4);v.P(f([(7.4 if not c else 0,m['comp']-.9),(m['barra']/2-.6,m['comp']-1)]))
            h=m['dec']/2
            if c:
                v.corpo([(0,-4.2),(h*.7,-3.9),(h+.2,-2.6,1),(h+.5,.2,1),(h*.6,1.6),(0,2.0)],w=2.6);v.PE([(0,-3.4),(h*.7,-3.1),(h-.4,-2.2)]);v.cota((0,-4.2),(0,2.0),'5',d=0,tam=15)
                v.nota((15,m['pala']+.6),(26,-6),'pala com fole de ação 2,5 cada lado')
                v.nota((13.4,32),(6,m['comp']+4.6),'recorte tira 2,5 por lado');v.nota((m['barra']/2-3,m['comp']-2),(4,m['comp']+8.4),'elástico só na lateral, 7')
                cotas_cima(v,m,True,g)
            else:
                for s in(1,-1):
                    v.L([(s*(h+.1),-2.6,1),(s*(h+4.6),-.2),(s*(h+5.4),4.6),(s*(h+2.6),9.6,1),(s*(6.5),11,1),(s*(h*.97),4)],w=2.6,fecha=True,fill='#fff');v.bola(s*(h+2.9),7.6)
                    v.P([(s*(h+.8),-1.6),(s*(h+4.0),.4),(s*(h+4.6),4.6),(s*(h+2.2),8.7)])
                v.L([(-h,-2.6),(0,-4.0),(h,-2.6)],w=2.4);v.L([(-h,-2.6),(0,.8),(h,-2.6)],w=1.3)
                cotas_cima(v,m,False);v.nota((17,45),(27,67),'zíper de bolso 13, inclinado 13°');v.nota((h+2.9,7.6),(26,-6),'gola de tira 4,5, botão de pressão')
        else:
            pr=perfil(m,m['prof'],frente_cai=1.4);v.L(pr,w=3,fecha=True,fill='#fff')
            v.L([(1.4,2),(1.0,30),(.6,m['comp']-4.5)],w=1.2);v.L([(-m['prof']*.46,m['comp']-3.6),(m['prof']*.43,m['comp']-4.6)],w=1.4)
            v.L([(-3.4,.6,1),(-7.4,1.6),(-8.6,4.2,1),(-5.2,5.4,1),(-1,2.4),(3.6,-.4,1),(3.8,-4.6,1),(0,-3.4)],w=2.6,fecha=True,fill='#fff')
            q=manga_lado(m);v.L(q['cont'],w=3,fecha=True,fill='#fff');y=q['yb'];v.L([(1.0,m['caida']+2),(2.2,m['caida']+m['manga']*.5),(q['x1']-2.5,y-.4)],w=1.5)
            v.ziper([(q['x1']-1.6,y),(q['x1']+1.4,y-11)]);v.L([(q['x0']+.5,y-5.8),(q['x1']+.6,y-4.4)],w=1.3)
            for k in range(3):v.L([(-m['biceps']*.46,m['caida']+28+3*k),(0,m['caida']+30+2.4*k)],w=1)
            v.cota((-m['biceps']/2,m['caida']+17),(m['biceps']/2,m['caida']+17),f"bíceps {m['biceps']:g}",tam=15);v.cota((-m['prof']*.46,m['comp']+1.4),(m['prof']*.44,m['comp']+1.4),f"perfil {m['prof']*.9:.0f}",d=12)
            v.nota((3.2,40),(15,30),'cotovelo já dobrado');v.nota((m['prof']*.36,15),(15,12),'ombro com quina')
        v.nome(m['comp']+(12 if vw!='lado' else 19),vw);out+=v.o
    return out
def malha_cima(ox,oy,m,passo,tipo):
    """camiseta, moletom, agasalho e jaqueta jeans: mesma base, acabamento por tipo"""
    out=[]
    for i,vw in enumerate(('frente','costas','lado')):
        v=Vista(ox+passo[i],oy);c=vw=='costas';h=m['dec']/2;yb=m['comp']
        if vw!='lado':
            g=curta(m) if m.get('curta') else manga(m);f=None
            if tipo in('moletom','capuz') and 1:
                pass
            for s in(1,-1):v.L([(s*q[0],)+tuple(q[1:]) for q in g['cont']],w=3,fecha=True,fill='#fff')
            v.corpo(metade(m,c))
            for s in(1,-1):
                f=lambda L:[(s*q[0],q[1])+tuple(q[2:]) for q in L];P,Pi,d2,n2=g['P'],g['Pi'],g['d2'],g['n2']
                if tipo=='camiseta':
                    v.P(f([P-d2*2,Pi-d2*2+n2*.6]))
                elif tipo in('moletom','agasalho','fino'):
                    r=m['punho'];pb=m['boca_r'];a,b=P-d2*r,Pi-d2*r;md=(P+Pi)/2;A1,B1=md+n2*pb/2,md-n2*pb/2
                    v.L(f([tuple(a)+(1,),tuple(A1)+(1,),tuple(B1)+(1,),tuple(b)+(1,)]),w=2.4,fecha=True,fill='#fff');v.ribana(f([a,b]),f([A1,B1]),10)
                    if tipo=='agasalho':
                        O,E=g['O'],g['E'];v.L(f([O+[0,0]+g['n1']*0,E,P-d2*r-n2*.4]),w=.1)
                        for t in np.linspace(.03,.93,15):
                            q=O+(E-O)*min(1,t/.54) if t<.54 else E+(P-d2*r-E)*((t-.54)/.46);n=g['n1'] if t<.54 else n2;d=g['d1'] if t<.54 else d2
                            v.L(f([tuple(q-n*.6),tuple(q-n*1.5),tuple(q-n*1.5+d*.7),tuple(q-n*2.3+d*.7),tuple(q-n*2.3+d*1.4),tuple(q-n*3.1+d*1.4),tuple(q-n*3.1+d*2.1),tuple(q-n*.6+d*2.1)]),w=.8,fecha=True,fill=V,reta=True)
                        v.L(f([O-g['n1']*3.7,E-g['n1']*3.7,P-d2*r-n2*3.4]),w=1.2)
                elif tipo=='jeans':
                    q1,q2=P-d2*5.5,Pi-d2*5.5;v.L(f([q1,q2]),w=1.6);v.P(f([q1-d2*.7,q2-d2*.7]));v.P(f([P-d2*.7,Pi-d2*.7]))
                    if c:v.bola(*(np.array(f([Pi-d2*2.7+n2*2])[0])))
                    v.L(f([g['O']*.4+g['A']*.6,g['Ei']+g['n1']*4,Pi+n2*4]),w=1.3)
            if tipo in('moletom','agasalho','fino'):
                r=m['rib'];w1=m['barra']/2;w2=m['barra_r']/2;v.L([(-w1,yb-r,1),(0,yb-r+.6),(w1,yb-r,1),(w2,yb,1),(0,yb+.6),(-w2,yb,1)],w=2.6,fecha=True,fill='#fff');v.ribana([(-w1,yb-r),(0,yb-r+.6),(w1,yb-r)],[(-w2,yb),(0,yb+.6),(w2,yb)],44)
            if tipo in('camiseta','fino'):
                dc=m['dc'] if c else m['df'];v.L([(-h,0),(-h*.62,dc*.8+.1),(0,dc),(h*.62,dc*.8+.1),(h,0)],w=2.2);v.L([(-h-1.5,.4),(-h*.72,dc*.8+1.6),(0,dc+1.8),(h*.72,dc*.8+1.6),(h+1.5,.4)],w=1.4)
                if not c:v.L([(-h,0),(0,m['dc']),(h,0)],w=1.4)
                if tipo=='camiseta':v.P([(-m['barra']/2+.4,yb-2),(0,yb-1.4),(m['barra']/2-.4,yb-2)])
                None if c or tipo=='fino' else v.nota((h*.9,m['df']*.85+1),(m['peito']/2+4,-2),'gola 1,6 já lasseada')
            if tipo=='moletom':
                if c:
                    v.corpo([(0,-1),(8,-2.2),(h+3.4,1),(h+3.6,8),(12,17),(6,24),(0,m['capuz_c']-8)],w=2.6);v.L([(0,-1),(0,m['capuz_c']-8)],w=1.6);v.PE([(.7,-.6),(.7,m['capuz_c']-8.6)]);v.cota((-h-3.6,7),(h+3.6,7),f"capuz largo {2*(h+3.6):.0f}")
                else:
                    v.L([(-h,0),(0,m['dc']),(h,0)],w=1.3)
                    for s in(1,-1):v.L([(s*h*.55,-3.2,1),(s*(h+2),-3.6),(s*(h+4.2),1.5),(s*(h+1.6),8),(s*1.2 if s>0 else .4,m['df']+4.2,1),(s*(h*.66),6)],w=2.6,fecha=True,fill='#fff');v.P([(s*h*.8,-2),(s*h*.9,5),(s*2.4,m['df']+1.6)])
                    v.L([(-h*.55,-3.2),(0,-4),(h*.55,-3.2)],w=2.4)
                    for s in(1,-1):v.bola(s*4.4,10,.45);v.L([(s*4.4,10.6),(s*4.9,18),(s*4.5,27)],w=2.6);v.L([(s*4.5,27),(s*4.5,29.4)],w=4.6)
                    y0=yb-m['rib'];b=m['bolso'];v.L([(-b[0]/2,y0-b[2],1),(b[0]/2,y0-b[2],1),(b[1]/2,y0-b[2]*.42,1),(b[1]/2,y0,1),(-b[1]/2,y0,1),(-b[1]/2,y0-b[2]*.42,1)],w=2,fecha=True);v.P([(-b[0]/2+.4,y0-b[2]+1),(b[0]/2-.4,y0-b[2]+1)]);v.PE([(b[0]/2-1,y0-b[2]+.6),(b[1]/2-1,y0-b[2]*.42)]);v.cota((-b[1]/2,y0-1.6),(b[1]/2,y0-1.6),f"canguru {b[1]:g}",tam=15);v.cota((0,y0-b[2]),(0,y0),f"{b[2]:g}",tam=15)
                    v.nota((m['barra_r']/2-1,yb-2),(m['barra']/2+6,yb+3),f"ribana {m['rib']:g}")
            if tipo=='agasalho':
                if c:v.corpo([(0,-7.6),(h*.8,-7.2),(h+.2,-5.6,1),(h+.4,.2,1),(0,1.6)],w=2.6);v.E([(0,-6),(h*.7,-5.7),(h-.2,-4.6)],w=1.3);v.cota((0,-7.6),(0,1.6),f"gola {m['alto']:g}",tam=15)
                else:
                    zp=17
                    for s in(1,-1):v.L([(s*(h*.98),-5.6,1),(s*(h+3.4),-2.4),(s*(h+3.8),2,1),(s*h*.8,9),(0,zp,1),(s*h*.55,8),(s*h*.9,0)],w=2.6,fecha=True,fill='#fff');v.L([(s*(h+2),-1.6),(s*(h*.8),6.4),(s*1.6,zp-2.6)],w=2.6,cor=V)
                    v.L([(-h*.98,-5.6),(0,-7),(h*.98,-5.6)],w=2.4);v.ziper([(0,zp),(0,yb)]);v.L([(0,zp),(0,zp+3.6)],w=5,cor=V);v.E([(4.5,14),(m['ombro']/2-1.2,13)],w=3.6,cor='#d9cfb8')
                    for s in(1,-1):v.L([(s*13,yb-15),(s*16.5,yb-6)],w=2.2);v.P([(s*12.2,yb-14.6),(s*15.6,yb-5.8)])
                    v.nota((14,13.4),(m['peito']/2+7,4),'vivo 0,9 cru no peito');v.nota((m['barra_r']/2-1,yb-2),(m['barra']/2+6,yb+3),f"ribana {m['rib']:g}")
            if tipo=='jeans':
                pf=m['pala']
                if c:
                    v.L([(-m['ombro']/2+1.8,pf),(0,pf+2.2),(m['ombro']/2-1.8,pf)],w=1.7);v.P([(-m['ombro']/2+1.8,pf+.9),(0,pf+3.1),(m['ombro']/2-1.8,pf+.9)])
                    v.E([(10.5,pf+1.6),(8.6,yb-5)],w=1.5);v.PE([(11.3,pf+1.6),(9.4,yb-5)]);v.nota((9.8,34),(3,yb+4.6),'recorte de 21 para 17');v.nota((m['barra']/2-3,yb-2.4),(3,yb+8.4),'lingueta com 2 botões')
                    v.E([(m['barra']/2-1,yb-3.6),(m['barra']/2-9,yb-3.6),(m['barra']/2-10,yb-2.6),(m['barra']/2-9,yb-1.6),(m['barra']/2-1,yb-1.6)],w=1.3);[v.bola(s*(m['barra']/2-7.6),yb-2.6,.5) for s in(1,-1)]
                    v.corpo([(0,-4.4),(h*.8,-4),(h+1,-2,1),(h+2.2,1.6,1),(h*.5,1.4),(0,1.6)],w=2.6);v.PE([(0,-3.5),(h*.8,-3.1),(h+.4,-1.4)])
                else:
                    v.L([(-1.6,m['df'],1),(-1.6,yb,1)],w=1.5);v.L([(1.6,m['df'],1),(1.6,yb,1)],w=1.5);[v.bola(0,y,.6,'#e9dcc8') for y in np.linspace(m['df']+1.8,yb-2.6,6)]
                    for s in(1,-1):
                        v.L([(s*1.6,pf),(s*(m['ombro']/2-2),pf-.6)],w=1.7);v.P([(s*1.6,pf+.9),(s*(m['ombro']/2-2),pf+.3)])
                        v.L([(s*7.4,pf,1),(s*7.6,pf+5.2,1),(s*13.4,pf+7.2),(s*19.4,pf+5,1),(s*19.4,pf-.2,1)],w=1.7);v.bola(s*13.4,pf+5.3,.55,'#e9dcc8')
                        v.L([(s*8.4,pf+5.6),(s*5.4,yb-5)],w=1.5);v.P([(s*9.2,pf+5.8),(s*6.2,yb-5)]);v.L([(s*18.4,pf+5.8),(s*15,yb-5)],w=1.5);v.P([(s*17.6,pf+6),(s*14.2,yb-5)]);v.L([(s*17.4,yb-20),(s*21.4,yb-9)],w=1.6)
                        v.L([(s*(h*.7),-2.6,1),(s*(h+3.4),-1.4),(s*(h+6.4),7.4,1),(s*3.8,m['df']+.8,1),(s*h*.8,3)],w=2.6,fecha=True,fill='#fff');v.P([(s*(h+2.6),-.6),(s*(h+5.2),6.7),(s*4.4,m['df']-.2)])
                    v.L([(-h*.7,-2.6),(0,-3.4),(h*.7,-2.6)],w=2.4)
                    v.nota((13.4,pf+6),(m['peito']/2+7,4),'lapela 12 x 7')
                v.L([(-m['barra']/2+.2,yb-4.6),(0,yb-4),(m['barra']/2-.2,yb-4.6)],w=1.7);v.P([(-m['barra']/2+.2,yb-5.4),(0,yb-4.8),(m['barra']/2-.2,yb-5.4)])
            cotas_cima(v,m,c,g)
        else:
            v.L(perfil(m,m['prof'],frente_cai=.8),w=3,fecha=True,fill='#fff')
            if tipo in('moletom','agasalho','jeans'):r=m.get('rib',4.6);v.L([(-m['prof']*.47,yb-r+.6),(m['prof']*.44,yb-r)],w=1.6)
            if tipo in('moletom','agasalho','fino'):v.ribana([(-m['prof']*.47,yb-r+.6),(m['prof']*.44,yb-r)],[(-m['prof']*.45,yb+.6),(m['prof']*.43,yb)],20)
            if tipo=='camiseta':v.L([(-3.2,.4),(-5.4,m['df']*.6)],w=1.4);v.P([(-m['prof']*.45,yb-1.2),(m['prof']*.43,yb-2)]);y=m['caida'];b=m['boca'];v.L([(-1,y-1.2,1),(-b*.52,y+8),(-b*.6,y+m['manga'],1),(b*.4,y+m['manga']+1,1),(b*.48,y+8),(1.4,y-1.2)],w=3,fecha=True,fill='#fff');v.P([(-b*.6,y+m['manga']-2),(b*.41,y+m['manga']-1)])
            else:
                q=manga_lado(m);v.L(q['cont'],w=3,fecha=True,fill='#fff');y=q['yb']
                if tipo=='jeans':v.L([(q['x0']+.4,y-6.4),(q['x1']+.7,y-5)],w=1.6);v.L([(1,m['caida']+2),(2.4,m['caida']+m['manga']*.5),(q['x1']-3,y-.4)],w=1.3);v.L([(-3.4,.6,1),(-8,3),(-9,8,1),(-4.6,6),(3.6,.4,1),(3.6,-4,1),(0,-3)],w=2.6,fecha=True,fill='#fff')
                else:
                    r=m['punho'];v.L([(q['x0']+.6,y-r-1.2),(q['x1']+.8,y-r+.6)],w=1.6);v.ribana([(q['x0']+.6,y-r-1.2),(q['x1']+.8,y-r+.6)],[(q['x0'],y-1.2),(q['x1'],y+1)],9)
                if tipo=='moletom':v.L([(-4.4,3.4,1),(-9.4,6),(-8.6,1),(-3.6,-3.4),(4,-5),(10.4,-1),(12,6),(9.4,12),(5,8),(1,5)],w=2.6,fecha=True,fill='#fff');v.L([(-3.6,-3),(4.5,-2),(8.6,4),(8.8,11)],w=1.3);v.nota((11,4),(17,-3),f"capuz {m['capuz'][0]}x{m['capuz'][1]}")
                if tipo=='agasalho':
                    v.L([(-3.6,.4,1),(-6.8,-3.4),(-5.6,-6.4,1),(0,-7.4),(3.4,-7.8,1),(3.8,-.4,1),(0,1.2)],w=2.6,fecha=True,fill='#fff')
                    y0=m['caida']
                    for t in np.linspace(.02,.86,14):
                        yy=y0+t*(m['manga']);x=0-6.2*max(0,t-.45)**1.3*1.9
                        v.L([(x-1.4,yy),(x-.5,yy),(x-.5,yy+.7),(x+.4,yy+.7),(x+.4,yy+1.4),(x+1.3,yy+1.4),(x+1.3,yy+2.1),(x-1.4,yy+2.1)],w=.8,fecha=True,fill=V,reta=True)
                    v.nota((1,18),(13,12),'fita 3 do escadão')
            v.cota((-m['prof']*.46,yb+1),(m['prof']*.44,yb+1),f"perfil {m['prof']*.9:.0f}",d=(6 if m.get('curta') else max(8,m['caida']+m['manga']-yb+5)))
        v.nome(yb+(11 if vw!='lado' or m.get('curta') else max(14,m['caida']+m['manga']-yb+11)),vw);out+=v.o
    return out
def regata(ox,oy,m,passo,tipo='regata'):
    out=[]
    for i,vw in enumerate(('frente','costas','lado')):
        v=Vista(ox+passo[i],oy);yb=m['comp'];a=m['alca'];h=m['dec']/2;c=vw=='costas';d=m['dc'] if c else m['df'];ya=m['cava'];p=m['peito']/2
        if vw!='lado':
            H=[(0,d),(h*.55,d*.86),(h*.92,d*.4),(h,0,1),(h+a,.8,1),(h+a*.8,ya*.5),(h+a+1.2,ya*.82),(p,ya,1),(m['cint']/2,ya+(yb-ya)*.5),(m['barra']/2,yb,1),(0,yb+.7)]
            v.corpo(H);v.PE([(0,d+1),(h*.6,d*.87+.9),(h+.6,d*.4),(h+.9,.4)]);v.PE([(h+a-.8,1),(h+a*.6,ya*.5),(h+a+.6,ya*.86),(p-.3,ya+1)])
            for t in np.linspace(-.95,.95,41):
                x=t*p;y0=(d+1.6 if abs(x)<h*.55 else (d*.6 if abs(x)<h*.95 else 2.2 if abs(x)<h+a-1.2 else ya*.75+3)) ;v.L([(x,y0),(t*m['cint']/2,ya+(yb-ya)*.5),(t*m['barra']/2,yb)],w=.7,op=.4)
            if not c:v.cota((-p,ya+1.5),(p,ya+1.5),f"peito {m['peito']:g} sem esticar");v.cota((-m['barra']/2,yb),(m['barra']/2,yb),f"barra {m['barra']:g}",d=4);v.cota((h,0),(h+a,.8),f"alça {a:g}",d=-3);v.cota((0,0),(0,d),f"decote {d:g}",tam=15)
            else:v.cota((h+a,.8),(h+a,yb),f"comprimento {yb:g}",d=-(p-h-a+4));v.cota((-h-a,.8),(-h-a,ya),f"cava {ya:g}",d=4 if 0 else 5);v.cota((-h,0),(h,0),f"decote {m['dec']:g}",d=-3)
        else:
            q=m['prof'];v.L([(-1.2,.6,1),(-q*.44,ya*.55),(-q*.5,ya*.95),(-q*.44,ya+(yb-ya)*.5),(-q*.46,yb+.8,1),(q*.42,yb,1),(q*.36,ya+(yb-ya)*.5),(q*.46,ya*.9),(q*.34,ya*.4),(1.6,.2,1)],w=3,fecha=True,fill='#fff');v.L([(-1.2,1),(-3.2,ya*.5),(-2.6,ya*.9),(0,ya),(2.6,ya*.86),(2.6,ya*.4),(1.4,1)],w=2.2,fill='#ece8e0');v.L([(0,ya),(.2,yb)],w=1.3);v.cota((-q*.46,yb+.8),(q*.42,yb+.8),f"perfil {q*.88:.0f}",d=5)
        v.nome(yb+12,vw);out+=v.o
    return out
# ------------------------------------------------ pecas de baixo
def calca(ox,oy,m,passo,tipo='jeans'):
    """m: cos,quadril,gf,gc,coxa,joelho,boca,entre (cm, larguras planas)"""
    out=[]
    for i,vw in enumerate(('frente','costas','lado')):
        v=Vista(ox+passo[i],oy);c=vw=='costas';g=(m['gc']-3.5 if c else m['gf']);w=m['cos']/2;q=m['quadril']/2;L=m['gf']+m['entre'];yc=m['gf'];ab=m.get('abre',5);bh=m['cosa']
        yj=yc+m['entre']*(.46 if m['entre']>50 else .9);lg=lambda y:np.interp(y,[yc+8,yj,L],[m['coxa'],m['joelho'],m['boca']]) if m['entre']>50 else np.interp(y,[yc+8,L],[m['coxa'],m['boca']]);cx=lambda y:(lambda a,b:a+(max(a,b)-a)*np.clip((y-yc-8)/max(yj-yc-8,1),0,1))(ab*(y-yc)/m['entre']+q-m['coxa']/2+.2,lg(y)/2+.5+3.2*max(0,(y-yc-8))/m['entre'])
        if vw!='lado':
            yt=-(1.6 if c else 0)
            P=[(0,yt+(.0 if c else 1.2),1),(w,yt*.3,1),(w+(q-w)*.75,yc*.42),(q,yc*.74),(cx(yc+8)+m['coxa']/2,yc+8)]
            if m['entre']>50:P+=[(cx(yj)+m['joelho']/2,yj)]
            P+=[(cx(L)+m['boca']/2,L,1),(cx(L)-m['boca']/2,L,1)]
            if m['entre']>50:P+=[(cx(yj)-m['joelho']/2,yj)]
            P+=[(max(.8,cx(yc+8)-m['coxa']/2),yc+8),(0,yc,1)]
            for s in(1,-1):v.L([(s*a[0],)+tuple(a[1:]) for a in P],w=3,fecha=True,fill='#fff')
            v.L([(-w,yt*.3+bh),(0,yt+bh+(1.2 if not c else .2)),(w,yt*.3+bh)],w=1.7)
            f=lambda LL,**k:v.E(LL,**k)
            if tipo in('jeans','bermuda','cargo','alfaiate'):
                for x in(w*.28,w*.72):v.E([(x-.6,yt*.6-.3,1),(x+.6,yt*.6-.3,1),(x+.6,yt*.6+bh+1.2,1),(x-.6,yt*.6+bh+1.2,1)],w=1.3,fecha=True,fill='#fff')
            if tipo!='alfaiate' and tipo!='agasalho':
                v.PE([(cx(L)-m['boca']/2+.3,L-1.6),(cx(L)+m['boca']/2-.3,L-1.6)])
            if not c:
                if tipo!='agasalho':v.L([(0,bh+1),(0,yc)],w=1.6);v.L([(3.6,bh+1.1),(3.4,yc*.52),(.2,yc*.72)],w=1.2) ;v.P([(3.0,bh+1.1),(2.8,yc*.5),(.2,yc*.68)])
                else:v.L([(0,bh+1),(0,yc)],w=1.6)
                if tipo in('jeans','bermuda'):f([(w*.52,bh+.9),(w*.62,bh+6.2),(w*1.02+.6,bh+8)],w=1.6);v.PE([(w*.46,bh+.9),(w*.56,bh+7),(w*1.02+.7,bh+8.9)])
                if tipo in('cargo','alfaiate','agasalho'):f([(w*.62,bh+.8),(q*.93,yc*.62)],w=1.6);v.PE([(w*.56,bh+.9),(q*.87,yc*.66)])
                if tipo=='alfaiate':
                    for x,l in((w*.42,14),(w*.62,9)):f([(x,bh+.8),(x+.6,bh+l)],w=1.5)
                    f([(w*.42+.6,bh+14),(cx(yj)-1,yj),(cx(L),L)],w=.8,tr='14 5')
                v.bola(0,bh*.5+1,.6,'#e9dcc8') if tipo!='agasalho' else None
            else:
                v.L([(0,yt+bh),(0,yc)],w=1.6)
                if tipo in('jeans','bermuda','cargo'):
                    v.L([(-w-.7,bh+5),(0,bh+8),(w+.7,bh+5)],w=1.6);v.P([(-w-.8,bh+5.8),(0,bh+8.8),(w+.8,bh+5.8)])
                    f([(3.6,bh+11,1),(17.4,bh+9.6,1),(17.8,bh+21,1),(11,bh+25.4,1),(4.4,bh+22.4,1)],w=1.7,fecha=True);v.PE([(3.6,bh+12.4),(17.4,bh+11)])
                elif tipo=='alfaiate':f([(w*.35,bh+7.5),(w*.92,bh+7)],w=2.4);f([(w*.62,bh+.6),(w*.62,bh+7)],w=1.2)
                elif tipo=='agasalho':f([(w*.3,bh+7),(w*.85,bh+6.6)],w=2.2)
            if tipo=='cargo':
                y0=yc+m['bolso_y'];x1=q+1.5;f([(x1-4.2,y0,1),(x1+2.6,y0+.4,1),(x1+3.6,y0+3),(x1+3.4,y0+20),(x1+1.4,y0+21.5,1),(x1-3.8,y0+21,1)],w=2.2,fecha=True,fill='#fff');f([(x1-4.2,y0+6),(x1+3.4,y0+6.4)],w=1.6)
            if tipo=='agasalho':
                v.ribana([(-w,.2),(0,1.4),(w,.2)] if not c else [(-w,0),(0,-1.4),(w,0)],[(-w,bh),(0,bh+1),(w,bh)] if not c else [(-w,bh),(0,bh-1.2),(w,bh)],40)
                if not c:v.E([(1.4,bh*.6),(2.6,bh+8),(2.0,bh+15)],w=2.6)
                X=lambda y:np.interp(y,[bh,yc*.74,yc+8,yj,L],[w+.4,q,cx(yc+8)+m['coxa']/2,cx(yj)+m['joelho']/2,cx(L)+m['boca']/2])
                yy=bh+1
                while yy<L-3:
                    for s in(1,-1):v.L([(s*(X(yy)-.4),yy),(s*(X(yy)-1.2),yy),(s*(X(yy)-1.2),yy+.75),(s*(X(yy+1)-2.0),yy+.75),(s*(X(yy+1)-2.0),yy+1.5),(s*(X(yy+2)-2.8),yy+1.5),(s*(X(yy+2)-2.8),yy+2.2),(s*(X(yy+2)-.4),yy+2.2)],w=.8,fecha=True,fill=V,reta=True)
                    yy+=5.2
                f([(X(t)-3.3,t) for t in np.linspace(bh,L,14)],w=1.1)
            if not c:
                v.cota((-w,0),(w,0),f"cós {m['cos']:g}",d=-3);v.cota((-q,yc*.74),(q,yc*.74),f"quadril {m['quadril']:g}")
                y=yc+8;v.cota((max(.8,cx(y)-m['coxa']/2),y),(cx(y)+m['coxa']/2,y),f"coxa {m['coxa']:g} com gancho",tam=15)
                if m['entre']>50:v.cota((cx(yj)-m['joelho']/2,yj),(cx(yj)+m['joelho']/2,yj),f"joelho {m['joelho']:g}",tam=15)
                v.cota((cx(L)-m['boca']/2,L),(cx(L)+m['boca']/2,L),f"boca {m['boca']:g}",d=4);v.cota((0,yc),(0,L),f"entreperna {m['entre']:g}",d=0);v.cota((0,0),(0,yc),f"gancho {m['gf']:g}",d=-0 if 0 else q+6)
            else:v.cota((w,0),(w+.01,L),f"lateral {L:g}",d=-(cx(L)+m['boca']/2-w+4));v.cota((0,yt),(0,yc),f"gancho {m['gc']:g}",d=q+6)
        else:
            pr=m['prof'];jb=m['joelho'];b=m['boca'];pk=m.get('quebra',0)
            F=[(-pr*.40,1.4,1),(-pr*.47,yc*.5),(-pr*.44,yc)]+([(-jb*.52,yj),(-b*.56-1,L-9),(-b*.60-1.2,L-(2.4 if pk else 0),1)] if m['entre']>50 else [(-b*.52,L,1)])
            B=([(b*.40-1.2,L+.4,1),(b*.38,L-10),(jb*.44,yj+2)] if m['entre']>50 else [(b*.46,L+.3,1)])+[(pr*.40,yc+4),(pr*.56,yc*.72),(pr*.50,yc*.4),(pr*.40,-1.4,1)]
            v.L(F+B,w=3,fecha=True,fill='#fff');v.L([(-pr*.41,1.4+bh),(pr*.42,bh-1.2)],w=1.7)
            if tipo!='agasalho':v.L([(0,bh),(.6,yc*.6),(0,yj),(-1.4,L-.6)],w=1.5);v.P([(.8,bh),(1.4,yc*.6),(.8,yj),(-.6,L-.6)])
            else:
                v.ribana([(-pr*.40,1.4),(pr*.40,-1.4)],[(-pr*.41,1.4+bh),(pr*.42,bh-1.2)],16);yy=bh+1
                while yy<L-3:x=np.interp(yy,[0,yj,L],[0,0,-1.4]);v.L([(x-1.4,yy),(x-.5,yy),(x-.5,yy+.75),(x+.4,yy+.75),(x+.4,yy+1.5),(x+1.3,yy+1.5),(x+1.3,yy+2.2),(x-1.4,yy+2.2)],w=.8,fecha=True,fill=V,reta=True);yy+=5.2
                v.E([(1.8,bh),(1.8,yj)],w=1.1)
            if tipo=='cargo':y0=yc+m['bolso_y'];v.L([(-9.5,y0,1),(9.5,y0,1),(9.8,y0+21,1),(-9.8,y0+21,1)],w=2.2,fecha=True,fill='#fff');v.L([(-9.9,y0-.4,1),(9.9,y0-.4,1),(9.6,y0+6,1),(-9.6,y0+6,1)],w=2,fecha=True,fill='#fff');[v.bola(x,y0+4.4,.55) for x in(-6.5,6.5)];v.L([(0,y0+6),(0,y0+21)],w=1.1);v.cota((-9.8,y0+21),(9.8,y0+21),'19,5',d=2.6,tam=15);v.cota((9.8,y0),(9.8,y0+21),'21, fole 3',d=-3,tam=15)
            if tipo in('jeans','bermuda'):v.L([(-pr*.44,bh+8),(-1,bh+6.8),(.2,bh)],w=1.6);v.L([(.8,bh+4.6),(pr*.5,bh+7)],w=1.6)
            if pk:
                for k,y in enumerate((L-13,L-8.5,L-4.6)):v.L([(-b*.52-1,y),(-b*.1,y+1.6),(b*.2,y+.6)] if k%2 else [(b*.36,y),(0,y+1.8),(-b*.34,y+.8)],w=1.2)
                v.nota((-b*.5,L-6),(-b*.5-14,L-14),f"quebra {pk:g}",'end')
            v.cota((-pr*.47,yc*.55),(pr*.54,yc*.55),f"{pr:g}",tam=15)
        v.nome(L+11,vw);out+=v.o
    return out
def vestido(ox,oy,m,passo):
    out=[]
    for i,vw in enumerate(('frente','costas','lado')):
        v=Vista(ox+passo[i],oy);c=vw=='costas';al=m['alca'];b=m['busto']/2;w=m['cint']/2;q=m['quadril']/2;L=m['comp'];r=m['barra']/2;yb=al+7;yw=al+24;yq=al+44
        if vw!='lado':
            H=[(0,al+(5.5 if not c else 9)),(b*.4,al+(4.4 if not c else 8.2)),(b*.62,al,1),(b*.86,al+4.5),(b,yb+3,1),(w,yw),(q,yq),(q+(r-q)*.42,yq+(L-yq)*.5),(r,L-2.6,1),(r*.66,L-.2),(r*.33,L-1),(0,L)]
            v.corpo(H);v.E([(b*.62,al),(b*.60,al*.5),(b*.56,0)],w=2.6);v.E([(b*.62-.8,al+.4),(b*.60-.8,al*.5),(b*.56-.8,0)],w=1.2)
            v.PE([(r-.4,L-3.6),(r*.66,L-1.2),(r*.33,L-2),(0,L-1)])
            if not c:
                for d in(2,4.4,7):v.L([(-b*.55+d*.3,al+.8+d*.2),(0,al+5.5+d),(b*.55-d*.3,al+.8+d*.2)],w=1)
                v.L([(-r*.38,L-.8),(-r*.24,L-m['fenda']*.5),(-r*.20,L-m['fenda'])],w=2.4);v.cota((-r*.20,L-m['fenda']),(-r*.38,L-.8),f"fenda {m['fenda']:g}",d=-3)
                v.cota((-b,yb+3),(b,yb+3),f"busto {m['busto']:g}");v.cota((-w,yw),(w,yw),f"cintura {m['cint']:g}");v.cota((-q,yq),(q,yq),f"quadril {m['quadril']:g}");v.cota((-r,L),(r,L),f"barra {m['barra']:g}",d=4)
                a=v.t([(q*.30,yq+14)])[0];v.o.append(f'<path d="M{a[0]-26:.0f} {a[1]+26:.0f}L{a[0]+26:.0f} {a[1]-26:.0f}m-12 1l12 -1l-1 12" fill="none" stroke="#1b1a1c" stroke-width="1.6"/>');v.txt(a+[14,34],'fio a 45°: corte no viés',0,15,'#1b1a1c')
            else:
                v.cota((b*.56,0),(b*.56,L),f"comprimento {L:g}",d=-(r-b*.56+4));v.cota((-b*.56,0),(-b*.62,al),f"alça {al:g} regulável",d=6);[v.bola(s*b*.6,al*.45,.6) for s in(1,-1)];v.L([(0,al+9),(0,yq+6)],w=1.3);v.nota((0,yq),(-r-2,yq+8),'zíper invisível 32','end')
        else:
            p=m['prof'];v.L([(-p*.46,al+1,1),(-p*.60,yb+2),(-p*.44,yw),(-p*.52,yq),(-p*.86,L-2,1),(p*.96,L,1),(p*.66,yq+20),(p*.62,yq-2),(p*.36,yw-2),(p*.44,yb,1),(0,yb+3.4)],w=3,fecha=True,fill='#fff');v.L([(-p*.46,al+1),(-p*.2,3),(0,0),(p*.24,3),(p*.38,al+8)],w=2.4);v.L([(0,yb+3.4),(0,yw),(.6,yq),(0,L-.4)],w=1.4)
            for a0,b0 in((-.3,-.5),(.3,.55)):v.L([(p*a0*.8,yq+8),(p*b0,L-2)],w=1)
            v.cota((-p*.86,L),(p*.96,L),f"{p*1.82:.0f}",d=5)
        v.nome(L+12,vw);out+=v.o
    return out
def calcado(ox,oy,passo,tipo,c=30):
    out=[]
    for i,vw in enumerate(('lado','frente','costas')):
        v=Vista(ox+passo[i],oy)
        if tipo=='tenis':
            if vw=='lado':
                u=lambda L:[((q[0]-.5)*c,-q[1]*11)+tuple(q[2:]) for q in L]
                v.L(u([(.03,.12,1),(-.01,.35),(.02,.62),(0,.98,1),(.13,1.02),(.36,.98,1),(.47,.80),(.62,.60),(.80,.47),(.94,.40),(1,.24),(1,.14,1)]),w=3,fecha=True,fill='#fff')
                v.L(u([(.13,.15),(.13,.5),(.19,.8),(.17,1.0)]),w=1.5);v.L(u([(.80,.12),(.78,.34),(.82,.47)]),w=1.5);v.L(u([(.36,.98),(.40,.72),(.50,.55),(.74,.40)]),w=1.3)
                v.L(u([(.79,.20),(.62,.205),(.46,.22),(.36,.33),(.31,.52),(.28,.92)]),w=6,cor=V);[v.bola(*u([q])[0],.5) for q in((.62,.205),(.36,.33),(.29,.8))]
                v.L(u([(.02,-.12,1),(-.03,.02),(-.01,.12,1),(.3,.09),(.6,.07),(.85,.09),(1.01,.17,1),(1.04,.08),(.98,-.07),(.88,-.12,1)]),w=3,fecha=True,fill='#fff');v.P(u([(0,.05),(.5,.03),(.95,.08)]))
                v.cota((-c/2,1.4),(c/2,1.4),f"{c:g}",d=3);v.cota((-c/2-.6,1.2),(-c/2,-10.8),"cano 9,5",d=-2.5);v.nota((-1.2,-3.4),(9,-13),'linha do ônibus, 0,8')
            else:
                k=5.2;u=lambda L:[(q[0]*k,-q[1]*10)+tuple(q[2:]) for q in L]
                v.L(u([(-.88,.12),(-.95,.32),(-.78,.55),(-.62,.8),(-.6,1.1,1),(.6,1.1,1),(.62,.8),(.78,.55),(.95,.32),(.88,.12)]),w=3,fecha=True,fill='#fff')
                if vw=='frente':v.L(u([(-.72,.44),(-.3,.58),(.3,.58),(.72,.44)]),w=1.5);[v.L(u([(-.4,.72+.12*j),(0,.67+.12*j),(.4,.72+.12*j)]),w=2.2) for j in range(4)]
                else:v.L(u([(-.42,.14),(-.36,.6),(-.44,1.1)]),w=1.5);v.L(u([(.42,.14),(.36,.6),(.44,1.1)]),w=1.5);v.txt(v.t([(0,-5)])[0],'contraforte vermelho',0,13,'#1b1a1c')
                v.L(u([(-.93,.18),(0,.1),(.93,.18),(.97,.02),(.8,-.12),(-.8,-.12),(-.97,.02)]),w=3,fecha=True,fill='#fff');v.cota((-k,1.2),(k,1.2),"10,4",d=3)
        else:
            if vw=='lado':v.L([(-c/2,0,1),(-c/2-.4,1.4),(-c/2+.6,2.2,1),(0,2.0),(c/2-.6,2.2,1),(c/2+.8,.6),(c/2+.2,-.5),(0,.2)],w=3,fecha=True,fill='#fff');v.L([(8,-.2),(4.5,-3.8),(0,-4.4),(-3.6,-1.6),(-4.4,.1)],w=3);v.L([(8.6,-.3),(4.8,-4.7),(0,-5.4),(-4.4,-2.2),(-5.4,.1)],w=2.4);v.cota((-c/2,2.2),(c/2,2.2),f"{c:g}",d=3);v.cota((-c/2-.4,0),(-c/2-.4,2.2),"2,2",d=5,tam=15)
            elif vw=='frente':
                S=[(0,-14),(3.8,-13),(5.3,-8.5),(4.8,-2),(3.9,5),(4,11),(2.6,14.6),(0,15.2)];v.corpo(S);[v.L([(x,-13.4+abs(x)*.5),(x*.92,14)],w=.7,op=.5) for x in np.linspace(-4.2,4.2,12)];[v.L([(-5,y),(5,y)],w=.7,op=.5) for y in np.linspace(-9,10,14)];v.L([(0,-8.5),(-2.6,-5),(-4.6,-.5)],w=5);v.L([(0,-8.5),(2.6,-5),(4.7,-.5)],w=5);v.bola(0,-8.8,.7);v.cota((-5.3,-8.5),(5.3,-8.5),"10,6",d=-7.5);v.nome(20,'de cima (palmilha de esteira)')
            else:
                S=[(0,-14),(3.8,-13),(5.3,-8.5),(4.8,-2),(3.9,5),(4,11),(2.6,14.6),(0,15.2)];v.corpo(S);[v.bola(x,y,.9) for x,y in((0,-8.8),(-4,.2),(4,.2))]
                for y in np.linspace(-11,12,12):v.L([(-3.4,y),(-1.7,y-1),(0,y),(1.7,y-1),(3.4,y)],w=1,reta=True)
                v.nome(20,'de baixo (sola)')
        if tipo=='tenis' or vw=='lado':v.nome(8.5,vw)
        out+=v.o
    return out
