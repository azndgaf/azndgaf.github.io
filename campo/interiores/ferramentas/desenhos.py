#!/usr/bin/env python3
"""Desenhos da casa (quadro, tapete, azulejo, rótulo, folha, mancha, painel de aparelho), todos nossos, em código.
Sai tex/desenhos.webp (2048 x 2048, com transparência) e tex/desenhos.json com a caixa de cada um. Uso: python3 desenhos.py"""
import cairocffi as cairo, math, random, json, os, numpy as np, cv2
A=os.path.dirname(os.path.abspath(__file__)); S=A+'/../tex/'; W=2048; HT=2048
sur=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,W); g=cairo.Context(sur); R=random.Random(7); CX={}
import ctypes
try:
    import subprocess; d=os.path.expanduser('~/.fonts'); os.makedirs(d,exist_ok=True)
    for f in ('BC-Bold','BC-Medium'): subprocess.call(['cp',A+f'/../../filme/{f}.ttf',d]); 
    subprocess.call(['fc-cache','-f'])
except Exception: pass
def cor(h,a=1): g.set_source_rgba((h>>16&255)/255,(h>>8&255)/255,(h&255)/255,a)
pos=[4,4,0]
FILA=[]
def caixa(nome,w,h,f,fundo=None): FILA.append((nome,w,h,f,fundo))
def encaixa():   # prateleiras da mais alta para a mais baixa; desenha na ordem em que foi pedido
    P={}; x=y=4; alt=0
    for nome,w,h,f,fundo in sorted(FILA,key=lambda q:-q[2]):
        if x+w+4>W: x=4; y+=alt+8; alt=0
        P[nome]=(x,y); x+=w+8; alt=max(alt,h); assert y+h+4<HT,(nome,y+h)
    pos[1],pos[2]=y,alt
    for nome,w,h,f,fundo in FILA:
        x,y=P[nome]; g.save(); g.rectangle(x-3,y-3,w+6,h+6); g.clip(); g.translate(x,y); g.new_path()
        if fundo is not None: cor(fundo); g.paint()
        f(w,h); g.restore(); CX[nome]=[round((x+.5)/W,5),round(1-(y+h-.5)/HT,5),round((x+w-.5)/W,5),round(1-(y+.5)/HT,5)]
def ret(x,y,w,h,c,a=1): cor(c,a); g.rectangle(x,y,w,h); g.fill()
def disco(x,y,r,c,a=1): cor(c,a); g.new_path(); g.arc(x,y,r,0,7); g.fill()
def poli(p,c,a=1): cor(c,a); g.new_path(); [g.line_to(*q) for q in p]; g.close_path(); g.fill()
def letra(t,x,y,s,c,peso='Barlow Condensed',meio=True,neg=True): g.select_font_face(peso,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if neg else cairo.FONT_WEIGHT_NORMAL); g.set_font_size(s); e=g.text_extents(t); cor(c); g.move_to(x-(e[2]/2+e[0] if meio else 0),y); g.show_text(t)
def pincel(x0,y0,x1,y1,l,c,n=14,a=.5):   # pincelada: feixe de fios
    if a>.6: cor(c,.85); g.set_line_width(l*.9); g.move_to(x0,y0); g.line_to(x1,y1); g.stroke()
    for i in range(n):
        k=(i/n-.5)*l; q=R.uniform(-.06,.06); r=[max(0,min(255,(c>>s&255)+R.randint(-22,22))) for s in (16,8,0)]; g.set_source_rgba(*[v/255 for v in r],a); g.set_line_width(l/n*1.8); d=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/d*k,(x1-x0)/d*k; g.move_to(x0+nx+R.uniform(-3,3),y0+ny); g.curve_to(x0+nx+(x1-x0)*.3,y0+ny+(y1-y0)*.3+q*20,x0+nx+(x1-x0)*.7,y0+ny+(y1-y0)*.7-q*20,x1+nx+R.uniform(-5,5),y1+ny); g.stroke()
# ---------------- quadros (criação nossa)
def concreto1(w,h):
    P=[0x1f2a44,0xd8432b,0xe8b23a,0x2f6f63]
    for i in range(5):
        for j in range(5):
            k=(i*2+j*3)%4; x,y=18+i*(w-36)/5,18+j*(h-36)/5; s=(w-36)/5; 
            if (i+j)%2: poli([(x,y),(x+s,y),(x,y+s)],P[k])
            else: poli([(x+s,y+s),(x+s,y),(x,y+s)],P[(k+1)%4])
def concreto2(w,h):
    for k,c in enumerate([0xc93f27,0x22252b,0xd9a441,0x2b5c7d]): ret(30+k*w*.17,30+k*h*.11,w*.20,h*.52,c)
    disco(w*.70,h*.26,w*.13,0x22252b); cor(0x22252b); g.set_line_width(3)
    for k in range(9): g.move_to(30,h*.86+k*0+k*3.6-8); g.line_to(w-30,h*.86+k*3.6-8); g.stroke()
def serra(w,h):
    G=cairo.LinearGradient(0,0,0,h); G.add_color_stop_rgb(0,.55,.68,.78); G.add_color_stop_rgb(.55,.95,.82,.62); g.set_source(G); g.paint()
    for k,(y,c) in enumerate([(.44,0x8ea3ac),(.52,0x6b8a86),(.62,0x4a6c58),(.75,0x35522f)]):
        p=[(0,h)]; [p.append((x,h*(y+.07*math.sin(x*.021*(1+k*.4)+k*2)+.03*math.sin(x*.07+k)))) for x in range(0,w+8,8)]; p.append((w,h)); poli(p,c)
        for _ in range(70): x,yy=R.uniform(0,w),h*(y+.06+R.uniform(0,.2)); pincel(x,yy,x+R.uniform(10,46),yy+R.uniform(-5,5),9,c,6,.35)
    ret(w*.60,h*.70,w*.13,h*.09,0xefe6d2); poli([(w*.58,h*.70),(w*.665,h*.64),(w*.75,h*.70)],0xa8482e); ret(w*.64,h*.735,w*.025,h*.055,0x2f5a7c)
