"""Mostradores (5 conjuntos, dia e noite), ponteiros, luzes de aviso, telas de rádio e multimídia. Desenho em SVG, fotografado pelo Chrome (Playwright). Tudo inventado.
Saída: painel/<id>_cor (com luz do dia), painel/<id>_luz (só o que acende à noite), painel/ponteiros, painel/avisos, tela/*, e painel/mostradores.json com centro, ângulos e escala de cada ponteiro."""
from comum import *
from comum import _grava
from PIL import Image
import io, math, base64
W,H=1600,500; M=(.248,.0775); PX=W/M[0]
B64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
FT=os.path.join(RAIZ,'..','..','filme'); FONTES=''.join(f"@font-face{{font-family:BC;font-weight:{w};src:url(data:font/ttf;base64,{B64(os.path.join(FT,a))})}}" for w,a in ((500,'BC-Medium.ttf'),(600,'BC-SemiBold.ttf'),(700,'BC-Bold.ttf')))
def fotos(L):
    from playwright.sync_api import sync_playwright
    o=[]
    with sync_playwright() as p:
        exe=os.environ.get('CHROME','/usr/bin/google-chrome'); b=p.chromium.launch(executable_path=exe if os.path.exists(exe) else None,args=['--no-sandbox']); pg=b.new_page()
        for w,h,svg in L:
            pg.set_viewport_size(dict(width=w,height=h)); pg.set_content(f"<style>{FONTES}*{{margin:0}}body{{background:transparent}}svg{{display:block}}</style><svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{svg}</svg>"); pg.evaluate('document.fonts.ready'); o.append(np.array(Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA')).astype(np.float32)/255)
        b.close()
    return o
pol=lambda cx,cy,r,a:(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a)))
def traco(cx,cy,r0,r1,a,l,c): (x0,y0),(x1,y1)=pol(cx,cy,r0,a),pol(cx,cy,r1,a); return f"<line x1='{x0:.2f}' y1='{y0:.2f}' x2='{x1:.2f}' y2='{y1:.2f}' stroke='{c}' stroke-width='{l}'/>"
def arco(cx,cy,r,a0,a1,l,c,extra=''): (x0,y0),(x1,y1)=pol(cx,cy,r,a0),pol(cx,cy,r,a1); g=1 if abs(a1-a0)>180 else 0; s=1 if a1<a0 else 0; return f"<path d='M{x0:.2f},{y0:.2f}A{r},{r} 0 {g} {s} {x1:.2f},{y1:.2f}' fill='none' stroke='{c}' stroke-width='{l}' {extra}/>"
def txt(x,y,t,s,c,f='BC',w=600,anc='middle',ex=''): return f"<text x='{x:.1f}' y='{y:.1f}' font-family='{f}' font-weight='{w}' font-size='{s}' fill='{c}' text-anchor='{anc}' dominant-baseline='central' {ex}>{t}</text>"
def escala(cx,cy,r,a0,a1,v0,v1,maior,menor,c,fs,cv=None,verm=None,rot=lambda v:f'{v:g}',rt=.70,l=(5,2.2),cp=(.17,.09),f='BC',w=600,rini=1.):
    s=''; n=int(round((v1-v0)/menor)); R=r*rini
    for i in range(n+1):
        v=v0+i*menor; a=a0+(a1-a0)*i/n; g=abs(v/maior-round(v/maior))<1e-6; cc=cv if verm is not None and v>=verm-1e-6 else c; s+=traco(cx,cy,R,R-r*(cp[0] if g else cp[1]),a,l[0] if g else l[1],cc)
        if g and rot(v)!='' : x,y=pol(cx,cy,r*rt,a); s+=txt(x,y,rot(v),fs,cc,f,w)
    return s
