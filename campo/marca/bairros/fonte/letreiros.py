# Um letreiro por bairro. Aparece no canto de baixo, a direita, quando voce entra. Cada um com a cara do lugar, nenhum com a letra do outro.
import base64,random,math,json
import reta,bomb
D={}; W,H=1000,340
def T(x,y,s,f,t,ex=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{s}" {ex}>{t}</text>'
def rolo(txt,h,x1,y,cor,c=420,w=112,t=72,esp=92,sem=1,pingos=5,larg=None,alt=1.):
    S,l=reta.linha(txt,c=c,w=w,t=t,esp=esp,larg=larg,alt=alt); s=h/1000; r=random.Random(sem); G=[]
    for i,(ch,P) in enumerate(S): G.append(f'<g class="l" style="--i:{i}">'+f'<path d="{" ".join("M"+"L".join(f"{a:.0f} {-b:.0f}" for a,b in reta.casco(p))+"Z" for p in P)}"/></g>')
    ks=sorted(r.sample([i for i,(c_,_) in enumerate(S)],min(pingos,len(S)))); dr=[]
    for k in ks:
        P=S[k][1]; x0=min(a for p in P for a,_ in p); xh=x0+w*.62; L=r.uniform(130,360); e=r.uniform(8,13); y0=min(b for p in P for a,b in p if abs(a-xh)<w)
        dr.append(f'<path class="pingo" d="M{xh-e:.0f} 20 V{-y0+L*.55:.0f} a{e:.0f} {e*1.5:.0f} 0 0 0 {2*e:.0f} 0 V20Z"/>')
    return f'<g transform="translate({x1-l*s:.1f} {y}) scale({s})" fill="{cor}" filter="url(#rolo)">'+''.join(G)+''.join(dr)+'</g>'
def gordo(txt,h,x1,y,**k):
    d,L,tudo=bomb.svg(txt,**k); x0,y0,x2,y2=tudo.bounds; s=h/(y2-y0+120); return f'<g transform="translate({x1-(x2+75)*s:.1f} {y+(y0)*s:.1f}) scale({s:.4f})">{d}</g>'
D['grajau']=('Grajaú','pixo',rolo('GRAJAÚ',188,985,274,'#f6f2e8',c=430,w=128,t=80,esp=84,pingos=3,sem=5))
D['capao']=('Capão','bomb',gordo('CAPÃO',290,985,300,miolo='#ffcf1f',linha='#15161a',fora='#f7f4ea',sombra='#15161a',brilho='#fff8d8',sem=2))
def heli():
    ra=''.join(f'<path d="M0 0L{-14} -250L14 -250Z" transform="rotate({a})"/>' for a in range(-84,85,14)); t='HELIÓPOLIS'
    return f'<g transform="translate(700 236)"><g fill="#ff9d1e" opacity=".95">{ra}</g><circle r="150" fill="#ffc53a"/></g><path d="M250 92Q560 150 1000 60" stroke="#1b1a1d" stroke-width="5" fill="none"/><path d="M250 74Q600 118 1000 34" stroke="#1b1a1d" stroke-width="4" fill="none"/>'+T(982,276,138,'Luckiest','HELIÓPOLIS','text-anchor="end" fill="#e2421b" stroke="#1b1a1d" stroke-width="26" stroke-linejoin="round" paint-order="stroke" letter-spacing="1"')+T(982,276,138,'Luckiest','HELIÓPOLIS','text-anchor="end" fill="#ff5a2a" letter-spacing="1"')
D['heliopolis']=('Heliópolis','sol',heli())
def parai():
    r=random.Random(4); cor=['#c2603c','#2f8f86','#e0a526','#b4532f','#d8517a','#3c6fb0','#c2603c','#7aa03a','#e07b2c','#b4532f','#2f8f86','#d8a63a']; t='PARAISÓPOLIS'; x=190; o=''; w=66
    for i,c in enumerate(t):
        h=116+[0,26,8,40,14,46,20,58,30,66,40,74][i]; y=300-[0,8,18,24,36,42,54,60,70,78,88,96][i]; k=cor[i]
        tj=''.join(f'<path d="M{x} {y-h+q}h{w}" stroke="#0002" stroke-width="2"/>' for q in range(14,h,14)) if k in('#c2603c','#b4532f') else ''
        ex=f'<rect x="{x+14}" y="{y-h-26}" width="34" height="24" rx="3" fill="#2f6fc0"/><path d="M{x+10} {y-h-2}h42" stroke="#1b1a1d" stroke-width="4"/>' if i in(3,7,10) else f'<path d="M{x-4} {y-h}h{w+8}l-6 -9h{-w+4}z" fill="#8d9296"/>' if i in(1,5,8) else ''
        o+=f'<g class="l" style="--i:{i}">{ex}<rect x="{x}" y="{y-h}" width="{w}" height="{h+60}" fill="{k}"/>{tj}<path d="M{x} {y-h}v{h+60}" stroke="#0003" stroke-width="5"/>'+T(x+w/2,y-14,82,'Bungee',c,'text-anchor="middle" fill="#fff6e2" stroke="#1b1a1d" stroke-width="9" paint-order="stroke" stroke-linejoin="round"')+'</g>'; x+=w
    return f'<g clip-path="url(#chao)">{o}</g>'
D['paraisopolis']=('Paraisópolis','laje',parai())
D['jardins']=('Jardins','esnobe',f'<g fill="#f2e8d2"><g transform="translate(700 92)" fill="none" stroke="#d9c08a" stroke-width="1.6"><circle r="40"/><circle r="35" stroke-width=".7"/></g>'+T(700,110,52,'Cormorant','J','text-anchor="middle" fill="#d9c08a" font-weight="300"')+T(714,236,112,'Cormorant','JARDINS','class="abre" text-anchor="middle" font-weight="300" letter-spacing="19"')+'<path class="fio" d="M430 272H970" stroke="#d9c08a" stroke-width="1.4"/></g>')
def bras():
    st='M'+'L'.join(f'{(76 if i%2 else 58)*math.cos(i*math.pi/14):.1f} {(76 if i%2 else 58)*math.sin(i*math.pi/14):.1f}' for i in range(28))+'Z'
    return '<g transform="rotate(-3 720 190)"><rect x="438" y="52" width="540" height="262" fill="#0005" transform="translate(9 11)"/><rect x="438" y="52" width="540" height="262" fill="#ffdc1c"/><rect x="438" y="52" width="540" height="50" fill="#d6131d"/>'+T(708,90,38,'Luckiest','ATACADO E VAREJO','text-anchor="middle" fill="#fff" letter-spacing="3"')+T(728,290,206,'Luckiest','BRÁS','text-anchor="middle" fill="#d6131d" letter-spacing="2"')+f'</g><g transform="translate(412 244) rotate(-14)"><path d="{st}" fill="#1a3f9c"/>'+T(0,-2,36,'Luckiest','SÓ','text-anchor="middle" fill="#fff"')+T(0,30,34,'Luckiest','HOJE','text-anchor="middle" fill="#fff"')+'</g>'
D['bras']=('Brás','comércio',bras())
def paul():
    a=lambda x,h:f'<g transform="translate({x} 172)"><path d="M-13 0L-3 {-h}H3L13 0M-13 0'+''.join(f'M{-13+10*q/h:.1f} {-q}L{13-10*(q+16)/h:.1f} {-q-16}M{13-10*q/h:.1f} {-q}L{-13+10*(q+16)/h:.1f} {-q-16}' for q in range(0,h-20,16))+f'" stroke="#e8e6e0" stroke-width="2.4" fill="none"/><path d="M0 {-h}V{-h-26}" stroke="#d4232a" stroke-width="4"/><circle class="pisca" cy="{-h-30}" r="6" fill="#ff3b33"/></g>'
    return a(628,96)+a(767,122)+a(906,80)+T(985,286,146,'Archivo','PAULISTA','text-anchor="end" fill="#f4f2ec" letter-spacing="-7"')+'<path d="M242 304H982" stroke="#d4232a" stroke-width="12"/>'
D['paulista']=('Paulista','avenida',paul())
D['augusta']=('Augusta','neon','<g class="neon">'+T(960,240,200,'Yellowtail','Augusta','text-anchor="end" fill="none" stroke="#ff2f86" stroke-width="9" filter="url(#brilho)" opacity=".95"')+T(960,240,200,'Yellowtail','Augusta','text-anchor="end" fill="none" stroke="#ffd9ea" stroke-width="3.2"')+'</g><g class="neon2"><path d="M420 286C560 262 760 262 950 282l-26 -16m26 16l-28 12" fill="none" stroke="#19d3ff" stroke-width="7" filter="url(#brilho)"/><path d="M420 286C560 262 760 262 950 282l-26 -16m26 16l-28 12" fill="none" stroke="#dffaff" stroke-width="2.6"/></g>')
D['centro']=('Centro','letreiro de latão','<g>'+''.join(f'<path d="M700 178L{700+640*math.cos(math.radians(a)):.0f} {178+640*math.sin(math.radians(a)):.0f}" stroke="#d2a24c" stroke-width="1.6" opacity=".55" clip-path="url(#leque)"/>' for a in range(180,361,6))+T(985,276,150,'Limelight','CENTRO','text-anchor="end" fill="#3b2508" letter-spacing="2" transform="translate(5 6)"')+T(985,276,150,'Limelight','CENTRO','text-anchor="end" fill="url(#latao)" stroke="#6d4a16" stroke-width="1.4" letter-spacing="2"')+'<path d="M330 296H982M330 305H982" stroke="#d2a24c" stroke-width="3"/></g>')
def lib():
    g=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r*2.1}" fill="#ffe9c0" opacity=".20"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff6df"/><path d="M{x-r*.55} {y-r*.92}h{r*1.1}" stroke="#1b1a1d" stroke-width="6"/>'
    return '<g transform="translate(-10 0) scale(.96)"><path d="M296 350V56M296 74C330 40 372 58 372 92M296 74C262 40 220 58 220 92" stroke="#c4171f" stroke-width="13" fill="none" stroke-linecap="round"/>'+g(372,120,27)+g(220,120,27)+g(296,176,31)+'</g>'+T(985,238,86,'Dela','LIBERDADE','text-anchor="end" fill="#f7f2e8" letter-spacing="-1"')+T(983,298,42,'DelaJ','リベルダーデ','text-anchor="end" fill="#e8313a" letter-spacing="14"')