def frutas(w,h):
    for _ in range(170): x,y=R.uniform(0,w),R.uniform(0,h*.62); pincel(x,y,x+R.uniform(-30,30),y+R.uniform(-30,30),16,0x5d6a55,6,.5)
    for _ in range(90): x,y=R.uniform(0,w),R.uniform(h*.62,h); pincel(x,y,x+R.uniform(20,70),y+R.uniform(-4,4),16,0xa06a3c,6,.5)
    cor(0xe9e2d0); g.save(); g.translate(w*.5,h*.66); g.scale(1,.34); g.arc(0,0,w*.32,0,7); g.restore(); g.fill()
    for x,y,r,c in [(.36,.52,.10,0xd98324),(.52,.48,.115,0xc8412c),(.67,.53,.095,0xd9a52a),(.45,.60,.09,0x7d8f35),(.60,.61,.085,0xd98324)]:
        disco(w*x,h*y,w*r,c); 
        for _ in range(16): a=R.uniform(0,6.28); pincel(w*(x+r*.5*math.cos(a)),h*y+w*r*.5*math.sin(a),w*(x+r*.6*math.cos(a+.7)),h*y+w*r*.6*math.sin(a+.7),10,c,5,.5)
        disco(w*(x-r*.3),h*y-w*r*.35,w*r*.18,0xfff2d8,.5)
def barco(w,h):
    ret(0,0,w,h*.58,0xcfe0e2); ret(0,h*.58,w,h*.42,0x3c7f8c)
    for _ in range(130): x,y=R.uniform(0,w),R.uniform(h*.58,h); pincel(x,y,x+R.uniform(20,60),y,7,R.choice([0x3c7f8c,0x5aa0a8,0x2c6475,0xbfdcd8]),5,.5)
    poli([(w*.2,h*.62),(w*.8,h*.62),(w*.7,h*.75),(w*.3,h*.75)],0xb8432b); ret(w*.485,h*.2,w*.02,h*.42,0x5b3a22); poli([(w*.52,h*.22),(w*.52,h*.58),(w*.74,h*.58)],0xf1ead8); poli([(w*.475,h*.28),(w*.475,h*.58),(w*.3,h*.58)],0xe0b24a); disco(w*.8,h*.16,w*.06,0xe7a13c)
def botanica(w,h):
    cor(0x3d6b3f); g.set_line_width(4); g.move_to(w*.5,h*.93); g.curve_to(w*.46,h*.6,w*.55,h*.4,w*.5,h*.1); g.stroke()
    for k in range(9):
        y=h*(.83-k*.078); s=1 if k%2 else -1; l=w*.34*math.sin((k+1.5)/11*math.pi); g.new_path(); g.move_to(w*.5,y); g.curve_to(w*.5+s*l*.4,y-h*.10,w*.5+s*l*.9,y-h*.09,w*.5+s*l,y-h*.055); g.curve_to(w*.5+s*l*.8,y+h*.02,w*.5+s*l*.4,y+h*.03,w*.5,y); cor([0x47784a,0x5b8f52,0x2f5d3f][k%3]); g.fill(); cor(0xe9efdc,.6); g.set_line_width(1.2); g.move_to(w*.5,y); g.line_to(w*.5+s*l*.9,y-h*.045); g.stroke()
def cartaz(w,h):
    for k in range(13): a0=k/13*6.283; poli([(w*.5,h*.42),(w*.5+w*math.cos(a0),h*.42+w*math.sin(a0)),(w*.5+w*math.cos(a0+.24),h*.42+w*math.sin(a0+.24))],0xe9b63c)
    disco(w*.5,h*.42,w*.29,0x22252b); disco(w*.5,h*.42,w*.11,0xd8432b); disco(w*.5,h*.42,w*.018,0xefe6d2); cor(0xefe6d2,.25); g.set_line_width(1)
    for k in range(9): g.arc(w*.5,h*.42,w*(.13+k*.016),0,7); g.stroke()
    letra('SÁBADO',w*.5,h*.84,w*.24,0xefe6d2); letra('NO CORETO · 21H',w*.5,h*.92,w*.088,0xefe6d2)
def mancha_ab(w,h):
    for _ in range(26): x,y=R.uniform(.15,.85)*w,R.uniform(.15,.85)*h; a=R.uniform(0,6.28); l=R.uniform(40,120); pincel(x,y,x+l*math.cos(a),y+l*math.sin(a),R.uniform(16,44),R.choice([0x24455c,0xc7502e,0xe2b65a,0x1d1d20,0x7a94a0,0xe9dfcb]),24,.7)