# ---- símbolos de aviso, desenhados numa grade de 100
def icone(n,c):
    S=f"fill='none' stroke='{c}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'"; Fz=f"fill='{c}'"; t=lambda x,y,q,s:txt(x,y,q,s,c,w=700)
    farol=f"<path d='M48,22C22,22 14,36 14,50S22,78 48,78C54,60 54,40 48,22Z' {S}/>"
    return {'seta_e':f"<path d='M8,50L46,16V36H92V64H46V84Z' {Fz}/>",'seta_d':f"<path d='M92,50L54,16V36H8V64H54V84Z' {Fz}/>",
     'farol_alto':farol+''.join(f"<path d='M62,{y}H92' {S}/>" for y in (26,42,58,74)),'farol_baixo':farol+''.join(f"<path d='M62,{y}L90,{y+10}' {S}/>" for y in (22,38,54,70)),
     'oleo':f"<path d='M20,44L34,56H46L50,48H66L90,36L70,72H34V56M20,44L12,40M50,48V38M42,38H58' {S}/><circle cx='91' cy='52' r='5' {Fz}/>",
     'bateria':f"<path d='M12,34H88V80H12ZM22,34V24H36V34M64,34V24H78V34M24,56H38M62,56H78M70,48V64' {S}/>",
     'motor':f"<path d='M30,38H40V28H32M40,28H62H54V38H66L74,48H80V42H88V74H80V66H74V78H42L32,68H24V56M24,68V44M14,44V68M14,56H24M24,46H30V38' {S}/>",
     'freio_mao':f"<circle cx='50' cy='50' r='27' {S}/><path d='M22,18C6,34 6,66 22,82M78,18C94,34 94,66 78,82M50,36V54' {S}/><circle cx='50' cy='65' r='4.6' {Fz}/>",
     'abs':f"<circle cx='50' cy='50' r='29' {S}/><path d='M20,18C4,34 4,66 20,82M80,18C96,34 96,66 80,82' {S}/>"+t(50,51,'ABS',29),
     'airbag':f"<circle cx='38' cy='20' r='8' {Fz}/><path d='M34,38L38,66H62L78,88M20,34V72L30,84H44' {S}/><circle cx='64' cy='46' r='14' {S}/>",
     'cinto':f"<circle cx='50' cy='20' r='10' {Fz}/><path d='M30,84V52C30,40 40,38 50,38S70,40 70,52V84M34,44L70,78' {S}/>",
     'combustivel':f"<path d='M20,84V20H56V84M12,84H64M28,30H48V46H28ZM56,40H66V70C66,80 82,80 82,70V40L70,26' {S}/>",
     'temperatura':f"<path d='M50,60V16M50,18H64M50,32H64M50,46H64M10,70C18,62 24,78 32,70M68,70C76,62 82,78 90,70M10,86C22,78 30,94 42,86S66,78 90,86' {S}/><circle cx='50' cy='66' r='9' {Fz}/>",
     'porta':f"<path d='M34,18H66L72,36V78H28V36ZM28,44L8,62M72,44L92,62' {S}/>",'neblina':f"<path d='M56,22C78,22 86,36 86,50S78,78 56,78C50,60 50,40 56,22ZM42,30L12,34M42,50L12,54M42,70L12,74M27,20C35,34 19,46 27,58S19,74 27,86' {S}/>",
     'pneu':f"<path d='M24,78C4,56 14,30 26,18M76,78C96,56 86,30 74,18M22,80H78M34,80V88M50,80V88M66,80V88M50,30V52' {S}/><circle cx='50' cy='65' r='4.6' {Fz}/>",
     'estabilidade':f"<path d='M28,44L34,26H66L72,44V58H28ZM34,66C20,72 44,82 28,92M70,66C56,72 80,82 64,92' {S}/>",'imobilizador':f"<circle cx='30' cy='50' r='16' {S}/><path d='M46,50H88V64M72,50V62' {S}/>"}[n]
COR=dict(seta_e='#19d94b',seta_d='#19d94b',farol_alto='#2b7bff',farol_baixo='#19d94b',oleo='#ff2414',bateria='#ff2414',motor='#ffa400',freio_mao='#ff2414',abs='#ffa400',airbag='#ff2414',cinto='#ff2414',combustivel='#ffa400',temperatura='#ff2414',porta='#ff2414',neblina='#19d94b',pneu='#ffa400',estabilidade='#ffa400',imobilizador='#ff2414')
NOM=list(COR)
def apagados(av,c): return ''.join(f"<g transform='translate({x-s/2},{y-s/2}) scale({s/100})'>{icone(n,c)}</g>" for n,(x,y,s) in av.items())
def fundo(d,a='#0b0b0c',b='#040405'): return "" if not d else f"<defs><radialGradient id='f' cx='.5' cy='.35' r='.8'><stop offset='0' stop-color='{a}'/><stop offset='1' stop-color='{b}'/></radialGradient></defs><rect width='{W}' height='{H}' fill='url(#f)'/>"
def aro(cx,cy,r,d,l=10,c=('#c9cbcd','#3a3b3d','#8f9193')):
    if not d: return ''
    i=f'a{int(cx)}{int(r)}'; return f"<defs><linearGradient id='{i}' x1='0' y1='0' x2='.4' y2='1'><stop offset='0' stop-color='{c[0]}'/><stop offset='.5' stop-color='{c[1]}'/><stop offset='1' stop-color='{c[2]}'/></linearGradient></defs><circle cx='{cx}' cy='{cy}' r='{r+l/2}' fill='none' stroke='url(#{i})' stroke-width='{l}'/><circle cx='{cx}' cy='{cy}' r='{r-1}' fill='none' stroke='#000' stroke-opacity='.65' stroke-width='5'/>"
