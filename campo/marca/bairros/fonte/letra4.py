# Letra redesenhada, 31/12 (Victor: "as tipografias ainda tão pobres"). A fonte é só o osso: cada nome é deformado, cortado ou costurado com o desenho do bairro. Matéria do Designer (materia/fonte.py)
import sys,math,random,io,os,importlib.util
from fontTools.ttLib import TTFont
AQ=os.path.dirname(os.path.abspath(__file__)); MT=os.environ.get('MATERIA','/home/claude/campo-repo/campo/marca/bairros/materia/')
sp=importlib.util.spec_from_file_location('mat',MT+'fonte.py'); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
from shapely.geometry import Polygon,box,LineString,Point; from shapely.ops import unary_union,transform; from shapely import affinity as AF
P,G,d,lg,rg,bl,grao,mis,palavra,chanfro=M.P,M.G,M.d,M.lg,M.rg,M.bl,M.grao,M.mis,M.palavra,M.chanfro
for n,a in dict(Ombro='big-shoulders-display/files/big-shoulders-display-latin-900-normal',Kan='kanit/files/kanit-latin-900-italic',Bod='bodoni-moda/files/bodoni-moda-latin-500-italic',Ital='italiana/files/italiana-latin-400-normal',Jos='josefin-sans/files/josefin-sans-latin-500-normal',Gloo='gloock/files/gloock-latin-400-normal').items(): M._F[n]=TTFont(f'{AQ}/f/node_modules/@fontsource/{a}.woff2')
denso=lambda p:p.segmentize(2.2)
def dobra(p,f): return transform(lambda xs,ys:tuple(zip(*[f(a,b) for a,b in zip(xs,ys)])) if hasattr(xs,'__iter__') else f(xs,ys),denso(p)).buffer(0)
def bloco3(p,dx,dy,n=14): return unary_union([AF.translate(p,dx*k/n,dy*k/n) for k in range(n+1)])
def heliopolis():   # o sol É a letra Ó; as letras crescem para as pontas, como letreiro de muro
    B=184.; H=palavra('Ombro','HELI',96,0,0,3); Q=palavra('Ombro','POLIS',96,0,0,3); w=lambda L:(L[0].bounds[0],L[-1].bounds[2]); a0,a1=w(H); b0,b1=w(Q); vao=84; tot=(a1-a0)+vao+(b1-b0); x=300-tot/2; SX=x+(a1-a0)+vao/2; R=33.5; SY=B-R+1
    L=[AF.translate(g,x-a0,0) for g in H]+[AF.translate(g,x+(a1-a0)+vao-b0,0) for g in Q]; s=lambda X:.86+.50*(abs(X-SX)/(tot/2))**1.5; env=lambda X,Y:(X,B+Y*s(X)); L=[dobra(g,env) for g in L]
    r=random.Random(23); ra=''
    for k in range(0,360,18): l=r.uniform(100,112) if k%36==0 else r.uniform(80,88); q=5.4 if k%36==0 else 3.2; ra+=f'<path d="M{SX-q*.5:.1f} {SY-45}L{SX-q*1.7:.1f} {SY-l:.1f}Q{SX:.1f} {SY-l-3.5:.1f} {SX+q*1.7:.1f} {SY-l:.1f}L{SX+q*.5:.1f} {SY-45}Z" transform="rotate({k} {SX:.1f} {SY:.1f})"/>'
    df=rg('hx_s',(0,'#fff6c8'),(.45,'#ffd95e'),(.82,'#ffa42e'),(1,'#f2701f'),ex='cx=".45" cy=".38" r=".66"')+rg('hx_h',(.2,'#ffc870',.5),(.7,'#ffa24a',.10),(1,'#ff9a3c',0))+rg('hx_r',(.3,'#ffcf55'),(1,'#f26a1e'),ex=f'gradientUnits="userSpaceOnUse" cx="{SX:.1f}" cy="{SY:.1f}" r="112"')+lg('hx_l',(0,'#fffaf0'),(.55,'#ffeecb'),(1,'#ffc873'))+lg('hx_a',(0,'#ff6a72'),(1,'#d11f36'),v=(0,0,1,1))+grao('hx_m','.10 .16',4,9,1.0,(.45,.22,.08),-.60)+f'<clipPath id="hx_c"><rect x="0" y="-40" width="600" height="{B+44}"/></clipPath>'
    let=''
    for g in L: e=bloco3(g,-5.5,7.5); let+=f'<g class="q">{P(e.buffer(2.6,join_style=1),"fill=%s#2a0f12%s"%(chr(34),chr(34)))}{P(e,"fill=%s#b3241c%s"%(chr(34),chr(34)))}{P(g.buffer(1.5,join_style=1),"fill=%s#2a0f12%s"%(chr(34),chr(34)))}{P(g,"fill=%surl(#hx_l)%s"%(chr(34),chr(34)))}<g filter="url(#hx_m)">{P(g)}</g></g>'
    ac=Polygon([(SX-2,SY-R-7),(SX+15,SY-R-25),(SX+25,SY-R-20),(SX+9,SY-R-3)]); ea=bloco3(ac,-3,4)
    sol=f'<g class="so"><circle cx="{SX:.1f}" cy="{SY:.1f}" r="120" fill="url(#hx_h)"/><g class="ro" style="transform-origin:{SX:.1f}px {SY:.1f}px" fill="url(#hx_r)">{ra}</g><circle cx="{SX:.1f}" cy="{SY:.1f}" r="{R+5}" fill="#2a0f12"/><circle cx="{SX:.1f}" cy="{SY:.1f}" r="{R+1.5}" fill="url(#hx_s)"/><path d="M{SX-22:.1f} {SY-12:.1f}A25 25 0 0 1 {SX-4:.1f} {SY-25:.1f}" stroke="#fffdf0" stroke-width="4" stroke-linecap="round" fill="none" opacity=".85"/></g>'
    fio=lambda q,w_:f'<path class="fi" pathLength="1" d="{q}" stroke="#15130f" stroke-width="{w_}" fill="none"/>'; o=M.B['heliopolis'](); i=o.index('<g data-nome="pipa"'); j=o.index('<g data-nome="letra de bloco"'); pipa=o[i:j].replace('he_','hx_').replace('url(#hx_b)','#fff3df')
    return '<defs>'+df+'</defs>'+fio('M60 52Q300 92 548 34',2)+fio('M60 42Q300 78 548 24',1.5)+pipa+f'<g clip-path="url(#hx_c)">{sol}</g>'+let+f'<g class="q">{P(ea.buffer(2.4),"fill=%s#2a0f12%s"%(chr(34),chr(34)))}{P(ea,"fill=%s#b3241c%s"%(chr(34),chr(34)))}{P(ac,"fill=%s#fff6e2%s"%(chr(34),chr(34)))}</g>'
