# as quatro ruas de prova: lido por foto_mais.py
if RUA=='centro':
    rua(-20,16.2,3.4,1.0); CC=[('#c2b291','#e0d8c4','#46543f'),('#a9b3ad','#dcd8cc','#5a402b')]
    def predio(x0,n,cor,mol,mad,and_,cd,lojas,brise=False):
        x=x0
        for i in range(n):
            if i==n//2 and not brise: pass
            poe(pega('centro_loja'),x,0,0,cd[0],idade=.04,limo=.9,moldura=mol,porta=lojas[i%len(lojas)][0],placa=lojas[i%len(lojas)][1],pi=lojas[i%len(lojas)][2])
            for k in range(and_): poe(pega('centro_brise' if brise else 'centro_andar',seed=i*3+k),x,0,3.4+2.8*k,cor,idade=.03,limo=.8,cam=.03,moldura=mol,madeira=mad,ferro='#23262a',acesa=.45)
            poe(predio_topo(2.7,1.1) if brise else pega('centro_topo'),x,0,3.4+2.8*and_,cor if brise else mol,idade=.03,limo=1.,moldura=mol); x+=2.7
        cx((x0,.24,0),(x,8,3.4+2.8*and_),lj); return x
    LJ=[('#7d8587','#7a2a22',.09),('#5f7f93','#2f4339',.05),('#8a8d88','#b59a4a',.13),('#3a3d40','#d9d4c6',.04)]; x=predio(-8.1,3,'#c2b291','#e0d8c4','#46543f',3,('#8f8468',),LJ); kw=dict(cor='#c2b291',idade=.03,limo=.8,moldura='#e0d8c4',madeira='#46543f',ferro='#23262a')
    poe(pega('esquina_loja'),x,0,0,**{**kw,'cor':'#8f8468'},porta='#8a5a3a',placa='#23415f'); [poe(pega('esquina_andar'),x,0,3.4+2.8*k,**kw,acesa=1) for k in range(3)]; poe(pega('esquina_topo'),x,0,11.8,**{**kw,'cor':'#e0d8c4'})
    # a fachada da rua do lado: as mesmas peças, giradas 90
    def lado(D): 
        for p in D.values(): p.v=[np.array([-y,x,z]) for x,y,z in p.v]; p.piv=np.array([-p.piv[1],p.piv[0],p.piv[2]])
        return D
    for i in range(2): poe(lado(pega('centro_loja')),x+1.8,1.8+2.7*i,0,'#8f8468',idade=.05,limo=.9,moldura='#e0d8c4',porta='#6d7476'); [poe(lado(pega('centro_andar',seed=i+k)),x+1.8,1.8+2.7*i,3.4+2.8*k,**kw) for k in range(3)]; poe(lado(pega('centro_topo')),x+1.8,1.8+2.7*i,11.8,**{**kw,'cor':'#e0d8c4'})
    predio(-19.0,4,'#6f8f93','#b9b3a5','#5a402b',5,('#5b5a55',),LJ[2:]+LJ[:2],True); cx((0,1.0,-.2),(1.8+3,12,0),chao); cx((4.8,-3.4,-.3),(16,12,-.14),asf)
elif RUA=='tres':
    rua(-6,24,2.6,1.); e=.875
    for j,(x0,cor,mo,fe) in enumerate(((0,'#b7a983','#e2dccd','#5b2c27'),(9.0,'#8fa0a6','#d8d3c6','#e0dcd0'))):
        X=['tres_janela','c','tres_janela'] if j==0 else ['tres_janela','c','tres_janela']
        for fl in range(3):
            for i,t in enumerate(X):
                kk=dict(cor=cor,idade=(.05,.02)[j],limo=.8,cam=.04,moldura=mo,ferro=fe,acesa=.55); z=e+2.8*fl; x=x0+2.7*i
                D=(pega('tres_entrada') if fl==0 else pega('tres_escada')) if t=='c' else pega('tres_janela',seed=i+fl*2+j,grade=fl==0); poe(D,x,1.6,z,**{**kk,**({'cor':mo} if t=='c' and fl else {})}); fl==2 and poe(predio_topo(2.7,.9),x,1.6,z+2.8,mo,limo=1.,idade=.05)
        [poe(embasamento(),x0+.9*k,1.6,e,mo if 0 else cor,idade=.08,limo=1.) for k in range(9)]; cx((x0,1.85,0),(x0+8.1,9,e+8.4),lj)
        for a,b in((x0-.0,x0+1.9),(x0+6.2,x0+8.1)): poe({'parede':muro('m',a,b,0,.55,0,.14,mat='pintura')},0,0,0,cor,idade=.06,limo=.9); f=P('g',(0,0,0),'ferro'); n=int((b-a)/.115); [caixa(f,(a+(b-a)*(i+.5)/n,0,.95),(.012,.03,.8)) for i in range(n)]; [tubo(f,(a,0,z),(b,0,z),.03) for z in(.60,1.33)]; poe({'g':f},0,0,0,ferro=fe); [planta((Dp:={'folha':P('fo',(0,0,0),'folha'),'barro':P('ba',(0,0,0),'barro')})['folha'],Dp['barro'],a+.3+.4*q,.8,0,.9,q,False,13) or poe(Dp,0,0,0) for q in range(4)]
