import sys; from cenario import *
D,po,car=monta('carro'); G.clear(); MATS.clear(); rua(); W,H_,am=[int(x) for x in (sys.argv[2:5] if len(sys.argv)>4 else (900,560,16))]; s=cena(W,H_,am,.35)
ps=[(po[n]@V((0,0,a)),po[n]@V((0,0,b)),r,q) for n,a,b,r,q in(('tronco',.62,3.7,.161,.139),('ponta',3.75,9.2,.139,.1))]; poe_carro(car,{'poste_65':1,'capotou':.35},ps)
wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(.035,.05,.09,1); wd.inputs[1].default_value=.32
for n in('concreto_poste','lanterna','farol'): pass
for m in bpy.data.materials:
    if m.name.split('.')[0] in('led_poste','LED'): q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Strength'].default_value=0; q.inputs['Base Color'].default_value=(.4,.4,.38,1)
    if m.name.startswith('lanterna'): q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.02,.01,1); q.inputs['Emission Strength'].default_value=5
    if m.name.startswith('ambar'): q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.35,.02,1); q.inputs['Emission Strength'].default_value=12
arco=(-5.35,-1.55,.10); luz((arco[0],arco[1],.22),420,(.52,.74,1),.03,(0,0,0),'POINT'); mb=mat('arco',(.7,.85,1),.5,0,0,gota=0,luz=((.6,.8,1),900)); R=np.random.default_rng(3)
for k in range(5): P=[np.array(arco)+[0,0,.05]]; [P.append(P[-1]+np.r_[R.normal(0,.028,2),-.012+R.normal(0,.02)]) for _ in range(9)]; base.tubo([p.clip([-99,-99,.004],99) for p in P],.0016,mb,5)
faiscas(arco,110,2); faiscas(arco,40,5,vel=3,cor=(.7,.85,1),forca=80)
luz((-1.7+1.9,-.62,.62),160,(1,.86,.62),.12,(5,-1.2,.2),'AREA'); luz((-13,-9,4.5),260,(.55,.7,1),2.5,(-5,0,.8)); luz((3.5,-3.8,.9),170,(1,.58,.26),.5,(-3,0,1.0)); luz((-3.9,.1,.75),25,(1,.05,.03),.3,(-7,0,.2))
CA=[((-10.6,-4.9,1.35),(-4.2,.1,.95),30),((3.1,-3.3,1.05),(-1.6,0,.95),30),((1.25,-1.15,.72),(.02,-.05,.44),36)]
for i in sys.argv[1]: P,A,l=CA[int(i)]; tira(P,A,l,f'/tmp/q/v{i}.png')