Qt=chr(34); f_=lambda c:f'fill={Qt}{c}{Qt}'
def interlagos():   # o O é pneu; as letras deitam na velocidade e o vento corta o comeco do nome
    L=palavra('Kan','INTERLAG S'.replace(' ','I'),74,300,146,-1.2); O=8 if False else None; L=palavra('Kan','INTERLAG',74,0,0,-1); S=palavra('Kan','S',74,0,0); a1=max(g.bounds[2] for g in L); a0=min(g.bounds[0] for g in L); D=56; sb=S[0].bounds; tot=(a1-a0)+D+1+(sb[2]-sb[0]); x=300-tot/2; B=148; L=[AF.translate(g,x-a0,B) for g in L]; S=AF.translate(S[0],x+(a1-a0)+D+1-sb[0],B); cx=x+(a1-a0)+D/2+1; cy=B-D/2+2
    T=unary_union(L+[S]); T=AF.scale(T,1,1.08,origin=(300,B)); x0,y0,x1,y1=T.bounds; fx=unary_union([Polygon([(x0-30,y),(x0+(x1-x0)*q,y+h*.5),(x0-30,y+h)]) for y,h,q in((y0+12,5.4,.62),(y0+24,6,.50),(y0+36,6,.40),(y0+47,5,.30))]); C=T.difference(fx)
    o=M.B['interlagos'](); i=o.index('<g data-nome="letra"'); j=o.index('<path class="ps"'); e=bloco3(C,3.4,4.2); q=C.difference(AF.translate(C.buffer(-1.1),1.0,1.4)); ban=''.join(f'<path d="M{cx-9*math.cos(a)*0+math.cos(a)*9:.1f} {cy+math.sin(a)*9:.1f}L{cx+math.cos(a)*16:.1f} {cy+math.sin(a)*16:.1f}" stroke="#d9dde0" stroke-width="3.2" stroke-linecap="round"/>' for a in(k*math.pi*2/7 for k in range(7)))
    pneu=f'<g class="pn3" style="transform-origin:{cx:.1f}px {cy:.1f}px"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{D/2+1}" fill="#0b0b0d"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{D/2-2}" fill="#1d1e22"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{D/2-5.5}" fill="none" stroke="#ffd60a" stroke-width="2.600" stroke-dasharray="30 11.400"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="#3b3e44"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="#16171a"/>{ban}<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.500" fill="#c9ced3"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.400" fill="#d8242c"/></g><path d="M{cx-20:.1f} {cy-13:.1f}A24 24 0 0 1 {cx+4:.1f} {cy-23.5:.1f}" stroke="#fff" stroke-width="2" fill="none" opacity=".28" stroke-linecap="round"/>'
    nm=P(AF.translate(e,1.2,1.4).buffer(1.2),f_('#0b0b0d'))+P(e,f_('#8a3a00'))+P(C,f_('url(#in_l)'))+P(q,f_('#fffbd0')+' opacity=".9"')+f'<g filter="url(#in_b)">{P(C)}</g>'
    return o[:i]+f'<g class="nm">{nm}{pneu}</g>'+o[j:]
