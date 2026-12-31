# Segunda volta de direcao, 31/12, 13h15 (Victor: "olhar de diretor da rockstar"). Regra: o letreiro é uma coisa que só existe naquele bairro
import math,random,re
from letra4 import M,P,G,d,lg,rg,bl,grao,mis,chanfro,palavra,bloco3,dobra,box,Polygon,LineString,Point,unary_union,AF,f_,Qt
corta=lambda o,*n:[o.index(f'<g data-nome="{k}"') for k in n]
def baixada():   # os predios tortos da orla: cada letra é um predio que afundou para um lado
    H,e=96,18; r=random.Random(12); ch=lambda p,*c:p.difference(unary_union([Polygon(q) for q in c])); W=44
    B=ch(box(0,-H,W,0),[(W,-H),(W,-H+9),(W-9,-H)],[(W,0),(W,-9),(W-9,0)],[(W+1,-H/2-10),(W+1,-H/2+6),(W-8,-H/2-2)]).difference(unary_union([box(e,-H+17,W-e+3,-H/2-10),box(e,-H/2+7,W-e+3,-17)]))
    A=box(0,-H,W,0).difference(unary_union([box(e,-H+17,W-e,-H/2-3),box(e,-H/2+14,W-e,1)])); A=ch(A,[(0,-H),(7,-H),(0,-H+9)],[(W,-H),(W-7,-H),(W,-H+9)]); I=box(0,-H,e+2,0)
    X=unary_union([Polygon([(0,-H),(19,-H),(W+4,0),(W-15,0)]),Polygon([(W-15,-H),(W+4,-H),(19,0),(0,0)])]); D=ch(box(0,-H,W+2,0),[(W+2,-H),(W-13,-H),(W+2,-H+17)],[(W+2,0),(W-13,0),(W+2,-17)]).difference(ch(box(e,-H+17,W-e+2,-17),[(W-e+2,-H+17),(W-e-5,-H+17),(W-e+2,-H+25)],[(W-e+2,-17),(W-e-5,-17),(W-e+2,-25)]))
    ang=(-3.5,4.5,-6.5,5.5,-2.5,8,-4.5); cor=('#f1e6cf','#cfe0d8','#f2c9b0','#efe3c4','#b9d3dc','#f0d58e','#e6c3bb'); x=0; o=M.B['baixada'](); i,j=corta(o,'letra de quiosque','mar'); s=''; df=grao('bx_m','.05 .22',4,8,1.7,(.28,.26,.20),-.86); BY=170
    gs=[]; 
    for c,a,k in zip('BAIXADA',ang,cor): g=dict(B=B,A=A,I=I,X=X,D=D)[c]; w=g.bounds[2]; gs.append((g,x,w,a,k)); x+=w+15
    x0=300-(x-15)/2
    for n,(g,x,w,a,k) in enumerate(gs):
        g=AF.translate(g,x0+x,BY); b=g.bounds; cx=(b[0]+b[2])/2; lado=bloco3(g,6,-3); id_=f'bx{n}'; df+=f'<clipPath id="{id_}"><path clip-rule="evenodd" d="{d(g)}"/></clipPath>'; an=''
        y=b[1]+4.5
        while y<BY-6:
            an+=f'<path d="M{b[0]-2} {y+7.6:.1f}H{b[2]+2}" stroke="#fffaf0" stroke-width="1.500" opacity=".85"/><path d="M{b[0]-2} {y+9:.1f}H{b[2]+2}" stroke="#3b2a22" stroke-width="1.300" opacity=".2"/>'; q=b[0]+2.4
            while q<b[2]-4: z=r.random(); an+=f'<rect x="{q:.1f}" y="{y:.1f}" width="5.200" height="5.400" fill="{"#ffcf7a" if z<.12 else mis(k,"#2f5f73",.62)}"/>'+(f'<path d="M{q:.1f} {y+3.6:.1f}h5.200" stroke="#eef6f4" stroke-width=".7" opacity=".8"/>' if z>.6 else ''); q+=8.1
            y+=11.4
        s+=f'<g class="tt" data-a="{a}" style="transform-origin:{cx:.1f}px {BY}px">{P(unary_union([lado,g]).buffer(3.4,join_style=2),f_("#0a2433"))}{P(lado,f_(mis(k,"#3a2226",.62)))}{P(g,f_(k))}<g clip-path="url(#{id_})">{an}<g filter="url(#bx_m)">{P(g)}</g></g>{P(g.difference(AF.translate(g,1.1,1.1)),f_("#fffdf4")+" opacity=%s.8%s"%(Qt,Qt))}'
        if n in(1,4,6): X=b[0]+w*.5; s+=f'<path d="M{X-6:.1f} {b[1]}v-6h11v6z" fill="{mis(k,"#40302c",.3)}" stroke="#0c2c3f" stroke-width="1.200"/><path d="M{X+12:.1f} {b[1]}v-12M{X+8.5:.1f} {b[1]-9:.1f}h7" stroke="#0c2c3f" stroke-width="1.100"/>'
        s+='</g>'
    areia='<path class="ar" d="M110 171C190 164 410 165 490 171V182H110Z" fill="#e9cf98"/><path class="ar" d="M110 171C190 164 410 165 490 171" stroke="#fff0c6" stroke-width="1.500" fill="none"/>'
    return f'<defs>{df}</defs>'+o[:i]+areia+f'<g class="pred">{s}</g>'+'<g transform="translate(0 4)">'+o[j:]+'</g>'