D['liberdade']=('Liberdade','luminária',lib())
D['perdizes']=('Perdizes','placa de rua','<g><rect x="452" y="92" width="526" height="206" rx="13" fill="#0006" transform="translate(6 9)"/><rect x="452" y="92" width="526" height="206" rx="13" fill="#1d3f8f"/><rect x="452" y="92" width="526" height="206" rx="13" fill="url(#esmalte)"/><rect x="463" y="103" width="504" height="184" rx="8" fill="none" stroke="#f2f1ea" stroke-width="4.5"/>'+T(715,238,132,'Saira','Perdizes','text-anchor="middle" fill="#f6f5ee" font-weight="700"')+''.join(f'<circle cx="{x}" cy="195" r="6" fill="#8b8f94" stroke="#0005" stroke-width="2"/>' for x in(478,952))+'<path d="M452 150l14 6 4 13-10 9-8 -2zM940 298l8 -13 15 3 5 10z" fill="#2b2622"/></g>')
D['pinheiros']=('Pinheiros','bar',T(985,266,104,'Syne','pinheiros','text-anchor="end" fill="#f5efe2" font-weight="800" letter-spacing="-3"')+'<g transform="translate(890 112) rotate(-12)"><circle r="58" fill="#ff5a2e"/>'+T(0,-4,18,'Syne','mesa','text-anchor="middle" fill="#1c1713" font-weight="800"')+T(0,17,18,'Syne','só fora','text-anchor="middle" fill="#1c1713" font-weight="800"')+'</g>')
D['ibirapuera']=('Ibirapuera','marquise','<path d="M182 250C120 170 250 96 360 130C450 158 470 84 590 74C720 62 730 128 830 108C960 82 1010 170 968 236C930 298 820 268 730 292C600 326 560 270 450 292C330 316 230 310 182 250Z" fill="#1f8a55"/><path d="M182 250C120 170 250 96 360 130C450 158 470 84 590 74C720 62 730 128 830 108C960 82 1010 170 968 236" fill="none" stroke="#f4f2e8" stroke-width="9" stroke-linecap="round"/>'+T(588,234,124,'Righteous','Ibirapuera','text-anchor="middle" fill="#f7f5ec"'))
def moru():
    r=random.Random(9); o=''
    for j in range(15):
        x=372
        while x<978: w=r.uniform(26,110); w=min(w,978-x); v=r.randint(38,62); o+=f'<rect x="{x:.0f}" y="{70+j*16}" width="{w-1:.0f}" height="15" fill="rgb({v+16},{v+9},{v})"/>'; x+=w
    return f'<rect x="372" y="70" width="606" height="240" fill="#1d1916"/>{o}<rect x="372" y="70" width="606" height="240" fill="url(#sombraalta)"/>'+T(684,216,84,'Mont','MORUMBI','class="acende" text-anchor="middle" fill="#fff3d6" font-weight="400" letter-spacing="17" filter="url(#halo)"')+T(684,216,84,'Mont','MORUMBI','text-anchor="middle" fill="#ece6da" font-weight="400" letter-spacing="17"')
