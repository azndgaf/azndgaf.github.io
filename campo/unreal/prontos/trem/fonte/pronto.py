"""python3 pronto.py assa CONJUNTO ...   depois   python3 pronto.py junta"""
from monta import *
import carro,assa as AS,json,shutil,re
DEST=os.path.join(AQ,'..')+'/'; NOME='trem-pedaco-6m'
def cj(n):
    k=n.split('_')[0]; return dict(piso='piso',soleira='piso',parede='parede',portal='parede',anteparo='parede',teto='teto',luz='teto',letreiro='teto',porta='porta',bandeira='porta',bancos='bancos').get(k,'miudos')
RES=dict(piso=(4096,2048),parede=(4096,2048),teto=(2048,2048),porta=(4096,2048),bancos=(4096,2048),miudos=(4096,2048))
def outras(c):
    import fora; from forma import Obra; o=Obra(); [f(o) for f in dict(fora=[fora.modulo],ponta=[fora.ponta],baixo=[fora.embaixo],truque=[fora.truque])[c]]; carro.LIM[:]=[1.,7.]; return o
RF=dict(fora=(4096,2048),ponta=(4096,2048),baixo=(4096,2048),truque=(2048,2048))
def mats():
    T=lambda i:dict(index='T_trem_'+i); pb=lambda n:dict(pbrMetallicRoughness=dict(baseColorTexture=T(n+'_cor.jpg'),metallicRoughnessTexture=T(n+'_orm.jpg')),normalTexture=T(n+'_normal.jpg'),occlusionTexture=T(n+'_orm.jpg')); f=lambda c,r,m=0:dict(baseColorFactor=[*c,1] if len(c)==3 else list(c),metallicFactor=m,roughnessFactor=r)
    mats={'M_trem_'+c:pb(c) for c in [*RES,*RF]}; mats.update(M_arte=dict(pbrMetallicRoughness=dict(baseColorTexture=T('arte_cor.jpg'),metallicFactor=0,roughnessFactor=.45)),M_adesivo=dict(alphaMode='BLEND',pbrMetallicRoughness=dict(baseColorTexture=T('adesivo_cor.png'),metallicFactor=0,roughnessFactor=.42)),M_vidro_trem=dict(alphaMode='BLEND',pbrMetallicRoughness=dict(baseColorTexture=T('vidro_cor.png'),metallicFactor=0,roughnessFactor=.08)),M_letreiro=dict(pbrMetallicRoughness=f((.004,)*3,.25),emissiveTexture=T('letreiro_luz.jpg'),emissiveFactor=[1,1,1]),M_preto=dict(pbrMetallicRoughness=f((.004,)*3,.9)),M_aceso_luz=dict(pbrMetallicRoughness=f((.8,)*3,.4),emissiveFactor=[.86,.95,1]),M_aceso_porta=dict(pbrMetallicRoughness=f((.5,.03,.02),.2),emissiveFactor=[.15,.008,.003]),M_pet=dict(alphaMode='BLEND',pbrMetallicRoughness=f((.75,.88,.95,.16),.06)))
    return mats
if __name__=='__main__':
    if sys.argv[1]=='assa' and sys.argv[2] in RF:
        for c in sys.argv[2:]: o=outras(c); MB.limpa(); O=MB.objetos(o,todos({p['mat'] for p in o.p})); AS.assa('trem_'+c,[x for x in O.values() if any(not m.name.startswith('M_') for m in x.data.materials)],SAI,*RF[c],am=(4,3,8),ao_d=.18)
        sys.exit()
    o=carro.faz()
    if sys.argv[1]=='assa':
        for c in sys.argv[2:]:
            MB.limpa(); MB.objetos(o,todos({p['mat'] for p in o.p})); obs=[x for x in bpy.data.objects if cj(x.name)==c and any(not m.name.startswith('M_') for m in x.data.materials)]; AS.assa('trem_'+c,obs,SAI,*RES[c],am=(4,3,8),ao_d=.18)
    if sys.argv[1]=='junta':
        R={}; [R.update(np.load(f'{SAI}trem_{c}.npy',allow_pickle=True).item()) for c in RES]
        for no,ps in o.junta().items():
            if no in R: continue
            f=lambda k:np.concatenate([p[k][p['F']].reshape(-1,p[k].shape[1]) for p in ps]); R[no]=dict(P=f('V'),N=f('N'),UV=f('uv'),M=np.concatenate([np.full(len(p['F']),p['mat']) for p in ps])); assert all(p['mat'].startswith('M_') for p in ps),no
        mats_=mats()
        nt=AS.gltf(R,o.piv,mats_,DEST+NOME+'.gltf'); [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith('T_trem_')]
        y=lambda a:[round(float(a[0]),4),round(float(a[2]),4),round(float(-a[1]),4)]; json.dump(dict(arquivo=NOME+'.gltf',sistema='metros; +X norte (sentido Osasco), +Y cima, +Z direita de quem vai para o norte; zero no piso, no meio do carro inteiro; boleto do trilho em y=-1.335; graus pela mão direita em volta do eixo',pedaco_x=carro.LIM,carro=dict(portas_x=carro.PORTAS,vao_porta=1.30,largura_dentro=2.75,altura_dentro=2.198,passo=5.10),triangulos=nt,pecas=[dict(no=k,pivo=y(v['pivo']),eixo=y(v['eixo']),de=v['de'],ate=v['ate'],unidade=v['unidade']) for k,v in o.piv.items()]),open(DEST+'trem.json','w'),ensure_ascii=False,indent=1)