def pizza(x,y,R,r):
    s=f'<circle cx="{x+3}" cy="{y+4}" r="{R+1}" fill="#1c3b2b"/><circle cx="{x}" cy="{y}" r="{R}" fill="#8a4a1c"/><circle cx="{x}" cy="{y}" r="{R-1.2}" fill="#d9974a"/><circle cx="{x}" cy="{y}" r="{R-5}" fill="#c8321f"/><circle cx="{x}" cy="{y}" r="{R-6.6}" fill="#f4c455"/>'
    for _ in range(9): a=r.uniform(0,6.28); q=r.uniform(4,R-12); s+=f'<ellipse cx="{x+math.cos(a)*q:.1f}" cy="{y+math.sin(a)*q:.1f}" rx="{r.uniform(3,5.4):.1f}" ry="{r.uniform(2.6,4.4):.1f}" fill="#fbe6b0" opacity=".9"/>'
    for a,q in((.4,.58),(1.5,.5),(2.5,.62),(3.6,.46),(4.4,.66),(5.5,.55)): X,Y=x+math.cos(a)*q*(R-7),y+math.sin(a)*q*(R-7); s+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4.900" fill="#a3201c"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="4" fill="#cf3a2a"/><circle cx="{X-1.2:.1f}" cy="{Y-1.2:.1f}" r="1.100" fill="#f08a6a"/>'
    for a,q in((1,.72),(3,.25),(5,.28)): X,Y=x+math.cos(a)*q*(R-7),y+math.sin(a)*q*(R-7); s+=f'<path d="M{X-4:.1f} {Y:.1f}q4 -4.500 8 0q-4 3.600 -8 0z" fill="#2f7a3a" transform="rotate({a*57:.0f} {X:.1f} {Y:.1f})"/>'
    s+=f'<path d="'+''.join(f'M{x} {y}L{x+math.cos(a)*(R-1):.1f} {y+math.sin(a)*(R-1):.1f}' for a in[k*math.pi/4+.2 for k in range(8)])+'" stroke="#8a4a1c" stroke-width="1.300" opacity=".75"/>'
    return s
