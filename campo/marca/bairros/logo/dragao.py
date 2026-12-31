# dragao japones (ryu) de fundo: traco de tatuagem, cor apagada, passa por tras da tabua. desenho nosso, escama por escama
import math,random,io,numpy as np,cairosvg
from PIL import Image,ImageFilter,ImageChops
from scipy.interpolate import splprep,splev
E=3; W,H=700,420; TI='#15110f'
def curva(P,n=900): tck,_=splprep(np.array(P,float).T,s=0,k=min(3,len(P)-1)); u=np.linspace(0,1,n); return np.array(splev(u,tck)).T
C=curva([(486,112),(520,88),(566,78),(612,96),(637,146),(630,206),(584,238),(490,206),(400,166),(322,128),(254,97),(180,88),(112,108),(68,156),(52,216),(60,268),(92,298),(124,284),(122,258),(104,254)])
D=np.gradient(C,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]; NO=np.stack([D[:,1],-D[:,0]],1)   # esquerda de quem anda
L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); LT=L[-1]
def meia(s): u=s/LT; return 27*min(1,.72+u*2.0)*(1-max(0,(u-.40)/.60)**1.35*.86)
VIRA=.40   # troca o lado das costas onde o corpo esta escondido
def pt(s,v):   # v: -1 barriga .. 1 costas
    s=min(max(s,0),LT); i=np.interp(s,L,np.arange(len(L))); f=lambda A:np.array([np.interp(i,np.arange(len(A)),A[:,k]) for k in(0,1)]); lado=1 if s/LT<VIRA else -1; return f(C)+f(NO)*meia(s)*v*lado
j=lambda P:'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
def fita(P,w,cor,fim=.0,tr=1.5,mi=.38,veios=0,vc='#15110f',curl=0):   # pincelada: engrossa e morre em ponta. base de juba, bigode, chama, garra
    c=curva(P,70); d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; n=np.stack([d[:,1],-d[:,0]],1); u=np.linspace(0,1,70); pf=np.where(u<mi,.62+.38*np.sin(u/mi*math.pi/2),np.cos((u-mi)/(1-mi)*math.pi/2)**.85*(1-fim)+fim); W_=(w*pf)[:,None]; o=f'<path d="M{j(np.concatenate([c+n*W_,(c-n*W_)[::-1]]))}Z" fill="{cor}" stroke="{TI}" stroke-width="{tr}" stroke-linejoin="round"/>'
    for k in range(veios): v=(k+1)/(veios+1)*2-1; a,b=4,int(40+14*(k%2)); q=c[a:b]+n[a:b]*W_[a:b]*v*.8; o+=f'<path d="M{j(q)}" stroke="{vc}" stroke-width="{max(.6,w*.10):.2f}" fill="none" stroke-linecap="round" opacity=".8"/>'
    return o