Fsim=lambda cx,cy,s,c,n:f"<g transform='translate({cx-s/2},{cy-s/2}) scale({s/100})'>{icone(n,c)}</g>"
J={}
def reg(i,p,av,**k): J[i]=dict(metros=M,ponteiros={n:dict(c=[round(cx/W,5),round(cy/H,5)],r=round(r/W,5),a=[a0,a1],v=[v0,v1],estilo=e) for n,(cx,cy,r,a0,a1,v0,v1,e) in p.items()},avisos={n:[round(x/W,5),round(y/H,5),round(s/W,5)] for n,(x,y,s) in av.items()},**k)
def anos70(d):
    c='#e9e2c8' if d else '#ffb35a'; v='#d23a1c' if d else '#ff4a20'; s=fundo(d,'#15130f','#070605')
    p=dict(kmh=(420,250,212,225,-45,0,160,0),rpm=(930,250,150,225,-45,0,6000,0),comb=(1300,170,118,150,30,0,1,0),temp=(1300,410,118,150,30,0,1,0)); av=dict(seta_e=(690,90,46),seta_d=(690,410,46),farol_alto=(690,170,46),oleo=(690,250,46),bateria=(690,330,46),freio_mao=(1130,440,46))
    if d: s+=''.join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#0a0908'/>" for x,y,r in ((420,250,218),(930,250,156)))+"<rect x='1165' y='38' width='270' height='190' rx='14' fill='#0a0908'/><rect x='1165' y='278' width='270' height='190' rx='14' fill='#0a0908'/>"
    s+=escala(420,250,206,225,-45,0,160,20,5,c,40,rt=.66,w=500,l=(6,2.4),cp=(.15,.08))+txt(420,186,'km/h',26,c,w=500)+escala(930,250,146,225,-45,0,60,10,5,c,31,v,50,rt=.62,w=500,l=(5,2.4))+txt(930,322,'rpm x100',19,c,w=500)
    for cy,a,b,n in ((170,'0','1','combustivel'),(410,'F','Q','temperatura')): s+=escala(1300,cy,118,150,30,0,4,2,1,c,1,rot=lambda v:'',l=(6,3))+arco(1300,cy,112,54 if n=='temperatura' else 150,30 if n=='temperatura' else 132,9,v)+txt(1208,cy+8,a,28,c,w=500)+txt(1392,cy+8,b,28,c,w=500)+Fsim(1300,cy+34,30,c,n)
    s+=(f"<rect x='362' y='322' width='116' height='30' rx='3' fill='#050505' stroke='#4a463c' stroke-width='2'/>" if d else '')+txt(420,338,'0 8 4 2 1 7',24,'#e9e2c8' if d else '#7a5a30',w=500)
    s+=aro(420,250,212,d,12)+aro(930,250,150,d,10); s+=apagados(av,'#1d1b17') if d else ''; reg('painel_70',p,av,nome='anos 70',luz=[1.,.62,.28]); return s
