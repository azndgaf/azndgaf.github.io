"""Tudo que a fachada da Cantina Tia Zuleika precisa e que é desenho nosso: contorno da letra-caixa, tubos de neon, atlas de papel, adesivo, acrílico e lousa, e o mapa da parede.
Saída: tex/cantina.json, tex/cantina.webp (atlas), tex/cantina_parede.webp (R = escorrido, G = placa velha arrancada, B = oclusão da placa)."""
import re, sys, json, base64, io, os, math, numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from traco import *; import neon as N
T=os.path.join(AQUI,'..','tex'); os.makedirs(T,exist_ok=True); D={}
import marca as K
FI=K.fichas()['cantina-tia-zuleika']; PE={p['id']:p for p in FI['pecas']}; CA=K.camadas('cantina-tia-zuleika'); og=lambda p:PE[p]['svg']['origem']; pt=lambda c,tol=.0003:K.area(CA[c][0],og(c.split('-')[0]),tol)
# ---- a placa do Marca: chapa esmaltada, letra de latão, pintura e tubo
D['chapa']=emjson(pt('fachada-chapa')); D['latao']=emjson(pt('fachada-cantina',.0002)); 
from shapely.ops import unary_union
D['ouro']=sum([emjson(pt(c,.0004)) for c in('fachada-filete','fachada-garfo','fachada-desde')],[])
Z=K.linhas(CA['fachada-zuleika'][0],og('fachada')); zi=[l for l in Z if l[:,0].min()<-.32]; zo=[l for l in Z if l[:,0].min()>=-.32]; ri=K.linhas(CA['fachada-risco'][0],og('fachada')); print('trechos',len(Z),[('%.2f'%(len(l)*.0015)) for l in Z])
D['placa']=[]
for c,l,d in (('vermelho',zi,.014),('vermelho',zo,.014),('amarelo',ri,.010)): p,m=N.tubo(l,d,fundo=.032,ponta=.052,ang=12); D['placa'].append(dict(cor=c,d=d,m=round(m,2),p=[v for q in p for v in q])); print('placa',c,'%.2f m'%m,len(p),'aneis')
# ---- neon: taça branca, vinho e letra vermelhos, risco verde
mv=lambda L,x,y:[l+np.array([x,y]) for l in L]
def bez(*S,n=40):
    o=[]
    for s in S:
        s=np.array(s,float); t=np.linspace(0,1,n)[:,None]; o.append((1-t)**3*s[0]+3*(1-t)**2*t*s[1]+3*(1-t)*t*t*s[2]+t**3*s[3])
    return N.denso(np.vstack(o))