def mooca():   # parede de cantina: letra gorda em arco, verde, creme e vermelho, e o O é a pizza saindo do forno
    o=M.B['mooca'](); a,b,c=corta(o,'letra a pincel','esmalte por cima','toalha'); r=random.Random(4); B=151.; L=[]; X=0; R=36; pz=None
    for ch in 'MOOCA':
        if ch=='O' and pz is None: pz=X+R; X+=2*R+5; continue
        g=AF.scale(palavra('Ombro',ch,118,0,0)[0],1.13,.90,origin=(0,0)); q=g.bounds; L.append(AF.translate(g,X-q[0],0)); X+=q[2]-q[0]+6
    X-=6; k=340/X; x0=300-170; env=lambda x,y:(x,B-6*(1-((x-300)/170)**2)+y*(1-.0+.14*(1-((x-300)/170)**2))); L=[dobra(AF.translate(AF.scale(g,k,1,origin=(0,0)),x0,0),env) for g in L]; px=x0+pz*k; R*=k; py=B-6-R-4; s=''
    for g in L: q=bloco3(g,5,5.5); s+=P(q.buffer(2.2,join_style=1),f_('#10261b'))+P(q,f_('#1f6a45'))+P(g.buffer(2.6,join_style=1),f_('#fff3dc'))+P(g,f_('url(#mk_t)'))+P(g.buffer(-3.4).difference(g.buffer(-4.7)),f_('#ffdcb8')+' opacity=".9"')
    fat=f'<g class="pz" style="transform-origin:{px:.1f}px {py:.1f}px">{pizza(round(px,1),round(py,1),R,r)}</g><path class="fum" pathLength="1" d="M{px-9:.1f} {py-R-3:.1f}c-6 -7 6 -11 0 -19" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" opacity=".6"/><path class="fum" pathLength="1" d="M{px+7:.1f} {py-R-4:.1f}c-6 -7 6 -11 0 -19" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" opacity=".6"/>'
    return o[:a]+o[b:c].replace('</g></g></g>','</g></g></g>',1).rsplit('</g>',1)[0]+f'<g class="mk">{s}</g></g>'+o[c:].rsplit('</g>',1)[0]+fat+'</g>'
