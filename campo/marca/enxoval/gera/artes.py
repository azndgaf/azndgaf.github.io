# desenha cada face em HTML, tira a foto no Chrome e guarda PNG. 6 pontos por mm
import os,sys,json,math,random,importlib
from simbolos import simb,raio
AQ=os.path.dirname(os.path.abspath(__file__));LET='/home/claude/repo/campo/marca/letras/'
U=4;ESC=1.5 # 4 px de página por mm, foto 1,5x
u=lambda x:f'{x*U:.2f}px'
nf=lambda f:f if f.split('-')[-1] in('italic','normal') else f+'-normal'
BASE='barlow-600';BC='barlow-condensed-700'
def css(fs): return '<style>'+''.join(f"@font-face{{font-family:'{f}';src:url('file://{LET}{nf(f)}.ttf')}}" for f in fs)+"""*{margin:0;padding:0;box-sizing:border-box}body{background:#888;-webkit-font-smoothing:antialiased}.f{position:absolute;overflow:hidden}.f *{position:absolute}.t{white-space:nowrap;line-height:1}.w{white-space:normal;line-height:1.12}.t i,.t b,.t span,.w i,.w b{position:static}svg{overflow:visible}</style>"""
FIT="""<script>window.pronto=document.fonts.ready.then(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));document.querySelectorAll('[data-w]').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize),W=+e.dataset.w,H=+e.dataset.h;for(let k=0;k<3;k++){let w=e.scrollWidth,h=e.scrollHeight;let q=Math.min(W/w,H/h,e.dataset.max?+e.dataset.max/s:99);s*=q;e.style.fontSize=s+'px';if(Math.abs(q-1)<.01)break}})})</script>"""
def tx(t,f,h,x,y,w,cor,al='left',cls='t',extra='',max=None):
    """caixa de texto que cabe em w × h (mm), encostada em x,y; al = left, center, right"""
    tr={'left':'0','center':'-50%','right':'-100%'}[al];return f"<div class='{cls}' data-w='{w*U:.1f}' data-h='{h*U:.1f}' {f'data-max={max*U:.1f}' if max else ''} style=\"left:{u(x)};top:{u(y)};transform:translate({tr},0) {extra.split('|')[1] if '|' in extra else ''};text-align:{al};font:{h*U}px '{f}';color:{cor};{extra.split('|')[0]}\">{t}</div>"
def par(t,h,x,y,w,cor,f=BASE,al='left',extra=''): return f"<div class='w' style=\"left:{u(x)};top:{u(y)};width:{u(w)};font:{h*U:.2f}px '{f}';color:{cor};text-align:{al};{extra}\">{t}</div>"
def ret(x,y,w,h,c,ex=''): return f"<div style='left:{u(x)};top:{u(y)};width:{u(w)};height:{u(h)};background:{c};{ex}'></div>"
def fig(p,x,y,s,cs=None,ex=''): F,T,A,B=cs or p['cor'];return f"<div style='left:{u(x-s/2)};top:{u(y-s/2)};width:{u(s)};height:{u(s)};{ex}'>{simb(p['sim'],A,T,F,B,'width:100%;height:100%')}</div>"
def barras(x,y,w,h,sd,cor='#111',bg='#fff'):
    r=random.Random(sd);o=ret(x-1,y-1,w+2,h+4,bg);q=0
    while q<w-1: e=r.choice([.33,.5,.8,1.1]);e=min(e,w-q);o+=ret(x+q,y,e,h,cor);q+=e+r.choice([.33,.5,.8])
    return o+tx(' '.join(str(r.randint(0,9)) for _ in range(12)),BC,1.9,x+w/2,y+h+.4,w,cor,'center')