for n,f,b,w,h in [('q_concreto',concreto1,0xefe8d8,240,240),('q_faixas',concreto2,0xf0e9da,300,220),('q_serra',serra,0x35522f,320,220),('q_frutas',frutas,0x59654f,280,220),('q_barco',barco,0xcfe0e2,220,220),('q_folha',botanica,0xf1ead8,180,250),('q_cartaz',cartaz,0xd8432b,180,250),('q_abstrato',mancha_ab,0xe4dac5,260,200)]: caixa(n,w,h,f,b)
def foto(k):   # retrato de viagem antigo, desbotado: lugar, nunca rosto
    def f(w,h):
        P=[(0xdcc9a2,0x6e5236,0xa88a5e),(0xc3cdc8,0x44545a,0x86969a),(0xe4cda6,0x7a4a34,0xb98a60),(0xd6cfa8,0x55603f,0x929668)][k%4]; G=cairo.LinearGradient(0,0,0,h); c0,c2=P[0],P[2]; G.add_color_stop_rgb(0,*[(c0>>s&255)/255 for s in (16,8,0)]); G.add_color_stop_rgb(1,*[(c2>>s&255)/255 for s in (16,8,0)]); g.set_source(G); g.paint()
        if k==0:
            poli([(0,h*.55),(w*.22,h*.40),(w*.4,h*.52),(w*.62,h*.34),(w*.85,h*.5),(w,h*.44),(w,h*.6),(0,h*.6)],P[1],.45); ret(0,h*.58,w,h*.17,P[1],.6); poli([(0,h),(0,h*.8),(w*.5,h*.72),(w,h*.77),(w,h)],0xead9b2); cor(P[1],.9); g.set_line_width(3); g.move_to(w*.7,h*.86); g.curve_to(w*.74,h*.6,w*.7,h*.45,w*.78,h*.3); g.stroke()
            for q in range(7): a0=q*.9; g.set_line_width(2.4); g.move_to(w*.78,h*.3); g.curve_to(w*(.78+.1*math.cos(a0)),h*(.26+.06*math.sin(a0)),w*(.78+.18*math.cos(a0)),h*(.30+.08*math.sin(a0)),w*(.78+.22*math.cos(a0)),h*(.37+.08*math.sin(a0))); g.stroke()
        elif k==1:
            for i,(x,l,t) in enumerate([(0,.16,.42),(.14,.13,.3),(.26,.2,.5),(.45,.12,.22),(.56,.18,.44),(.73,.13,.33),(.85,.16,.5)]):
                ret(w*x,h*t,w*l,h*(.8-t),P[1],.55+.07*(i%3))
                for a0 in range(int((.78-t)*26)):
                    for b0 in range(int(l*26)): ret(w*(x+.015+b0*.036),h*(t+.02+a0*.037),w*.016,h*.016,P[0],.6)
            ret(0,h*.8,w,h*.2,P[1],.9); poli([(w*.42,h),(w*.5,h*.8),(w*.53,h*.8),(w*.72,h)],P[2])
        elif k==2:
            ret(0,h*.76,w,h*.24,P[1],.55); ret(w*.17,h*.44,w*.62,h*.34,0xf0e2c4); poli([(w*.10,h*.45),(w*.28,h*.27),(w*.68,h*.27),(w*.86,h*.45)],P[1]); ret(w*.42,h*.54,w*.12,h*.24,P[1]); 
            for x in (.24,.62): ret(w*x,h*.54,w*.11,h*.11,P[1]); ret(w*(x+.05),h*.54,w*.01,h*.11,0xf0e2c4)
            for q in range(9): disco(w*(.06+q*.11),h*.80,w*.05,P[1],.8)
        else:
            for y,a0 in [(.5,.4),(.58,.6),(.68,.85)]: p=[(0,h)]+[(x,h*(y+.05*math.sin(x*.05+y*20))) for x in range(0,int(w)+5,5)]+[(w,h)]; poli(p,P[1],a0)
            ret(w*.47,h*.5,w*.03,h*.35,0x3a3020); [disco(w*(.48+dx),h*(.42+dy),w*.12,0x3f4a2c,.95) for dx,dy in [(-.1,.02),(.1,.03),(0,-.06),(0,.05)]]
        for _ in range(500): ret(R.uniform(0,w),R.uniform(0,h),1,1,0xffffff if R.random()<.5 else 0x3a2a1a,.10)
        G=cairo.RadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.85); G.add_color_stop_rgba(0,0,0,0,0); G.add_color_stop_rgba(1,.15,.08,.02,.40); g.set_source(G); g.paint(); cor(0xefe6d2); g.set_line_width(7); g.rectangle(0,0,w,h); g.stroke()
    return f
for k in range(4): caixa(f'foto{k}',100,120,foto(k))
# ---------------- tapetes
def persa(w,h):
    for k,(m,c) in enumerate([(0,0x2a1c1c),(8,0x7a1f22),(16,0xc49a5a),(20,0x23304a),(50,0xc49a5a),(54,0x7a1f22)]): ret(m,m,w-2*m,h-2*m,c)
    for lado in range(2):
        L=(w if lado==0 else h)-70; n=int(L/22)
        for i in range(n+1):
            for b in (35,(h if lado==0 else w)-35):
                p=35+i*L/n; x,y=(p,b) if lado==0 else (b,p); poli([(x-8,y),(x,y-8),(x+8,y),(x,y+8)],[0xc49a5a,0xa8432f,0xd9c7a0][i%3]); disco(x,y,2.6,0x23304a)
    for r,c in [(1,0x23304a),(.86,0xc49a5a),(.80,0x7a2b28),(.52,0xd9c7a0),(.44,0x23304a),(.2,0xc49a5a)]:
        p=[]; 
        for i in range(120): a=i/120*6.283; q=r*(1+.07*math.cos(a*12)); p.append((w/2+w*.27*q*math.cos(a)*(abs(math.cos(a))**.15),h/2+h*.30*q*math.sin(a)))
        poli(p,c)
    for sx in (0,1):
        for sy in (0,1):
            for _ in range(26): x,y=R.uniform(62,w*.30),R.uniform(62,h*.34); x,y=(w-x if sx else x),(h-y if sy else y); disco(x,y,R.uniform(2,5),R.choice([0xc49a5a,0x23304a,0xd9c7a0,0x4b6a5a])); 
def geo70(w,h):
    P=[0xb5532a,0xe0a63c,0x5a2f1e,0xefe0bd]
    n=6; s=w/n
    for i in range(n):
        for j in range(int(h/s)+1):
            for k in range(4):
                a=s*.06+k*s*.10; q=(s/2-a)*.8; x,y=i*s,j*s; g.new_sub_path(); g.arc(x+a+q,y+a+q,q,math.pi,1.5*math.pi); g.arc(x+s-a-q,y+a+q,q,-math.pi/2,0); g.arc(x+s-a-q,y+s-a-q,q,0,math.pi/2); g.arc(x+a+q,y+s-a-q,q,math.pi/2,math.pi); g.close_path(); cor(P[(k+(i+j)%2)%4]); g.fill()
def listras(w,h):
    x=0; P=[0xe6dcc6,0x2f4858,0xc65b38,0xe0b050,0x7a8f77]
    while x<w: l=R.choice([6,10,16,26,34]); ret(x,0,l,h,R.choice(P)); x+=l
caixa('t_persa',480,320,persa); caixa('t_geo',360,240,geo70,0x4a2a1c); caixa('t_listras',300,200,listras)
# ---------------- azulejo decorado e ladrilho hidráulico (um módulo, repete)
def az_flor(w,h):
    ret(-3,-3,w+6,h+6,0xeef0ea); c=0x2d5f92
    for k in range(4): 
        g.save(); g.translate(w/2,h/2); g.rotate(k*math.pi/2); g.new_path(); g.move_to(0,-6); g.curve_to(-22,-20,-12,-44,0,-50); g.curve_to(12,-44,22,-20,0,-6); cor(c); g.fill(); g.new_path(); g.arc(-w/2,-h/2,26,0,7); cor(c,.85); g.set_line_width(4); g.stroke(); g.restore()
    disco(w/2,h/2,8,0xe0a63c)