def pombo(x,y,e,cl,vira=1): return f'<g class="{cl}"><g transform="translate({x} {y}) scale({e*vira} {e})"><path d="M-3 0v-4M2 0v-4" stroke="#c9503a" stroke-width="1.300"/><path d="M-15 -7L-7 -12C-2 -16 4 -16 7 -14C8 -18 10 -21 13 -21C16 -21 17.500 -18.500 17 -16L20.500 -14.800L16.500 -14C15 -8 9 -3 2 -3C-4 -3 -8 -5 -15 -7Z" fill="#7f8a96"/><path d="M7 -14C8 -18 10 -21 13 -21C16 -21 17.500 -18.500 17 -16C16 -13 13 -11 9 -11Z" fill="#4d6a66"/><path d="M-11 -8C-6 -13 1 -13 5 -9C1 -5 -5 -5 -11 -8Z" fill="#a9b3bd"/><path d="M-5 -10.500l2 5M-1 -11l2 5.500" stroke="#39424c" stroke-width="1.500"/><circle cx="14" cy="-18" r=".9" fill="#e8762c"/></g></g>'
def centro():   # letra de portaria de 1935: haste de tres filetes, cintura alta, circulo perfeito. E pombo, que é o dono do Centro
    t,v=4.3,2.0; h3=3*t+2*v; H=61; ln=lambda *p:LineString(p).buffer(t/2,cap_style=2,join_style=2,mitre_limit=9); st=lambda x:unary_union([box(x+k*(t+v),-H,x+k*(t+v)+t,0) for k in range(3)]); R=H/2
    arc=lambda cx,rr,a0,a1:LineString([(cx+rr*math.cos(math.radians(a)),-R+rr*math.sin(math.radians(a))) for a in range(a0,a1+1,4)]).buffer(t/2,cap_style=2)
    C=unary_union([arc(R,R-t/2,40,320),arc(R,R-t/2-t-v,96,264),arc(R,R-t/2-2*t-2*v,108,252)]); O=unary_union([arc(R,R-t/2,0,360),arc(R,R-t/2-t-v,96,264),arc(R,R-t/2-2*t-2*v,108,252)]); E=unary_union([st(0)]+[box(h3-.5,y,h3+w,y+t) for y,w in((-H,21),(-H*.64,16),(-t,23))]); N=unary_union([st(0),ln((h3-1,-H+1),(h3+27,-1)),box(h3+25,-H,h3+25+t,0)]); T=unary_union([box(0,-H,46,-H+t),st(23-h3/2)]); Rr=unary_union([st(0),box(h3-.5,-H,h3+10,-H+t),box(h3-.5,-H*.46-t,h3+10,-H*.46),LineString([(h3+10+9.6*math.cos(math.radians(a)),-H*.73+(H*.27-t/2)*math.sin(math.radians(a))) for a in range(-90,91,6)]).buffer(t/2,cap_style=2),ln((h3+4,-H*.47),(h3+20,0))])
    X=0; L=[]
    for g,k in((C,6),(E,8),(N,8),(T,8),(Rr,5),(O,0)): b=g.bounds; L.append(AF.translate(g,X-b[0],0)); X+=b[2]-b[0]+k
    k=322/X; L=[AF.translate(AF.scale(g,k,1,origin=(0,0)),300-161,190) for g in L]; pal=M.palavra; M.palavra=lambda n,*a,**kw:L if n=='Limelight' else pal(n,*a,**kw)
    try: o=M.B['centro']()
    finally: M.palavra=pal
    c=L[-1].bounds; coco=f'<path class="cc" d="M{c[2]-15:.1f} 131.500q4 -2 7 1q2 5 -.500 9q1 6 -1.500 9q-2.500 -2 -1.700 -8q-3.500 -3 -3.300 -11z" fill="#f4f3ec"/><circle class="cc" cx="{c[2]-9:.1f}" cy="134" r="1.300" fill="#5d6a4c"/>'
    # embaixo da marquise: quem mora no Centro de verdade. Pequeno, quieto, dormindo; ninguem é piada
    bar=lambda x,e,c1,c2,c3:f'<g transform="translate({x} 233) scale({e})"><path d="M-20 0C-17 -13 -8 -19 1 -19C10 -19 17 -12 20 0Z" fill="{c1}"/><path d="M1 -19C10 -19 17 -12 20 0H5C7 -8 6 -14 1 -19Z" fill="{c2}"/><path d="M-8 0C-7 -7 -4 -12 0 -13.500C1 -8 1 -4 0 0Z" fill="{c3}"/><path d="M-4 0C-3.500 -6 -2 -10 0 -13.500" stroke="#dfe5e8" stroke-width=".7" fill="none"/><path d="M-20 0C-17 -13 -8 -19 1 -19C10 -19 17 -12 20 0" stroke="#fff" stroke-width=".8" fill="none" opacity=".45"/></g>'
    dor=lambda x,e,c,l,p,b,v=1:f'<g transform="translate({x} 233) scale({e*v} {e})"><path d="M-22 0H20L17 -3H-20Z" fill="#a37a4c"/><path d="M-20 -3h9q2 -4 -2 -5h-5q-3 1 -2 5z" fill="#d8d3c6"/><circle cx="-14" cy="-7" r="3.500" fill="{p}"/><path d="M-17.400 -7.500q.500 -4 4 -3.900q3.500 .400 3 4z" fill="{b}"/><g class="res"><path d="M-11 -3C-11 -9.500 -2 -10.500 6 -8.500C12 -7.500 16 -6 16.500 -3Z" fill="{c}"/><path d="M-6 -9V-3M1 -9.500V-3M8 -8V-3" stroke="{l}" stroke-width="1.200"/></g></g>'
    cao='<g transform="translate(262 233)"><g class="res"><path d="M-9 0C-10 -5 -5 -7 0 -6.500C6 -6.500 9 -4 8 0Z" fill="#c58a48"/></g><path d="M-7 -1C-12 -1 -13 -5 -10 -6.500L-9 -9L-6.500 -7C-4 -6 -4 -2 -7 -1Z" fill="#b97d3e"/><path d="M8 -1q4 0 3 -4" stroke="#b97d3e" stroke-width="1.800" fill="none" stroke-linecap="round"/></g>'
    car='<g transform="translate(424 233)"><path d="M-16 -14H13L10 -3H-14Z" fill="#6d5236"/><path d="M-15 -14C-14 -21 -8 -19 -6 -22C-3 -25 3 -20 6 -22C10 -23 12 -18 12.500 -14Z" fill="#b89a68"/><path d="M-9 -20l7 1v5h-7zM2 -21l7 2l-1 5h-6z" fill="#d4ba86"/><path d="M-3 -23l5 -1l1 6h-5z" fill="#7fa3b5"/><path d="M12 -11H26" stroke="#8a8f93" stroke-width="1.700"/><circle cx="-5" cy="-3.500" r="4" fill="#24262a"/><circle cx="-5" cy="-3.500" r="1.500" fill="#8d9398"/></g>'
    ch=lambda t,x,v,g:f'<g class="ch" data-t="{t}" data-x="{x}" data-v="{v}" style="transform-origin:{x}px 233px">{g}</g>'
    rua='<g class="mrq"><path d="M142 208.500H458L452 214H148Z" fill="#120c06" opacity=".55"/><path d="M140 233.500H460" stroke="#cdbf9e" stroke-width="1.200" opacity=".55"/>'+ch('b',166,-1,bar(166,1,'#3f6d9a','#2c4f73','#1b2f45'))+ch('d',215,-1,dor(215,1,'#7b7f86','#a5a9b0','#8a5a3c','#2a1d16'))+ch('c',262,-1,cao)+ch('b',304,1,bar(304,.88,'#6f7a4a','#525b36','#2b3019'))+ch('d',355,1,dor(355,1,'#8b4a44','#b56f62','#d9ab86','#8f8b86',-1))+ch('b',389,1,bar(389,.8,'#8c9197','#666b72','#33363b'))+ch('r',424,1,car)+'</g>'
    return o+rua+coco+pombo(round(L[3].centroid.x-9),129.4,.86,'pb1')+pombo(round(c[0]+33),129.4,.80,'pb2',-1)