def lum(c): return sum(int(c[i:i+2],16)*k for i,k in((1,.3),(3,.59),(5,.11)))/255
LAB={'estrela':'Laboratório Zica-Fora','retro':'Laboratório Serafim','banda':'Laboratório Araucária','diagonal':'Araucária Consumo','popular':'Indústrias Dois Irmãos','pe':'Laboratório Serafim','fino':'Casa Madureira'}
def lab(p): return 'Farmácia Anchieta' if p.get('casa') else LAB[p['lay']]
def cont(r,c): return 'text-shadow:'+','.join(f'{r*k*math.cos(i*math.pi/14):.1f}px {r*k*math.sin(i*math.pi/14):.1f}px 0 {c}' for k in(.5,1) for i in range(28))+';'
def fundo(p,W,H,sx,sy,cil=False):
    F,T,A,B=p['cor'];L=p['lay'];o=ret(0,0,W,H,F)
    if L=='estrela':
        R=max(W,H)*1.3;o+=f"<svg style='left:{u(sx)};top:{u(sy)};width:1px;height:1px'><g transform='scale({U})' opacity='.55'>"+''.join(f"<path d='M0 0L{R*math.cos(a):.1f} {R*math.sin(a):.1f}L{R*math.cos(a+.13):.1f} {R*math.sin(a+.13):.1f}Z' fill='{B}'/>" for a in [i*2*math.pi/24 for i in range(24)])+'</g></svg>'
    if L=='diagonal': o+=f"<svg style='left:0;top:0;width:{u(W)};height:{u(H)}' viewBox='0 0 {W} {H}' preserveAspectRatio='none'><path d='M{W*.52} 0H{W}V{H}H{W*.30}Z' fill='{B}'/><path d='M{W*.60} 0H{W*.64}L{W*.42} {H}H{W*.38}Z' fill='{A}'/></svg>" if W>H*1.15 and not cil else f"<svg style='left:0;top:0;width:{u(W)};height:{u(H)}' viewBox='0 0 {W} {H}' preserveAspectRatio='none'><path d='M0 {H*.56}L{W} {H*.36}V{H}H0Z' fill='{B}'/><path d='M0 {H*.52}L{W} {H*.32}V{H*.36}L0 {H*.56}Z' fill='{A}'/></svg>"
    if L=='popular': o+=f"<svg style='left:{u(sx)};top:{u(sy)};width:1px;height:1px'><g transform='scale({U})'><circle r='{max(W,H)*.62}' fill='{B}' opacity='.35'/><circle r='{max(W,H)*.43}' fill='{B}' opacity='.5'/><circle r='{max(W,H)*.27}' fill='{B}'/></g></svg>"
    if L=='retro': o+=ret(2.2,2.2,W-4.4,H-4.4,'none',f'border:{u(.7)} solid {A}')+ret(3.6,3.6,W-7.2,H-7.2,'none',f'border:{u(.25)} solid {A}')
    return o
def frente(p,W,H,cil=False):
    F,T,A,B=p['cor'];L=p['lay'];f=p['fonte'];deit=W>H*1.15 and not cil;m=min(W,H)*.09 if not cil else min(W,H)*.06;o='';mini=min(W,H)
    big={'estrela':cont(mini*.032*U,T if lum(F)>.5 else '#0E1730'),'popular':cont(mini*.024*U,T if lum(F)>.45 else '#1B0830')}.get(L,'')
    bg=(lambda *a:'') if cil else fundo;csb=(F,T,A,F) if L=='banda' else None
    cn=A if L=='estrela' else ('#FFFFFF' if L=='popular' and lum(F)<=.75 else (A if L=='popular' else T))
    nome=p['nome'];n2=nome.split(' ')
    def quebra(k): # em pé o nome comprido quebra
        if len(nome)<8 or len(n2)==1: return nome
        q=min(range(1,len(n2)),key=lambda i:abs(len(' '.join(n2[:i]))-len(' '.join(n2[i:]))));return ' '.join(n2[:q])+'<br>'+' '.join(n2[q:])
    if deit:
        s=H*(.86 if L in('estrela','banda') else .74);sx=W-s*.50-m*.4;sy=H*.47
        if L=='banda': o+=bg(p,W,H,sx,sy)+ret(W-s*1.08,0,s*1.08,H,B);
        else: o+=bg(p,W,H,sx,sy)
        if L=='fino': s=H*.62;sx=W-s*.72;o+=ret(m,H*.78,W-2*m,.35,A)
        o+=fig(p,sx,sy,s,csb);ww=sx-s*.52-m*(1.4 if L=='retro' else 1);x=m*(1.5 if L=='retro' else 1)
        cor2=T
        quebrar=len(nome)>11 and ' ' in nome;nm=quebra(1) if quebrar else nome
        o+=tx(nm,f,H*(.60 if quebrar else .48),x,H*(.08 if quebrar else .13),ww,cn,'left','t',big+('line-height:.95;' if quebrar else '')+('|rotate(-3deg)' if L=='estrela' else ''))
        y=H*({'fino':.62,'retro':.63}.get(L,.685))
        if L=='estrela': o+=ret(-2,H*.80,W+4,H*.22,T if lum(F)>.5 else '#F2552C')+tx(p['sub'],BC,H*.095,x,H*.855,W*.60,F if lum(F)>.5 else '#FFF4D6',max=H*.095)+tx(p['qtd'],BC,H*.085,W-m,H*.86,W*.3,'#FFC21A','right',max=H*.085)
        else: o+=tx(p['sub'],BC,H*.14,x,y,ww,A if (L in('banda','fino') and abs(lum(A)-lum(F))>.28) else T,max=H*.14)+tx(p['qtd'],BASE,H*.075,x,H-m*(1.5 if L=='retro' else 1)-H*.075,ww,T,max=H*.08)
    else:
        s=min(W*.86,H*.46);sx=W/2;sy=H*.265 if not cil else H*.26
        if cil: s=min(W*.66,H*.44)
        o+=bg(p,W,H,sx,sy)
        if L=='banda' and not cil: o+=ret(0,0,W,H*.50,B)
        if L=='fino': s*=.8;o+=ret(W*.5-6,H*.52,12,.5,A)
        o+=fig(p,sx,sy,s,csb);nm=quebra(1);l2='<br>' in nm
        o+=tx(nm,f,H*(.25 if l2 else .19),W/2,H*(.535 if not l2 else .51),W-2*m*(1.6 if L=='retro' else .7),cn,'center','t',big+'line-height:.95;'+('|rotate(-4deg)' if L=='estrela' else ''))
        o+=tx(p['sub'],BC,H*.06,W/2,H*.785,W-1.4*m,T,'center',max=mini*.115)
        o+=tx(p['qtd'],BASE,H*.045,W/2,H*.89,W-2.4*m,T,'center',max=mini*.075)
    return o
