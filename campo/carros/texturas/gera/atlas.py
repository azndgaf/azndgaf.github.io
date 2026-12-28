"""Três atlas 2048 para o dev: interior, borracha_metal e cofre (cor, normal, orm) + atlas.json. Cada caixa repete sem emenda e tem sangria em volta para o mipmap não vazar.
Rode depois dos outros scripts. O que é do cofre do motor nasce aqui."""
from comum import *
from comum import _grava
from PIL import Image
from superficies import fibras,cz
from fotos import foto, amostra, tinge, forca, curva_rug, ferro_foto
N_=2048
def le(n,s): a=np.asarray(Image.open(f'{RAIZ}/{n}_{s}.webp').convert('RGB'),np.float32)/255; return lin(a).astype(np.float32) if s=='cor' else a
IDXD=json.load(open(IDX))
class Atlas:
    def __init__(s,nome): s.n=nome; s.c=np.full((N_,N_,3),.02,np.float32); s.m=np.full((N_,N_,3),(.5,.5,1),np.float32); s.o=np.full((N_,N_,3),(1,.8,0),np.float32); s.j={}
    def poe(s,nomes,x,y,w,h,tex=None,metros=None,g=16,mapas=None,tinta=1.,**k):
        gx=0 if w==N_ else g; a,b=w-2*gx,h-2*g
        if tex: metros=IDXD[tex]['metros']; mapas=[le(tex,q) if q in IDXD[tex]['arquivos'] else None for q in ('cor','normal','orm')]
        for d,q,t in ((s.c,mapas[0],0),(s.m,mapas[1],1),(s.o,mapas[2],2)):
            if q is None: continue
            q=cv2.resize(q.astype(np.float32),(a,b),interpolation=cv2.INTER_AREA)
            if t==1: v=q*2-1; q=v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6)*.5+.5
            if t==0: q=q*tinta
            d[y:y+h,x:x+w]=np.pad(q,((g,g),(gx,gx),(0,0)),mode='edge' if k.get('faixa') else 'wrap')
        for n in ([nomes] if isinstance(nomes,str) else nomes): s.j[n]=dict(caixa=[x+gx,y+g,a,b],metros=[round(float(z),5) for z in metros],**k)
    def liso(s,n,x,y,w,h,cor,rug,met): s.poe(n,x,y,w,h,metros=(1,1),mapas=[np.full((8,8,3),cor,np.float32),np.full((8,8,3),(.5,.5,1),np.float32),np.full((8,8,3),(1,rug,met),np.float32)],liso=True)
    def grava(s):
        for q,a,z in (('cor',srgb(s.c),88),('normal',s.m,86),('orm',s.o,80)): _grava(f'{RAIZ}/atlas/{s.n}_{q}.webp',a,z); _grava(f'{RAIZ}/512/atlas/{s.n}_{q}.webp',reduz(a,512),84)
        print('atlas',s.n,len(s.j)); return s.j
def pbr(m,cor,H,rug,metal=0.,forca=1.,ao=1.): o=np.empty(H.shape+(3,),np.float32); o[...,0]=oclusao(H.astype(np.float32),m,forca=ao); o[...,1]=np.clip(rug,0,1); o[...,2]=np.clip(metal,0,1); return [np.clip(cor*(.5+.5*o[...,:1]),0,1).astype(np.float32),(normal(H.astype(np.float32),m,forca)*.5+.5).astype(np.float32),o]
n=960
def solto(f,m,p): # os que o ateliê pede com nome próprio também saem como conjunto, em 512
    k={'aluminio':'aluminio','chapa':'chapa','radiador':'radiador','escape':'escape'}.get(f.__name__)
    if not k: return
    q=lambda a:cv2.resize(a.astype(np.float32),(512,512),interpolation=cv2.INTER_AREA); N=q(p[1])*2-1; N/=np.linalg.norm(N,axis=-1,keepdims=True); o=q(p[2]); fo={'aluminio':['ambientcg:Metal059C'],'chapa':['ambientcg:Metal049C'],'escape':['ambientcg:Metal056C']}.get(k); salva('cofre/'+k,m,cor=q(p[0]),N=N,rug=o[...,1],ao=o[...,0],metal=o[...,2],longe=256,**(dict(foto=fo,escala='estimada') if fo else {}))