def anos80(d):
    c='#f1f1ee' if d else '#7dff9a'; v='#e2341d' if d else '#ff5028'; s=fundo(d,'#101112','#08090a')
    if d: s+="<rect x='70' y='34' width='1460' height='432' rx='22' fill='#0b0c0d' stroke='#222427' stroke-width='5'/>"+''.join(f"<path d='M{x},44V456' stroke='#1b1d20' stroke-width='4'/>" for x in (640,960))
    p=dict(kmh=(365,300,232,205,-25,0,200,1),rpm=(1235,300,232,205,-25,0,7000,1),comb=(800,172,92,150,30,0,1,1),temp=(800,336,92,150,30,0,1,1)); av=dict(seta_e=(690,72,40),seta_d=(910,72,40),oleo=(690,432,40),bateria=(745,432,40),freio_mao=(800,432,40),farol_alto=(855,432,40),motor=(910,432,40))
    s+=escala(365,300,232,205,-25,0,200,20,10,c,36,rt=.72,w=600,l=(8,3.5),cp=(.10,.10))+txt(365,236,'km/h',26,c)+escala(1235,300,232,205,-25,0,7,1,.25,c,46,v,6,rt=.72,l=(8,3),cp=(.12,.07))+arco(1235,300,226,8.6,-25,11,v)+txt(1235,236,'rpm x1000',24,c)
    for cy,a,b,n in ((172,'0','1/1','combustivel'),(336,'C','H','temperatura')): s+=escala(800,cy,92,150,30,0,4,2,1,c,1,rot=lambda v:'',l=(7,4))+arco(800,cy,88,150 if n=='combustivel' else 54,134 if n=='combustivel' else 30,10,v)+txt(722,cy-18,a,23,c)+txt(878,cy-18,b,23,c)+Fsim(800,cy+34,26,c,n)
    s+=(f"<rect x='287' y='368' width='156' height='38' rx='3' fill='#030303' stroke='#33363a' stroke-width='2'/>" if d else '')+txt(365,388,'1 3 0 4 2 6',30,'#f1f1ee' if d else '#4a9a5c',w=600); s+=apagados(av,'#1c1e20') if d else ''; reg('painel_80',p,av,nome='anos 80',luz=[.45,1.,.55]); return s
def anos2000(d): # centros e raios iguais aos do quadro modelado em interior.py
    c='#f4f4f4' if d else '#ff9a3c'; v='#ff2a1a' if d else '#ff2a10'; s=fundo(d,'#0d0e10','#050506'); x1,x2,x3=[800+u*PX for u in (-.062,.036,.092)]; r=.034*PX; q=.019*PX
    p=dict(kmh=(x1,250,r,225,-45,0,200,2),rpm=(x2,250,r,225,-45,0,8000,2),comb=(x3,250,q*.80,150,30,0,1,2),temp=(x3,250,q*.80,210,330,0,1,2)); av=dict(seta_e=(662,120,42),seta_d=(770,120,42),farol_alto=(716,120,42),abs=(690,190,42),airbag=(742,190,42),oleo=(690,310,42),bateria=(742,310,42),motor=(690,372,42),freio_mao=(742,372,42),porta=(716,434,42),combustivel=(x3,206,28),cinto=(1216,420,40))
    if d: s+=''.join(f"<circle cx='{x}' cy='250' r='{k}' fill='#060607'/><circle cx='{x}' cy='250' r='{k*.60}' fill='#0c0d0f'/>" for x,k in ((x1,r),(x2,r),(x3,q)))
    s+=escala(x1,250,r*.95,225,-45,0,200,20,10,c,35,rt=.70,w=700,l=(6,3),cp=(.13,.08))+txt(x1,176,'km/h',22,c,w=500)+escala(x2,250,r*.95,225,-45,0,8,1,.2,c,43,v,6.4,rt=.70,w=700,l=(6,2.4),cp=(.13,.07))+arco(x2,250,r*.93,225-270*.8,-45,8,v)+txt(x2,176,'rpm x1000',20,c,w=500)
    for a0,a1,a,b,n in ((150,30,'R','1','combustivel'),(210,330,'60','120','temperatura')): k=1 if n=='combustivel' else -1; z=a0+(a1-a0)*(0 if k>0 else .8); s+=escala(x3,250,q*.88,a0,a1,0,4,2,1,c,1,rot=lambda v:'',l=(5,3),cp=(.16,.10))+arco(x3,250,q*.85,z,z+(a1-a0)*.2,7,v)+''.join(txt(*pol(x3,250,q*.55,w_),t_,18,c) for w_,t_ in ((a0,a),(a1,b)))+(Fsim(x3,292,24,c,n) if k<0 else '')
    s+=f"<rect x='{x1-74}' y='342' width='148' height='56' rx='6' fill='{'#4d5a3c' if d else '#8a3a08'}'/>"+aro(x1,250,r,d,7,('#9fa2a6','#2a2b2d','#6b6d70'))+aro(x2,250,r,d,7,('#9fa2a6','#2a2b2d','#6b6d70'))+aro(x3,250,q,d,6,('#9fa2a6','#2a2b2d','#6b6d70')); s+=apagados(av,'#1a1b1e') if d else ''
    reg('painel_2000',p,av,nome='anos 2000',luz=[1.,.52,.16],textos=[dict(id='odo',x=x1/W,y=360/H,t=26/W,cor='#10140a',cor_noite='#1c0a00',ex='084217'),dict(id='trip',x=x1/W,y=384/H,t=18/W,cor='#10140a',cor_noite='#1c0a00',ex='312.4')]); return s
