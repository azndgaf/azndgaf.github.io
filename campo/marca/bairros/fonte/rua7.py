# rua7: Grajau refeito (31/12, 14h40): letra reta de rolinho, preta no reboco, e alguem de fato pixando da laje. Letra nossa, ninguem copiado
import math,random,json
from rua6 import P,d,lg,rg,bl,grao,palavra,Polygon,LineString,Point,unary_union,AF,f_
import rua5; M=rua5.M
# cada gesto e um puxao so de rolinho: linha quebrada, canto em ponta de faca. y para cima, H=1000
G7={'G':(470,[[(440,745),(300,1050),(20,800),(70,150),(270,-60),(455,335),(170,470)]]),
 'R':(500,[[(70,1090),(50,-90)],[(-90,900),(400,745),(75,455),(480,-70),(565,45)]]),
 'A':(490,[[(-70,75),(5,-65),(235,1110),(450,-65),(520,85)],[(-60,300),(545,405)]]),
 'J':(440,[[(-60,860),(20,985),(500,985)],[(330,1080),(345,120),(170,-85),(-35,235)]]),
 'Á':(490,[[(-70,75),(5,-65),(235,1110),(450,-65),(520,85)],[(-45,430),(225,215),(520,440)]]),
 'U':(500,[[(-85,880),(30,1060),(75,190),(265,-80),(440,190),(470,1060),(580,890)]]),'´':(0,[[(190,1150),(392,1335)]])}
def faca(a,b,w,v):   # a ponta do puxao: sai de lado, em lamina
    L=math.dist(a,b); u=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-u[1]*w/2,u[0]*w/2); return Polygon([(b[0]+n[0]-u[0],b[1]+n[1]-u[1]),(b[0]-n[0]-u[0],b[1]-n[1]-u[1]),(b[0]+v*n[0]+u[0]*w*1.15,b[1]+v*n[1]+u[1]*w*1.15)])
