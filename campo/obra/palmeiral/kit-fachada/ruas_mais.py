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