def anos2014(d):
    c='#f7f8f8' if d else '#ffffff'; v='#ff3426'; s=fundo(d,'#0c0d0f','#030304'); p=dict(kmh=(1190,250,222,220,-40,0,240,3),rpm=(410,250,222,220,-40,0,8000,3)); av=dict(seta_e=(655,70,46),seta_d=(945,70,46),farol_baixo=(728,66,38),farol_alto=(800,66,38),neblina=(872,66,38),motor=(655,440,36),abs=(703,440,36),airbag=(751,440,36),estabilidade=(799,440,36),pneu=(847,440,36),freio_mao=(895,440,36),bateria=(943,440,36),oleo=(655,392,34),cinto=(943,392,34),combustivel=(655,344,34),temperatura=(943,344,34))
    if d:
        for x in (410,1190): s+=f"<defs><radialGradient id='g{x}'><stop offset='.55' stop-color='#141619'/><stop offset='.78' stop-color='#08090a'/><stop offset='1' stop-color='#1a1c1f'/></radialGradient></defs><circle cx='{x}' cy='250' r='228' fill='url(#g{x})'/><circle cx='{x}' cy='250' r='122' fill='#050506' stroke='#3f4347' stroke-width='3'/>"
        s+="<rect x='676' y='104' width='248' height='226' rx='10' fill='#010102' stroke='#15171a' stroke-width='4'/>"
    s+=escala(410,250,214,220,-40,0,8,1,.25,c,44,v,6.25,rt=.73,l=(6,2.6),cp=(.10,.055))+arco(410,250,211,220-260*6.25/8,-40,7,v)+txt(410,196,'rpm x1000',19,c,w=500)+escala(1190,250,214,220,-40,0,240,20,5,c,33,rt=.75,l=(6,2.2),cp=(.10,.05))+txt(1190,196,'km/h',22,c,w=500)+aro(410,250,226,d,9,('#d4d7da','#4b4e52','#9a9da1'))+aro(1190,250,226,d,9,('#d4d7da','#4b4e52','#9a9da1')); s+=apagados(av,'#15161a') if d else ''
    T=lambda i,x,y,t,ex,**k:dict(id=i,x=x/W,y=y/H,t=t/W,cor='#dfe9f2',cor_noite='#dfe9f2',ex=ex,**k); reg('painel_2014',p,av,nome='anos 2014',luz=[1,1,1],textos=[T('hora',726,128,24,'14:32'),T('ext',876,128,24,'23 °C'),T('vel',800,196,76,'0'),T('odo',800,314,20,'048 217 km')],barras=[dict(id='comb',x=690/W,y=286/H,l=100/W,h=9/H,n=8),dict(id='temp',x=810/W,y=286/H,l=100/W,h=9/H,n=8)]); return s
