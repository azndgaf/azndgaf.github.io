# as outras dez. Cada função devolve (símbolo, símbolo pequeno, nome), em listas de (forma, qual cor: 0 letra, 1 destaque)
import warnings;warnings.filterwarnings('ignore')
from logos import *
U=unary_union
def pal(t,f,h=60,esp=.01): return U(letras(t,f,h,esp)[0])
def rr(x,y,w,h,r): return box(x+r,y+r,x+w-r,y+h-r).buffer(r)
def linha(p,l,cap=1): return LineString(p).buffer(l/2,cap_style=cap,join_style=1)
def lado(g,s,dx=16,k=1): # põe a forma s à esquerda de g, na mesma altura vezes k
    a,b,c,e=g.bounds;s=enquadra(s,0,0,h=(e-b)*k);w=s.bounds[2];return A.translate(s,a-w-dx,(b+e)/2-(e-b)*k/2)
def grave(): # teclado de telefone: 0, 1, 1 apertados. A tecla funda é cheia
    def tec(l,g,r):
        o=[];d=[]
        for j in range(4):
            for i in range(3):
                q=rr(i*(l+g),j*(l+g),l,l,r)
                if (i,j) in((0,0),(1,3)): d.append(q.buffer(g*.28))
                else: o.append(q.difference(q.buffer(-l*.17)))
        return [(U(o),0),(U(d),1)]
    n=pal('GRAVE','archivo-black-400-normal',60,-.02);b=n.bounds;z=pal('011','archivo-black-400-normal',60,-.02);z=A.translate(z,b[2]+16-z.bounds[0],0)
    m=[(U([rr(i*30,j*30,24,24,6) for j in range(4) for i in range(3) if (i,j) not in((0,0),(1,3))]).difference(U([rr(i*30+6,j*30+6,12,12,2) for j in range(4) for i in range(3)])),0),(U([rr(0,0,24,24,6),rr(30,90,24,24,6)]),1)]
    return tec(24,7,6),m,[(n,0),(z,1)]
def passaporte(): # carimbo que não fecha: a metade de baixo é de outro carimbo
    def carimbo(g,m,l,cx):
        a,b,c,e=g.bounds;q=rr(a-m,b-m,c-a+2*m,e-b+2*m,m*.55);g=U([g,q.difference(q.buffer(-l))]);y=(b+e)/2+cx;G=g.bounds
        return U([g.intersection(box(-999,-999,999,y-1.3)),A.rotate(A.translate(g.intersection(box(-999,y+1.3,999,999)),(c-a)*.055,1),-1.2,origin=(0,y))])
    n=pal('PASSAPORTE','bevan-400-normal',34,.03);f=pal('FALSO','bevan-400-normal',62,.05);w=n.bounds[2]-n.bounds[0];f=enquadra(f,n.bounds[0],n.bounds[3]+9,w=w);nome=carimbo(U([n,f]),14,4.5,3)
    p=pal('PF','bevan-400-normal',60,.02);return [(carimbo(p,17,7,0),0)],[(carimbo(p,18,10,0),0)],[(nome,0)]
def sudor(): # o código de barras do boleto, dançando
    def bar(W,h,am,g):
        o=[];x=0
        for i,w in enumerate(W):
            H=h+(9 if i in(0,1,len(W)-1) else 0);e=[(x+am*(math.exp(-((t/24-.60)/.15)**2)-.62*math.exp(-((t/24-.27)/.13)**2)),t/24*H) for t in range(25)];o.append(Polygon(e+[(q+w,y) for q,y in reversed(e)]).buffer(.2));x+=w+g
        return U(o)
    n=pal('Sudor','chango-400-normal',60,-.01);return [(bar([5,5,11,4,15,7,4,11,5,5],112,13,7),0)],[(bar([7,16,8,20,7],106,17,12),0)],[(n,1)]
def sempressa(): # a rede. O nome deita nela
    def rede(l,W=130,f=46): 
        c=[(-W/2+W*i/40,f*(1-(2*i/40-1)**2)) for i in range(41)];d=[(x,y-(f*.62)*(1-(2*i/40-1)**2)**1.5) for i,(x,y) in enumerate(c)];s=Polygon(c+d[::-1]).buffer(l*.16)
        return s,U([linha([(s_*W/2,-24),(s_*W/2,66)],l) for s_ in(-1,1)])
    r,p=rede(10);r2,p2=rede(15)
    n=pal('Sem Pressa','baloo-2-800-normal',46,.0);a,b,c,e=n.bounds;w=c-a;n=deforma(n,lambda x,y:(x-a-w/2,y+34*(1-((x-a)/w*2-1)**2)))
    w2=w/2+16;po=U([linha([(s*w2,-44),(s*w2,56)],7) for s in(-1,1)]);co=linha([(-w2+2*w2*i/60,50*(1-(2*i/60-1)**2)*.86+9) for i in range(61)],3.4)
    return [(p,0),(r,1)],[(p2,0),(r2,1)],[(n,0),(po,0),(co,1)]