D['morumbi']=('Morumbi','portaria',moru())
D['ipiranga']=('Ipiranga','balaústre',T(985,226,122,'Cinzel','IPIRANGA','text-anchor="end" fill="#6b4310" font-weight="700" transform="translate(4 5)"')+T(985,226,122,'Cinzel','IPIRANGA','text-anchor="end" fill="#f3d98c" font-weight="700"')+'<g fill="#f3e3b8"><path d="M300 246H985V258H300ZM300 316H985V330H300Z"/>'+''.join(f'<path d="M{x} 258h18v6c0 6 -4 7 -4 12c0 8 8 10 8 20c0 9 -6 11 -6 16v4h-14v-4c0 -5 -6 -7 -6 -16c0 -10 8 -12 8 -20c0 -5 -4 -6 -4 -12z"/>' for x in range(312,970,37))+'</g>')
D['mooca']=('Mooca','cantina',f'<g transform="rotate(-5 700 200)">'+'<path d="M470 262C640 236 820 232 984 250C860 256 700 270 600 312C590 290 540 276 470 262Z" fill="#7c1522" stroke="#fbf2dc" stroke-width="9" stroke-linejoin="round"/>'+T(966,226,232,'Oleo','Mooca','text-anchor="end" fill="#7c1522" font-weight="700" stroke="#fbf2dc" stroke-width="24" stroke-linejoin="round" paint-order="stroke"')+'<path d="M470 262C640 236 820 232 984 250C860 256 700 270 600 312C590 290 540 276 470 262Z" fill="#7c1522"/></g>')
F57={'S':'01111 10000 10000 01110 00001 00001 11110','A':'01110 10001 10001 11111 10001 10001 10001','N':'10001 11001 10101 10011 10001 10001 10001','T':'11111 00100 00100 00100 00100 00100 00100','O':'01110 10001 10001 10001 10001 10001 01110','M':'10001 11011 10101 10101 10001 10001 10001','R':'11110 10001 10001 11110 10100 10010 10001'}
def led():
    q=8.6; cols=[]
    for c in 'SANTO AMARO': cols+=([[0]*7]*3 if c==' ' else [[int(l[i]) for l in F57[c].split()] for i in range(5)]+[[0]*7])
    n=len(cols)+3; x0=978-(n+1)*q-10; o=''
    for i in range(n):
        for j in range(-2,9): on=2<=i+0 and i-2<len(cols) and 0<=j<7 and cols[i-2][j]; o+=f'<circle cx="{x0+10+(i+.5)*q:.1f}" cy="{160+j*q*1.28:.1f}" r="{3.9 if on else 2.4}" fill="{"#ffae1a" if on else "#2b2113"}"/>'
    return f'<rect x="{x0-14:.0f}" y="112" width="{978-x0+16:.0f}" height="176" rx="16" fill="#0b0b0c"/><rect x="{x0-5:.0f}" y="121" width="{978-x0-2:.0f}" height="158" rx="9" fill="#120f0a"/><g transform="translate(0 8)">{o}</g>'