def ano2026(d):
    s=("<rect width='1600' height='500' fill='#010102'/>" if d else '')
    if d: reg('painel_2026',{},dict(seta_e=(560,56,48),seta_d=(1040,56,48),farol_baixo=(640,54,34),farol_alto=(690,54,34),neblina=(910,54,34),pneu=(960,54,34),motor=(80,452,34),abs=(126,452,34),airbag=(172,452,34),estabilidade=(218,452,34),freio_mao=(1382,452,34),bateria=(1428,452,34),oleo=(1474,452,34),cinto=(1520,452,34)),nome='tela 2026',tela=True,luz=[1,1,1],
        textos=[dict(id='vel',x=.5,y=214/H,t=170/W,cor='#fff',cor_noite='#fff',ex='0'),dict(id='hora',x=.5,y=54/H,t=30/W,cor='#fff',cor_noite='#fff',ex='14:32'),dict(id='marcha',x=1175/W,y=250/H,t=80/W,cor='#fff',cor_noite='#fff',ex='D'),dict(id='autonomia',x=300/W,y=356/H,t=34/W,cor='#fff',cor_noite='#fff',ex='412 km'),dict(id='ext',x=1300/W,y=356/H,t=34/W,cor='#fff',cor_noite='#fff',ex='23 °C')],barras=[dict(id='comb',x=170/W,y=390/H,l=260/W,h=12/H,n=1),dict(id='temp',x=1170/W,y=390/H,l=260/W,h=12/H,n=1)],arcos=[dict(id='rpm',c=[300/W,214/H],r=118/W,a=[215,-35],v=[0,7000],l=18/W,cor='#35c2ff',vermelho=6000)]); return s
    c='#ffffff'; g='#6f7c88'; s+=f"<defs><linearGradient id='q' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#10314a' stop-opacity='0'/><stop offset='1' stop-color='#1b4d70'/></linearGradient></defs><path d='M640,440L744,340H856L960,440Z' fill='url(#q)'/><path d='M640,440L744,340M960,440L856,340' stroke='#49b8ef' stroke-width='5'/><path d='M800,344V354M800,368V386M800,404V432' stroke='#8aa' stroke-width='4'/>"
    s+=txt(800,300,'km/h',26,g,w=500)+arco(300,214,118,215,-35,18,'#17222c')+txt(300,214,'x1000',22,g,w=500)+txt(300,268,'rpm',22,g,w=500)+Fsim(140,396,30,g,'combustivel')+Fsim(1460,396,30,g,'temperatura')+"<rect x='170' y='390' width='260' height='12' rx='6' fill='#17222c'/><rect x='1170' y='390' width='260' height='12' rx='6' fill='#17222c'/>"
    s+=f"<rect x='1250' y='110' width='200' height='200' rx='18' fill='#0c141b'/><path d='M1350,300V214L1398,166V124' fill='none' stroke='#49b8ef' stroke-width='12' stroke-linejoin='round'/><path d='M1262,214H1438M1300,122V298' stroke='#22303b' stroke-width='8'/><path d='M1350,282l-13,24h26z' fill='#fff'/>"+''.join(txt(1175,y,t,30,'#3b4650',w=600) for y,t in ((140,'P'),(180,'R'),(320,'N')))
    return s
PONT=[("#e8501c",7,3,'#111',34),("#ff6a13",10,6,'#0c0c0c',30),("#ff2b1a",8,3,'#101012',36),("#ff3a2c",7,2.5,'#1a1b1d',38),("#ffffff",6,3,'#111',24)]
def ponteiros():
    s=''
    for k,(c,a,b,m,r) in enumerate(PONT): y=48+96*k; s+=f"<path d='M40,{y-a*.9}L560,{y-b/2}V{y+b/2}L40,{y+a*.9}Z' fill='{c}'/><path d='M40,{y-a*.9}L560,{y-b/2}V{y}L40,{y}Z' fill='#fff' fill-opacity='.16'/><circle cx='96' cy='{y}' r='{r}' fill='{m}'/><circle cx='96' cy='{y}' r='{r-2}' fill='none' stroke='#fff' stroke-opacity='.14' stroke-width='3'/>"
    return s
# ---- telas
def radio(n):
    c='#0f1408' if not n else '#ffb25c'; a='#8d9a66' if not n else '#241004'; f='BC'
    s=f"<rect width='1024' height='200' fill='{a}'/>"+txt(40,66,'FM1',44,c,f,700,'start')+txt(40,142,'ESTÉREO',28,c,f,600,'start')+txt(540,102,'88:88',170,c,f,700,ex="fill-opacity='.07'")+txt(470,102,'101.7',160,c,f,700)+txt(700,136,'MHz',48,c,f,600,'start')+txt(990,58,'14:32',52,c,f,700,'end')+txt(990,140,'P4',62,c,f,700,'end')
    return s+''.join(f"<rect x='{820+i*17}' y='{150-h}' width='11' height='{h}' fill='{c}'/>" for i,h in enumerate((18,34,52,40,24)))