def az_60(w,h):
    ret(-3,-3,w+6,h+6,0xf0ead8); g.set_line_width(7); cor(0x3f7f78)
    for k in (.18,.34,.5): g.arc(0,0,w*k*1.42,0,math.pi/2); g.stroke(); g.arc(w,h,w*k*1.42,math.pi,1.5*math.pi); g.stroke()
    disco(w*.78,h*.22,9,0xd98a35)
def az_folha(w,h):
    ret(-3,-3,w+6,h+6,0xf2efe4)
    for x,y,a in [(.3,.7,-.7),(.7,.35,-2.2),(.75,.8,-1.2)]:
        g.save(); g.translate(w*x,h*y); g.rotate(a); 
        for k in range(5): g.new_path(); g.move_to(0,0); q=(k-2)*.36; l=30-abs(k-2)*4; g.curve_to(l*.5,l*(q-.24),l*.8,l*(q-.1),l,l*q); g.curve_to(l*.8,l*(q+.16),l*.5,l*(q+.2),0,0); cor([0xb06a3a,0x8a9a5b][k%2]); g.fill()
        g.restore()
def lad1(w,h):
    ret(-3,-3,w+6,h+6,0xd8cdb4)
    for x,y in [(0,0),(w,0),(0,h),(w,h)]: disco(x,y,w*.36,0x7c3b30); disco(x,y,w*.27,0xd8cdb4); disco(x,y,w*.13,0x34434a)
    poli([(w/2,h*.16),(w*.84,h/2),(w/2,h*.84),(w*.16,h/2)],0x34434a); poli([(w/2,h*.30),(w*.70,h/2),(w/2,h*.70),(w*.30,h/2)],0xd8cdb4); disco(w/2,h/2,w*.08,0x7c3b30)
def lad2(w,h):
    ret(-3,-3,w+6,h+6,0x8f9b94)
    for k in range(8): a=k*math.pi/4; poli([(w/2,h/2),(w/2+w*.46*math.cos(a-.39),h/2+h*.46*math.sin(a-.39)),(w/2+w*.62*math.cos(a),h/2+h*.62*math.sin(a))],[0xe3dcc8,0x2e4650][k%2])
    disco(w/2,h/2,w*.12,0xc7873a)
