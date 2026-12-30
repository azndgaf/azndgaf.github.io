# python3 prova_parede.py rasante|frente|reflexo saida.jpg [x z] [dist]
from nos import *
I=lambda k,f,uv,**a:k.sep(k.img(f'{S}/{f}',uv,**a))
def parede(cima=(.150,.275,.205),baixo=(.60,.40,.33),evento=1.):
    k=K('parede'); u=uvn(k,'UVMap'); k.uvn='UVMap'; m_=k.esc(u,2.4); sl,tr,rm=I(k,'M_parede.png',u,cub=True); mao,um,pi=I(k,'M_parede_uso.png',u,cub=True); T=lambda n,l:(k.img(f'{S}/T_{n}_cor.jpg',k.esc(m_,1/l),True),k.dec(k.img(f'{S}/T_{n}_normal.jpg',k.esc(m_,1/l))),k.sep(k.img(f'{S}/T_{n}_orm.jpg',k.esc(m_,1/l)))[1]); cr,nr,rr=T('rolo',.92); cp,np_,rp=T('pincel',.5); cm,nm,rm_=T('massa',.5); a4=k.var(.37,0); a9=k.var(.09,1); a2=k.var(1.7,1)
    sd=k.mu(k.su(sl,.5),.020); dt=k.mu(k.um(tr),.012); dr=k.mu(k.su(rm,.5),.020)
    n=k.mix(nr,np_,pi); t=k.mix(cr,cp,pi); r=k.mf(rr,rp,pi); nr2=k.V('MULTIPLY',nr,(.55,.55,1)); q=k.ss(-.001,.001,dr); n=k.mix(n,nr2,q)      # retoque: rolinho, menos casca
    c=k.V('MULTIPLY',cima,t); c=k.esc(c,k.mf(.90,1.08,a2)); c=k.mix(c,k.V('MULTIPLY',c,(1.22,1.16,1.05)),q); r=k.ad(r,k.mu(q,.10))
    c=k.mix(c,k.V('MULTIPLY',c,(.50,.42,.33)),k.mu(mao,.80)); r=k.su(r,k.mu(mao,.17)); c=k.mix(c,k.V('ADD',k.V('MULTIPLY',c,(.75,.62,.40)),(.030,.018,.004)),k.mu(um,.80)); r=k.ad(r,k.mu(um,.18)); n=k.mix(n,k.V('MULTIPLY',n,(.55,.55,1)),k.mu(mao,.6))
    # lasca: tinta de cima, tinta de baixo, massa
    e=k.ad(sd,k.mu(.0010,k.su(a9,.5))); l1=k.ss(-.00015,.00015,e); e2=k.su(e,k.ad(.0022,k.mu(.0075,a4))); l2=k.ss(-.00015,.00015,e2); cb=k.V('MULTIPLY',baixo,cr); cb=k.esc(cb,k.mf(.82,1.05,a9)); c=k.mix(c,k.V('MULTIPLY',cima,(1.7,1.6,1.5)),k.mu(k.ss(-.0007,-.0001,e),k.um(l1),.55)); c=k.mix(c,cb,l1); c=k.mix(c,k.esc(cb,.62),k.mu(l1,k.um(k.ss(0.,.0014,e)),.7)); c=k.mix(c,cm,l2); c=k.mix(c,k.esc(cm,.60),k.mu(l2,k.um(k.ss(0.,.0010,e2)),.7)); r=k.mf(r,.62,l1); r=k.mf(r,.92,l2); n=k.mix(n,k.V('MULTIPLY',nr,(.6,.6,1)),l1); n=k.mix(n,nm,l2)
    c=k.mix(c,k.V('MULTIPLY',c,(.62,.56,.48)),k.mu(k.um(k.ss(0.,.005,dt)),k.mf(.15,.6,a9)))
    H=k.ad(k.mu(l1,-.00022),k.mu(l2,-.00034),k.mu(k.um(k.ss(.0004,.0022,dt)),k.um(l1),.00010),k.mu(k.ss(-.0030,-.0002,e),k.um(l1),.00022)); return fecha(k,c,k.M('MINIMUM',k.M('MAXIMUM',r,.22),.96),n,H)      # beirada da tinta empina
if __name__=='__main__':
    luz,arq=sys.argv[1:3]; al=tuple(float(v) for v in sys.argv[3:5]) if len(sys.argv)>4 else (.86,1.60); di=float(sys.argv[5]) if len(sys.argv)>5 else .2; sala(); m=parede()
    for i,a in enumerate(('parede_vivida','parede_quieta')): bpy.ops.import_scene.gltf(filepath=f'{S}/{a}.gltf'); o=bpy.context.selected_objects[0]; o.data.materials[0]=m; o.location=(2.4*i,0,0)
    monta(luz,al); foto(arq,luz,al,di)