def tag(p,W,H,x=0,y=0): # a frase, sozinha, no lado
    F,T,A,B=p['cor'];return ''
def lado(p,W,H,k=0):
    F,T,A,B=p['cor'];o=ret(0,0,W,H,T if k==0 and lum(T)<.75 else F);c=F if k==0 and lum(T)<.75 else T
    if p['lay']=='estrela' and lum(F)<.5:o=ret(0,0,W,H,A);c=F
    if H>=W: # escrito em pé, lendo de baixo para cima
        return o+f"<div style='left:0;top:{u(H)};width:{u(H)};height:{u(W)};transform-origin:0 0;transform:rotate(-90deg)'>"+(tx(p['nome'],p['fonte'],W*.50,H*.06,W*.24,H*.60,c)+tx(p['sub'],BC,W*.2,H*.95,W*.40,H*.27,c,'right',max=W*.2) if k==0 else tx(p['tag'],BASE,W*.26,H*.06,W*.36,H*.85,c,max=3.6))+'</div>'
    return o+(tx(p['nome'],p['fonte'],H*.5,W*.06,H*.24,W*.6,c)+tx(p['sub'],BC,H*.2,W*.95,H*.40,W*.27,c,'right',max=H*.2) if k==0 else tx(p['tag'],BASE,H*.3,W/2,H*.35,W*.88,c,'center',max=3.8))
def topo(p,W,H):
    F,T,A,B=p['cor'];claro=lum(F)>.5;bg=(A if p['lay'] in('estrela','popular','diagonal') and abs(lum(A)-lum(T))>.35 else F);return ret(0,0,W,H,bg)+tx(p['nome'],p['fonte'],H*.46,W*.05,H*.26,W*.50,T)+tx(p['tag'],BASE,H*.2,W*.95,H*.40,W*.38,T,'right',max=3.0)
INFO=lambda p:(f"<b>{p['nome']}</b>. {p['sub'][0].upper()+p['sub'][1:]}. {p['qtd']}. Guarde longe de calor, de criança e de cunhado. Se não melhorar, procure um médico, não um primo.")
def verso(p,W,H):
    F,T,A,B=p['cor'];o=ret(0,0,W,H,F);mi=min(W,H);m=mi*.09;k=max(1.25,min(2.3,(W*H)**.5*.024))
    c=T
    if W>H: o+=tx(p['nome'],p['fonte'],H*.20,m,m,W*.52,c)+tx(p['tag'],BASE,H*.09,m,m+H*.24,W*.52,c,max=4.2)+par(INFO(p),k,m,m+H*.42,W*.52,c)+barras(W-m-W*.30,m,W*.30,H*.36,p['id'])+tx(lab(p),BC,H*.07,W-m,H-m-H*.07,W*.34,c,'right',max=3.2)+tx('São Paulo · lote 23 · vence quando vencer',BASE,1.7,W-m,H-m-H*.07-3,W*.36,c,'right',max=1.7)
    else: o+=tx(p['nome'],p['fonte'],H*.10,W/2,m,W-2*m,c,'center')+tx(p['tag'],BASE,H*.035,W/2,m+H*.13,W-2*m,c,'center',max=4.2)+par(INFO(p),k,m,m+H*.21,W-2*m,c)+barras(W*.5-W*.34,H*.70,W*.68,H*.12,p['id'])+tx(lab(p),BC,H*.03,W/2,H-m-H*.03,W-2*m,c,'center',max=3.4)
    return o