for n,f in [('az_flor',az_flor),('az_60',az_60),('az_folha',az_folha),('lad_1',lad1),('lad_2',lad2)]: caixa(n,128,128,f)
# ---------------- papel, rótulo, painel
def calend(w,h):
    ret(0,0,w,h*.45,0x5f8fae); poli([(0,h*.45),(0,h*.33),(w*.3,h*.2),(w*.55,h*.32),(w*.8,h*.16),(w,h*.3),(w,h*.45)],0x35603f); disco(w*.75,h*.1,9,0xf6dc92); letra('DEZEMBRO 2026',w/2,h*.55,19,0xb23a2a)
    for i,d in enumerate('DSTQQSS'): letra(d,w*(.1+i*.133),h*.63,11,0xb23a2a if i==0 else 0x444444)
    for d in range(1,32): k=d+1; letra(str(d),w*(.1+(k%7)*.133),h*(.70+(k//7)*.066),12,0xb23a2a if k%7==0 or d==25 else 0x222222)
caixa('calendario',150,220,calend,0xf4f1e8)
def rot(t,sub,c1,c2):
    def f(w,h): ret(0,0,w,h,c1); ret(0,h*.30,w,h*.34,c2); letra(t,w/2,h*.55,min(h*.26,w*1.75/len(t)),c1); letra(sub,w/2,h*.80,min(h*.10,w*2.0/len(sub)),c2); ret(0,h*.92,w,h*.04,c2); disco(w*.5,h*.16,h*.08,c2)
    return f
for n,t,s,a,b in [('r_cafe','CAFÉ','TORRADO E MOÍDO 500 g',0x6d1f1a,0xf0d9a0),('r_arroz','ARROZ','AGULHINHA 5 kg',0xf3efe3,0x2b5f9b),('r_feijao','FEIJÃO','CARIOCA 1 kg',0xe7d9b8,0x8a3324),('r_oleo','ÓLEO','DE SOJA 900 ml',0xf0c63a,0x2d6b3c),('r_sabao','SABÃO','EM PÓ 1,6 kg',0x2456a4,0xf5f5f0),('r_leite','LEITE','INTEGRAL 1 L',0xf6f6f2,0x2f7cc0),('r_molho','TOMATE','EXTRATO 340 g',0xb8271f,0xf7e9b9),('r_neutro','NEUTRO','DETERGENTE 500 ml',0xe9efe6,0x3f8f5b)]: caixa(n,96,128,rot(t,s,a,b))
def jornal(w,h):
    letra('Diário do Bairro',w/2,24,24,0x222222); ret(8,30,w-16,1.5,0x222222); letra('Chuva fecha a semana na capital',w/2,50,14,0x222222); ret(8,58,w*.5,h*.34,0x9a9a94)
    for c in range(3):
        for k in range(30):
            y=62+k*6; x=8+c*(w-16)/3
            if y>h-6 or (c<2 and y<62+h*.34): continue
            ret(x,y,(w-16)/3-6-R.randint(0,14)*(k%7==6),1.7,0x5a5a56)
caixa('jornal',180,240,jornal,0xe6e2d5)
for i,(c,d,t) in enumerate([(0xd9482f,0xf4e3b5,'PRAIA'),(0x2d5c78,0xe9efe8,'QUINTAL'),(0xe0a63c,0x3a2a20,'RECEITAS'),(0x3f6f4f,0xf1ead8,'PLANTAS')]):
    def f(w,h,c=c,d=d,t=t): letra(t,w/2,34,min(38,190/len(t)*1.5),d); disco(w*.5,h*.58,w*.30,d,.9); disco(w*.42,h*.52,w*.16,c); ret(10,h-22,w*.5,5,d); ret(10,h-13,w*.35,4,d)
    caixa(f'revista{i}',120,160,f,c)
def desenho(w,h):
    ret(0,h*.78,w,h*.22,0x6fb04c); disco(w*.82,h*.18,18,0xf3c62c); ret(w*.2,h*.45,w*.32,h*.34,0xd9603c); poli([(w*.15,h*.46),(w*.36,h*.24),(w*.57,h*.46)],0x7a3fa0); ret(w*.32,h*.6,w*.09,h*.19,0x5b3a22); cor(0x333333); g.set_line_width(3)
    for x in (.68,.84): g.arc(w*x,h*.56,8,0,7); g.stroke(); g.move_to(w*x,h*.6); g.line_to(w*x,h*.73); g.line_to(w*(x-.05),h*.8); g.move_to(w*x,h*.73); g.line_to(w*(x+.05),h*.8); g.move_to(w*(x-.06),h*.65); g.line_to(w*(x+.06),h*.65); g.stroke()
caixa('desenho',140,110,desenho,0xfbfaf4)
def lista(w,h):
    for i,t in enumerate(['pão','leite','sabão','banana','pilha']): letra(t,14,24+i*18,16,0x2b4a9a,'DejaVu Sans',False,False); 
    cor(0x2b4a9a); g.set_line_width(2); g.move_to(10,19); g.line_to(46,18); g.stroke()
caixa('lista',80,110,lista,0xf7ee9c)
def relogio(w,h):
    disco(w/2,h/2,w/2-1,0xf6f3ea)
    for k in range(60): a=k*math.pi/30; r1=.44 if k%5 else .40; g.set_line_width(1.5 if k%5 else 4); cor(0x222222); g.move_to(w/2+w*.46*math.sin(a),h/2-h*.46*math.cos(a)); g.line_to(w/2+w*r1*math.sin(a),h/2-h*r1*math.cos(a)); g.stroke()
    for k in range(1,13): a=k*math.pi/6; letra(str(k),w/2+w*.325*math.sin(a),h/2-h*.325*math.cos(a)+7,20,0x222222)
caixa('relogio',150,150,relogio)
def fogao(w,h):
    for i in range(6): x=w*(.08+i*.115); disco(x,h/2,h*.34,0x1d1d1d); disco(x,h/2,h*.27,0xd8d8d4); ret(x-2,h*.24,4,h*.3,0x1d1d1d)
    ret(w*.80,h*.22,w*.16,h*.56,0x101418); letra('12:00',w*.88,h*.66,h*.38,0x4fe08a)
caixa('p_fogao',300,50,fogao,0xe9e9e4)
def lavadora(w,h):
    disco(w*.16,h/2,h*.36,0x9aa0a4); disco(w*.16,h/2,h*.28,0xf0f0ee); ret(w*.158,h*.2,3,h*.2,0x333333)
    for i,t in enumerate(['CHEIO','MÉDIO','BAIXO']): letra(t,w*.36,h*(.32+i*.25),11,0x4a5a68); disco(w*.29,h*(.28+i*.25),3,0x2f7cc0 if i==1 else 0xb9bfc3)
    for i in range(4): ret(w*(.5+i*.115),h*.3,w*.09,h*.4,0xd6dadc); 
caixa('p_lavadora',240,60,lavadora,0xf2f3f1)
def dial(w,h):
    ret(6,h*.2,w-12,h*.6,0x1d2a24); 
    for i in range(24): ret(14+i*(w-28)/24,h*.36,1.5,h*(.16 if i%4 else .28),0xe8d9a0)
    ret(w*.44,h*.24,2,h*.5,0xe0452e)
caixa('p_radio',160,40,dial,0x2a1d14)
def interf(w,h):
    for j in range(4):
        for i in range(3): ret(w*(.2+i*.22),h*(.50+j*.11),w*.16,h*.075,0xb9b7ae); letra('123456789*0#'[j*3+i],w*(.28+i*.22),h*(.56+j*.11),9,0x333333)
caixa('p_interfone',90,150,interf,0xe7e3d6)
def quadroluz(w,h):
    ret(10,10,w-20,h-20,0xc9c9c2)
    for i in range(6): x=22+i*(w-44)/6; ret(x,h*.25,(w-44)/6-3,h*.5,0x23252a); ret(x+4,h*.38,(w-44)/6-11,h*.12,0xe6e6e0 if i!=3 else 0xe08a2e)
caixa('p_luz',140,110,quadroluz,0xe3e2da)
def tomada(w,h):
    cor(0xffffff); g.new_path(); r=16; cx,cy=w/2,h/2; ww,hh=40,20; g.new_sub_path(); g.arc(cx-ww/2,cy,hh/2+3,math.pi/2,1.5*math.pi); g.arc(cx+ww/2,cy,hh/2+3,-math.pi/2,math.pi/2); g.close_path(); cor(0xd9d8d0); g.fill()
    for x,y in [(-15,0),(0,3),(15,0)]: disco(cx+x,cy+y,3.6,0x1a1a1a)
caixa('tomada',80,56,tomada,0xf1f0ea)
def tv_jogo(w,h):
    for k in range(9): ret(k*w/9,0,w/9+1,h,0x3f8a3a if k%2 else 0x4a9944)
    cor(0xf2f5ee); g.set_line_width(2); g.move_to(w*.42,0); g.line_to(w*.34,h); g.stroke(); g.save(); g.translate(w*.38,h*.5); g.scale(1,.55); g.arc(0,0,42,0,7); g.restore(); g.stroke()
    for i in range(13): x,y=R.uniform(.05,.95)*w,R.uniform(.16,.95)*h; c=[0xf4f4f4,0x1d6b3a][i%2]; ret(x-2.5,y-9,5,8,c); ret(x-2,y-1,4,5,0x22252b if i%2==0 else 0xf4f4f4); disco(x,y-11,2.3,R.choice([0x5b3a26,0xb98560,0x3a2418])); g.save(); g.translate(x+3,y+5); g.scale(1,.3); cor(0x1b3d1b,.5); g.arc(0,0,6,0,7); g.restore(); g.fill()
    disco(w*.52,h*.6,1.8,0xffffff); ret(10,8,118,18,0x15181d); letra('COR 1 × 1 COQ',69,22,15,0xffffff); letra("38'",146,22,15,0xffffff)
caixa('tv_jogo',320,180,tv_jogo)
def tv_novela(w,h):
    G=cairo.LinearGradient(0,0,w,h); G.add_color_stop_rgb(0,.55,.36,.22); G.add_color_stop_rgb(1,.18,.12,.16); g.set_source(G); g.paint(); ret(w*.62,h*.1,w*.28,h*.5,0xe8c684); ret(w*.755,h*.1,4,h*.5,0x4a2a18)
    for x,s,c,p,k in [(.30,1,0x8c2f3b,0x8a5a3c,0x1c1210),(.66,.92,0x2d4258,0xc79a76,0x3a2414)]: disco(w*x,h*.46,30*s,k); disco(w*x,h*.50,23*s,p); g.new_path(); g.move_to(w*x-58*s,h); g.curve_to(w*x-54*s,h*.72,w*x-22*s,h*.72,w*x,h*.72); g.curve_to(w*x+22*s,h*.72,w*x+54*s,h*.72,w*x+58*s,h); cor(c); g.fill()
caixa('tv_novela',320,180,tv_novela)
# ---------------- recortes com transparência
def croche(w,h):
    c=w/2; cor(0xf3eee0); 
    for r,n in [(.46,28),(.36,22),(.26,16),(.16,10)]:
        g.set_line_width(4.5)
        for k in range(n): a=k/n*6.283; g.arc(c+w*r*math.cos(a),c+w*r*math.sin(a),w*r*3.0/n,0,7); g.stroke()
        g.set_line_width(5); g.arc(c,c,w*(r-.055),0,7); g.stroke()
    g.set_line_width(3)
    for k in range(20): a=k/20*6.283; g.move_to(c+w*.1*math.cos(a),c+w*.1*math.sin(a)); g.line_to(c+w*.42*math.cos(a),c+w*.42*math.sin(a)); g.stroke()
    disco(c,c,w*.085,0xf3eee0)
caixa('croche',200,200,croche)
def folha_larga(w,h,c1=0x3f7a3c,c2=0x8fbf6a):
    g.new_path(); g.move_to(w*.5,h*.99); g.curve_to(-w*.12,h*.80,w*.02,h*.25,w*.5,h*.02); g.curve_to(w*.98,h*.25,w*1.12,h*.80,w*.5,h*.99); G=cairo.LinearGradient(0,0,w,0); G.add_color_stop_rgb(0,.20,.42,.18); G.add_color_stop_rgb(.5,.33,.58,.27); G.add_color_stop_rgb(1,.18,.38,.17); g.set_source(G); g.fill(); cor(c2,.8); g.set_line_width(2.4); g.move_to(w*.5,h*.99); g.line_to(w*.5,h*.05); g.stroke(); g.set_line_width(1)
    for k in range(8):
        for s in (-1,1): y=h*(.88-k*.1); g.move_to(w*.5,y); g.curve_to(w*(.5+s*.15),y-h*.04,w*(.5+s*.28),y-h*.09,w*(.5+s*.36),y-h*.14); g.stroke()
caixa('folha_larga',96,140,folha_larga)
def costela(w,h):
    g.push_group(); g.new_path(); g.move_to(w*.5,h*.90); g.curve_to(-w*.10,h*1.05,-w*.08,h*.35,w*.5,h*.02); g.curve_to(w*1.08,h*.35,w*1.10,h*1.05,w*.5,h*.90); G=cairo.LinearGradient(0,0,w,h); G.add_color_stop_rgb(0,.12,.33,.15); G.add_color_stop_rgb(1,.24,.47,.22); g.set_source(G); g.fill(); g.set_operator(cairo.OPERATOR_CLEAR)
    for k in range(5):
        for s in (-1,1): y=h*(.78-k*.13); g.new_path(); g.move_to(w*(.5+s*.12),y-h*.02); g.curve_to(w*(.5+s*.3),y-h*.02,w*(.5+s*.5),y-h*.10,w*(.5+s*.64),y-h*.17); g.line_to(w*(.5+s*.64),y-h*.10); g.curve_to(w*(.5+s*.5),y-h*.03,w*(.5+s*.3),y+h*.035,w*(.5+s*.12),y-h*.02); g.fill()
    g.set_operator(cairo.OPERATOR_ATOP); cor(0x9cc47c,.8); g.set_line_width(3); g.move_to(w*.5,h*.92); g.line_to(w*.5,h*.06); g.stroke(); g.set_line_width(1.2)
    for k in range(5):
        for s in (-1,1): y=h*(.84-k*.13); g.move_to(w*.5,y); g.curve_to(w*(.5+s*.15),y-h*.04,w*(.5+s*.3),y-h*.08,w*(.5+s*.40),y-h*.15); g.stroke()
    g.pop_group_to_source(); g.paint()
caixa('costela',220,220,costela)
def samamb(w,h):
    cor(0x5c7a3a); g.set_line_width(3); g.move_to(w*.5,h); g.line_to(w*.5,2); g.stroke()
    for k in range(34):
        y=h*(.985-k*.0287); l=w*.47*math.sin(min(1,(k+5)/16)*math.pi/2)*(1-(k/34)**2.2)+3
        for s in (-1,1): g.new_path(); g.move_to(w*.5,y); g.curve_to(w*.5+s*l*.4,y-11,w*.5+s*l*.8,y-10,w*.5+s*l,y-9); g.curve_to(w*.5+s*l*.8,y-1,w*.5+s*l*.4,y+3,w*.5,y); cor([0x4f8a3b,0x5f9c46,0x44783a][k%3]); g.fill()
caixa('samambaia',110,330,samamb)
def sujo(tipo):
    def f(w,h):
        n=128; r=np.random.RandomState(3+tipo); 
        def no(s): return cv2.resize(r.rand(max(2,h//s),max(2,w//s)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
        N=no(40)*.4+no(16)*.3+no(6)*.2+no(3)*.1; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); xx/=w; yy/=h
        if tipo==0: m=np.clip((N-.36-np.minimum(1,(1-yy)*1.1+np.abs(xx-.5)*.9)*.33)*5,0,1); pt=(no(4)>.55); a=m*(.35+.6*pt)*.75; c=(28,32,30)       # mofo que sobe do canto
        elif tipo==1: a=np.clip((np.exp(-((yy-.5+(no(20)-.5)*.03)/.05)**2)+.7*np.exp(-((yy-.62)/.02)**2)+.4*np.exp(-((yy-.41)/.012)**2))*np.clip(no(12)*1.6-.45,0,1),0,1)*np.sin(xx*3.14)**.5*.75; c=(62,52,42)  # encosto de cadeira
        elif tipo==2: d=np.hypot(xx-.5,yy-.5); a=np.clip((.5-d)*2.2*(N*1.3+.1),0,1)*.16; c=(70,55,40)       # mão em volta do interruptor
        elif tipo==3: a=np.clip((N-.35)*3,0,1)*(1-yy)**1.2*np.clip(np.minimum(xx,1-xx)*8,0,1)*.5*(.4+no(4)*.9)*np.clip(yy*20,0,1); c=(120,84,40)      # escorrido de água
        else: d=np.abs(np.hypot(xx-.5,yy-.5)-.40+(N-.5)*.03); a=np.exp(-(d/.022)**2)*(.35+.6*no(24))*.55; c=(74,44,24)   # marca de copo
        a=np.clip(a,0,1); im=np.zeros((h,w,4),np.uint8); 
        for i,q in enumerate(c[::-1]): im[...,i]=q*a
        im[...,3]=a*255; st=cairo.ImageSurface.create_for_data(bytearray(im.tobytes()),cairo.FORMAT_ARGB32,w,h); g.set_source_surface(st,0,0); g.paint()
    return f
for i,(n,w,h) in enumerate([('mofo',240,160),('risco',260,60),('mao',110,110),('escorrido',90,220),('copo',72,72)]): caixa(n,w,h,sujo(i))
# ---------------- embalagens e nome da padaria: arte do Marca (campo/marca), só a frente; lata e garrafa entram abertas
import cairosvg, io
MA=A+'/../../marca/'; MJ={q['id']:q for b0 in json.load(open(MA+'marcas.json'))['marcas'] for q in b0.get('produtos',[])}
def arte(nome,svg,px,aberta=False):
    q=MJ.get(svg); W0,H0=q['arte_mm']; fr=q['frente_mm'] if not aberta else dict(x=0,y=0,larg=W0,alt=H0); e=px; im=cairosvg.svg2png(url=MA+q['arte'],output_width=int(W0*e*2),output_height=int(H0*e*2)); si=cairo.ImageSurface.create_from_png(io.BytesIO(im))
    def f(w,h):
        for d in ((0,W0) if fr['x']<0 else (0,)):
            g.save(); g.rectangle(-2,-2,w+4,h+4); g.clip(); g.translate((-fr['x']-d)*e,-fr['y']*e); g.scale(.5,.5); g.set_source_surface(si,0,0); g.get_source().set_filter(cairo.FILTER_BEST); g.paint(); g.restore()
    caixa(nome,int(fr['larg']*e),int(fr['alt']*e),f,None); TAM[nome]=[fr['larg']/1000,fr['alt']/1000]
TAM={}
for n,e in [('cafe-500',1.15),('leite',1.15),('leite-po',.9),('acucar',1.15),('farinha',.95),('macarrao',1.0),('polvilho',.85),('saco-pao',.75),('caixa-bolo',.7),('arroz',.55),('feijao',.8),('sabao-po',.8),('extrato',1.0),('bolacha',1.35),('bolacha-doce',1.35),('recheado',1.35),('manteiga',1.2),('margarina',1.1),('chocolate',1.35),('pao-forma',1.0),('salgadinho',.8),('chiclete',1.3),('bala',1.0),('detergente',1.0)]:
    if n in MJ: arte('m_'+n,n,e)
    else: print('sem',n)
for n,e in [('guarana',1.0),('cerveja',1.0),('agua',1.0),('ideal',.9),('copo-cafe',1.0)]: arte('l_'+n,n,e,True)
def flor(w,h):
    im=cairosvg.svg2png(url=MA+'logos/flor-da-augusta.svg',output_width=w*2); si=cairo.ImageSurface.create_from_png(io.BytesIO(im)); g.scale(.5,.5); g.set_source_surface(si,0,0); g.get_source().set_filter(cairo.FILTER_BEST); g.paint()
caixa('flor',620,159,flor,0xf3e2bd); TAM['flor']=[3.4,.872]
for c in '0123456789R$,/kgun': caixa('c_'+c,20,30,lambda w,h,c=c: letra(c,w/2,25,29,0x1c1a17),0xfbf6e6)
def lousa(w,h):
    for _ in range(60): x,y=R.uniform(0,w),R.uniform(0,h); pincel(x,y,x+R.uniform(20,90),y+R.uniform(-8,8),30,0x3a4640,8,.10)
    letra('HOJE TEM',w/2,34,30,0xf0ead8); 
    for i,t in enumerate(['Café coado','Pão na chapa','Pão de queijo','Misto quente','Bauru','Suco de laranja']): letra(t,14,72+i*27,23,0xf0ead8,meio=False,neg=False); cor(0xf0ead8,.35); g.set_line_width(1.5); g.set_dash([2,5]); g.move_to(150,70+i*27); g.line_to(w-14,70+i*27); g.stroke(); g.set_dash([])
# ---------------- Trapo: loja de roupa (artes do Marca) e os avisos da loja (nossos)
for n,e in [('camiseta-linha',.62),('camiseta-chuva',.62),('camiseta-ponto',.62),('etiqueta-trapo',2.2),('sacola-trapo',.32),('etiqueta-rdb',1.6),('caixa-varzea-lado',.8),('caixa-esteves',.55)]: arte('t_'+n,n,e)
# ---------------- apartamento do casal jovem: entrega, caixas e cartazes de show (os cartazes são nossos)
for n,e in [('caixa-pizza',.36),('mochila-myfudi',.27)]: arte('j_'+n,n,e)
for n,e in [('cola',.7),('enxurrada',.7)]: arte('l_'+n,n,e,True)
def show1(w,h):
    for k in range(9): disco(w/2,h*.40,w*(.46-k*.05),[0xe8542f,0xf2c14e][k%2])
    letra('GAROA',w/2,h*.80,38,0xf4ead2); letra('ao vivo no porão, sexta 23h',w/2,h*.88,12,0xf4ead2,neg=False); letra('RUA DO LAVAPÉS, SÃO PAULO',w/2,h*.95,10,0xf2c14e)
def show2(w,h):
    for k in range(26): g.set_line_width(5); cor([0x2b2f77,0xe84393,0x18b7a0][k%3]); g.move_to(0,h*(.02+k*.028)); [g.line_to(x,h*(.02+k*.028)+13*math.sin(x*.045+k*.7)) for x in range(0,w+6,6)]; g.stroke()
    ret(0,h*.76,w,h*.24,0x14131c); letra('NOITE TORTA',w/2,h*.86,25,0xf7f3ff); letra('som, luz e gente até de manhã',w/2,h*.94,11,0x18b7a0,neg=False)
caixa('j_show1',160,224,show1,0x23303f); caixa('j_show2',160,224,show2,0xf0ead8)
def trapo(w,h):
    im=cairosvg.svg2png(url=MA+'logos/trapo.svg',output_width=w*2); si=cairo.ImageSurface.create_from_png(io.BytesIO(im)); g.scale(.5,.5); g.set_source_surface(si,0,0); g.get_source().set_filter(cairo.FILTER_BEST); g.paint()
caixa('trapo',520,169,trapo,0xd9d3c4); TAM['trapo']=[1.6,.52]
def aviso(l,t=26):
    def f(w,h):
        for i,q in enumerate(l): letra(q,14,30+i*(t+5),t if i else t+2,0x1c1c1c,meio=False,neg=i==0)
    return f
caixa('t_aviso1',250,104,aviso(['UMA PEÇA POR PESSOA','no provador.','Obrigado por entender.'],22),0xefebe0); caixa('t_aviso2',250,104,aviso(['ALGODÃO CRU, 220 g','Lava do avesso.','Seca na sombra. Não passa.'],22),0xefebe0); caixa('t_fila',190,190,aviso(['A FILA','COMEÇA','AQUI'],44),0x1c1c1c if False else 0xefebe0)
# ---------------- quitanda, farmácia e bar: embalagens e letreiros do Marca, lousa e cartazes nossos
for n,e in [('caixa-remedio',.9),('serafim-dor',.9),('serafim-febre',.9),('serafim-gases',.9),('curativo',.8),('dental',.7),('sabonete',.9),('xampu',.8),('condicionador',.8),('protetor',.7),('absorvente',.55),('papel-hig',.34),('oleo',.9),('macarrao-500',.42),('acucar-5',.36),('agua-sanitaria',.8),('amaciante',.7),('multiuso',.8),('sabao-barra',.5),('ovos',.6),('salgadinho-cebola',.42),('amendoim',.42),('cerveja-600',.7),('cachaca',.6),('cola-2l',.45),('guarana-2l',.45)]:
    if 'm_'+n not in [q[0] for q in FILA]: arte('m_'+n,n,e)
arte('l_desodorante','desodorante',.8,True)
def letreiro(arq,w,h):
    im=cairosvg.svg2png(url=MA+arq,output_width=w*2); si=cairo.ImageSurface.create_from_png(io.BytesIO(im)); g.scale(.5,.5); g.set_source_surface(si,0,0); g.get_source().set_filter(cairo.FILTER_BEST); g.paint()
for n,arq,w,h,f in [('le_quitanda','letreiros/quitanda-do-nelson.svg',360,75,None),('le_bar','letreiros/bar-do-tio-nercio.svg',360,92,None),('le_sossego','letreiros/drogaria-sossego.svg',380,64,None)]: caixa(n,w,h,lambda w,h,arq=arq: letreiro(arq,w,h),f)
def lousa_bar(w,h):
    for _ in range(50): x,y=R.uniform(0,w),R.uniform(0,h); pincel(x,y,x+R.uniform(20,90),y+R.uniform(-8,8),30,0x3a4640,8,.10)
    letra('NO BALCÃO',w/2,34,30,0xf2c14e)
    for i,t in enumerate(['Prato feito','Bauru','Misto quente','Coxinha','Café coado','Suco de laranja']): letra(t,14,72+i*27,23,0xf0ead8,meio=False,neg=False); cor(0xf0ead8,.35); g.set_line_width(1.5); g.set_dash([2,5]); g.move_to(150,70+i*27); g.line_to(w-14,70+i*27); g.stroke(); g.set_dash([])
caixa('lousa_bar',300,240,lousa_bar,0x27302b)
caixa('av_fiado',220,150,aviso(['FIADO SÓ AMANHÃ.','Hoje a gente','conversa.'],29),0xf6e7a8); caixa('av_receita',220,150,aviso(['REMÉDIO DE TARJA','só com receita.','Pergunte no balcão.'],27),0xf4f6f4); caixa('av_apalpa',220,150,aviso(['NÃO APERTE','O TOMATE.','Ele também é gente.'],25),0xf6e7a8)
caixa('lousa',300,240,lousa,0x27302b); TAM['lousa']=[1.2,.96]
encaixa()
for ap,n in [('r_cafe','m_cafe-500'),('r_arroz','m_arroz'),('r_feijao','m_feijao'),('r_sabao','m_sabao-po'),('r_leite','m_leite'),('r_molho','m_extrato'),('r_neutro','m_detergente')]:
    if n in CX: CX[ap]=CX[n]
CX['_mm']=TAM
b=np.frombuffer(sur.get_data(),np.uint8).reshape(W,W,4).astype(np.float32); a=b[...,3:]/255; rgb=np.where(a>0,b[...,:3]/np.maximum(a,1e-3),0); al=b[...,3]
assert pos[1]+pos[2]<HT
# espalha a cor para fora do recorte: sem borda preta no mipmap
q=rgb*(a>.5); p=(a>.5).astype(np.float32)[...,0]
for k in (3,7,15,31): z=cv2.blur(p,(k,k)); m=(p<.5)&(z>1e-3); q[m]=(cv2.blur(q,(k,k))/np.maximum(z[...,None],1e-3))[m]; p[m]=1
rgb=np.where(a>.02,rgb,q); o=np.dstack([np.clip(rgb,0,255),al]).astype(np.uint8)[:HT]; al=al[:HT]; h=(pos[1]+pos[2]+8); print('altura usada',h,'de',HT,len(CX))
cv2.imwrite(S+'desenhos_cor.webp',o[...,:3],[cv2.IMWRITE_WEBP_QUALITY,88]); cv2.imwrite(S+'desenhos_alfa.webp',o[...,3],[cv2.IMWRITE_WEBP_QUALITY,90]); json.dump(CX,open(S+'desenhos.json','w')); cv2.imwrite('/tmp/d.jpg',(o[...,:3]*(al[...,None]/255.)+90*(1-al[...,None]/255.)).astype(np.uint8)[:h])
