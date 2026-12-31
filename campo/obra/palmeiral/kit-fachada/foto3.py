# Ruas de prova da terceira leva. RUA=mooca|noventa|conjunto|neo|torre|casas|quebra python3 foto3.py modo LARG ALT AM cams
import os,sys; A3=os.path.dirname(os.path.abspath(__file__)); __file__=A3+'/foto_fachada.py'; T3=open(__file__).read(); a=T3.index("if RUA=='jardins':"); sys.path.insert(0,A3); from leva3 import *
exec(T3[:a].replace("'antigo':9,","'antigo':9,'mooca':2,'noventa':3,'conjunto':4,'neo':5,'torre':6,'casas':7,'quebra':8,")); B.update(ceramica=liso('F_ce','#8f8674',.35),ardosia=folhagem('F_ar','#2b2f33','#4a4f54'),tanque=B['plastico'])
def giro(D,ang,ox,oy):   # gira a peça em torno da origem, para lateral
    c,s_=math.cos(ang),math.sin(ang)
    for p in D.values(): p.v[:]=[np.array((q[0]*c-q[1]*s_+ox,q[0]*s_+q[1]*c+oy,q[2])) for q in p.v]; p.piv=np.zeros(3)
    return D
def vira(D,nos,eixo,g):   # abre a peça no pivô dela, no referencial do Blender
    R3=np.array(__import__('mathutils').Matrix.Rotation(math.radians(g),3,'XYZ'[eixo]))
    for n in nos: p=D[n]; p.v[:]=[p.piv+R3@(np.array(q)-p.piv) for q in p.v]
if RUA=='mooca':
    rua(-3,21,1.9)
    for i,(c,m,w,v) in enumerate((('#b49a72','#d8cfb8','#4a3524','#9c8c70'),('#7f9089','#d9d4c6','#33493f','#a59a80'),('#a8705c','#dcd2bd','#5b3a26','#b7a586'),('#b9b6ab','#8f8a7c','#33475a','#8d8577'))): poe(mooca_terrea(seed=i),i*4.5,0,0,c,v,(.03,.10,.05,.14)[i],.9,.05,moldura=m,madeira=w); cx((i*4.5+.02,.25,3.),(i*4.5+4.48,6,4.3),lj)
elif RUA=='noventa':
    rua(-3,20)
    for i,(c,m,ml,cg) in enumerate((('#c2b59a','#e0dacb','#5b3a26','#d3d0c6'),('#a3a89f','#d9d6cc','#3b2a1e','#3a3f42'),('#bd9f8a','#e0d8c8','#6b4a2f','#6a3b2c'))):
        x=i*5.4; k_=dict(cor=c,velha='#a39a86',idade=(.01,.05,.02)[i],limo=.6,cam=.03,moldura=m,madeira=ml); poe(noventa_garagem(seed=i),x,0,0,**k_); poe(noventa_andar(seed=i),x,0,2.8,**k_); obs,_d=K.monta('social',i+7,L=3.6,H=2.3); M_={q:K.material(f'g{i}_{q}',**(dict(cor=cg,velha='#a9a493',idade=.04,camada=.03,metal=0.,limo=.5,lustro=.45) if q=='ferro' else K.FIXO[q])) for q in('ferro','cromado','plastico')}
        for o in obs: o.location=V(o.location)+V((x+.9,.08,.014)); o.data.materials.append(M_[o['mat']])
elif RUA=='conjunto':
    rua(-6,26,4.); cx((-6,-1.2,.0),(24,16,.06),gr); X=((conjunto_andar,5.4),(conjunto_escada,2.7),(conjunto_andar,5.4)); c='#c4b48e'; mo='#8a5545'
    for fl in range(5):
        x=0.
        for j,(fn,L) in enumerate(X): poe(fn(L=L,H=2.8,**(dict(seed=fl*7+j*3) if L>3 else dict(ultimo=fl==4))),x,0,.1+2.8*fl,c,velha='#a89d84',idade=.03,limo=.8,moldura=mo,ferro=R.choice(('#d9d6cc','#2f3336','#6a3b2c','#4c5f6b')),acesa=.6); x+=L
        [poe(giro((lateral_cega if k==1 else lateral_janelinha)(L=2.7,H=2.8),pi/2,x,2.7*k),0,0,.1+2.8*fl,c,velha='#a89d84',idade=.03,limo=.9,acesa=0) for k in range(3)]; LF.append((6.75,.7,.1+2.8*fl+2.45))
    x=0.
    for L in(5.4,2.7,5.4): poe(conjunto_topo(L=L,F=8.),x,0,14.1,c,idade=.05,limo=1.); x+=L
    poe(giro(conjunto_topo(L=8.1,F=.4),pi/2,13.5,0),0,0,14.1,c,idade=.05,limo=1.)