D['santo_amaro']=('Santo Amaro','letreiro de ônibus',led())
def inter():
    x=''.join(f'<rect x="{330+i*22}" y="{262+j*16}" width="22" height="16" fill="{"#f4f2ec" if (i+j)%2 else "#121214"}"/>' for i in range(30) for j in range(3)); return f'<g transform="skewX(-9) translate(28 0)">{x}<path d="M150 150H330M90 182H300M190 214H310" stroke="#e8222b" stroke-width="9"/>'+T(985,238,150,'Racing','INTERLAGOS','text-anchor="end" fill="#121214" transform="translate(6 7)" textLength="650" lengthAdjust="spacingAndGlyphs"')+T(985,238,150,'Racing','INTERLAGOS','text-anchor="end" fill="#ffd400" textLength="650" lengthAdjust="spacingAndGlyphs"')+'</g>'
D['interlagos']=('Interlagos','corrida',inter())
def sant():
    asa=''.join(f'<path d="M{60+0} {i*15}C{150} {i*15-26} {250-i*18} {i*15-34} {300-i*34} {i*15-46+i*3}C{250-i*26} {i*15+4} {150-i*8} {i*15+16} 60 {i*15+13}Z"/>' for i in range(5)); return f'<g transform="translate(690 108)" fill="url(#prata)" stroke="#2a2d33" stroke-width="2.5">{asa}<g transform="scale(-1 1)">{asa}</g><circle cy="26" r="66" fill="#1f4fa3" stroke="#e3e6ea" stroke-width="7"/><path d="M0 -26V78M-46 16L0 34L46 16M-18 66L0 72L18 66" stroke="#f4f5f7" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>'+T(690,302,124,'Contrail','SANTANA','text-anchor="middle" fill="#f1f3f5" stroke="#1b2a49" stroke-width="16" paint-order="stroke" letter-spacing="8"')