def espiral(x,y,r,vt=1.6,a0=0,sg=1,lw=1.6,c='#15110f'): P=[(x+r*(1-u)*math.cos(a0+sg*u*vt*2*math.pi),y+r*(1-u)*math.sin(a0+sg*u*vt*2*math.pi)) for u in np.linspace(0,.93,40)]; return f'<path d="M{j(P)}" stroke="{c}" stroke-width="{lw}" fill="none" stroke-linecap="round"/>'
def corpo():
    S=np.linspace(0,LT,300); cont='M'+j([pt(s,1) for s in S]+[pt(s,-1) for s in S[::-1]])+'Z'; cr=''; s=LT-18
    while s>4:
        h=meia(s); P=[pt(s-h*.10,.88),pt(s+h*.16,1.30),pt(s+h*.55,1.50),pt(s+h*1.02,1.42),pt(s+h*1.10,1.20)]; cr+=fita(P,h*.25,'#b23a28',tr=max(.8,h*.055),mi=.25,veios=1 if h>10 else 0); s-=max(5,h*.70)
    o=cr+f'<path d="{cont}" fill="#101c22" stroke="{TI}" stroke-width="3.2"/><clipPath id="cp"><path d="{cont}"/></clipPath><g clip-path="url(#cp)">'; s=LT; k=0; nf=4
    while s>-10:
        h=meia(s); p=max(3,h*.60)
        for i in range(nf):
            w=1.40/nf*.60; v=-.30+(i+(.5 if k%2 else 0)+.35)*(1.36/nf)
            if v>1.1: continue
            for e,(l,c) in enumerate(((1.0,'#0d171c'),(.93,'#1d3a44'),(.80,'#356672'),(.62,'#24464f'),(.44,'#152930'))):   # do fio claro da borda para o preto do miolo
                a,b,q=pt(s-p*.35,v-w*l),pt(s-p*.35,v+w*l),pt(s-p*.35+p*1.62*l,v); c1,c2=pt(s-p*.35+p*1.36*l,v-w*1.16*l),pt(s-p*.35+p*1.36*l,v+w*1.16*l); o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {q[0]:.1f} {q[1]:.1f}Q{c2[0]:.1f} {c2[1]:.1f} {b[0]:.1f} {b[1]:.1f}Z" fill="{c}"'+(f' stroke="{TI}" stroke-width="{max(.7,h*.07):.2f}"' if e==0 else '')+(f' stroke="#a9c4bd" stroke-width="{max(.4,h*.030):.2f}"' if e==1 and h>8 else '')+'/>'
        s-=p; k+=1
    ba='M'+j([pt(x,-.30) for x in S]+[pt(x,-1.05) for x in S[::-1]])+'Z'; o+=f'<path d="{ba}" fill="#d9c08a" stroke="{TI}" stroke-width="2"/>'; s=LT-6
    while s>0:
        h=meia(s); a,m_,b=pt(s,-.30),pt(s+h*.20,-.66),pt(s-h*.06,-1.05); a2,m2,b2=pt(s-h*.20,-.30),pt(s+h*.02,-.66),pt(s-h*.24,-1.05); o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{m_[0]:.1f} {m_[1]:.1f} {b[0]:.1f} {b[1]:.1f}L{b2[0]:.1f} {b2[1]:.1f}Q{m2[0]:.1f} {m2[1]:.1f} {a2[0]:.1f} {a2[1]:.1f}Z" fill="#a8502f" opacity=".75"/><path d="M{a[0]:.1f} {a[1]:.1f}Q{m_[0]:.1f} {m_[1]:.1f} {b[0]:.1f} {b[1]:.1f}" stroke="{TI}" stroke-width="{max(.8,h*.07):.2f}" fill="none"/>'; s-=max(3.5,h*.46)
    return o+'</g>'
def fogo(x,y,a,l,w,c='#a8452f'):   # mecha em labareda
    f=lambda u,v:(x+math.cos(a)*u-math.sin(a)*v,y+math.sin(a)*u+math.cos(a)*v); P=[f(0,-w),f(l*.38,-w*1.5),f(l*.62,-w*.2),f(l,-w*1.1),f(l*.72,w*.75),f(l*.36,w*.5),f(0,w)]; q=lambda k:f'{P[k][0]:.1f} {P[k][1]:.1f}'
    return f'<path d="M{q(0)}Q{q(1)} {q(2)}T{q(3)}Q{q(4)} {q(5)}T{q(6)}Z" fill="{c}" stroke="{TI}" stroke-width="1.3" stroke-linejoin="round"/>'
JU,JV='#e9dfc6','#6d665c'
def cauda():
    p=pt(LT,0); d=-(p-pt(LT-10,0)); a0=math.atan2(-d[1],-d[0]); o=''
    for da,l,w in((-.95,34,4.2),(.95,34,4.2),(-.5,42,4.8),(.5,42,4.8),(0,48,5)): f=lambda u,v:(p[0]+math.cos(a0+da)*u-math.sin(a0+da)*v,p[1]+math.sin(a0+da)*u+math.cos(a0+da)*v); sg=1 if da>=0 else -1; o+=fita([f(-3,0),f(l*.35,-3*sg),f(l*.7,3*sg),f(l,-5*sg)],w,JU,veios=2,vc=JV)
    return o