def ipiranga():   # a espada erguida do grito é o I
    o=M.B['ipiranga'](); g=palavra('Cinzel','IPIRANGA',62,300,118,2)[0]; X=(g.bounds[0]+g.bounds[2])/2-3; i=o.index('<g data-nome="bronze"'); j=o.index('<g data-nome="bronze"',i+9)
    lam=Polygon([(X-5.4,102),(X-4.5,30),(X,15),(X+4.5,30),(X+5.4,102)]); gd=Polygon([(X-17,100),(X-19,95),(X-14,96.5),(X,98.5),(X+14,96.5),(X+19,95),(X+17,100),(X+13,104),(X,105.5),(X-13,104)]); pu=box(X-3.3,104,X+3.3,121); pm=Point(X,124.5).buffer(5)
    e='<defs>'+lg('es_l',(0,'#6f7a86'),(.48,'#f4f8fb'),(.52,'#8b97a4'),(1,'#dfe6ec'),v=(0,0,1,0))+'</defs><g class="esp">'+P(unary_union([lam,gd,pu,pm]).buffer(1.5),f_('#1a1206')+' opacity=".9"')+P(lam,f_('url(#es_l)'))+f'<path d="M{X:.1f} 34V96" stroke="#5f6b77" stroke-width="1.300" opacity=".7"/>'+chanfro(unary_union([gd,pm]),1.6,'#fff6d0','#c99a48','#5a3a12')+P(unary_union([gd,pm]).buffer(-1.6),f_('url(#ip_f)'))+P(pu,f_('#4a2414'))+f'<path d="{"".join(f"M{X-3.3:.1f} {y}L{X+3.3:.1f} {y-2.4:.1f}" for y in (108,111.5,115,118.5))}" stroke="#d8ac57" stroke-width="1"/></g><g class="bri" style="transform-origin:{X:.1f}px 24px"><path d="M{X:.1f} 4C{X+1.2:.1f} 20 {X+4:.1f} 22.800 {X+20:.1f} 24C{X+4:.1f} 25.200 {X+1.2:.1f} 28 {X:.1f} 44C{X-1.2:.1f} 28 {X-4:.1f} 25.200 {X-20:.1f} 24C{X-4:.1f} 22.800 {X-1.2:.1f} 20 {X:.1f} 4Z" fill="#fff"/></g>'
    return o[:i]+o[j:]+e