def faces(p):
    """devolve {face:(larg,alt,html)} em mm"""
    f=p['forma'];F,T,A,B=p['cor']
    if f=='caixa':
        W,H,D=p['med'];return dict(frente=(W,H,frente(p,W,H)),verso=(W,H,verso(p,W,H)),esq=(D,H,lado(p,D,H,0)),dir=(D,H,lado(p,D,H,1)),topo=(W,D,topo(p,W,D)),base=(W,D,ret(0,0,W,D,F)))
    if f=='sache': W,H=p['med'];return dict(frente=(W,H,frente(p,W,H)),verso=(W,H,verso(p,W,H)))
    d,h=p['med'];C=math.pi*d;hh=h*dict(tubo=.86,frasco=.52,pote=.70,aerosol=.74,garrafa=.50,isotonico=.46,bisnaga=.80,rolo=1.0)[f];FW=C*(.46 if f!='bisnaga' else .5)
    r=fundo(p,C,hh,C/2,hh*.26,True) if p['lay']!='retro' else ret(0,0,C,hh,F)+ret(0,2,C,.8,A)+ret(0,3.6,C,.3,A)+ret(0,hh-2.8,C,.8,A)+ret(0,hh-3.9,C,.3,A)
    if p['lay']=='banda': r+=ret(0,0,C,hh*.50,B)
    r+=f"<div class='f' style='left:{u((C-FW)/2)};top:0;width:{u(FW)};height:{u(hh)};overflow:visible'>{frente(p,FW,hh,True)}</div>"
    q=(C-FW)/2;bx=q*.80;pn=lambda x,c:f"<div class='f' style='left:{u(x)};top:{u(hh*.08)};width:{u(bx)};height:{u(hh*.84)};background:{'rgba(255,255,255,.88)' if lum(T)<.5 else 'rgba(0,0,0,.42)'};border-radius:{u(1.6)}'>{c}</div>"
    r+=pn(q*.08,par(INFO(p),max(1.3,min(2.6,(bx*hh)**.5*.055)),bx*.07,hh*.05,bx*.86,T))+pn(C-q*.88,tx(p['tag'],BASE,hh*.10,bx*.5,hh*.07,bx*.86,T,'center',max=3.4)+barras(bx*.12,hh*.27,bx*.76,hh*.28,p['id'])+tx(lab(p),BC,hh*.06,bx*.5,hh*.70,bx*.86,T,'center',max=2.8))
    return dict(rotulo=(C,hh,r))
def fotografa(lista,pasta,extra_fontes=()):
    """lista de (nome, larg, alt, html)"""
    from playwright.sync_api import sync_playwright
    os.makedirs(pasta,exist_ok=True);fs=set(extra_fontes)|{BASE,BC}
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);pg=b.new_page(device_scale_factor=ESC)
        for i in range(0,len(lista),24):
            L=lista[i:i+24];y=0;h='';pos=[]
            for n,W,H,c in L: h+=f"<div class='f' id='q{len(pos)}' style='left:0;top:{y}px;width:{u(W)};height:{u(H)}'>{c}</div>";pos.append((n,W,H,y));y+=math.ceil(H*U)+8
            open('/tmp/x/p.html','w').write('<meta charset=utf8>'+css(fs)+f"<body style='height:{y}px'>"+h+FIT);pg.set_viewport_size(dict(width=int(max(x[1] for x in L)*U)+8,height=900));pg.goto('file:///tmp/x/p.html');pg.evaluate('window.pronto')
            for k,(n,W,H,y0) in enumerate(pos): pg.screenshot(path=f'{pasta}/{n}.png',clip=dict(x=0,y=y0,width=W*U,height=H*U),full_page=True)
        b.close()
if __name__=='__main__':
    m=importlib.import_module(sys.argv[1]);L=[];fs={p['fonte'] for p in m.P}
    for p in m.P:
        for k,(W,H,c) in faces(p).items(): L.append((p['id']+'__'+k,W,H,c))
    fotografa(L,'/tmp/x/'+sys.argv[1],fs);print(len(L))