def jf(f,cor,N,rug,metal=0.): h=f['ao'].shape[0]; o=np.empty((h,h,3),np.float32); o[...,0]=f['ao']; o[...,1]=np.clip(rug,0,1); o[...,2]=np.clip(metal,0,1); return [np.clip(cor*(.55+.45*o[...,:1]),0,1).astype(np.float32),(N*.5+.5).astype(np.float32),o]
RU=lambda t,s,q=2.: ruido(1024,1024,t,(.3,.3),s,q)
def aluminio(): f=foto('fundido'); g=suave(.5,2.2,RU(.05,2)); return (.22,.22),jf(f,mistura(tinge(f['cor'],[.36,.355,.35],.8),np.array([.040,.032,.024]),g*.75),forca(f['N'],2.),curva_rug(f['rug'],.48,.07)+.2*g,.95-.75*g)
def radiador():
    m=(.06,.06); y,x=(np.mgrid[0:n,0:n]+.5)/n; tb=8; p=(y*tb)%1; tubo=suave(.80,.84,p)*suave(1.,.97,p); on=np.abs(((x*30+.0)%1)*2-1); z=p/.80; al=np.abs(np.where(np.floor(y*tb)%2==0,on,1-on)-z); fio=suave(.16,.07,al)*(1-tubo); po=suave(-.4,2.,ruido(n,n,.02,m,5,1.8)); am=suave(1.3,1.7,ruido(n,n,.012,m,6,2.2)); f=np.maximum(fio,tubo); c=mistura(np.full((n,n,3),.006),mistura(cz([.42,.42,.42],0*x),np.array([.15,.125,.095]),po*.75),np.clip(f+am*.6,0,1)); return m,pbr(m,c,f*.0011+tubo*.0004,.45+.35*po,f*(1-po*.7),.6)
def chapa(): f=foto('aluminio'); po=suave(-.8,2.2,RU(.10,8,1.9)); ol=suave(1.0,1.9,RU(.07,9)); return (.40,.40),jf(f,mistura(mistura(tinge(f['cor'],[.62,.62,.62],1.2),np.array([.36,.33,.28]),po*.5),np.array([.035,.028,.02]),ol*.7),f['N'],.42+.33*po-.08*ol)
def escape(): f,c=ferro_foto('ferrugem_056',.085,1.1); s=(f['cor'].max(-1)-f['cor'].min(-1))/np.maximum(f['cor'].max(-1),1e-3); r=suave(.3,.6,s); return (.35,.35),jf(f,c,forca(f['N'],1.6),.45+.42*r,1-.95*r)
def manta(): m=(.12,.12); H,C=[cv2.resize(q,(n,n),interpolation=cv2.INTER_AREA) for q in fibras(30000,40,140,13,3,.6)]; x=(np.arange(n)+.5)/n; X,Y=np.meshgrid(x,x); k=6; d=np.minimum(np.abs((X*k)%1-.5),np.abs((Y*k)%1-.5)); q=1-np.exp(-(d/.07)**2); return m,pbr(m,cz([.030,.030,.031],(C-.95)*.35)*(.6+.4*q)[...,None],H*.0002+q*.0022,.95+0*q,0.,.7)
def corda(): # chicote corrugado: anéis atravessados
    m=(.06,.06); y,x=(np.mgrid[0:n,0:n]+.5)/n; p=np.cos(2*np.pi*y*16); po=suave(-.2,2.,ruido(n,n,.02,m,15,1.8)); return m,pbr(m,mistura(cz([.016,.016,.017],0*x),np.array([.11,.095,.075]),po*.45*(1-.5*suave(-.4,.4,p))),np.tanh(p*2)*.0007,.45+.35*po)