D['santana']=('Santana','campo de aviação',sant())
D['diadema']=('Diadema','chapa','<rect x="424" y="86" width="556" height="220" fill="#0006" transform="translate(6 9)"/><rect x="424" y="86" width="556" height="220" fill="url(#chapa)"/><g clip-path="url(#faixa)">'+''.join(f'<path d="M{400+i*44} 306l40 -34h22l-40 34z" fill="#17181a"/>' for i in range(15))+'</g>'+T(702,244,160,'Stencil','DIADEMA','text-anchor="middle" fill="#17181a" font-weight="900" textLength="462" lengthAdjust="spacingAndGlyphs"')+''.join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="#d9dde0" stroke="#5c6166" stroke-width="2.5"/>' for x in(442,962) for y in(104,254)))
def baixa():
    o=''.join(f'<path d="M280 {286+k*22}'+''.join(f'q22 -22 44 0t44 0' for _ in range(8))+f'V{297+k*22}'+''.join(f'q-22 22 -44 0t-44 0' for _ in range(8))+'Z" fill="'+('#f7f3e8' if k%2==0 else '#0f3b52')+'"/>' for k in range(2)); return '<circle cx="640" cy="164" r="118" fill="url(#poente)"/>'+T(972,254,190,'Shrik','Baixada','text-anchor="end" fill="#fff4dc" stroke="#0f3b52" stroke-width="22" paint-order="stroke" stroke-linejoin="round"')+o
D['baixada']=('Baixada','orla',baixa())
ORD=['grajau','jardins','bras','capao','paulista','augusta','centro','liberdade','perdizes','pinheiros','ibirapuera','morumbi','paraisopolis','heliopolis','ipiranga','mooca','santo_amaro','interlagos','santana','diadema','baixada']
DEFS='''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="rolo" x="-5%" y="-20%" width="110%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".5 .05" numOctaves="3" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -7 6.1" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>
<filter id="brilho" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="16" result="a"/><feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/><feMerge><feMergeNode in="a"/><feMergeNode in="a"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="halo" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="14" result="a"/><feMerge><feMergeNode in="a"/><feMergeNode in="a"/></feMerge></filter>
<linearGradient id="latao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset=".45" stop-color="#d9a544"/><stop offset=".52" stop-color="#8f6120"/><stop offset="1" stop-color="#f0c566"/></linearGradient>
<linearGradient id="esmalte" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="sombraalta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient>
<linearGradient id="prata" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fafbfc"/><stop offset="1" stop-color="#9aa3ad"/></linearGradient>
<linearGradient id="chapa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9b92c"/><stop offset=".5" stop-color="#f5cb42"/><stop offset="1" stop-color="#cf9a16"/></linearGradient>
<linearGradient id="poente" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb52e"/><stop offset="1" stop-color="#ff4f5e"/></linearGradient>
<clipPath id="leque"><path d="M330 40H985V150H330Z"/></clipPath><clipPath id="faixa"><rect x="424" y="272" width="556" height="34"/></clipPath><clipPath id="chao"><rect x="150" y="0" width="850" height="322"/></clipPath></defs></svg>'''
FT=dict(Cormorant=[('cormorant-garamond',300)],Luckiest=[('luckiest-guy',400)],Archivo=[('archivo-black',400)],Yellowtail=[('yellowtail',400)],Limelight=[('limelight',400)],Dela=[('dela-gothic-one',400)],Saira=[('saira-condensed',700)],Syne=[('syne',800)],Righteous=[('righteous',400)],Mont=[('montserrat',400)],Cinzel=[('cinzel',700)],Oleo=[('oleo-script',700)],Racing=[('racing-sans-one',400)],Contrail=[('contrail-one',400)],Stencil=[('big-shoulders-stencil-display',900)],Shrik=[('shrikhand',400)],Bungee=[('bungee',400)],Overpass=[('overpass',400),('overpass',700)])
def fontes():
    o=''
    for n,l in FT.items():
        for p,w in l: o+=f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'/home/claude/letra3/f/node_modules/@fontsource/{p}/files/{p}-latin-{w}-normal.woff2','rb').read()).decode()}) format('woff2')}}\n"
    import glob,io; from fontTools.ttLib import TTFont; from fontTools import subset; alvo='リベルダーデ'
    for q in glob.glob('/home/claude/letra3/f/node_modules/@fontsource/dela-gothic-one/files/*japanese*normal.woff2')+glob.glob('/home/claude/letra3/f/node_modules/@fontsource/dela-gothic-one/files/*-[0-9]*-400-normal.woff2'):
        f=TTFont(q)
        if all(ord(c) in f.getBestCmap() for c in 'リベ'):
            op=subset.Options(); op.flavor='woff2'; s=subset.Subsetter(op); s.populate(text=alvo); s.subset(f); b=io.BytesIO(); f.flavor='woff2'; f.save(b); o+=f"@font-face{{font-family:DelaJ;src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}\n"; print('japones',q.split('/')[-1]); break
    return o