def morumbi():   # letra de metal larga e fina, com o O em circulo perfeito, na pedra do Designer
    o=M.B['morumbi'](); i=o.index('<g class="hz">'); L=palavra('Jos','MORUMBI',49,300,135,17); s=''
    hz='';lm=''
    for g in L:
        g=g.buffer(.25); x0,_,x1,_=g.bounds; cx=(x0+x1)/2; hz+=f'<g class="hz"><g clip-path="url(#mo_k)"><ellipse cx="{cx:.1f}" cy="119" rx="42" ry="40" fill="url(#mo_z)" style="mix-blend-mode:soft-light"/><ellipse cx="{cx:.1f}" cy="119" rx="34" ry="30" fill="url(#mo_z)" opacity=".42"/></g>{P(g.buffer(2.4),f_("#ffd391")+" filter=%surl(#mo_h)%s"%(Qt,Qt))}{P(g.buffer(1.3),f_("#fff0c8")+" filter=%surl(#mo_j)%s"%(Qt,Qt))}</g>'; lm+=f'<g class="lm">{P(AF.translate(g,1.2,1.7),f_("#3a2d19"))}{P(g,f_("url(#mo_l)"))}{P(g.difference(AF.translate(g,.6,.7)),f_("#fffdf2"))}</g>'
    return o[:i]+hz+lm
def ibirapuera_nome():   # cardapio de restaurante caro: italico de contraste, com a cauda do a
    L=palavra('Bod','Ibirapuera',63,298,196,-.4); x1=L[-1].bounds[2]; return ''.join(f'<g class="q">{P(g.buffer(.35),f_("#fbf6e6"))}</g>' for g in L)+f'<path class="cau" pathLength="1" d="M{x1-4:.1f} 194.500C{x1+10:.1f} 199 {x1+22:.1f} 186 {x1+12:.1f} 182.500C{x1+4:.1f} 181 {x1+3:.1f} 192 {x1+15:.1f} 195.500C{x1+28:.1f} 199 {x1+38:.1f} 193 {x1+48:.1f} 188" fill="none" stroke="#e3bd68" stroke-width="1.700" stroke-linecap="round"/>'
def jardins_nome():   # capital fina de portaria, com o J descendo ate virar o ramo
    L=palavra('Ital','JARDINS',86,300,140,15); return ''.join(f'<g class="q">{P(g.buffer(.45),f_("#f5ecd8"))}</g>' for g in L)
def pinheiros_nome():   # os pingos do i sao as lampadas do varal
    L=palavra('Gloo','Pinheiros',60,300,180,-.6); s=''; lz=''
    for c,g in zip('Pinheiros',L):
        if c=='i': ps=sorted(M.gs_(g),key=lambda q:q.bounds[1]); b=ps[0].bounds; g=unary_union(ps[1:]); X,Y=(b[0]+b[2])/2,(b[1]+b[3])/2; lz+=f'<g class="q"><circle cx="{X:.1f}" cy="{Y:.1f}" r="11" fill="url(#lampada)"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="4.800" fill="#ffd98a"/><circle cx="{X-1.2:.1f}" cy="{Y-1.4:.1f}" r="1.700" fill="#fff8e0"/></g>'
        s+=f'<g class="q">{P(g,f_("#f8f2e4"))}</g>'
    return s+lz
def santana_nome():   # aviacao dos anos 40: o A sem travessa e uma asa; filete aceso dentro da letra
    H=50; W=43; e=13.2; A=Polygon([(0,0),(W/2-e*.36,-H),(W/2+e*.36,-H),(W,0),(W-e,0),(W/2,-H+e*1.35),(e,0)]); X=0; L=[]
    for c in 'SANTANA':
        if c=='A': L.append(AF.translate(A,X,0)); X+=W-1.5
        else: g=palavra('Ombro',c,H/.8,0,0)[0]; g=AF.scale(g,1.25,1,origin=(0,0)); b=g.bounds; g=AF.scale(g,1,H/(b[3]-b[1]),origin=(0,0)); b=g.bounds; g=AF.translate(g,X-b[0]+(2 if c!='T' else -3),-b[3]); L.append(g); X+=b[2]-b[0]+(5 if c!='T' else -4)
    x0,x1=L[0].bounds[0],L[-1].bounds[2]; L=[AF.skew(AF.translate(g,300-(x0+x1)/2,182),xs=-9,origin=(300,182)) for g in L]; s='<defs>'+lg('sx',(0,'#ffffff'),(.48,'#c3ccd6'),(.52,'#8d99a8'),(1,'#e6ebf0'))+'</defs>'
    for g in L: m=g.buffer(-4.1); s+=f'<g class="q">{P(bloco3(g,2.6,3.2).buffer(2.2,join_style=2),f_("#0e1c36"))}{P(g,f_("url(#sx)"))}{P(g.buffer(-3.0),f_("#17366f"))}{P(m,f_("#f6f8fb"))}</g>'
    return s