elif RUA=='neo':
    rua(-10,28,3.); y0=5.; c='#d3c8b2'; mo='#e4ddcc'; x=-1.35; cx((-10,.3,0),(28,y0+20,.05),gr)
    for i in range(6):
        poe(neo_terreo(porta=i in(2,3)),x,y0,0,c,idade=0.,limo=.4,moldura=mo,ferro='#24282a',acesa=.9)
        for fl in range(7): poe(neo_andar(sacada=(i+fl)%2==0 or fl==0,seed=i*3+fl),x,y0,4.2+2.8*fl,c,idade=0.,limo=.4,moldura=mo,ferro='#24282a',acesa=.45)
        poe(neo_topo(seed=i),x,y0,4.2+19.6,'#4a4f54',moldura=mo,acesa=.5); x+=2.7
    [poe(gradil_ferro(),xx,0,0,'#d3c8b2',idade=0.,limo=.4,ferro='#24282a') for xx in(-6.75,-4.05,-1.35,1.35,9.45,12.15,14.85)]; poe(guarita(),4.05+.0,0,0,'#d3c8b2',idade=0.,limo=.3); poe(gradil_vidro(L=1.8),7.65,0,0,'#d3c8b2',idade=0.,limo=.3)
elif RUA=='torre':
    rua(-8,22,3.); c='#dcdad2'; mo='#5b5f61'; cx((-8,.3,0),(22,20,.05),gr); y0=3.4
    for fl in range(7):
        x=0.
        for fn,L in((torre_miolo,2.7),(torre_varanda,5.4),(torre_miolo,2.7)): poe(fn(seed=fl*5+int(x)+fl,**(dict(forro=fl==6) if L>3 else {})),x,y0,.4+2.8*fl,c,idade=0.,limo=.35,moldura=mo if fn is torre_miolo else '#cfcdc4',acesa=.5); x+=L
        LF.append((5.4,y0-.9,.4+2.8*fl+2.5))
    [poe(gradil_vidro(),xx,0,0,'#5b5f61',idade=0.,limo=.3,alum='#3a3d40') for xx in(-2.7,0,2.7,5.4,8.1,10.8)]
elif RUA=='casas':
    rua(-12,20,.0); cx((-12,-5,-.05),(20,9,.006),asf); c='#cbb893'; poe(portaria_casas(),0,0,.12,c,idade=0.,limo=.5,ferro='#2f3336'); cx((.2,-1.4,0),(5.2,4.1,.12),lj); poe(cancela(L=3.4),5.0,.6,.01,ferro='#c9c6bd'); D=giro(cancela(L=3.4),pi,.4,.6); poe(D,0,0,.01,ferro='#c9c6bd'); [poe(jardins_muro(5.4,2.6,k),x,1.2,0,c,idade=0.,limo=.6) for k,x in((2,8.6),(3,-9.0))]; cx((14.,1.2,0),(14.1,9,2),lj); poe(escadaria_social(),-5.,-2.6,.85) if 0 else 0; poe(caixas_correio(),2.2+.0,-1.3+.3,.12,c) if 0 else 0; LF=[(1.75,-.45,2.7),(3.65,-.45,2.7)]
    poe(caixas_correio(),4.25,-.25,.12,c,idade=0.) if 0 else 0
else:
    rua(-3,21); D=casa_janelas(); WV=D.pop('vidro_claro'); poe(D,0,0,.0,'#a3a89a','#b8ae92',.05); r=random.Random(5)
    for w,f in enumerate(WV.f):
        for j,c_ in enumerate(cacos([WV.v[k] for k in f],w*31+12)):
            n=c_['n']; u=P('c',c_['c'],'vidro_claro'); u.add(c_['v'],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)],(.3,0,0)); o=faz(u); o.data.materials.append(B['vidro_claro'])
            if w==1 and not c_['preso']: o.location=(c_['c'][0]+r.uniform(-.5,.5),-r.uniform(.15,1.1),.006); o.rotation_euler=(pi/2,0,r.uniform(0,6.28)); o.rotation_mode='QUATERNION'; import mathutils; o.rotation_quaternion=mathutils.Euler((0,0,r.uniform(0,6.28))).to_quaternion()@mathutils.Euler((pi/2,0,0)).to_quaternion()
    poe(escadaria_social(),6.,.0,.85); cx((5.6,0,0),(9.1,3,.85),chao); poe(caixas_correio(),9.6,-.4,0,'#a29e95',idade=0.); D=gaiola(); vira(D,('porta_rua','porta_rua_vidro'),2,85); poe(D,11.,.0,0,alum='#d8d8d4'); D=portao_garagem(); vira(D,('folha',),0,62); poe(D,14.2,0,0,'#6a6864',idade=0.,limo=.4,alum='#d8d8d4'); cx((14.2,4.,0),(19.6,4.1,3.3),lj)
T=open(AF_+'/../fileira/foto.py').read(); exec(T3[T3.index('exec(T[T.index("nos=lambda m")'):] if 'exec(T[T.index("nos=lambda m")' in T3 else T3[T3.index("T=open(AF_+'/../fileira/foto.py')"):])