def svgde(k): return f'<svg viewBox="150 0 850 340" role="img" aria-label="{D[k][0]}">{D[k][2]}</svg>'
if __name__=='__main__':
    F=fontes(); open('pg/fontes.css','w').write(F); AN=dict(grajau='pinta',capao='pula',jardins='abre',bras='bate',paulista='passa',augusta='acende',centro='brilha',liberdade='sobe',perdizes='balanca',pinheiros='entra',ibirapuera='passa',morumbi='halo',paraisopolis='empilha',heliopolis='sol',ipiranga='brilha',mooca='pula',santo_amaro='led',interlagos='corre',santana='sobe',diadema='bate',baixada='onda')
    c=''.join(f'<div class="c">{svgde(k)}</div>' for k in ORD); open('g.html','w').write(f'<meta charset="utf-8"><style>{F}body{{margin:0;background:#2b2e33;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px;width:1784px}}.c{{background:linear-gradient(160deg,#5b5e5f,#33363b);height:240px;display:flex;align-items:end;justify-content:end}}svg{{width:100%;height:100%}}</style>{DEFS}{c}')
    let=''.join(f'<div class="lt {AN[k]}" id="l-{k}">{svgde(k)}</div>' for k in ORD); bt=''.join(f'<button data-k="{k}">{D[k][0]}</button>' for k in ORD)
    open('pg/index.html','w').write(open('molde.html').read().replace('%DEFS%',DEFS).replace('%LET%',let).replace('%BT%',bt).replace('%ORD%',json.dumps(ORD)))