MN=dict(L=(44,),I=(18,),B=(46,),E=(42,),R=(50,),D=(50,),A=(52,))
def mincho(c,H=58,g=11.5,f=3.1):   # latina com alma de ideograma: haste grossa com corte de pincel no pe, travessa fina com o triangulo na ponta
    def haste(x,y0=0,y1=1,w=g): a,b=-H*(1-y0),-H*(1-y1); return Polygon([(x-3.4,a-1.2),(x+w*.35,a+2.2),(x+w,a),(x+w,b-1.5),(x+w-3,b+1.6),(x+1.5,b+.4),(x,b-2.5),(x,a+4.5)])
    def trav(x0,x1,y): return unary_union([box(x0,y-f/2,x1-1,y+f/2),Polygon([(x1-13,y-f/2+.2),(x1-5.5,y-8.4),(x1+1.6,y-1),(x1,y+f/2)])])
    def barriga(x,y0,y1,l): a,b=-H*(1-y0),-H*(1-y1); m=(a+b)/2; ext=[]; inn=[]
    W={'L':44,'I':20,'B':44,'E':42,'R':49,'D':50,'A':54}[c]; S=[]
    def bojo(x,a,b,l):
        e=[];n=[]
        for q in range(-90,91,6): k=math.radians(q); e.append((x+l*math.cos(k)**.8 if math.cos(k)>0 else x,(a+b)/2+(b-a)/2*math.sin(k))); n.append((x+(l-g)*max(0,math.cos(k))**.8,(a+b)/2+((b-a)/2-f)*math.sin(k)))
        return Polygon(e+n[::-1]).buffer(0)
    if c=='I': S=[haste(4)]
    if c=='L': S=[haste(4),trav(8,W,-f/2-.6)]
    if c=='E': S=[haste(4),trav(8,W-2,-H+f/2+1),trav(8,W-7,-H*.52),trav(8,W+1,-f/2-.6)]
    if c=='D': S=[haste(4),bojo(14,-H+.5,-.5,W-14)]
    if c=='B': S=[haste(4),bojo(14,-H+.5,-H*.48,W-18),bojo(14,-H*.48-f,-.5,W-13)]
    if c=='R': S=[haste(4),bojo(14,-H+.5,-H*.44,W-19),Polygon([(22,-H*.46),(28,-H*.46),(W-6,-6),(W+4,-3),(W+1,1.2),(W-9,.6)])]
    if c=='A': S=[Polygon([(25,-H-3),(31,-H+1),(W+2,-3),(W-4,1.4),(W-14,0)]),Polygon([(25,-H-3),(28.5,-H+7),(8,-1),(1,1),(3.4,-5)]),trav(14,W-10,-H*.31)]
    return unary_union(S).buffer(.35).buffer(-.35+.25)