def midia2014(n):
    b,t,p,a=('#e9ecef','#15202b','#ffffff','#c2410c') if not n else ('#0a0e13','#e8eef4','#151c25','#ff8a3d'); s=f"<rect width='1024' height='546' fill='{b}'/><rect width='1024' height='58' fill='{p}'/>"+txt(30,30,'14:32',32,t,w=700,anc='start')+txt(994,30,'23 °C',30,t,w=600,anc='end')+txt(512,30,'Rádio',30,t,w=600)
    s+=f"<rect x='30' y='88' width='300' height='300' fill='#26323e'/><circle cx='180' cy='238' r='112' fill='none' stroke='#f59e0b' stroke-width='5'/>"+''.join(f"<path d='M180,238 m-{r},0 a{r},{r} 0 0 1 {2*r},0' fill='none' stroke='#fbbf24' stroke-width='7' stroke-opacity='{1-r/130}'/>" for r in (24,48,72,96))+f"<circle cx='180' cy='238' r='10' fill='#fbbf24'/>"
    s+=txt(366,132,'Rádio Minhocão',52,t,w=700,anc='start')+txt(366,186,'FM 101,7 MHz',36,t,w=500,anc='start',ex="fill-opacity='.72'")+txt(366,244,'Trânsito lento na avenida, sentido centro',28,t,w=500,anc='start',ex="fill-opacity='.72'")
    s+=f"<path d='M366,318H984' stroke='{t}' stroke-opacity='.25' stroke-width='4'/>"+''.join(f"<path d='M{366+i*12.4:.0f},{318-(16 if i%5==0 else 8)}V318' stroke='{t}' stroke-opacity='.5' stroke-width='2'/>" for i in range(51))+f"<rect x='728' y='286' width='6' height='46' fill='{a}'/>"
    for i,(q,r) in enumerate((('88,1','Praça'),('91,3','Viaduto'),('96,9','Mirante'),('101,7','Minhocão'),('104,5','Feira'))): x=30+i*194; s+=f"<rect x='{x}' y='420' width='184' height='100' rx='6' fill='{a if i==3 else p}'/>"+txt(x+92,456,q,36,'#fff' if i==3 else t,w=700)+txt(x+92,494,r,24,'#fff' if i==3 else t,w=500)
    return s
def midia2026(n):
    r=rng(5); b,q,ru,t=('#dfe3e0','#cfd5d1','#ffffff','#1c2422') if not n else ('#0d1214','#141b1e','#2a363b','#eef4f3'); s=f"<rect width='1024' height='546' fill='{b}'/><g transform='rotate(-17 420 280)'>"
    for i in range(-4,15):
        for j in range(-4,11):
            x,y=i*92,j*78
            if r.random()<.9: s+=f"<rect x='{x+7}' y='{y+6}' width='78' height='66' rx='3' fill='{q if r.random()<.86 else ('#bcd3b4' if not n else '#16291d')}'/>"
    s+=f"<path d='M-400,234H1300' stroke='{ru}' stroke-width='26'/><path d='M368,-400V900' stroke='{ru}' stroke-width='18'/><path d='M368,900V234H920V-400' fill='none' stroke='#0ea5a4' stroke-width='13' stroke-linejoin='round'/></g><path d='M392,392l-22,44 22,-11 22,11z' fill='#0ea5a4' stroke='#fff' stroke-width='5' stroke-linejoin='round'/>"
    p='#ffffff' if not n else '#1a2326'; s+=f"<rect x='24' y='22' width='330' height='104' rx='14' fill='#0b6e6d'/><path d='M66,104V66H104M88,48l20,18-20,18' fill='none' stroke='#fff' stroke-width='9' stroke-linejoin='round' stroke-linecap='round'/>"+txt(136,56,'180 m',42,'#fff',w=700,anc='start')+txt(136,96,'Rua dos Inventos',26,'#fff',w=500,anc='start')
    s+=f"<rect x='690' y='22' width='312' height='300' rx='14' fill='{p}'/><rect x='710' y='42' width='272' height='150' rx='8' fill='#7c2d12'/><path d='M710,192L800,96L858,150L904,108L982,192Z' fill='#f59e0b'/><circle cx='920' cy='84' r='20' fill='#fde68a'/>"+txt(710,222,'Noite de garoa',30,t,w=700,anc='start')+txt(710,254,'Banda do Beco',24,t,w=500,anc='start',ex="fill-opacity='.7'")+f"<path d='M710,288H982' stroke='{t}' stroke-opacity='.2' stroke-width='6'/><path d='M710,288H820' stroke='#0ea5a4' stroke-width='6'/>"
    s+=f"<rect x='690' y='338' width='312' height='112' rx='14' fill='{p}'/>"+txt(712,374,'Chegada 14:51',32,t,w=700,anc='start')+txt(712,416,'6,2 km   19 min',28,t,w=500,anc='start',ex="fill-opacity='.7'")+f"<rect y='474' width='1024' height='72' fill='{p}'/>"+txt(512,511,'14:32',32,t,w=700)
    for x,a_ in ((60,'21°'),(964,'23°')): s+=txt(x,511,a_,36,t,w=700)
    for i,x in enumerate((210,300,724,814)): s+=[f"<circle cx='{x}' cy='510' r='17' fill='none' stroke='{t}' stroke-width='5'/>",f"<path d='M{x-16},496h32v28h-32z' fill='none' stroke='{t}' stroke-width='5'/>",f"<path d='M{x-15},526V506h9v20M{x-2},526V494h9v32M{x+11},526V500h8v26' fill='{t}'/>",f"<path d='M{x-14},510a14,14 0 1 0 14,-16M{x},486v12' fill='none' stroke='{t}' stroke-width='5'/>"][i]
    return s
