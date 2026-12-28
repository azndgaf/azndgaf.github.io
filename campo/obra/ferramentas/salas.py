#!/usr/bin/env python3
"""Modela e assa as salas falsas (paralaxe). Uso: python3 salas.py [indices] [spp] [prof: refaz só a profundidade]. Saída: ../tex/sala_XX.webp, 512x512, vista de uma câmera a uma largura do vão."""
import sys, os, math, random, subprocess, numpy as np, cv2
A = os.path.dirname(os.path.abspath(__file__)); T = A+'/../tex'; TMP = '/tmp/salas'; os.makedirs(TMP, exist_ok=True)
hexa = lambda h: [((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16) > 10 else int(h[i:i+2],16)/255/12.92 for i in (1,3,5)]
R = random.Random(7)
class S:
    def __init__(s, w, h, d, amb=(.10,.12,.15)): s.w, s.h, s.d, s.amb, s.p = w, h, d, amb, []
    def _(s, t, c, h, cor, a=0, em=0, br=0, tex=-1, esc=1): s.p.append((t,*c,*h,a,*(hexa(cor) if isinstance(cor,str) else cor),em,br,tex,esc))
    def cx(s, x0,x1,y0,y1,z0,z1, cor, **k): s._(0, ((x0+x1)/2,(y0+y1)/2,(z0+z1)/2), (max(abs(x1-x0)/2,.002),max(abs(y1-y0)/2,.002),max(abs(z1-z0)/2,.002)), cor, **k)
    def cl(s, x,y0,y1,z,r, cor, **k): s._(2, (x,(y0+y1)/2,z), (r,abs(y1-y0)/2,r), cor, **k)
    def es(s, x,y,z,rx,ry,rz, cor, **k): s._(1, (x,y,z), (rx,ry,rz), cor, **k)
    def casca(s, piso, parede, teto='#d8d6d0', tp=8, tw=0, ep=2.0, fundo=None, br=.6):
        w,h,d = s.w/2, s.h, s.d
        s.cx(-w-.1,w+.1,-.1,0,.0,-d-.1, piso, tex=tp, esc=ep, br=br); s.cx(-w-.1,w+.1,h,h+.1,0,-d-.1, teto, tex=0, esc=3)
        s.cx(-w-.1,-w,0,h,0,-d, parede, tex=tw, esc=3); s.cx(w,w+.1,0,h,0,-d, parede, tex=tw, esc=3); s.cx(-w,w,0,h,-d,-d-.1, fundo or parede, tex=tw, esc=3)
        s.cx(-w,w,0,.1,-d,-d+.02,'#4a443c')
    def painel(s, x, z, lx=.6, lz=.6, cor='#eef4ff', em=9): s.cx(x-lx/2,x+lx/2,s.h-.03,s.h-.01,z-lz/2,z+lz/2, cor, em=em)
    def bola(s, x, y, z, r=.14, cor='#ffcf8a', em=16): s.cl(x,y+r,s.h,z,.008,'#222222'); s.es(x,y,z,r,r,r,cor,em=em)
    def mesa(s, x, z, l=.7, cor='#6b4a30', h=.74): s.cx(x-l/2,x+l/2,h-.04,h,z-l/2,z+l/2,cor,br=.5); s.cl(x,0,h-.04,z,.035,'#2a2a2a')
    def cadeira(s, x, z, cor='#7a4a2a', f=1):
        for a in (-.17,.17):
            for b in (-.17,.17): s.cx(x+a-.015,x+a+.015,0,.44,z+b-.015,z+b+.015,cor)
        s.cx(x-.2,x+.2,.43,.47,z-.2,z+.2,cor); s.cx(x-.2,x+.2,.62,.88,z-f*.19,z-f*.21,cor)
    def estante(s, x0,x1,y0,y1,z, cor, itens, prof=.32, n=5, parede='z', cheio=.92, hmin=.12, hmax=.3, larg=(.05,.16)):
        # estante no fundo (parede z) ou na lateral (parede x: x0..x1 viram z)
        def b(a0,a1,c0,c1,e0,e1,k,**q):
            if parede == 'z': s.cx(a0,a1,c0,c1,z+e0,z+e1,k,**q)
            else: sg = -1 if z > 0 else 1; s.cx(z+sg*e0,z+sg*e1,c0,c1,a0,a1,k,**q)
        b(x0,x1,y0,y1,0,.02,cor); st=(y1-y0)/n
        for i in range(n+1): b(x0,x1,y0+i*st-.012,y0+i*st+.012,0,prof,cor)
        for q in range(int(abs(x1-x0)/1.0)+2):
            a = x0+(x1-x0)*q/(int(abs(x1-x0)/1.0)+1); b(a-.012,a+.012,y0,y1,0,prof,cor)
        for i in range(n):
            a = min(x0,x1)+.03
            while a < max(x0,x1)-.05:
                l = R.uniform(*larg); hh = min(st-.04, R.uniform(hmin,hmax))
                if R.random() < cheio: b(a,a+l*.93,y0+i*st+.012,y0+i*st+.012+hh,prof*.15,prof*R.uniform(.75,.95),R.choice(itens))
                a += l
    def quadro(s, x, y, z, l, h, cor, mold='#1c1a18'): s.cx(x-l/2-.03,x+l/2+.03,y-h/2-.03,y+h/2+.03,z,z+.03,mold); s.cx(x-l/2,x+l/2,y-h/2,y+h/2,z+.03,z+.035,cor)
    def pessoa(s, x, z, cor='#2c3a55', pele='#b98a66', alt=1.7, cal='#23252b'):
        if os.environ.get('SEM_GENTE'): return   # boneco de cilindro atrás do vidro é o que mais entrega
        s.cl(x-.08,0,alt*.48,z,.07,cal); s.cl(x+.08,0,alt*.48,z,.07,cal); s.es(x,alt*.64,z,.2,.3,.13,cor); s.es(x-.23,alt*.6,z,.055,.27,.06,cor); s.es(x+.23,alt*.6,z,.055,.27,.06,cor); s.es(x,alt*.925,z,.085,.12,.1,pele); s.es(x,alt*.955,z-.02,.095,.1,.105,'#1a1310')
    def manequim(s, x, z, c1, c2): s.pessoa(x,z,c1,'#d9d5cc',1.75,c2); s.es(x,1.67,z-.02,.09,.11,.1,'#d9d5cc'); s.cl(x,0,.03,z,.2,'#444444')
    def salva(s, i, spp, expo=1.0):
        with open(f'{TMP}/{i}.txt','w') as f:
            f.write(f'{s.w} {s.h} {s.d} {s.amb[0]} {s.amb[1]} {s.amb[2]} {len(s.p)}\n'); f.writelines(' '.join('%g'%q for q in p)+'\n' for p in s.p)
        subprocess.run([TMP+'/salas',f'{TMP}/{i}.txt',f'{TMP}/{i}.raw',str(spp),TMP],check=True)
        a = np.fromfile(f'{TMP}/{i}.raw',np.float32).reshape(512,512,4); z = a[...,3]; a = a[...,:3]; m = np.median(a.mean(2)); a = a*expo*.30/max(m,.02); a = a/(1+a*.35)*1.05
        o = (np.where(a<=.0031308,a*12.92,1.055*np.power(np.maximum(a,1e-9),1/2.4)-.055).clip(0,1)*255).astype(np.uint8)[...,::-1]
        o = cv2.bilateralFilter(o, 5, 14, 2); so_prof = len(sys.argv) > 3; cv2.imwrite(f'{T}/prof_{i:02d}.png', (z.clip(0,1)*255+.5).astype(np.uint8)); so_prof or cv2.imwrite(f'{T}/sala_{i:02d}.webp', o, [cv2.IMWRITE_WEBP_QUALITY,84])
GAR = ['#4a2a12','#1f4a22','#7a4a14','#c9b98a','#8a1f1a','#d8d4c4','#20252c','#b8791e']; LIV = ['#7a1f1c','#1f3a5a','#d8cba8','#2c5a3c','#c98a2c','#3a2a44','#e4ddcc','#8a4a2a','#20242a','#5a7a8a']
PRO = ['#d23a2a','#e8c22c','#2a6ab8','#2c9a4c','#f0ece0','#e87a1c','#7a3a9a','#f4f0e8','#b81c2c','#3cb0b8']; ROU = ['#1c1d22','#5a6a7a','#b8a888','#7a2c2c','#e0dccf','#3a4a34','#c98a5a','#2c3a5a','#8a8a8a','#d8b8a0']
def boteco():
    s = S(5,3.2,7); s.casca('#b9a88a','#e6dcc0',tp=3,ep=1.2,fundo='#e6dcc0'); s.cx(-2.5,-2.48,0,1.6,0,-7,'#5a8f94',tex=2,esc=.8,br=1); s.cx(2.48,2.5,0,1.6,0,-7,'#5a8f94',tex=2,esc=.8,br=1); s.cx(-2.5,2.5,0,1.6,-7,-6.98,'#5a8f94',tex=2,esc=.8,br=1)
    s.cx(-2.4,.9,0,1.05,-4.2,-4.8,'#6a3a20',br=.4); s.cx(-2.45,.98,1.05,1.1,-4.1,-4.85,'#c4bfb4',br=1); s.estante(-2.3,1.4,1.3,2.75,-6.95,'#5a3a22',GAR,n=4,prof=.26,hmin=.2,hmax=.31,larg=(.07,.1)); s.cx(1.6,2.35,0,2,-6.9,-6.2,'#e8e8e4',br=.8); s.cx(1.66,2.29,.25,1.85,-6.2,-6.18,'#7fb8c8',em=1.0)
    s.cx(-2.2,-1.2,1.1,1.5,-4.25,-4.7,'#d8d4c8',br=1); [s.es(-2.1+.13*i,1.2,-4.4,.05,.05,.05,'#c98a2c') for i in range(7)]
    for x,z in ((-1.3,-1.6),(1.3,-1.5),(1.4,-3.4)): s.mesa(x,z,.72,'#e0b020'); s.cadeira(x-.55,z,'#e0b020',0); s.cadeira(x,z-.6,'#e0b020',1); s.cl(x+.1,.74,.98,z,.035,'#5a2e10'); s.cl(x-.15,.74,.86,z+.1,.03,'#d8b04a')
    s.pessoa(-.6,-5.3,'#e8e4da'); s.pessoa(.2,-3.8,'#3a5a7a','#8a5a3c'); s.painel(-1,-2,1.2,.14,'#f4f8ff',10); s.painel(1,-4.6,1.2,.14,'#f4f8ff',10); s.cx(-.6,1.6,2.2+.62,2.2+.9,-6.9,-6.85,'#c41c1c',em=1.2); s.cx(1.9,2.45,2.0,2.45,-1.8,-2.6,'#1a4aa8',em=1.2); return s
def cafe():
    s = S(5,3.2,7); s.casca('#8a7458','#d8c8a8',tp=8,ep=2.6,fundo='#2c3a34'); s.cx(-2.4,1.2,0,1.0,-4.3,-5,'#7a5230',br=.3); s.cx(-2.45,1.25,1.0,1.05,-4.2,-5.05,'#ded8cc',br=1); s.cx(-2.2,-.9,1.05,1.5,-4.25,-4.7,'#cfe0e0',br=1); [s.es(-2.1+.16*i,1.14,-4.4,.06,.05,.06,R.choice(['#b8752c','#6a3414','#e0c090'])) for i in range(8)]
    s.cx(-.2,.5,1.05,1.5,-4.5,-4.95,'#b8bcc0',br=1); s.estante(-2.3,2.3,1.6,2.7,-6.95,'#7a5230',['#3a2418','#e4dccb','#8a5a34','#2c2c2c','#c4a070'],n=3,prof=.26,cheio=.8); [s.cx(-2+1.1*i,-1.1+1.1*i,2.75,3.05,-6.9,-6.86,'#1c1c1a') for i in range(4)]
    for x,z in ((-1.4,-1.4),(1.3,-1.6),(1.5,-3.3)): s.mesa(x,z,.65,'#a8784a'); s.cadeira(x-.5,z+.1,'#3a2a1c',0); s.cadeira(x+.05,z-.55,'#3a2a1c',1); s.cl(x,.74,.8,z,.04,'#f4f0e8')
    [s.bola(x,2.25,z) for x,z in ((-1.7,-4.4),(-.6,-4.4),(.5,-4.4),(-1.4,-1.5),(1.4,-1.7),(1.5,-3.3))]; s.pessoa(-.5,-5.6,'#5a3a28'); s.pessoa(1.75,-3.45,'#8a3a3a','#d8a888',1.25); s.cl(2.1,0,.4,-.7,.18,'#b86a44'); [s.es(2.1+R.uniform(-.2,.2),.75+R.uniform(-.2,.35),-.7+R.uniform(-.2,.2),.13,.05,.12,'#2f5a2c',a=R.random()*3) for _ in range(26)]; return s
def roupa(a='#ece8e0', b='#c9c2b4', arr=ROU):
    s = S(5,3.2,6.5); s.casca('#c8c0b0',a,tp=8,ep=2.6,fundo=b)
    for z0,x in ((-1.2,-2.2),(-1.2,2.2)):
        s.cx(x-.02,x+.02,1.72,1.75,z0,-5.8,'#1c1c1c'); z = z0
        while z > -5.7: s.cx(x-.24,x+.24,R.uniform(.55,.9),1.68,z,z-.045,R.choice(arr)); z -= .075
    for z in (-3,-4.4): 
        s.cx(-.7,.7,.0,.8,z-.35,z+.35,'#b89468',br=.3)
        for i in range(5):
            for q in range(R.randint(2,5)): s.cx(-.62+.26*i,-.4+.26*i,.8+.04*q,.835+.04*q,z-.2,z+.2,R.choice(arr))
    s.cx(.6,2,0,1.05,-5.4,-5.9,'#e8e4da'); s.pessoa(1.2,-6.1,'#1c1d22','#8a5a3c'); s.cx(-1.9,-.9,.1,2.1,-6.5,-6.46,'#aeb8bc',br=1)
    [s.painel(x,z,.16,.16,'#fff0da',60) for x in (-1.6,0,1.6) for z in (-.9,-2.4,-4,-5.6)]; return s
def mercado():
    s = S(5,3.2,8); s.casca('#d8d6d0','#f0eee8',tp=9,ep=2.4); 
    for x in (-2.48,2.48): s.estante(-.8,-7.4,.1,2.1,x,'#e4e4e0',PRO,parede='x',n=5,prof=.4,larg=(.07,.2))
    for x in (-.55,.75):
        s.cx(x-.3,x+.3,0,1.5,-2,-6.2,'#dcdcd8')
        for lado in (-1,1):
            for y in (.12,.48,.84,1.18):
                z=-2.05
                while z>-6.1: l=R.uniform(.08,.2); s.cx(x+lado*.3,x+lado*.42,y,y+R.uniform(.14,.28),z,z-l*.92,R.choice(PRO)); z-=l
        for y in (.12,.48,.84,1.18):
            q=x-.28
            while q<x+.24: l=R.uniform(.07,.14); s.cx(q,q+l*.9,y,y+R.uniform(.14,.28),-2+.0,-2+.12,R.choice(PRO)); q+=l
    s.cx(-2.4,2.4,.1,2.2,-7.95,-7.4,'#e8ecec'); s.cx(-2.3,2.3,.3,2.05,-7.4,-7.38,'#cfe8f0',em=.9); [s.cx(-2.2+.18*i,-2.08+.18*i,.35+.42*j,.62+.42*j,-7.38,-7.36,R.choice(PRO)) for i in range(25) for j in range(4)]
    s.cx(1.2,2.4,0,1,-.7,-1.4,'#c8c8c4'); s.pessoa(1.9,-1.75,'#b81c2c','#8a5a3c'); [s.painel(x,z,.2,1.2,'#f2f8ff',10) for x in (-1.3,.1,1.5) for z in (-1.4,-3.6,-6)]; return s
def barbearia():
    s = S(5,3.2,6.5); s.casca('#c4bba8','#3c4a44',tp=3,ep=1.6,fundo='#7a3428',tw=0); s.cx(-2.5,2.5,0,1,-6.5,-6.48,'#e8e4d8',tex=2,esc=.8,br=1)
    for i,z in enumerate((-1.6,-3.2,-4.8)):
        s.cx(-2.48,-2.44,1.05,2.25,z-.45,z+.45,'#c8d4d8',br=1); s.cx(-2.48,-2.45,1.0,2.3,z-.5,z+.5,'#8a6a3a'); s.cx(-2.48,-2.05,.86,.92,z-.6,z+.6,'#5a3a24'); [s.cl(-2.25,.92,1.1,z-.4+.12*k,.03,R.choice(PRO)) for k in range(6)]
        s.cl(-1.2,.0,.5,z,.05,'#b8bcc0',br=1); s.cl(-1.2,0,.05,z,.28,'#b8bcc0',br=1); s.cx(-1.48,-.92,.5,.64,z-.28,z+.28,'#7a1f1c',br=.6); s.cx(-.98,-.86,.62,1.3,z-.26,z+.26,'#7a1f1c',br=.6); s.cx(-1.45,-.95,.78,.84,z-.33,z-.26,'#c8c8c8',br=1); s.cx(-1.45,-.95,.78,.84,z+.26,z+.33,'#c8c8c8',br=1); s.bola(-2.1,2.55,z,.09,'#ffe0b0',22)
    s.cx(1.7,2.4,0,.45,-1.2,-4.2,'#2c2018',br=.4); s.cx(2.2,2.42,.45,.95,-1.2,-4.2,'#2c2018',br=.4); s.pessoa(1.7,-2.4,'#d8d4c4','#c89a78',1.25); s.pessoa(-.75,-3.75,'#1a1a1c','#6a432c'); [s.quadro(x,2.0,-6.46,.5,.65,R.choice(LIV)) for x in (-1.6,-.8,0,.8,1.6)]; [s.painel(x,z,.15,1,'#fff0d8',10) for x in (0,1.4) for z in (-1.6,-4.2)]; return s
def livraria(itens=LIV, cor='#6a4428'):
    s = S(5,3.2,7); s.casca('#8a6a48','#d8ccb0',tp=8,ep=2.6); 
    for x in (-2.48,2.48): s.estante(-.6,-6.6,.05,2.7,x,cor,itens,parede='x',n=8,prof=.3,larg=(.025,.06),hmin=.18,hmax=.29)
    s.estante(-2.1,2.1,.05,2.7,-6.95,cor,itens,n=8,prof=.3,larg=(.025,.06),hmin=.18,hmax=.29)
    for z in (-2,-4.2):
        s.cx(-.8,.8,0,.78,z-.45,z+.45,'#7a5230')
        for i in range(7):
            for j in range(3): s.cx(-.74+.22*i,-.56+.22*i,.78,.8+R.uniform(.02,.16),z-.4+.28*j,z-.17+.28*j,R.choice(itens))
    s.pessoa(1.35,-3.1,'#8a6a3a','#d8a888'); s.pessoa(-1.4,-4.9,'#3a4a5a','#5a3a28',1.75); [s.bola(x,2.5,z,.13) for x in (-.9,.9) for z in (-1.4,-3.2,-5.2)]; return s
def restaurante():
    s = S(5,3.2,8); s.casca('#5a4230','#b8a890',tp=8,ep=2.6,fundo='#4a2c20'); s.cx(-2.5,2.5,0,1.1,-8,-7.98,'#3a2418'); s.cx(-1.8,1.8,1.3,2.5,-7.98,-7.95,'#e8a860',em=.55)
    for x in (-1.6,0,1.6):
        for z in (-1.3,-3.0,-4.7,-6.4):
            s.mesa(x,z,.75,'#ece6d8'); s.cadeira(x,z-.6,'#2c1c14',1); s.cadeira(x,z+.58,'#2c1c14',-1); [s.cl(x+a,.74,.9,z+b,.03,'#d8e0e0',br=1) for a,b in ((-.2,.1),(.2,-.1))]; s.cl(x,.74,.752,z,.13,'#f8f6f0'); s.bola(x,2.1,z,.1,'#ffbe70',20)
    for x,z,c in ((0,-3.65,'#7a2c2c'),(1.6,-5.35,'#2c4a6a'),(-1.6,-1.95,'#d8cdb4'),(-1.6,-.7,'#2c3a34')): s.pessoa(x,z,c,R.choice(['#d8a888','#8a5a3c','#5a3a28']),1.28)
    s.pessoa(.8,-5.6,'#16161a'); [s.quadro(-2.44,1.9,z,.02,.6,'#c98a4a') for z in (-2,-4,-6)]; return s
def farmacia():
    s = S(5,3.2,7); s.casca('#e8ecec','#f4f6f6',tp=9,ep=2.4); B=['#f8f8f8','#2a7ab8','#e8eef4','#d23a4a','#f4c83a','#2c9a6c','#c8dcec']
    for x in (-2.48,2.48): s.estante(-.6,-6.4,.1,2.3,x,'#f4f4f4',B,parede='x',n=6,prof=.34,larg=(.05,.12),hmin=.1,hmax=.24)
    s.estante(-2.1,2.1,1.1,2.6,-6.95,'#f4f4f4',B,n=5,larg=(.05,.12),hmin=.1,hmax=.24); s.cx(-1.9,1.9,0,1.05,-5.4,-5.9,'#dfe8ea',br=.6); s.cx(-.45,.45,0,1.35,-2,-3.8,'#f0f0f0')
    for y in (.15,.5,.9): 
        z=-2.02
        while z>-3.75: l=R.uniform(.07,.14); s.cx(-.55,-.45,y,y+.22,z,z-l*.9,R.choice(B)); s.cx(.45,.55,y,y+.22,z,z-l*.9,R.choice(B)); z-=l
    s.pessoa(-.6,-6.2,'#f4f6f6','#c89a78'); s.pessoa(.9,-4.8,'#3a4a5a','#6a432c'); [s.painel(x,z,.6,.6,'#eef6ff',7) for x in (-1.3,1.3) for z in (-1.2,-3,-4.8)]; s.cx(-1.2,1.2,2.7,3.0,-6.9,-6.85,'#18a07a',em=1.6); return s
def discos():
    s = livraria(['#1c1c20','#d23a2a','#e8c22c','#3a5a8a','#e4dccb','#c96a2c','#6a2c5a','#1f6a5a'],'#2c2c30'); s.cx(-2.4,2.4,2.75,2.95,-6.6,-6.55,'#ff4a7a',em=2.5); return s
def tatuagem():
    s = S(5,3.2,6.5); s.casca('#2a2a2c','#1f2224',tp=8,ep=2.6,fundo='#26282a',br=1); 
    for i in range(9):
        for j in range(4):
            if R.random()<.9: s.quadro(-2.1+.52*i,.95+.5*j,-6.48,.36,.38,R.choice(['#e8e0cc','#d8c8a8','#c8bca0','#efe9da']))
    s.cx(-1.7,-.1,.55,.7,-3.6,-4.3,'#1a1a1c',br=.8); s.cl(-.9,0,.55,-3.95,.08,'#b0b4b8',br=1); s.pessoa(-.4,-4.7,'#101012','#d8a888'); s.cx(1.1,2.3,0,1.05,-1.6,-3.4,'#3a2a20',br=.4); s.pessoa(1.8,-3.7,'#5a1f1c','#c89a78'); s.cx(-2.44,-2.4,1.4,2.2,-1.2,-3.4,'#ff3a5a',em=2.2); [s.bola(x,2.5,z,.1,'#ffd9a0',24) for x,z in ((-1.4,-3.6),(-.4,-3.9),(1.7,-2.4),(0,-1.4))]; return s
def lobby(p='#b8a88c', br=1):
    s = S(5,3.4,8,(.14,.16,.2)); s.casca('#a89c88',p,tp=4,ep=2.4,tw=4,br=1); s.cx(-2,.2,0,1.1,-5.6,-6.3,'#4a3020',br=.6); s.cx(-2.05,.25,1.1,1.14,-5.5,-6.35,'#1c1c1c',br=1); s.pessoa(-1,-6.6,'#1c2230','#8a5a3c'); s.cx(1,1.95,0,2.2,-8,-7.95,'#b8bcc0',br=1); s.cx(1.46,1.48,0,2.2,-7.95,-7.94,'#222222')
    s.cx(1.6,2.4,.2,.45,-2,-4.2,'#3a4a44'); s.cx(2.2,2.44,.45,.85,-2,-4.2,'#3a4a44'); s.cl(-2.1,0,.5,-1.2,.2,'#d8d4cc'); [s.es(-2.1+R.uniform(-.3,.3),.95+R.uniform(-.35,.6),-1.2+R.uniform(-.3,.3),.16,.05,.1,'#2f5a2c',a=R.random()*3) for _ in range(40)]; s.quadro(-1,2.1,-7.98,1.6,.9,'#c98a4a'); [s.painel(x,z,.18,.18,'#ffe2b8',55) for x in (-1.4,0,1.4) for z in (-1.2,-3.2,-5.4,-7.2)]; return s
def corredor():
    s = S(4,3,14); s.casca('#b8b0a0','#e4dccb',tp=3,ep=1.6); 
    for i,z in enumerate(range(-1,-13,-2)):
        for x,g in ((-1.98,1),(1.98,-1)): s.cx(x,x+g*.03,.1,2.3,z,z-1.6,R.choice(['#ffd9a0','#dcecff','#ffc4d0','#d8ffe0','#ffe8c8']),em=.9); s.cx(x,x+g*.12,2.35,2.75,z,z-1.6,R.choice(PRO),em=.5); [s.cx(x+g*.03,x+g*.1,.3+.5*q,.65+.5*q,z-.1-.25*k,z-.28-.25*k,R.choice(PRO+ROU)) for q in range(4) for k in range(6)]
        s.painel(0,z-.8,1.2,.15,'#f0f6ff',9)
    s.pessoa(.4,-6,'#2c3a55'); s.pessoa(-.6,-9,'#7a2c2c','#d8a888'); return s
def apto(k):
    s = S(3.6,2.7,4.5); q = [('#e8dcc4','#a8784a'),('#c8d4cc','#8a6a48'),('#e4d0c0','#b89468')][k]; s.casca(q[1],q[0],tp=8,ep=2.6)
    if k == 0:
        s.cx(-1.7,-.9,0,.42,-1.2,-3.4,'#6a4a5a'); s.cx(-1.78,-1.5,.4,.85,-1.2,-3.4,'#6a4a5a'); s.cx(1.45,1.75,0,.5,-1.4,-3.2,'#4a3020'); s.cx(1.62,1.68,.6,1.35,-1.6,-3,'#4a7ab8',em=1.6); s.quadro(-.4,1.6,-4.48,1.0,.7,'#c96a3c'); s.estante(.5,1.6,.1,2.2,-4.48,'#5a3a24',LIV,n=6,prof=.28,larg=(.03,.09)); s.cl(-1.5,0,1.5,-3.8,.02,'#222222'); s.es(-1.5,1.6,-3.8,.2,.16,.2,'#ffd090',em=9); s.bola(0,2.2,-2.2,.13)
    elif k == 1:
        s.cx(-.9,.9,.0,.45,-2.3,-4.4,'#5a3a24'); s.cx(-.88,.88,.45,.65,-2.3,-4.35,'#d8dce4'); s.cx(-.88,.88,.6,.7,-2.4,-3.5,'#4a6a8a'); s.cx(-.95,.95,.4,1.2,-4.4,-4.47,'#5a3a24'); s.cx(1.0,1.75,0,2.3,-2.4,-4.4,'#c8b490'); s.cx(-1.6,-1.1,0,.5,-3.9,-4.4,'#5a3a24'); s.es(-1.35,.8,-4.1,.14,.13,.14,'#ffc880',em=22); s.quadro(-.2,1.75,-4.48,.8,.5,'#7a9a8a'); s.painel(0,-1.8,.4,.4,'#ffe8c8',10)
    else:
        s.cx(-1.7,1.7,0,.9,-3.9,-4.48,'#e8e4dc'); s.cx(-1.72,1.72,.9,.94,-3.85,-4.48,'#2a2a2c',br=1); s.cx(-1.7,.6,1.5,2.3,-4.1,-4.48,'#e8e4dc'); s.cx(-1.7,1.7,.94,1.5,-4.48,-4.46,'#a8c4c0',tex=2,esc=.8,br=1); s.cx(.95,1.7,0,1.85,-3.75,-4.45,'#dcdee0',br=.6); s.mesa(-.2,-1.9,.9,'#c8a070'); s.cadeira(-.9,-1.9,'#3a3a3c',0); s.cadeira(-.2,-2.6,'#3a3a3c',1); s.pessoa(.6,-3.3,'#8a3a4a','#c89a78',1.62); s.painel(0,-2.4,1.2,.15,'#f4f8ff',12)
    return s
def escritorio(k):
    s = S(4.4,2.8,7); s.casca('#6a7078',['#dcdcd8','#c8ccd0'][k],tp=8,ep=2.6)
    if k == 0:
        for x in (-1.5,0,1.5):
            for z in (-1.3,-3.2,-5.1): s.cx(x-.6,x+.6,.7,.74,z-.35,z+.35,'#d8ccb4'); s.cx(x-.55,x-.5,0,.7,z-.3,z+.3,'#888888'); s.cx(x+.5,x+.55,0,.7,z-.3,z+.3,'#888888'); s.cx(x-.27,x+.27,.88,1.2,z-.1,z-.07,'#16181c'); s.cx(x-.25,x+.25,.9,1.18,z-.07,z-.065,'#8ab4e0',em=1.1); s.cx(x-.22,x+.22,.5,1.05,z+.65,z+.72,'#20242a'); s.cl(x,.0,.45,z+.55,.03,'#222222')
        s.pessoa(0,-2.6,'#d8dce4','#c89a78',1.28); s.pessoa(1.5,-4.5,'#3a4a6a','#6a432c',1.28)
    else: [s.cx(-1.9+.9*i,-1.1+.9*i,0,R.choice([.7,1.3,1.3,2]),-6.9,-6.3,R.choice(['#8a9094','#b0b4b4','#6a7074'])) for i in range(4)]; s.cx(-1.9,-.3,.7,.75,-2,-2.9,'#8a6a48'); s.cx(-2.1,-1.4,0,.5,-4,-4.6,'#b08a58')
    [s.painel(x,z,.6,.6,'#eef6ff',7) for x in (-1.1,1.1) for z in (-1.4,-3.4,-5.4)]; return s
def hotelq():
    s = S(3.6,2.8,4.5); s.casca('#6a2c2c','#d8c49a',tp=8,ep=2.6); s.cx(-.8,.8,0,.5,-2.2,-4.4,'#4a2c1c'); s.cx(-.78,.78,.5,.62,-2.2,-4.3,'#e8e4d8'); s.cx(-.78,.78,.55,.66,-2.3,-3.2,'#8a3a34'); s.cx(-.9,.9,.4,1.3,-4.42,-4.48,'#4a2c1c'); [s.es(x,1.15,-4.25,.13,.13,.13,'#ffc070',em=24) for x in (-1.25,1.25)]; [s.cx(x-.25,x+.25,0,.6,-4.1,-4.45,'#4a2c1c') for x in (-1.25,1.25)]; s.quadro(0,1.9,-4.48,.7,.5,'#5a7a6a'); s.painel(0,-1.6,.3,.3,'#ffdca8',14); return s
def deposito():
    s = S(4,2.8,6); s.casca('#8a8478','#b8b4a8',tp=8,ep=2.6)
    for _ in range(46): x=R.uniform(-1.8,1.8); z=R.uniform(-1.6,-5.8); h=R.uniform(.25,.5); y=R.choice([0,0,.45,.9]); s._(0,(x,y+h/2,z),(R.uniform(.2,.35),h/2,R.uniform(.2,.3)),R.choice(['#b08a58','#a07a48','#c49a68','#8a8a84']),a=R.uniform(-.3,.3))
    s.painel(.3,-3,1.2,.12,'#e8f0ff',12); return s
def galeria_museu():   # acervo em cavaletes de vidro num salão sem parede no meio; as telas são manchas de cor inventadas, nenhum quadro real
    s = S(11.6,5.4,14,(.2,.22,.25)); s.casca('#4a4a48','#d8d6d0',teto='#c4c2bc',tp=8,ep=3.2,br=.8); TIN=['#8a5a34','#3a4a5a','#a8452c','#c8a45a','#4a5a3a','#6a3a4a','#d8c8a4','#2c3a44','#b87a4a']
    for j,z in enumerate((-2.2,-4.8,-7.4,-10,-12.4)):
        for i in range(5):
            x = -4.4+2.2*i+(j%2)*.7; w = R.uniform(.45,.85); h = R.uniform(.5,1.05); y = 1.55
            s.cx(x-.25,x+.25,0,.3,z-.2,z+.2,'#a8a49a'); s.cx(x-w/2-.12,x-w/2-.10,.3,2.3,z-.01,z+.01,'#b8ccca',br=1); s.cx(x+w/2+.10,x+w/2+.12,.3,2.3,z-.01,z+.01,'#b8ccca',br=1); s.cx(x-w/2-.05,x+w/2+.05,y-h/2-.05,y+h/2+.05,z-.03,z+.02,R.choice(['#7a5a2a','#2c2018','#b8924a'])); s.cx(x-w/2,x+w/2,y-h/2,y+h/2,z+.02,z+.035,R.choice(TIN))
            for _ in range(4): a = R.uniform(-w/2,w/4); b = R.uniform(-h/2,h/4); s.cx(x+a,x+a+w*.25,y+b,y+b+h*.25,z+.035,z+.04,R.choice(TIN))
    s.pessoa(-1.2,-3.5,'#2c3a4a'); s.pessoa(2.9,-6.2,'#8a3a34','#d8a888'); s.pessoa(3.4,-6.4,'#d8d4c8','#6a432c'); s.pessoa(-3.4,-8.6,'#3a4a3a')
    for x in (-4.6,-2.3,0,2.3,4.6): s.cx(x-.05,x+.05,5.25,5.35,-.5,-13.5,'#e8e8e4'); [s.painel(x,z,.16,.5,'#ffe9c8',34) for z in (-1.4,-4,-6.6,-9.2,-11.8)]
    return s
LISTA = [boteco,cafe,roupa,mercado,barbearia,livraria,restaurante,farmacia,discos,tatuagem,lobby,corredor,lambda:apto(0),lambda:apto(1),lambda:apto(2),lambda:escritorio(0),lambda:escritorio(1),hotelq,deposito,lambda:roupa('#2c2a2c','#5a2c3a',['#8a2c5a','#e8c22c','#2c6a5a','#c96a2c','#3a2c5a','#e4dccb']),galeria_museu]
if __name__ == '__main__':
    subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp',A+'/salas.c','-o',TMP+'/salas','-lm'],check=True)
    for i in range(14): cv2.cvtColor(cv2.imread(f'{T}/c{i:02d}.webp'),cv2.COLOR_BGR2RGB).tofile(f'{TMP}/t{i:02d}.rgb')
    qs = [int(q) for q in sys.argv[1].split(',')] if len(sys.argv) > 1 and sys.argv[1] != '-' else range(len(LISTA)); spp = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    for i in qs: R.seed(100+i); LISTA[i]().salva(i, spp); print('sala', i, flush=True)