def liberdade():   # placa bilingue de rua: o romano escrito com a construcao do ideograma, e a coluna de placas acesas
    o=M.B['liberdade'](); L=[]; X=0
    for c,k in zip('LIBERDADE',(3,5,4,4,3,2,2,4,0)): g=mincho(c); b=g.bounds; L.append(AF.translate(g,X-b[0],0)); X+=b[2]-b[0]+k+2
    k=min(1,352/X); L=[AF.translate(AF.scale(g,k,1,origin=(0,0)),300-X*k/2+1,166) for g in L]; pal=M.palavra; M.palavra=lambda n,*a,**kw:L if n=='Dela' else pal(n,*a,**kw)
    try: return M.B['liberdade']()
    finally: M.palavra=pal

def jardins():   # hera aparada na regua, cerca eletrica e a camera que segue voce: o bairro chique olhando para quem chega
    r=random.Random(7); L=palavra('Ital','JARDINS',82,292,146,12); s=''; df=lg('jd_o',(0,'#fff6da'),(.45,'#e9cd94'),(.55,'#c79f5c'),(1,'#f3dfb2'))+f'<clipPath id="jd_c"><path d="M98 160Q100 150 112 150H490Q502 150 504 160V200H98Z"/></clipPath>'+lg('jd_s',(0,'#0b1a0e',0),(.5,'#0b1a0e',.12),(1,'#0b1a0e',.72))
    for i,g in enumerate(L):
        g=g.buffer(.75); s+=f'<g class="q">{P(AF.translate(g,1.3,1.9),f_("#1c1509")+" opacity=%s.75%s"%(Qt,Qt))}{P(g,f_("url(#jd_o)"))}{P(g.difference(AF.translate(g,.6,.7)),f_("#fffbea"))}</g>'
    fo=''
    for k in range(560):
        y=r.uniform(148,206); x=r.uniform(96,506); t=(y-148)/58; c=r.choice(['#5d8a4c','#6fa05a','#4a7540','#86b56a','#3d6637']) if r.random()>t*.55 else r.choice(['#2f5230','#27482a','#386039']); z=r.uniform(3.4,5.4); a=r.uniform(0,360); fo+=f'<path d="M0 0C{z*.4:.1f} {-z*.75:.1f} {z*1.3:.1f} {-z*.75:.1f} {z*1.8:.1f} 0C{z*1.3:.1f} {z*.75:.1f} {z*.4:.1f} {z*.75:.1f} 0 0Z" transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})" fill="{c}"/>'
    hera=f'<g class="he"><path d="M98 160Q100 150 112 150H490Q502 150 504 160V200H98Z" fill="#234326"/><g clip-path="url(#jd_c)">{fo}<rect x="94" y="146" width="416" height="60" fill="url(#jd_s)"/></g><path d="M106 151.500Q110 149 118 149H484Q494 149 498 152" stroke="#c6e39a" stroke-width="1.600" fill="none" opacity=".75" stroke-linecap="round"/></g>'
    iso=''.join(f'<path d="M{x} 150V108" stroke="#8b9298" stroke-width="2.200"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="2.200" fill="#f2f4f5"/>' for y in(112,122,132)) for x in(112,494)); fios=''.join(f'<path class="fe" pathLength="1" d="M112 {y}H494" stroke="#dfe5ea" stroke-width=".9" opacity=".7" fill="none"/>' for y in(112,122,132))
    cam='<path d="M494 110V76" stroke="#6d747b" stroke-width="3"/><g transform="translate(10 -18)"><g class="cam" style="transform-origin:484px 90px"><path d="M488 80h-35l-4 5v9l4 3h35q4 0 4 -4v-9q0 -4 -4 -4z" fill="#eef1f3"/><path d="M492 91v2q0 4 -4 4h-35l-4 -3v-3z" fill="#a4acb4"/><path d="M445 77.500h46v3h-46z" fill="#cfd5da"/><rect x="446" y="83" width="6" height="11" rx="2" fill="#15181c"/><circle cx="449" cy="88.500" r="2.600" fill="#3b6ea8"/><circle class="led" cx="457" cy="93" r="1.500" fill="#ff2a22"/></g></g>'
    return f'<defs>{df}</defs>'+fios+iso+'<path class="rai" d="M330 112l5 4l-4 2l6 4" stroke="#bfe6ff" stroke-width="1.600" fill="none"/>'+s+hera+cam
