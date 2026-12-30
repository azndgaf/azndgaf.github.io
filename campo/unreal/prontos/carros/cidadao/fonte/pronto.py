"""python3 pronto.py assa painel|volante   -> /tmp/cid ; python3 pronto.py junta -> ../cidadao-interior.gltf"""
from monta import *
import json,shutil,assa as A
SAI='/tmp/cid/'; DEST=os.path.join(AQ,'..')+'/'
CJ=dict(painel=lambda n:n!='volante',volante=lambda n:n=='volante')
RES=dict(painel=(4096,2048),volante=(2048,2048))
def obra():
    import painel,volante; o=painel.faz(); volante.faz(o); return o
def prepara():
    import nos,materiais; o=obra(); limpa(); g=volante_q(); nos.TOQUE[:]=toques(); nos.GASTO[:],nos.RASGO[:]=uso(); M=materiais.todos({p['mat'] for p in o.p}); return o,objetos(o,M)
def volante_q(): import volante; return volante.Q0
if __name__=='__main__':
    if sys.argv[1]=='assa': o,O=prepara(); S=cena(); [A.assa('cid_'+c,[x for n,x in O.items() if CJ[c](n) and n!='vidro_painel'],SAI,*RES[c],am=(6,4,10) if c=='volante' else (4,3,8)) for c in sys.argv[2:]]
    if sys.argv[1]=='junta':
        o=obra(); R={}; [R.update(np.load(f'{SAI}cid_{c}.npy',allow_pickle=True).item()) for c in CJ]
        v=[p for p in o.p if p['no']=='vidro_painel']; f=lambda k:np.concatenate([p[k][p['F']].reshape(-1,p[k].shape[1]) for p in v]); R['vidro_painel']=dict(P=f('V'),N=f('N'),UV=f('uv'),M=np.array(['M_vidro_painel']*(sum(len(p['F']) for p in v))))
        T=lambda i:dict(index='T_cid_'+i); pb=lambda n:dict(pbrMetallicRoughness=dict(baseColorTexture=T(n+'_cor.jpg'),metallicRoughnessTexture=T(n+'_orm.jpg')),normalTexture=T(n+'_normal.jpg'),occlusionTexture=T(n+'_orm.jpg')); mats={'M_cid_'+c:pb(c) for c in CJ}
        mats.update(M_preto=dict(pbrMetallicRoughness=dict(baseColorFactor=[.004,.004,.004,1],metallicFactor=0,roughnessFactor=.9)),M_simbolo=dict(alphaMode='BLEND',pbrMetallicRoughness=dict(baseColorTexture=T('simbolo_cor.png'),metallicFactor=0,roughnessFactor=.45)),M_mostrador=dict(pbrMetallicRoughness=dict(baseColorTexture=T('mostrador_cor.jpg'),metallicFactor=0,roughnessFactor=.42),emissiveTexture=T('mostrador_luz.jpg'),emissiveFactor=[.35]*3),M_tela=dict(pbrMetallicRoughness=dict(baseColorFactor=[.004,.004,.005,1],metallicFactor=0,roughnessFactor=.10),emissiveTexture=T('tela_luz.jpg'),emissiveFactor=[1,1,1]),M_vidro_painel=dict(alphaMode='BLEND',pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,.07],metallicFactor=0,roughnessFactor=.05)),M_aceso_ponteiro=dict(pbrMetallicRoughness=dict(baseColorFactor=[.85,.06,.02,1],metallicFactor=0,roughnessFactor=.35),emissiveFactor=[.54,.036,.012]))
        n=A.gltf(R,o.piv,mats,DEST+'cidadao-interior.gltf'); [shutil.copy(SAI+f,DEST+f) for f in os.listdir(SAI) if f.startswith('T_cid_')]
        y=lambda a:[round(float(a[0]),5),round(float(a[2]),5),round(float(-a[1]),5)]; pc=[dict(no=k,pivo=y(v['pivo']),eixo=y(v['eixo']),de=v['de'],ate=v['ate'],unidade=v['unidade']) for k,v in o.piv.items()]
        json.dump(dict(carro='cidadao',arquivo='cidadao-interior.gltf',sistema='metros; +Y cima, +Z frente do carro, +X esquerda do motorista; zero no chão no meio dos eixos; graus pela mão direita em volta do eixo',triangulos=n,troca=['painel','centro','quadro','volante'],olho=[.3695,1.135,.055],pecas=pc,ponteiros=dict(ponteiro_vel='270 graus = 220 km/h, linear',ponteiro_rpm='270 graus = 8000 rpm, linear',ponteiro_comb='100 graus = tanque cheio',ponteiro_temp='100 graus = quente; normal 50')),open(DEST+'carro.json','w'),ensure_ascii=False,indent=1)