elif RUA=='bras':
    rua(-8,30,2.6); kk=[('#a8553f','#cfc6b2','#7d8587','#5b2c27',.09),('#a8553f','#cfc6b2','#33617f','#5b2c27',.05),('#b9b29c','#8a8d88','#7d8587','#2f4339',.14),('#b9b29c','#8a8d88','#7e2320','#2f4339',.06)]
    for i,(c,m,p,f,i_) in enumerate(kk): poe(pega('bras_galpao'),i*5.4,0,0,c,'#8f8a7c',i_,.95,.06,moldura=m,porta=p,ferro=f,pi=i_)
    for i in(0,2): poe(pega('bras_empena'),i*5.4,0,5.6,kk[i][0],'#8f8a7c',kk[i][4],1.,.06,moldura=kk[i][1]); cx((i*5.4,.24,0),(i*5.4+10.8,9,5.6),lj)
elif RUA=='morumbi':
    rua(-8,24,2.8,.9); ks=dict(cor='#d8d2c4',idade=0.,limo=.4,madeira='#7a4f30',ferro='#2c2a28'); poe(pega('morumbi_muro',seed=2),-5.4,0,0,**ks); poe(pega('morumbi_entrada'),0,0,0,**ks); poe(pega('morumbi_muro'),7.2,0,0,**ks); poe(pega('morumbi_muro',seed=5),12.6,0,0,**ks); cx((-8,.9,0),(24,30,.05),gr); y0=9.
    for t,(x0,n) in enumerate(((-1.5,9),(12.,7))):
        for fl in range(n): z=3.2+2.8*fl; [poe(pega('morumbi_torre',seed=fl*3+(fl//2)+t),x0+1.8+0*i,y0+t*3,z,cor='#d9d4c9' if t==0 else '#b9aa92',idade=0.,limo=.3,moldura='#e6e2d8',madeira='#5a402b',acesa=.55) for i in(0,)]; [poe(predio_pilar(.9,2.8,.12),x0+x_,y0+t*3,z,cor='#6b5a49' if t==0 else '#e0dbcf',idade=0.,limo=.3) for x_ in(0,.9,7.2,8.1)]
        cx((x0,y0+t*3+.2,0),(x0+9.,y0+t*3+12,3.2+2.8*n),lj); cx((x0-.2,y0+t*3-.3,3.2+2.8*n),(x0+9.2,y0+t*3+12,3.6+2.8*n),lj)
elif RUA=='vidro':
    cx((-40,-9,-.2),(70,40,0),chao); cx((-60,-70,-.3),(90,-9,-.14),asf); y0=3.; k1=dict(cor='#c9c6bf',idade=0.,limo=.3,pele='#22343d',alum='#8f9498',moldura='#d8d6d0'); n=15
    for i in range(4): poe(pega('paulista_saguao',porta=i in(1,2)),i*5.4,y0,0,**k1)
    for i in range(8):
        for f in range(n): poe(pega('paulista_vidro',seed=i*31+f,luz=(R.random()<.45)),i*2.7,y0,5.6+2.8*f,**k1)
        poe(pega('paulista_coroa'),i*2.7,y0,5.6+2.8*n,**k1)
    for i in range(4):
        for f in range(n): poe(lado(pega('paulista_vidro',seed=i*17+f+3)),21.6,y0+2.7*i,5.6+2.8*f,**k1)
        poe(lado(pega('paulista_coroa')),21.6,y0+2.7*i,5.6+2.8*n,**k1)
    [poe(lado(pega('paulista_saguao',porta=False)),21.6,y0+5.4*i,0,**k1) for i in range(2)]; cx((.05,y0+1.05,5.6),(21.6-1.05,y0+10.8,5.6+2.8*n+3),lj); cx((0,y0+4.3,0),(17,y0+10.8,5.6),lj); poe(pega('paulista_canteiro'),1.6,-3.2,0); poe(pega('paulista_canteiro'),14.6,-3.2,0)
    k2=dict(cor='#aaa598',idade=0.,limo=.6,moldura='#c9c4b8',alum='#6f7274'); x0=-19.8
    for i in range(6): poe(pega('paulista_saguao',porta=i==1),x0+i*5.4,1.0,0,**{**k2,'fundo':'#6b4a33'}) if i<3 else 0
    for i in range(6):
        for f in range(11): poe(pega('paulista_aleta',seed=i*7+f),x0+i*2.7,1.0,5.6+2.8*f,**k2)
        poe(predio_topo(2.7,1.2),x0+i*2.7,1.0,5.6+30.8,**k2)
    cx((x0,2.05,5.6),(x0+16.2,14,37),lj); cx((x0,5.3,0),(x0+16.2,14,5.6),lj); cx((x0+16.0,1.05,5.6),(x0+16.2,14,37),lj)
elif RUA=='periferia':
    rua(-8,30,1.8,1.); LO=[('#c9c2b0','#2f5a4a'),('#d9d2bf','#8e2f28'),('#d8d0b8','#2f4f86')]; x=0.
    IT=[('periferia_comercio','#b7a983','periferia_sacada','#b7a983',2,0),('periferia_escada','#8f9a94',None,0,0,0),('periferia_comercio','#73878f',heliopolis_andar,'#ffffff',1,1),('T','#9d8580','periferia_sacada','#c9b39a',2,1),('periferia_escada','#a08a72',None,0,0,0),('periferia_comercio','#848b72','periferia_sacada','#848b72',1,2),('T','#95634a',heliopolis_andar,'#ffffff',2,1)]
    for j,(t,c,u,cu,n,q) in enumerate(IT):
        fe=('#5b2c27','#e0dcd0','#2f4339','#2f3336')[j%4]; kk=dict(idade=(.05,.11,.03,.08)[j%4],limo=1.,cam=.05,ferro=fe,lona=LO[j%3],moldura=('#d9c25a','#c9c2ac','#b0412f')[j%3],porta=('#7d8587','#5f7f93','#8a8d88')[j%3],acesa=.5); L=1.8 if 'escada' in t else 4.5
        poe(heliopolis_terreo(4.5,2.8,j) if t=='T' else pega(t),x,0,0,c,**kk)
        for f in range(n if u else 0):
            fn=u if (f==0 or not isinstance(u,str)) else heliopolis_andar; D=pega(fn,seed=j+f) if isinstance(fn,str) else fn(4.5,2.8,j*2+f); poe(D,x,-.0 if f==0 else -.1,2.8*(f+1),cu if isinstance(fn,str) else '#ffffff',**kk)
        if u: poe(heliopolis_cobertura(4.5,j),x,0,2.8*(n+1),'#ffffff'); cx((x+.01,.25,0),(x+L-.01,6.5,2.8*(n+1)),lj)
        else: cx((x,6.5,0),(x+L,7,5.6),lj)
        x+=L
elif RUA=='praia':
    cx((-30,-6,-.2),(50,20,0),chao); cx((-40,-16,-.3),(60,-6,-.14),asf); cx((-40,-40,-.3),(60,-16,-.1),liso('areia','#b8a27c',.95)); 
    for j,(x0,n,m,c,mo,gu,gi) in enumerate(((-13.,9,2,'#c9d2cc','#e6e2d6','#86a3a6',0.),(0.,11,3,'#d9cdb4','#ece6d8','#b98f7d',1.8),(19.2,8,2,'#a9bcc2','#e6e2d6','#c9bb86',-.6))):
        ja=set(bpy.data.objects); kk=dict(cor=c,idade=.02,limo=.7,moldura=mo,guarda=gu,lona=(('#d9d2bf','#2f6f8f'),('#e0d8c4','#b0412f'),('#e0d8c4','#3f7a5a'))[j],acesa=.5)
        for i in range(m):
            poe(pega('praia_pilotis'),x0+5.4*i,0,0,**kk); [poe(pega('praia_andar',seed=R.randrange(12)),x0+5.4*i,0,2.8*(f+1),**kk) for f in range(n)]; poe(pega('praia_topo'),x0+5.4*i,0,2.8*(n+1),**{**kk,'cor':mo})
        cx((x0,.25,2.8),(x0+5.4*m,12,2.8*(n+1)),lj); cx((x0+.0,4.2,0),(x0+5.4*m,12,2.8),lj)
        if gi:
            import mathutils; P0=V((x0+5.4*m/2,0,0)); G=mathutils.Matrix.Translation(P0)@mathutils.Matrix.Rotation(math.radians(gi),4,'Y')@mathutils.Matrix.Translation(-P0); bpy.context.view_layer.update()
            for o in set(bpy.data.objects)-ja: o.matrix_world=G@o.matrix_world
elif RUA=='casa':
    cx((-30,-30,-.3),(50,40,-.02),gr); poe(pega('morumbi_casa'),0,0,0,'#d8d2c4',idade=0.,limo=.3,moldura='#e6e2d8',madeira='#7a4f30',ferro='#23211f',acesa=1); cx((.2,.6,0),(14.2,7.9,2.98),lj); cx((2.7,.9,3.3),(14.7,6.9,6.1),lj)
elif RUA=='faria':
    pd=mat_muro('pd','#c3bdb0','#a29a8a',.0,.3,0.); cx((-50,-14,-.2),(90,40,0),pd); cx((-70,-80,-.3),(110,-14,-.14),asf); kf=dict(cor='#8fb0b4',idade=0.,limo=.2,moldura='#e4e2dc',alum='#b9bdc0',madeira='#8a5f3c',ferro='#26282a'); D=pega('farialima_torre'); poe(D,0,4,0,**kf)
    [poe(pega('farialima_arvore',h=h,seed=i),x,y,.40 if i<2 else 0,**kf) for i,(x,y,h) in enumerate(((20.5,-3.5,7.2),(29.5,-6.0,6.6),(-3,-8,7.8),(36,-9,7.)))]; [poe(pega('farialima_banco'),x,y,0,**kf) for x,y in((20.5,-3.5),(29.5,-6.0))]; poe(pega('farialima_cafe'),4.0,-6.6,0,**kf,placa='#2b2d2c')
    for q in((5.4,-3.4,2.9),(8.8,-3.4,2.9),(11,-3.4,2.9),(7.2,-5.2,3.1)): l_=bpy.data.lights.new('caf','POINT'); l_.energy=38 if not noite else 26; l_.color=(1,.74,.48); l_.shadow_soft_size=.10; o_=bpy.data.objects.new('caf',l_); o_.location=q; s.collection.objects.link(o_)
    if noite:
        for q in((6,7.5,5.4),(16,7.5,5.4),(26,7.5,5.4)): l_=bpy.data.lights.new('sg','AREA'); l_.energy=420; l_.size=6; l_.color=(1,.86,.68); o_=bpy.data.objects.new('sg',l_); o_.location=q; s.collection.objects.link(o_)
        l_=bpy.data.lights.new('jd','AREA'); l_.energy=300; l_.size=5; l_.color=(1,.80,.58); o_=bpy.data.objects.new('jd',l_); o_.visible_camera=False; o_.visible_glossy=False; o_.location=(11.5,5.6,PE+2.8*18-.4); s.collection.objects.link(o_)
    x0=-26.; km={**kf,'pele':'#b9c6c4','peitoril':'#9aa8a8'}; n=12
    for i in range(3): poe(pega('paulista_saguao',porta=i==1),x0+5.4*i,6,0,**{**km,'cor':'#dcdad4','granito':'#8a857c'})
    for i in range(6): [poe(pega('farialima_andar',seed=i*5+f),x0+2.7*i,6,5.6+2.8*f,**km) for f in range(n)]; poe(predio_topo(2.7,1.1),x0+2.7*i,6,5.6+2.8*n,'#dcdad4',idade=0.,limo=.3)
    cx((x0,9.2,5.6),(x0+16.2,20,5.6+2.8*n),lj); cx((x0,10.3,0),(x0+16.2,20,5.6),lj); [cx((x0+q,6.05,5.6),(x0+q+.15,20,5.6+2.8*n+1),lj) for q in(-.15,16.2)]
