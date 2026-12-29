import sys; from estado import *; from luz import *
c=sys.argv[1]; D,po,car=monta(c); cena(1000,720,10,.6)
if car is not None:
    ps=[(po[n]@V((0,0,a)),po[n]@V((0,0,b)),r,q) for n,a,b,r,q in(('tronco',.62,3.7,.161,.139),('ponta',3.75,9.2,.139,.1))] if c=='carro' else []
    poe_carro(car,{'poste_65':1,'capotou':.35} if c=='carro' else {'poste_45':1},ps)
base.obj('chao',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],mat('ch',(.08,.08,.08),.35,0,.3,gota=0)); luz((-6,-6,7),1600,(1,.8,.6),1.5,(-2,-1,1)); luz((5,-4,5),900,(.6,.75,1),1.5,(-1,-1,1)); luz((-4,6,6),700,(.7,.8,1),1,(-3,0,1))
if c=='carro': tira((3.2,-6.2,2.0),(-3.2,.2,1.0),30,'/tmp/q/v0.png'); tira((-9.5,-4.6,1.9),(-3.6,.6,.8),32,'/tmp/q/v1.png'); tira((1.2,-1.6,1.5),(-.3,0,.8),35,'/tmp/q/v2.png')
if c=='livre': tira((4.5,-7.5,2.2),(-1,-3.4,.5),30,'/tmp/q/v0.png'); tira((-5.5,-7.5,2.0),(-1.6,-4.4,.5),32,'/tmp/q/v1.png'); tira((1.0,-1.0,1.2),(0,-.1,.55),35,'/tmp/q/v2.png')
if c=='rachado': tira((1.5,-7.5,1.6),(-.6,0,3.4),24,'/tmp/q/v0.png'); tira((.2,-1.3,1.0),(-.02,0,.6),40,'/tmp/q/v1.png'); tira((1.1,-.7,.9),(0,0,.6),40,'/tmp/q/v2.png')
