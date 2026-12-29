# Oito quadros da mesma batida
import sys; from cenario import *; import cv2
W,H_,am=[int(x) for x in sys.argv[1:4]]; TT=[-.06,.06,.42,.80,1.15,1.50,1.95,None]
for n in([int(c) for c in sys.argv[4]] if len(sys.argv)>4 else range(8)):
    TI=.25; t=None if TT[n] is None else TI+TT[n]; D,po,car=monta('carro',t); G.clear(); MATS.clear(); rua(); s=cena(W,H_,am,.45); w=0 if t is None and 0 else 1. if t is None else max(0,min(1,(t-TI+.02)/.10)); q=pickle.load(open(S+'queda_carro.pkl','rb')); tb=next(x[0] for x in q['ev'] if x[1]=='segunda quebra')
    mole=0 if t is not None and t<TI+.75 else 1; ps=[(po[m]@V((0,0,a)),po[m]@V((0,0,b)),r,r2) for m,a,b,r,r2 in(('tronco',.62,3.7,.161,.139),('ponta',3.75,9.2,.139,.1))] if mole else None; poe_carro(car,{'poste_65':w,'capotou':.35*min(1,max(0,((t or 9)-TI-.7)/.5))},ps)
    wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(.035,.05,.09,1); wd.inputs[1].default_value=.55; aceso=t is not None and t<TI+.38
    for m in bpy.data.materials:
        b=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
        if m.name.split('.')[0]=='led_poste': b.inputs['Emission Strength'].default_value=40 if aceso else 0
        if m.name.startswith('lanterna'): b.inputs['Emission Color'].default_value=(1,.02,.01,1); b.inputs['Emission Strength'].default_value=6
    lp=po['luminaria']@V((0,-2.2,8.95)); aceso and luz(lp,2600,(1,.80,.55),.4,(lp.x,lp.y,0))
    if aceso:
        for x in(-12,9): luz((x,3.0,2.6),500,(1,.85,.62),2,(x,-3,0))
    luz((car+2.05,-.55,.62),220,(1,.88,.66),.12,(car+6,-.8,.2)); luz((-13,-9,4.5),420,(.55,.7,1),2.5,(-4,0,2)); luz((4.5,-6.5,3.5),240,(.6,.72,1),1.5,(-2,0,1.5))
    if n in(2,3,4,5):   # clarão do fio que arrebenta
        c={2:(1.2,.2,8.5),3:(-3.2,-.1,7.6),4:(-5.5,.4,4.4),5:(-7.0,-.2,2.3)}[n]; luz(c,{2:2600,3:5200,4:2600,5:1800}[n],(.52,.74,1),.06,(0,0,0),'POINT'); mb=mat('arco',(.7,.85,1),.5,0,0,gota=0,luz=((.6,.8,1),900)); R=np.random.default_rng(n); P=[np.array(c)]; [P.append(P[-1]+R.normal(0,.07,3)) for _ in range(8)]; base.tubo(P,.006,mb,5); faiscas(c,70,n,vel=4.5)
    if n in(6,7): c=(-5.35,-1.55,.1); luz((c[0],c[1],.25),{6:900,7:260}[n],(.52,.74,1),.03,(0,0,0),'POINT'); faiscas(c,{6:120,7:50}[n],n)
    tira((3.6,-11.5,2.3),(-2.3,0,3.15),26,f'/tmp/q/f{n}.png'); print('QUADRO',n,flush=True)