def grajau():
    r=random.Random(19); W=74; X=0; ges=[]
    for ch in 'GRAJÁU´':
        l,gs=G7[ch]
        if ch=='´': X-=l0+92
        for g in gs: ges.append([(X+a+r.uniform(-7,7),b+r.uniform(-9,9)) for a,b in g])
        l0=l; X+=l+92
    tot=max(x for g in ges for x,_ in g); s=.106; dx=300-tot*s/2; by=197
    pt=[[(dx+x*s,by-y*s) for x,y in g] for g in ges]; w=W*s
    form=[unary_union([LineString(g).buffer(w/2,cap_style=2,join_style=2,mitre_limit=4.2)]+[faca(g[1],g[0],w,1),faca(g[-2],g[-1],w,-1)]) for g in pt]
    df=lg('gj_w',(0,'#a9a69d'),(.5,'#98948a'),(1,'#7d796f'))+lg('gj_c',(0,'#b9b4a8'),(1,'#8d887c'))+grao('gj_m','.018 .03',4,3,1.5,(.18,.16,.13),-.66)+grao('gj_a','.6 .6',3,8,1.1,(.1,.09,.08),-.50)+grao('gj_k','.04 .28',3,5,3.2,(.62,.60,.55),-2.02)+rg('gj_r',(0,'#ff2b2b',.85),(1,'#ff2b2b',0))+rg('gj_b',(0,'#2b6bff',.85),(1,'#2b6bff',0))+bl('gj_s',2.5)
    X0,X1,Y0,Y1=96,504,52,214
    mur=Polygon([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]); q1=unary_union([Polygon([(X0,Y1),(X0,172),(104,168),(112,178),(126,182),(130,196),(146,203),(150,Y1)]),Polygon([(X1,Y0),(X1,84),(496,88),(489,78),(480,75),(476,64),(468,60),(466,Y0)]),Polygon([(368,Y1),(376,207),(398,205),(420,208),(426,Y1)])])
    tij=M.bloco(X0,Y0,X1,Y1,random.Random(5),9,19,('#b5623f','#a45536','#c07050')) if hasattr(M,'bloco') else ''
    ms=''.join(f'<mask id="gm{i}" maskUnits="userSpaceOnUse" x="0" y="-40" width="600" height="300"><path class="r" data-i="{i}" d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in g)+f'" pathLength="1" fill="none" stroke="#fff" stroke-width="{w*2.3:.1f}" stroke-linejoin="miter" stroke-miterlimit="5" stroke-linecap="square"/></mask>' for i,g in enumerate(pt))
    let=''.join(f'<g mask="url(#gm{i})">{P(f,f_("#0d0c0d"))}</g>' for i,f in enumerate(form)); T=unary_union(form)
    fund=[(x,y) for g in pt for x,y in g if y>by-2]; r.shuffle(fund); esc=''.join(f'<path class="pg" d="M{x-1.1:.1f} {y-3:.1f}h2.200v{h:.1f}a1.500 2 0 0 1 -2.200 0z" fill="#0d0c0d"/>' for (x,y),h in zip(fund[:7],[19,11,24,8,15,21,10]))
    ver=''.join(f'<path d="M{x} {Y0-6}V{Y0-6-h}q{b} -5 {b*2} -3" stroke="#6b3d28" stroke-width="2" fill="none"/>' for x,h,b in((470,20,2),(477,26,-2),(497,18,2),(103,17,2),(109,22,-2)))
    cx='<g transform="translate(424 46)"><path d="M-22 0L-19 -23H19L22 0Z" fill="#2a66b8"/><path d="M-20 -23Q0 -34 20 -23L21 -19H-21Z" fill="#3c7fd6"/><path d="M-20 -13H20M-21 -6H21" stroke="#1d4c8e" stroke-width="1.500"/><path d="M-16 -21L-18 -2" stroke="#fff" stroke-width="2" opacity=".35"/></g>'
    var='<g transform="translate(14 -14)"><path d="M104 60V28M196 60V30" stroke="#4d4a45" stroke-width="2.200"/><path d="M104 30Q150 39 196 32" stroke="#d9d5ca" stroke-width="1" fill="none"/>'+''.join(f'<g class="rp" style="transform-origin:{x}px {y}px"><path d="{p}" fill="{c}"/></g>' for x,y,p,c in((122,33.500,'M114 33l5 1.500h6l5 -1l4 7l-4 2.500l-1.500 -3v12h-11v-12l-2 3l-4 -3z','#d8412f'),(150,35.500,'M142 35h16l1.500 19h-6l-2.500 -12l-2.500 12h-6z','#3b5f96'),(178,34.500,'M168 35l20 -1.500v13l-20 1.500z','#efe9da')))+'</g>'
    ant='<path transform="translate(-22 -14)" d="M508 60V14M498 18H518M500 23H516M502 28H514" stroke="#3a3a3c" stroke-width="1.600"/>'
    # quem pixa: agachado na beirada, capuz, segurando o cabo. e depois correndo
    k='#17161a'; ag=f'<g class="ag"><path d="M-9 0L-11 -8L-3 -13L4 -12L8 -7L6 0H11V-9L5 -17L6 -28Q2 -34 -5 -32L-10 -20L-15 -9L-14 0Z" fill="{k}"/><path d="M-6 -30Q-9 -42 1 -43Q10 -42 9 -33L4 -28Z" fill="#2c2b33"/><path d="M4 -39Q9 -38 9 -34L5 -32Q2 -35 4 -39Z" fill="#c98f6b"/><path d="M3 -35.500l6 .5v3l-5 1.500z" fill="{k}"/><path d="M2 -27L10 -17L0 -7M-4 -26L4 -13L0 -3" stroke="#2c2b33" stroke-width="4.600" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="0" cy="-6" r="2.600" fill="#c98f6b"/><circle cx="0" cy="0" r="2.600" fill="#c98f6b"/><path d="M-15 -28q-5 6 -2 13l7 1z" fill="#6d2a2a"/><path d="M-15 0h8M5 0h8" stroke="#e8e4da" stroke-width="2.600" stroke-linecap="round"/></g>'
    co=f'<g class="co"><g class="p1a" style="transform-origin:0px -18px"><path d="M0 -18L10 -11L5 0" stroke="{k}" stroke-width="5.500" stroke-linejoin="round" fill="none"/><path d="M4 0h7" stroke="#e8e4da" stroke-width="2.800" stroke-linecap="round"/></g><g class="p2a" style="transform-origin:0px -18px"><path d="M0 -18L-7 -9L-16 -8" stroke="{k}" stroke-width="5.500" stroke-linejoin="round" fill="none"/><path d="M-16 -9l-1 -6" stroke="#e8e4da" stroke-width="2.800" stroke-linecap="round"/></g><path d="M-4 -16L0 -35L8 -34L5 -16Z" fill="#2c2b33"/><path d="M3 -33L11 -26L17 -31M2 -33L-7 -27L-11 -20" stroke="#2c2b33" stroke-width="4.400" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M1 -34Q-1 -45 8 -46Q15 -45 14 -37L9 -33Z" fill="#2c2b33"/><path d="M10 -42Q14 -41 14 -37L10 -35Z" fill="#c98f6b"/><path d="M-4 -34q-7 5 -5 14l7 1z" fill="#6d2a2a"/></g>'
    rolo=f'<g class="cabo"><path d="M0 0V-164" stroke="#c9a46a" stroke-width="2.600"/><path d="M0 0V-164" stroke="#fff" stroke-width=".7" opacity=".4"/></g><path d="M0 0V-7H7V-2" stroke="#8d9296" stroke-width="1.500" fill="none"/><rect x="-6.500" y="-3.400" width="13" height="6.800" rx="2.600" fill="#141315" stroke="#3a383c" stroke-width=".8"/>'
    return f'<defs>{df}{ms}<clipPath id="gj_q"><path d="{d(q1)}"/></clipPath><clipPath id="gj_p"><rect x="88" y="44" width="424" height="170"/></clipPath></defs><g class="mur">{var}{ant}{ver}<g class="tnk">{cx}</g>{P(mur.buffer(2,join_style=2),f_("#1f1b18"))}{P(mur,f_("url(#gj_w)"))}<g clip-path="url(#gj_q)">{tij}</g><path d="{d(q1)}" fill="none" stroke="#6e695e" stroke-width="1.600"/><g filter="url(#gj_m)">{P(mur)}</g><g filter="url(#gj_a)" opacity=".5">{P(mur)}</g>{let}<g class="sec" filter="url(#gj_k)" opacity=".5">{P(T)}</g>{esc}<rect x="88" y="44" width="424" height="11" fill="url(#gj_c)" stroke="#1f1b18" stroke-width="1.600"/><path d="M89 46H511" stroke="#e3dfd3" stroke-width="1.500"/><path d="M96 55H504V60H96Z" fill="#000" opacity=".3"/><g class="sir" clip-path="url(#gj_p)"><g class="s1"><ellipse cx="110" cy="190" rx="250" ry="120" fill="url(#gj_r)"/></g><g class="s2"><ellipse cx="180" cy="200" rx="270" ry="130" fill="url(#gj_b)"/></g></g></g><g class="cara">{ag}{co}</g><g class="rolo">{rolo}</g>'