def cabeca():   # ryu de irezumi, de perfil para a esquerda: cara curta, tudo em curva. origem na nuca
    o=''
    juba=[[(-20,-30),(8,-52),(42,-50),(66,-70),(92,-66)],[(-14,-24),(16,-38),(48,-30),(76,-44),(104,-34)],[(-8,-14),(24,-20),(54,-8),(84,-18),(112,-4)],[(-6,-2),(24,-2),(52,14),(80,8),(106,24)],[(-8,10),(20,16),(44,34),(70,32),(92,50)],[(-14,20),(10,32),(28,52),(52,54),(68,74)],[(-22,28),(-4,46),(6,66),(26,74),(34,94)],[(-34,34),(-24,54),(-18,72),(-2,84),(-2,104)]]
    for k in(0,7,2,5,1,6,3,4): o+=fita(juba[k],8.6,JU,veios=3,vc=JV,tr=1.9)
    ch=lambda P,w:fita(P,w,'#cbb07a',fim=.18,mi=.1,tr=2,veios=1,vc='#7d6636')
    o+=ch([(-34,-38),(-24,-62),(-2,-78),(22,-80)],5.2)+ch([(-20,-64),(-14,-82),(-2,-94)],3.6)
    # maxila de baixo, boca, lingua
    o+=''.join(fita(P,5,JU,veios=2,vc=JV,tr=1.6) for P in([(-74,42),(-84,54),(-80,68),(-94,78),(-104,74)],[(-60,46),(-66,60),(-58,74),(-68,90),(-82,92)],[(-46,44),(-46,60),(-36,72),(-42,88),(-54,96)]))
    o+='<path d="M-20 10C-22 30 -38 44 -58 46C-76 47 -90 40 -94 29C-96 21 -90 15 -83 18C-84 27 -72 32 -60 30C-46 28 -38 20 -36 8Z" fill="#27505a" stroke="#15110f" stroke-width="2.600" stroke-linejoin="round"/><path d="M-88 27C-80 36 -64 38 -52 34C-42 30 -35 24 -31 14" stroke="#d9c08a" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-88 27C-80 36 -64 38 -52 34C-42 30 -35 24 -31 14" stroke="#15110f" stroke-width="1" fill="none" stroke-dasharray="1.200 5"/>'
    o+='<path d="M-34 4C-50 6 -74 6 -90 0L-84 20C-74 31 -50 31 -36 14Z" fill="#3a0d10"/>'+fita([(-38,16),(-54,24),(-70,14),(-84,16),(-96,6),(-104,10)],6,'#c8382c',mi=.35,tr=1.7,veios=1,vc='#7a1a16')
    dt=lambda x,y,w,h,cx:f'<path d="M{x} {y}C{x+cx} {y+h*.45} {x+w*.5+cx} {y+h*.8} {x+w*.5+cx*1.6} {y+h}C{x+w*.8+cx} {y+h*.6} {x+w} {y+h*.3} {x+w} {y}Z" fill="#f6eed8" stroke="#15110f" stroke-width="1.300" stroke-linejoin="round"/>'
    o+=dt(-90,22,7,-15,-1)+dt(-77,28,5,-7,0)+dt(-69,30,5,-7,0)+dt(-61,30,5,-7,0)+dt(-53,28,5,-6,0)+dt(-88,2,7,17,1.5)+''.join(dt(x,5,5.4,h,0) for x,h in((-78,8),(-70,8),(-62,8),(-54,7)))+dt(-46,4,7,15,2)
    # cranio e focinho curto, narina de bola virada para cima, labio em onda
    o+='<path d="M-2 -10C-4 -30 -18 -44 -36 -44C-46 -46 -54 -42 -58 -34C-64 -30 -70 -30 -74 -33C-78 -46 -96 -48 -104 -37C-112 -26 -106 -12 -95 -9C-101 -5 -103 1 -98 6C-93 10 -88 5 -83 3C-78 9 -71 9 -66 4C-60 10 -53 9 -48 4C-42 10 -36 10 -30 7C-24 16 -12 18 -5 10C2 4 0 -4 -2 -10Z" fill="#27505a" stroke="#15110f" stroke-width="3" stroke-linejoin="round"/><path d="M-6 -12C-8 -28 -20 -38 -36 -38C-30 -30 -18 -28 -14 -14C-12 -4 -16 4 -22 7C-14 11 -4 8 -4 0Z" fill="#15323a"/><path d="M-100 -32C-94 -41 -82 -40 -79 -31M-54 -36C-48 -41 -40 -41 -34 -38" stroke="#a9c4bd" stroke-width="2.200" fill="none" stroke-linecap="round"/>'
    o+=espiral(-93,-24,9.5,1.25,2.6,1,2.4)+'<path d="M-82 -17C-77 -13 -71 -14 -67 -19M-79 -11C-73 -6 -66 -8 -61 -13M-73 -28C-69 -23 -64 -22 -59 -24M-96 -4C-84 -3 -72 -4 -62 -2C-52 0 -44 -1 -36 2" stroke="#15110f" stroke-width="1.900" fill="none" stroke-linecap="round"/>'
    # olho arregalado e sobrancelha em chama
    o+='<ellipse cx="-44" cy="-21" rx="11.500" ry="10" fill="#c8382c" stroke="#15110f" stroke-width="2"/><ellipse cx="-45" cy="-21.500" rx="8.600" ry="7.800" fill="#f4e6b4" stroke="#15110f" stroke-width="1.700"/><circle cx="-48" cy="-21" r="3" fill="#15110f"/><circle cx="-49.200" cy="-22.300" r=".9" fill="#fff"/><path d="M-58 -28C-52 -35 -38 -35 -30 -25" stroke="#15110f" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-54 -11C-46 -7 -38 -8 -32 -13M-51 -7C-44 -4 -38 -4 -33 -7" stroke="#15110f" stroke-width="1.500" fill="none"/>'
    o+=fita([(-58,-32),(-64,-46),(-56,-58),(-62,-70)],4.6,JU,veios=1,vc=JV,tr=1.7)+fita([(-50,-36),(-50,-52),(-38,-62),(-40,-76)],5,JU,veios=1,vc=JV,tr=1.7)+fita([(-40,-36),(-34,-50),(-20,-54),(-14,-66)],5,JU,veios=1,vc=JV,tr=1.7)
    # orelha em folha e voluta da bochecha
    o+=fita([(-20,-24),(-6,-36),(14,-38),(30,-32)],8,'#27505a',mi=.45,tr=2.2)+fita([(-16,-25),(-3,-33),(12,-35),(22,-33)],3.6,'#b23a28',mi=.45,tr=1.1)+espiral(-20,-1,9,1.3,-.6,-1,2.1,'#a9c4bd')
    o+=ch([(-30,-38),(-14,-56),(10,-62),(32,-56),(46,-62)],5.8)+ch([(4,-61),(14,-74),(28,-80)],3.8)
    o+=fita([(-97,-12),(-116,-8),(-130,-22),(-150,-24),(-160,-10),(-150,-2),(-144,-9)],3.6,'#d8a93c',mi=.12,tr=1.9)+fita([(-92,-6),(-108,8),(-126,4),(-140,14),(-140,28),(-129,28)],3.3,'#d8a93c',mi=.12,tr=1.9)
    return o