def augusta_placa():   # o letreiro de boate: caixa de lata descascada e a seta de lampadas correndo, metade queimada
    r=random.Random(9); pts=[]; cx=lambda t:t
    cam=[(126,88),(126,62),(146,46),(200,40),(300,36),(400,38),(462,44),(494,66),(500,104),(492,146),(470,176)]; ls=LineString(cam); suave=LineString([ls.interpolate(k/60,normalized=True) for k in range(61)]).buffer(14).buffer(-14); fita=LineString(cam).buffer(11,join_style=1)
    ponta=Polygon([(446,166),(492,190),(440,212)]); seta=unary_union([LineString(cam).buffer(10.5,join_style=1),ponta.buffer(1.5)]); corpo=Polygon([(120,70),(474,58),(482,182),(300,196),(128,190)]).buffer(9,join_style=1)
    df=lg('au_c',(0,'#3a2230'),(.5,'#24131d'),(1,'#150a11'))+lg('au_s',(0,'#7a2436'),(1,'#4a1220'))+grao('au_f','.05 .08',4,6,3.0,(.42,.20,.08),-1.62)+grao('au_g','.3 .4',3,2,1.2,(0,0,0),-.52)
    p=lambda g,c,o=2.2:P(g.buffer(o),f_('#0a0508'))+P(g,f_(c))+f'<g filter="url(#au_f)">{P(g)}</g><g filter="url(#au_g)">{P(g)}</g>'+P(g.difference(AF.translate(g,1.2,1.4)),f_('#e6b9a0')+' opacity=".35"')
    s=p(corpo,'url(#au_c)')+p(seta,'url(#au_s)'); n=31; mortas={3,4,9,14,19,20,26}
    for k in range(n):
        q=ls.interpolate((k+.3)/n,normalized=True); x,y=q.x,q.y; s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.200" fill="#1a0b10"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3.100" fill="{"#4b3a34" if k in mortas else "#8a6a3c"}"/>'
        if k not in mortas: s+=f'<g class="lp" data-k="{k}"><circle cx="{x:.1f}" cy="{y:.1f}" r="9.500" fill="url(#lampada)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3.100" fill="#fff1c4"/></g>'
        elif k in(9,20): s+=f'<path d="M{x-2:.1f} {y-2:.1f}l4 4m0 -4l-2 3" stroke="#0a0508" stroke-width=".9"/>'
    return f'<defs>{df}</defs><g class="plc">{s}</g>'

def paraisopolis():   # nome pintado a rolo nas paredes das casas: letra gorda e estreita, cada uma de um vizinho
    pal=M.palavra; r=random.Random(6)
    def troca(n,tx,s_,x,y,ls=0,larg=None):
        if n!='Bungee': return pal(n,tx,s_,x,y,ls,larg)
        o=pal(n,tx,s_,x,y,ls,larg); q=[]
        for c,g in zip(tx,o):
            h=pal('Ombro',c,s_*1.62,0,0)[0]; b=h.bounds; a=g.bounds; w=min(24.5,(b[2]-b[0])*1.12) if c!='I' else (b[2]-b[0])*1.1; h=AF.scale(AF.translate(h,-(b[0]+b[2])/2,0),w/(b[2]-b[0]),1,origin=(0,0)); h=AF.rotate(h,r.uniform(-3.4,3.4),origin=(0,-14)); q.append(AF.translate(h,(a[0]+a[2])/2,a[3]))
        return q
    M.palavra=troca
    try: return M.B['paraisopolis']()
    finally: M.palavra=pal
