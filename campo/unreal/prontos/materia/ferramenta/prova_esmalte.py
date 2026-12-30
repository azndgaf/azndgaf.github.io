# python3 prova_esmalte.py rasante|frente|reflexo saida.jpg [x z]
from nos import *
I=lambda k,f,uv,**a:k.sep(k.img(f'{S}/{f}',uv,**a))
def esmalte(tinta=(.74,.70,.60),pano=1.2):
    k=K('esmalte'); u0=uvn(k,'UVMap'); u1=uvn(k,'UVMap.001'); k.uvn='UVMap'; sl,bo,tom=I(k,'M_azulejo.png',u0,cub=True); cr,pe,en=I(k,'M_azulejo_uso.png',u0,cub=True); po,d2,d1=(lambda v:(v[2],v[1],v[0]))(I(k,'M_craquelado.png',u1,cub=True)); bo=k.mu(bo,.010)
    bar=k.img(f'{S}/T_barro_cor.jpg',k.esc(u0,4.),True); bh=k.sep(bar)[1]; sd=k.ad(k.mu(k.su(sl,.5),.010),k.mu(.0012,k.su(bh,.28))); la=k.ss(-.00012,.00012,sd)
    c=k.esc(tinta,k.mf(.90,1.05,tom)); c=k.mix(c,k.V('MULTIPLY',c,(.88,.85,.80)),k.um(k.ss(.0012,.0055,bo)))      # esmalte empoçado na borda é mais escuro
    l1=k.mu(k.um(k.ss(.00003,.00011,k.mu(k.um(d1),.0012))),k.ss(.05,.45,cr)); l2=k.mu(k.um(k.ss(.00002,.00008,k.mu(k.um(d2),.0012))),k.ss(.55,1.,cr),.75); li=k.M('MAXIMUM',l1,l2); ha=k.mu(k.um(k.ss(0.,.0007,k.mu(k.um(d1),.0012))),k.ss(.4,1.,cr),.22); c=k.mix(c,(.40,.28,.16),ha); c=k.mix(c,k.mix((.21,.145,.085),(.085,.055,.035),cr),k.mu(li,.88)); c=k.mix(c,(.10,.075,.055),k.mu(po,.75))
    c=k.mix(c,(.23,.17,.105),k.mu(en,.62)); r=k.ad(.035,k.mu(.34,k.ss(.10,.80,pe)),k.mu(.42,en),k.mu(.18,li),k.mu(.25,po)); c=k.mix(c,(.50,.46,.38),k.mu(.05,pe))
    ao=k.ss(-.0004,-.0,sd); br=k.mu(ao,k.um(k.ss(.0001,.0006,sd))); cb=k.mix(bar,(.62,.56,.47),k.mu(br,.55)); cb=k.mix(cb,(.10,.07,.05),k.mu(k.ss(.35,.6,k.var(.09,1)),.45)); c=k.mix(c,cb,la); r=k.mf(r,.93,la)
    nf=k.dec(k.img(f'{S}/T_esmalte_fino_normal.jpg',u1)); n=k.mix(k.V('MULTIPLY',nf,(.125,.125,1)),(0,0,1),la); H=k.ad(k.mu(la,-.0011),k.mu(la,bh,.0011),k.mu(li,-.00002)); k.b.inputs['IOR'].default_value=1.55; return fecha(k,c,r,n,H)
def rejunte():
    k=K('rejunte'); u=uvn(k,'UVMap'); k.uvn='UVMap'; c=k.img(f'{S}/T_rejunte_cor.jpg',u,True); z=k.sep(k.P)[2]; en=k.ss(.30,.75,k.ad(k.mu(.7,k.var(.23,1)),k.mu(.3,k.var(.05,0)))); c=k.mix(c,(.060,.042,.028),k.mu(en,.62)); return fecha(k,c,k.mf(.95,.55,k.mu(en,.6)),k.dec(k.img(f'{S}/T_rejunte_normal.jpg',u)))
if __name__=='__main__':
    luz,arq=sys.argv[1:3]; al=tuple(float(v) for v in sys.argv[3:5]) if len(sys.argv)>4 else (1.16,1.12); sala(); bpy.ops.import_scene.gltf(filepath=f'{S}/azulejo_pano.gltf'); O=[o for o in bpy.data.objects if o.type=='MESH']; E,Rj=esmalte(),rejunte(); o=O[0]
    for i,m in enumerate(o.data.materials): o.data.materials[i]=E if m.name.startswith('esmalte') else Rj
    for a in range(3):
        for b in range(2): c=o.copy(); bpy.context.scene.collection.objects.link(c); c.location=(a*1.2,0,b*1.2)
    bpy.data.objects.remove(o); monta(luz,al); foto(arq,luz,al)