def garra(x,y):   # tres dedos gordos com unha em gancho, segurando a beirada
    o=''
    for dx,b in((-11,-4),(11,4),(0,0)): o+=f'<path d="M{x+dx-6.5} {y-6}C{x+dx-9} {y+4} {x+dx-7+b*.3} {y+12} {x+dx+b*.4} {y+13}C{x+dx+7+b*.3} {y+12} {x+dx+9} {y+4} {x+dx+6.5} {y-6}Z" fill="#27505a" stroke="{TI}" stroke-width="2"/><path d="M{x+dx-4} {y+3}q4 3 8 0" stroke="#a9c4bd" stroke-width="1.300" fill="none"/>'+fita([(x+dx+b*.4,y+9),(x+dx+b*.9+2,y+17),(x+dx+b*1.1-1,y+25)],3.5,'#efe3c2',mi=.1,tr=1.5)
    return o+f'<path d="M{x-17} {y-2}C{x-16} {y-14} {x+16} {y-14} {x+17} {y-2}C{x+12} {y+4} {x-12} {y+4} {x-17} {y-2}Z" fill="#1d3a44" stroke="{TI}" stroke-width="2.200"/>'
def nuvem(x,y,k,fl=1):   # sombra de nuvem que emoldura a tatuagem
    v='M-70 20C-92 16 -92 -10 -70 -12C-70 -32 -40 -38 -30 -22C-20 -40 12 -38 16 -18C34 -28 56 -14 48 4C66 4 70 22 54 26C20 34 -40 32 -70 20Z'; return f'<g transform="translate({x} {y}) scale({k*fl} {k})" opacity=".62"><path d="{v}" fill="url(#nv)"/><path d="{v}" fill="none" stroke="#b9b2a6" stroke-width="1.300" opacity=".45"/>{espiral(-66,4,11,1.2,0,1,1.4,"#b9b2a6")}{espiral(-24,-12,11,1.3,1,1,1.4,"#b9b2a6")}{espiral(24,-6,12,1.3,2,1,1.4,"#b9b2a6")}</g>'