def tetobaixo(): # o teto desce, a letra se abaixa; a faixa é a do aviso de garagem
    def faixa(x0,x1,y,h,p): return U([Polygon([(x,y),(x+p,y),(x+p-h*.9,y+h),(x-h*.9,y+h)]) for x in[x0-h+i*p*2 for i in range(int((x1-x0)/p/2)+4)]]).intersection(box(x0,y,x1,y+h))
    n=pal('TETO BAIXO','anton-400-normal',100,.02);a,b,c,e=n.bounds;w=c-a
    k=lambda x:1-.66*((x-a)/w)**.85
    n=deforma(n,lambda x,y:((x-a)*1.0,y*k(x)));t=Polygon([((i/40)*w-0,-100*k(a+w*i/40)-7) for i in range(-1,42)]+[((i/40)*w,-100*k(a+w*i/40)-23) for i in range(41,-2,-1)]) if 0 else deforma(faixa(a,c,-122,16,13),lambda x,y:(x-a,-(100*k(max(a,min(c,x)))+7)-(-106-y)))
    ha=U([box(-15,24,15,62)]);tt=lambda p,hh:[(faixa(-60,60,0,hh,p),1),(U([box(-60,hh+4,60,hh+8),box(-17,hh+8,17,hh+48)]),0)]
    return tt(12,26),tt(17,30),[(n,0),(t,1)]
def tres15(): # às 3h15 os dois ponteiros quase viram um: o relógio fica de olho entreaberto
    def rel(l,curto,longo): # disco com os ponteiros vazados; nenhum chega na borda
        h=math.radians(9.5);return Point(0,0).buffer(60,64).difference(U([linha([(-13,0),(longo,0)],l),linha([(0,0),(curto*math.cos(h),curto*math.sin(h))],l*1.75),Point(0,0).buffer(l*1.3)]))
    n=pal('3h15','urbanist-700-normal',60,.02);return [(rel(5.4,31,49),0)],[(rel(9,28,47),0)],[(n,0)]
def matadouro(): # três ganchos no trilho, e os três são 6
    def gan(l,r=18,h=74):
        c=[(r*1.95*(1-q/24)**1.9,(h-r)*(q/24)**1.0) for q in range(25)];a=[(r-r*math.cos(math.radians(q)),h-r+r*math.sin(math.radians(q))) for q in range(8,322,6)];return linha([(r*1.95,-6)]+c+a,l,2)
    def tr(l,d,H): 
        o=[A.translate(gan(l),i*d,0) for i in range(3)];return [(U(o),1),(box(-l*1.4,-12,2*d+34+l*1.4,-1),0)]
    n=pal('MATADOURO','big-shoulders-display-900-normal',70,.015);a,b,c,e=n.bounds;ni=pal('666','big-shoulders-display-900-normal',70,.03);ni=A.translate(ni,c+14-ni.bounds[0],0);t=box(a-4,b-14,ni.bounds[2]+4,b-6);pe=U([box(x-1.6,b-7,x+1.6,b+3) for x in[a+(c-a)*q for q in(.06,.36,.66,.94)]])
    return tr(9,48,66),tr(12,50,66),[(U([n,t,pe]),0),(ni,1)]
def luto(): # a plaquinha da porta
    def placa(g,m,l,f,ang,prego=True):
        a,b,c,e=g.bounds;q=rr(a-m,b-m,c-a+2*m,e-b+2*m,m*.3);cx=(a+c)/2;top=b-m;s=U([q.difference(g),linha([(cx-(c-a)*.32,top+1),(cx,top-f)],l),linha([(cx+(c-a)*.32,top+1),(cx,top-f)],l)]);s=A.rotate(s,ang,origin=(cx,top-f));return U([s,Point(cx,top-f).buffer(l*1.5)])
    n=pal('luto','bodoni-moda-700-normal',62,.02);f=pal('FECHADO','bodoni-moda-600-normal',15,.30);a,b,c,e=n.bounds;f=enquadra(f,a,e+9,w=c-a)
    s=pal('L','bodoni-moda-700-normal',60,0);a,b,c,e=s.bounds;s2=box(a-14,b,c+14,e);z=U([s]);q=lambda m,l:placa(U([z,Point(a-16,b+30).buffer(.1),Point(c+16,b+30).buffer(.1)]),m,l,30,-7)
    return [(q(12,3.4),0)],[(q(11,6),0)],[(placa(U([n,f]),13,2.4,24,-3),0)]