esp=lambda l:l*np.array([-1,1])
meia=bez([(.062,.235),(.082,.150),(.072,.075),(.010,.052)],[(.010,.052),(.007,.045),(.007,.03),(.007,-.02)],[(.007,-.02),(.007,-.10),(.006,-.118),(.066,-.128)])
taca=N.macio(np.vstack([esp(meia)[::-1][len(meia)//3*0:],[[0,-.131]][:0] or np.zeros((0,2))]),.004); dir_=N.macio(meia,.004)
boca=bez([(-.062,.235),(-.03,.222),(.03,.222),(.062,.235)]); pe=bez([(-.066,-.128),(-.03,-.139),(.03,-.139),(.066,-.128)])
corpo=N.macio(np.vstack([boca,dir_,pe[::-1],esp(meia)[::-1]]),.0045)
vinho=N.macio(np.vstack([bez([(-.058,.150),(-.03,.175),(-.015,.130),(.012,.150)],[(.012,.150),(.03,.163),(.045,.160),(.058,.150)]),bez([(.056,.142),(.050,.098),(.030,.080),(.0,.074)],[(.0,.074),(-.030,.080),(-.050,.098),(-.055,.138)])]),.004)
L2=mv(N.cursiva('Vinhos',.52),.085,.0)
risco=bez([(-.16,-.130),(-.0,-.100),(.16,-.165),(.35,-.118)])
rol=[('branco',mv([corpo],-.29,-.03),.010),('vinho',mv([vinho],-.29,-.03),.010),('vermelho',L2,.012),('verde',[risco],.012)]
D['neon']=[]; tot=0
for c,l,d in rol: p,m=N.tubo(l,d,ang=18 if c=='vermelho' else 11); D['neon'].append(dict(cor=c,d=d,m=round(m,2),p=[v for q in p for v in q])); tot+=m; print('tubo',c,'%.2f m'%m,len(p),'aneis')
print('neon %.1f m de tubo'%tot)
# ---- atlas 2048
F=lambda n:base64.b64encode(open(os.path.join(AQUI,'..','letras',n+'.ttf'),'rb').read()).decode()
FT=''.join(f"@font-face{{font-family:{a};src:url(data:font/ttf;base64,{F(b)})}}" for a,b in (('Lob','lobster'),('Beb','bebas-neue'),('Giz','caveat-brush'),('Abr','abril-fatface'),('Pac','pacifico')))
FT+=f"@font-face{{font-family:Red;font-weight:800;src:url(data:font/ttf;base64,{base64.b64encode(open(os.path.join(AQUI,'../../marca/letras/red-hat-display-800-normal.ttf'),'rb').read()).decode()})}}"
t=lambda x,y,s,f,c,q,a='middle',ex='':f"<text x='{x}' y='{y}' font-family='{f}' font-size='{s}' fill='{c}' text-anchor='{a}' {ex}>{q}</text>"
A={}; S=[]
def poe(n,x,y,w,h,svg): A[n]=[x/2048,1-(y+h)/2048,(x+w)/2048,1-y/2048]; S.append(f"<svg x='{x}' y='{y}' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{svg}</svg>")
V,C,VD,CR='#a3161a','#fff3da','#1f6b3a','#efe2c4'
BR=open(os.path.join(K.M,'cantina-tia-zuleika.svg')).read()
def dele(gr,tira=(),ex=''):
    g=re.search(r'<g id="%s".*?</g>'%gr,BR,re.S)[0]
    for t_ in tira: g=re.sub(r'<path [^>]*id="%s"[^>]*>'%t_,'',g)
    return g
def poe_dele(n,gr,x,y,px,caixa,tira=(),fundo='',fil=''):
    """caixa = [x0,y0,x1,y1] em mm dentro do SVG do Marca; px por mm"""
    w,h=[round((caixa[k+2]-caixa[k])*px) for k in(0,1)]; poe(n,x,y,w,h,fundo+f"<g {fil}><g transform='scale({px}) translate({-caixa[0]},{-caixa[1]})'>{dele(gr,tira)}</g></g>"); return w,h
bb=lambda c:[f(np.vstack(CA[c][0])[:,k]) for f in(np.min,np.max) for k in(0,1)]
c_=bb('massas-acrilico'); print('acrilico',[round(v) for v in c_],poe_dele('luminoso','massas',0,0,1.40,[c_[0]+2,c_[1]+2,c_[2]-2,c_[3]-2],['massas-caixa'],"<rect width='1400' height='500' fill='#f3e6bf'/>"))
D['luminoso_m']=[(c_[2]-c_[0])/1e3,(c_[3]-c_[1])/1e3]
o_=np.vstack([np.vstack(CA[c][0]) for c in('porta-oval','porta-z','porta-letra')]); c_=[o_[:,0].min()-4,o_[:,1].min()-4,o_[:,0].max()+4,o_[:,1].max()+4]; print('porta',poe_dele('porta','porta',0,430,.96,c_)); D['porta_m']=(c_[2]-c_[0])/1e3
def cartao(x,y,cor,nome,des,ct='#fff'): return f"<g transform='translate({x},{y})'><rect width='150' height='96' rx='11' fill='{cor}'/>{des}"+t(75,84,25,'Red',ct,nome,'middle',"font-weight='800'")+"</g>"
poe('cartoes',430,430,520,250,"<rect width='520' height='250' rx='16' fill='#f7f7f4'/>"+t(260,34,25,'Red','#444','ACEITAMOS','middle',"font-weight='800' letter-spacing='4'")+cartao(20,44,'#23407c','Caravela',"<path d='M50,50 q25,-46 50,0z' fill='#f2b632'/><path d='M44,54h62l-8,9h-46z' fill='#fff'/>")+cartao(185,44,'#c9472b','Bufunfa',"<path d='M60,18h30l-7,9c24,14 20,34 -8,34s-32,-20 -8,-34z' fill='#ffd36b'/>")+cartao(350,44,'#1d1f22','Lastro',"<path d='M50,18h50l12,20l-37,24l-37,-24z' fill='#c8ccd2'/>")+cartao(20,148,'#2d7a4f','Vale Rango',"<path d='M55,14v22a10,10 0 0 0 8,10v16M71,14v22a10,10 0 0 1 -8,10M63,14v20M94,14c-14,8 -10,30 0,32v16' stroke='#fff' stroke-width='6' fill='none'/>")+cartao(185,148,'#6b3fa0','Tostão',"<circle cx='75' cy='36' r='24' fill='none' stroke='#fff' stroke-width='7'/><path d='M75,24v24' stroke='#fff' stroke-width='7'/>")+cartao(350,148,'#f1c40f','Zás',"<path d='M82,10L52,42H72L64,64L100,30H78Z' fill='#1d1f22'/>",'#1d1f22'))
poe('empurre',430,690,360,110,"<rect width='360' height='110' rx='10' fill='#a3161a'/>"+t(180,84,88,'Beb',C,'EMPURRE','middle',"letter-spacing='8'"))
poe('sorria',430,810,360,150,"<rect width='360' height='150' rx='8' fill='#ffd21f'/>"+t(180,62,46,'Red','#111','SORRIA','middle',"font-weight='800'")+t(180,98,24,'Red','#111','você está sendo filmado','middle',"font-weight='800'")+"<path d='M130,114h54v24h-54zM184,120l20,-8v28l-20,-8z' fill='#111'/>")
# cardápio de papel
P=[('ENTRADAS',[('Sardella da casa','32'),('Pão de linguiça','38'),('Berinjela na brasa','36')]),('MASSAS',[('Fusilli ao sugo','62'),('Nhoque ao ragu','74'),('Lasanha da Tia','79'),('Capeletti in brodo','68')]),('CARNES',[('Perna de cabrito','129'),('Bife à parmegiana','98'),('Polpetone','92')])]
y=170; q=f"<rect width='620' height='880' fill='#f4ead2'/><rect x='22' y='22' width='576' height='836' fill='none' stroke='{V}' stroke-width='4'/><rect x='32' y='32' width='556' height='816' fill='none' stroke='{V}' stroke-width='1.5'/>"+t(310,112,72,'Lob',V,'Tia Zuleika')+t(310,144,22,'Red','#5a4636','desde 1961','middle',"font-weight='800' letter-spacing='4'")
for a,l in P:
    y+=34; q+=t(310,y,40,'Beb',VD,a,'middle',"letter-spacing='7'"); y+=10
    for n,p in l: y+=39; q+=t(62,y,31,'Abr','#33241c',n,'start')+f"<line x1='{70+len(n)*15.6:.0f}' x2='505' y1='{y-3}' y2='{y-3}' stroke='#8a7460' stroke-width='2.5' stroke-dasharray='2.5 7'/>"+t(558,y,31,'Abr','#33241c',p,'end')
    y+=26
q+=t(310,828,21,'Red','#5a4636','Couvert 14 por pessoa · serviço 13% opcional','middle',"font-weight='800'")
poe('cardapio',1410,0,620,880,q)
# lousa do Marca, com giz de verdade: grão, pó esfregado e metade de um prato apagada com a mão
c_=bb('giz-quadro'); g0="<rect width='780' height='1100' fill='#1d2321'/><filter id='g' x='-5%' y='-5%' width='110%' height='110%'><feTurbulence type='fractalNoise' baseFrequency='.42 .5' numOctaves='2' seed='4'/><feColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -4.4 3.25'/><feComposite in='SourceGraphic' operator='in'/></filter><filter id='b'><feGaussianBlur stdDeviation='20'/></filter><g filter='url(#b)' opacity='.17'><path d='M80,250Q400,180 640,300M60,480Q300,430 660,520M90,820Q420,700 620,860' stroke='#dfe6e0' stroke-width='74' fill='none'/></g><g opacity='.07' fill='#fff'>"+t(360,720,140,'Giz','#fff','feijoada','middle',"transform='rotate(-4 360 720)'")+"</g>"
w_,h_=poe_dele('lousa','giz',0,980,1.27,c_,['giz-moldura','giz-quadro'],g0,"filter='url(#g)'"); print('lousa',w_,h_); ap=f"<g filter='url(#b)'><path d='M{w_*.60},{h_*.665}q90,-14 190,6' stroke='#262d2a' stroke-width='62' fill='none' opacity='.93'/></g>"; S.append(f"<svg x='0' y='980' width='{w_}' height='{h_}' viewBox='0 0 {w_} {h_}'>{ap}</svg>"); D['lousa_m']=[(c_[2]-c_[0])/1e3,(c_[3]-c_[1])/1e3]
# rótulos e quadros
def rot(x,cor,tx,sub,des,ct): poe('rotulo%d'%x,780+x*210,980,200,260,f"<rect width='200' height='260' fill='{cor}'/><rect x='9' y='9' width='182' height='242' fill='none' stroke='{ct}' stroke-width='2'/>{des}"+t(100,196,38 if len(tx)<10 else 30,'Abr',ct,tx)+t(100,228,19,'Red',ct,sub,'middle',"font-weight='800'"))
rot(0,'#efe6cf','Serra Fina','TINTO SECO',"<path d='M30,140L78,62L102,98L126,50L170,140Z' fill='#6d1a22'/>",'#3a2018'); rot(1,'#4a1218','Bom Retiro','VINHO DE MESA',"<circle cx='100' cy='88' r='46' fill='none' stroke='#e9c46a' stroke-width='5'/><path d='M72,96q28,-50 56,0' stroke='#e9c46a' stroke-width='6' fill='none'/>",'#e9c46a')
rot(2,'#f6f2e6','Mooca','BRANCO SUAVE',"<path d='M60,126V70l20,-20v76M88,126V60h24v66M120,126V78h26v48' stroke='#2b5d44' stroke-width='7' fill='none'/>",'#2b5d44'); rot(3,'#c98a2b','Pau-a-Pique','CACHAÇA',"<path d='M44,50h112M44,80h112M44,110h112M64,38v90M100,38v90M136,38v90' stroke='#4b2a12' stroke-width='8'/>",'#33190a')
poe('quadro0',780,1250,400,300,"<filter id='q'><feTurbulence type='fractalNoise' baseFrequency='.035 .09' numOctaves='4' seed='8'/><feDisplacementMap in='SourceGraphic' scale='16'/><feColorMatrix type='saturate' values='.62'/></filter><g filter='url(#q)'><rect width='400' height='300' fill='#c9b48a'/><rect y='150' width='400' height='150' fill='#7f8f6a'/><path d='M0,170Q90,90 170,160T400,130V300H0Z' fill='#5e7a58'/><circle cx='310' cy='70' r='28' fill='#e9d7a0'/><path d='M120,200h70v-44l35,-24l35,24v44h40v52h-180z' fill='#b5653f'/><path d='M60,300q90,-70 200,-40t140,-10v50z' fill='#46603f'/></g>")
poe('quadro1',1190,1250,300,300,"<rect width='300' height='300' fill='#3b2b22'/><rect x='14' y='14' width='272' height='272' fill='#a8957c'/><ellipse cx='110' cy='130' rx='30' ry='38' fill='#4a3a2e'/><path d='M50,260q0,-92 60,-92t60,92z' fill='#3a2c24'/><ellipse cx='196' cy='140' rx='27' ry='34' fill='#5a4838'/><path d='M140,260q0,-84 56,-84t56,84z' fill='#c9b99c'/>")
poe('xadrez',1500,1250,300,300,"<rect width='300' height='300' fill='#efe9dd'/>"+''.join(f"<rect x='{i*50}' width='25' height='300' fill='#a31c1f' opacity='.62'/><rect y='{i*50}' width='300' height='25' fill='#a31c1f' opacity='.62'/>" for i in range(6)))
poe('numero',1090,1560,300,190,"<rect width='300' height='190' fill='#a8803c'/>"+t(150,142,150,'Abr','#1c130a','1437'))
poe('aviso',780,1560,300,150,"<rect width='300' height='150' fill='#fff'/>"+t(150,60,34,'Red','#1c1c1c','CUIDADO','middle',"font-weight='800'")+t(150,104,30,'Red','#a3161a','DEGRAU','middle',"font-weight='800'"))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=br.new_page(viewport=dict(width=2048,height=2048)); pg.set_content(f"<style>{FT}*{{margin:0}}body{{background:transparent}}</style><svg xmlns='http://www.w3.org/2000/svg' width='2048' height='2048'>{''.join(S)}</svg>"); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500); im=cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1); br.close()
a=im[...,3:]; 
# vazio do adesivo recebe branco, para a borda do recorte não escurecer
im[430:975,0:425,:3]=[95,175,215]; cv2.imwrite(os.path.join(T,'cantina.webp'),im,[cv2.IMWRITE_WEBP_QUALITY,90]); cv2.imwrite('/tmp/atlas.png',im)
D['atlas']=A
# ---- mapa da parede: x de -2,8 a 2,8; y de 0 a 4,4
W,H=1792,1408; px=W/5.6; Y=lambda y:H-y*px; X=lambda x:(x+2.8)*px
def enche(U,cx,cy,k=1.):
    I=np.zeros((H,W),np.uint8)
    for g_ in (U.geoms if hasattr(U,'geoms') else [U]):
        f=lambda c:np.round(np.array([[X(cx+x*k),Y(cy+y*k)] for x,y in c.coords])*16).astype(np.int32); cv2.fillPoly(I,[f(g_.exterior)],255,cv2.LINE_AA,4)
        for i in g_.interiors: cv2.fillPoly(I,[f(i)],0,cv2.LINE_AA,4)
    return I.astype(np.float32)/255
bl=lambda I,s:cv2.GaussianBlur(I,(0,0),s*px)
from shapely.geometry import box
CH=pt('fachada-chapa'); L=enche(CH,0,3.18); ao=1-np.clip(.45*bl(L,.02)+.55*bl(np.roll(L,int(.05*px),0),.07),0,1)*.85; ao=np.minimum(ao,1-.35*bl(enche(box(-2.72,-.02,-.68,.02),0,2.70),.05)*2)
# placa anterior, mais larga: a tinta debaixo dela não desbotou
G=bl(enche(box(-1.78,-.36,1.78,.36),0,3.20),.003)
rg=np.random.default_rng(5); esc=np.zeros((H,W),np.float32)
def pinga(x,y,comp,l,f):
    n=int(comp*px); xs=X(x)
    for i in range(n): 
        yy=int(Y(y)+i); 
        if 0<=yy<H: d=(np.arange(W)-xs-math.sin(i*.013+x*9)*1.6)/(l*px*(1+.6*i/n)); esc[yy]=np.maximum(esc[yy],f*np.exp(-d*d)*(1-i/n)**.8)
for x in np.arange(-1.36,1.38,.05): pinga(x+rg.uniform(-.02,.02),2.752,rg.uniform(.04,.26),rg.uniform(.004,.014),rg.uniform(.1,.7))
for x in (-1.36,1.36,-.62,.62): pinga(x,2.752,.45,.010,.9) # parafuso enferrujado chora
for x in np.arange(-2.7,2.75,.08): pinga(x+rg.uniform(-.04,.04),3.98,rg.uniform(.05,.55)*(1+(rg.random()<.12)),rg.uniform(.006,.022),rg.uniform(.15,.7))
M=np.stack([bl(esc,.0012),G,ao],2)[...,::-1]; cv2.imwrite(os.path.join(T,'cantina_parede.webp'),np.clip(M*255,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86]); cv2.imwrite('/tmp/par.png',np.clip(M*255,0,255).astype(np.uint8))
# ---- luz do tubo na chapa: R e G = irradiância do vermelho e do amarelo (conta de linha a 45 mm), B = o tubo, para o espelho do esmalte
bx=CH.bounds; w=1536; e=w/(bx[2]-bx[0]); h=round((bx[3]-bx[1])*e); I=np.zeros((2,h,w),np.float32); mk=np.zeros((h,w),np.uint8)
for n in D['placa']:
    a=np.array(n['p']).reshape(-1,4); q=np.c_[(a[:,0]-bx[0])*e,(bx[3]-a[:,1])*e]; lin=np.zeros((h,w),np.uint8)
    for i in range(len(q)-1):
        if a[i,3]==0 and a[i+1,3]==0: A_,B_=[tuple(int(v*16) for v in q[k]) for k in(i,i+1)]; cv2.line(lin,A_,B_,255,2,cv2.LINE_AA,4); cv2.line(mk,A_,B_,255,max(1,round(n['d']*e)),cv2.LINE_AA,4)
    r=int(.55*e); y_,x_=np.mgrid[-r:r+1,-r:r+1]/e; k=.045**2/(x_**2+y_**2+.045**2)**2*.045/.045; k=(k/k.sum()*r*0+k/e).astype(np.float32); I[1 if n['cor']=='amarelo' else 0]+=cv2.filter2D(lin.astype(np.float32)/255/2,-1,k,borderType=cv2.BORDER_CONSTANT)
print('irradiancia max',I.max((1,2))); pic=I.max(); D['halo_pico']=float(pic); cv2.imwrite(os.path.join(T,'cantina_placa.webp'),np.stack([cv2.GaussianBlur(mk,(0,0),1.2),*(np.sqrt(np.clip(I[::-1]/pic,0,1))*255)],2).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88]); D['chapa_ret']=[float(v) for v in bx]
json.dump(D,open(os.path.join(T,'cantina.json'),'w'),separators=(',',':')); print({f:os.path.getsize(os.path.join(T,f))//1024 for f in os.listdir(T)},'KB')