def braco(P,w0,w1):
    c=curva(P,60); d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([d[:,1],-d[:,0]],1); w=np.linspace(w0,w1,60)[:,None]; a=np.concatenate([c+n*w,(c-n*w)[::-1]]); o=f'<path d="M{j(a)}Z" fill="#1d3a44" stroke="{TI}" stroke-width="2.4"/>'
    for i in range(5,56,6): o+=''.join(f'<path d="M{(c[i]+n[i]*w[i]*(v-.28))[0]:.1f} {(c[i]+n[i]*w[i]*(v-.28))[1]:.1f}Q{(c[i]+n[i]*w[i]*v+d[i]*5)[0]:.1f} {(c[i]+n[i]*w[i]*v+d[i]*5)[1]:.1f} {(c[i]+n[i]*w[i]*(v+.28))[0]:.1f} {(c[i]+n[i]*w[i]*(v+.28))[1]:.1f}" stroke="{TI}" stroke-width="1" fill="none"/>' for v in((-.6,0,.6) if i%12==5 else (-.3,.3)))
    return o
def ras(svg): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*E}" height="{H*E}">{svg}</svg>'.encode()))).convert('RGBA')
BR1=[(252,100),(262,118),(262,140)]
def tras(): return ras('<defs><linearGradient id="nv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14151a"/><stop offset="1" stop-color="#14151a" stop-opacity="0"/></linearGradient></defs>'+cauda()+corpo()+braco(BR1,10,7)+f'<g transform="translate(500 100) rotate(2) scale(.80)">{cabeca()}</g>')
def maos(): return ras('<g transform="translate(262 147) scale(.80) translate(-262 -150)">'+garra(262,150)+'</g>')
def cena(placa,tom=.74):
    im=Image.new('RGBA',(W*E,H*E)); dr=tras(); a=np.asarray(dr,'f4')/255; g=np.random.default_rng(3); r=np.asarray(Image.fromarray(g.random((210,350)).astype('f4')).resize((W*E,H*E),Image.BICUBIC)); r2=np.asarray(Image.fromarray(g.random((60,100)).astype('f4')).resize((W*E,H*E),Image.BICUBIC)); a=a.copy(); yy=np.linspace(0,1,H*E)[:,None]; cz=a[...,:3].mean(-1,keepdims=True); a[...,:3]=(cz*.12+a[...,:3]*.88)*((tom+.18*(r-.5)+.22*(r2-.5))*(1.08-.35*yy))[...,None]; dr=Image.fromarray((np.clip(a,0,1)*255).astype('u1'),'RGBA')
    k=(W-620)//2; p=placa.resize((620*E,260*E),Image.LANCZOS); q=Image.new('RGBA',im.size); q.alpha_composite(p,(k*E,104*E)); so=Image.new('RGBA',im.size); so.putalpha(ImageChops.multiply(q.getchannel('A').filter(ImageFilter.GaussianBlur(12*E/3*2)).point(lambda v:int(v*.75)),dr.getchannel('A'))); s1=Image.new('RGBA',im.size); s1.putalpha(dr.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.45))); im.alpha_composite(s1,(4,12)); im.alpha_composite(dr); im.alpha_composite(so); im.alpha_composite(q)
    m=maos(); s2=Image.new('RGBA',im.size); s2.putalpha(m.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.6))); im.alpha_composite(s2,(4,9)); im.alpha_composite(m); return im
if __name__=='__main__':
    import placa_lib as P; pl=P.kanban(3,'Reg',[1,1,1]).img(); pl.save('placa3.png'); im=cena(pl); im.save('liberdade_dragao.png'); w,h=1400,840; g=np.linspace(0,1,h)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(h,w,3)).astype('u1').copy()); q=im.resize((w,h),Image.LANCZOS); n.paste(q,(0,0),q); n.save('q.jpg',quality=93)