def mangueira(): f=foto('borracha'); po=suave(-.3,2.2,RU(.05,17,1.9)); return (.25,.25),jf(f,mistura(tinge(f['cor'],[.0175,.0172,.0172],.9),np.array([.12,.105,.085]),po*.38),f['N'],curva_rug(f['rug'],.60,.05)+.22*po)
def correia(): m=(.05,.05); y,x=(np.mgrid[0:n,0:n]+.5)/n; p=np.abs(((y*14)%1)*2-1); a=ruido(n,n,.0006,m,18,1.6); r=suave(.05,0,np.abs(((x*9+.02*np.sin(y*40))%1)-.5))*.5; return m,pbr(m,cz([.022,.021,.020],.12*a),suave(.15,.75,p)*.0011-r*.0004,.72+.05*a)
def plastico(): f=foto('plastico_012b'); po=suave(-.3,2.2,RU(.05,20,1.9)); return (.40,.40),jf(f,mistura(tinge(f['cor'],[.023,.023,.024],1.1),np.array([.14,.12,.095]),po*.40),forca(f['N'],2.2),curva_rug(f['rug'],.58,.05)+.26*po)
def main():
    J={}; A=Atlas('interior'); L=[(['tecido','tecido_malha'],'tecido/malha_preta'),('tecido_veludo','tecido/veludo'),('tecido_xadrez','tecido/xadrez'),(['tecido2','tecido_pontilhado'],'tecido/pontilhado'),('couro','tecido/couro_liso'),('couro_perfurado','tecido/couro_perfurado'),('painel','plastico/painel_couro'),('painel_areia','plastico/painel_areia'),('soft_touch','plastico/soft_touch'),('preto_liso','plastico/preto_brilhante'),('carpete','tecido/carpete'),('forro','tecido/forro'),('painel_claro','plastico/painel_areia')]
    for i,(a,t) in enumerate(L): A.poe(a,(i%4)*512,(i//4)*512,512,512,t,tinta=np.array([5.6,5.4,5.1]) if a=='painel_claro' else 1.)
    for k,(a,c,r,q) in enumerate((('cinto',(.02,.02,.022),.7,0),('serigrafia',(.004,.004,.004),.35,0),('miolo',(.5,.51,.53),.25,.9),('ponteiro',(.9,.12,.03),.4,0),('marca',(.8,.8,.8),.5,0),('cromado',(.78,.79,.80),.06,1))): A.liso(a,512+(k%6)*256,1536,256,256,c,r,q)
    J['interior']=A.grava(); A=Atlas('borracha_metal'); y=0
    for a,t,h in ((['pneu_lado','pneu'],'pneu/lateral_185_60_r15_novo',256),('pneu_lado_gasto','pneu/lateral_185_60_r15_gasto',256),('banda','pneu/banda_comum_novo',256),('banda_gasta','pneu/banda_comum_gasto',256),('disco','metal/disco_riscado',128),('disco_enferrujado','metal/disco_enferrujado',128)): A.poe(a,0,y,2048,h,t,g=8,faixa=True); y+=h
    for i,(a,t) in enumerate((('borracha','plastico/borracha'),('plastico','plastico/parachoque_novo'),('plastico_desbotado','plastico/parachoque_desbotado'),(['aro','calota'],'metal/liga'))): A.poe(a,i*512,y,512,512,t)
    y+=512; A.poe(['pinca','tambor'],0,y,256,256,'metal/fundido'); A.poe('roda_aco',256,y,256,256,'metal/roda_aco')
    for k,(a,c,r,q) in enumerate((('aro_escuro',(.055,.055,.058),.42,.6),('cromado',(.78,.79,.80),.06,1),('refletor',(.90,.91,.93),.10,1),('farol_fundo',(.16,.165,.175),.28,.7),('espelho',(.92,.93,.95),.02,1),('preto',(.004,.004,.004),.9,0))): A.liso(a,512+k*256,y,256,256,c,r,q)
    J['borracha_metal']=A.grava(); A=Atlas('cofre')
    for i,(a,f) in enumerate(((['cofre'],chapa),(['motor','aluminio'],aluminio),('radiador',radiador),('escapamento',escape),('manta',manta),('chicote',corda),('mangueira',mangueira),('correia',correia),(['plastico_motor','bateria'],plastico))): m,p=f(); solto(f,m,p); A.poe(a,(i%4)*512,(i//4)*512,512,512,metros=m,mapas=p,**(dict(pinta=True) if f is chapa else {}))
    A.poe('ferro','ferro' and 512,1024,512,512,'metal/fundido'); A.poe('chapa_aco',1024,1024,512,512,'metal/roda_aco'); J['cofre']=A.grava()
    json.dump(dict(lado=N_,aviso='caixa=[x,y,largura,altura] em pixels a partir do CANTO DE CIMA da imagem; metros=tamanho real da caixa; faixa=true usa UV 0..1 (u repete, v não); pinta=true multiplica pela cor do carro',atlas=J),open(f'{RAIZ}/atlas/atlas.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