def main():
    cj=[('painel_70',anos70),('painel_80',anos80),('painel_2000',anos2000),('painel_2014',anos2014),('painel_2026',ano2026)]; ic=''.join(f"<g transform='translate({(i%6)*128+14},{(i//6)*128+14})'>{icone(n,COR[n])}</g>" for i,n in enumerate(NOM)); ap=[(W,H,f(d)) for _,f in cj for d in (1,0)]; te=[('radio_2000',radio,1024,200,(.092,.018)),('multimidia_2014',midia2014,1024,546,(.21,.112)),('multimidia_2026',midia2026,1024,546,(.21,.112))]
    R=fotos(ap+[(640,480,ponteiros()),(768,384,ic)]+[(w,h,f(n)) for _,f,w,h,_ in te for n in (0,1)]); fz=lambda a:a[...,:3]*a[...,3:]
    for i,(n,_) in enumerate(cj):
        d,l=fz(R[2*i]),fz(R[2*i+1])
        if n!='painel_2026': k=lin(l); k=k+.10*cv2.GaussianBlur(k.astype(np.float32),(0,0),7); y,x=np.mgrid[0:H,0:W]; k=k*(.80+.20*np.sin(x/W*np.pi*3)**2)[...,None]; l=srgb(k)   # lampadinhas: luz não é igual em todo o painel
        _grava(f'{RAIZ}/painel/{n}_cor.webp',d,92); _grava(f'{RAIZ}/painel/{n}_luz.webp',l,90); _grava(f'{RAIZ}/512/painel/{n}_cor.webp',reduz(d,512),86); _grava(f'{RAIZ}/512/painel/{n}_luz.webp',reduz(l,512),86); anota(f'painel/{n}',M,['cor','luz'],repete=False)
    for n,a,k in (('ponteiros',R[10],1),('avisos',R[11],1)): Image.fromarray((a*255).astype(np.uint8)).save(f'{RAIZ}/painel/{n}.webp','WEBP',quality=95,method=6); Image.fromarray((np.clip(cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),0,1)*255).astype(np.uint8)).save(f'{RAIZ}/512/painel/{n}.webp','WEBP',quality=92,method=6)
    for i,(n,_,w,h,m) in enumerate(te):
        for j,s in enumerate(('dia','noite')): a=fz(R[12+2*i+j]); _grava(f'{RAIZ}/tela/{n}_{s}.webp',a,90); _grava(f'{RAIZ}/512/tela/{n}_{s}.webp',reduz(a,512),86)
        anota(f'tela/{n}',m,['dia','noite'],repete=False)
    json.dump(dict(conjuntos=J,avisos=dict(ordem=NOM,colunas=6,celula=128,margem=14),ponteiros=dict(linha=96,pivo=[96,48],ponta=560,largura=640)),open(f'{RAIZ}/painel/mostradores.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