def franja(): # a franja cobre o que ele sente; sobra um olho
    def cab(pt,ol,cor):
        r=60;c=rr(-r,-r,2*r,2*r,60);m=[(r+20,-r-20),(r+20,-22)]+pt+[(-r-20,-r-20)];t=Polygon(m).intersection(c)
        return [(c.difference(t.buffer(cor)).difference(A.scale(Point(27,20).buffer(ol),.72,1.25)),0),(t,1)]
    n=pal('FRANJA','league-gothic-400-normal',100,.02);a,b,c,e=n.bounds;fr=[]
    q=[];D=[34,24,50,30,46,24,38,22,32,16,24,10]
    for i,h in enumerate(D): x=a-6+(i+1)*(c-a+16)/len(D);q+=[(x-22,b+h),(x-8,b+h*.30)]
    fr=[Polygon([(a-12,b-9),(c+30,b-9)]+q[::-1]+[(a-40,b+30)])]
    f=U(fr).intersection(box(a-20,b-8,c+22,e));return cab([(34,-30),(22,-8),(14,-24),(-4,18),(-8,-6),(-28,44),(-30,14),(-54,56),(-80,40)],9,3),cab([(30,-28),(4,14),(-4,-8),(-34,54),(-80,40)],13,6),[(n.difference(f.buffer(2.6)),0),(f,1)]
def boato(): # a vírgula que cresce de boca em boca
    v=enquadra(pal(',','dm-serif-display-400-normal',100),0,0,h=100)
    def fila(K,g):
        x=0;o=[]
        for i,k in enumerate(K): q=A.scale(v,k,k,origin=(0,0));w=q.bounds[2];o.append((A.translate(q,x,0),1 if i==len(K)-1 else 0));x+=w+g
        return o
    n=pal('Boato','dm-serif-display-400-normal',62,0);f=pal('FM','archivo-800-normal',19,.06);f=A.translate(f,n.bounds[2]+9,-43);return fila([.26,.5,1],12),fila([.45,1],14),[(n,0),(f,1)]
D2=dict(grave=(grave,'grave-011',('#F4EFE6','#1B1A1D','#FF7A1A')),passaporte=(passaporte,'passaporte-falso',('#2C3FA8','#EFE7D3','#2C3FA8')),sudor=(sudor,'sudor',('#FFF1DC','#B3123F','#FFB21E')),sempressa=(sempressa,'sem-pressa',('#F6EBCB','#0F4A3C','#F29A2E')),teto=(tetobaixo,'teto-baixo',('#1B1530','#FF8FC4','#1B1530')),tres15=(tres15,'3h15',('#C9FF5E','#101B3D','#C9FF5E')),matadouro=(matadouro,'matadouro-666',('#EDE8E2','#161214','#D3222A')),luto=(luto,'luto-fechado',('#E9E3EE','#241A2E','#A98BC9')),franja=(franja,'franja',('#F5F0F2','#17131A','#FF3D7F')),boato=(boato,'boato-fm',('#16181C','#F3EFE6','#D8261C')))
if __name__=='__main__':
    o='';W=1560;H=230
    for i,(id,(fn,_,(c,f,a))) in enumerate(D2.items()):
        s,m,p=fn();C=lambda L:[(g,(c,a)[q]) for g,q in L];X=(i%2)*780;Y=(i//2)*H
        o+=f'<rect x="{X}" y="{Y}" width="780" height="{H}" fill="{f}"/>'+poe(C(s),X+30,Y+30,h=170,w=190)[0]+poe(C(p),X+260,Y+45,w=370,h=140)[0]+poe(C(m),X+670,Y+30,h=44,w=70)[0]+poe(C(m),X+670,Y+92,h=22,w=40)[0]+poe(C(p),X+660,Y+150,w=100,h=40)[0]
    open('/tmp/l2.svg','w').write(doc(W,H*5,o));subprocess.run(['rsvg-convert','/tmp/l2.svg','-o','/tmp/l2.png'],check=True)
