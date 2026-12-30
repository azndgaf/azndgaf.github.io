"""Leva a roupa basica para o esqueleto do MetaHuman 5.9.

POR QUE EXISTE: nos GLB daqui os ossos tem os NOMES do MetaHuman, mas estao sem giro proprio e no corpo de medida.
Prender o GLB direto no esqueleto do MetaHuman torce a peca. Este arquivo faz em dois tempos:
  1. leva()    Python puro, testado fora da Unreal: move a peca para a pose de repouso do corpo real, osso por osso.
  2. na_unreal() copia o peso da pele do proprio corpo e grava a malha no esqueleto dele. NAO TESTADO na Unreal.

Na Unreal (console Python):
  import sys; sys.path.append(r'<pasta desta roupa>'); import veste_mh
  veste_mh.na_unreal('/Game/.../CorpoEle.CorpoEle', 'ele', '/Game/Moda/Basica')
"""
import json, math, os, struct
AQUI = os.path.dirname(os.path.abspath(__file__))
FILHO = {'pelvis':'spine_01','spine_01':'spine_02','spine_02':'spine_03','spine_03':'spine_04','spine_04':'spine_05','spine_05':'neck_01','neck_01':'neck_02','neck_02':'head'}
for _s in 'lr':
    FILHO.update({'clavicle_'+_s:'upperarm_'+_s,'upperarm_'+_s:'lowerarm_'+_s,'lowerarm_'+_s:'hand_'+_s,'thigh_'+_s:'calf_'+_s,'calf_'+_s:'foot_'+_s,'foot_'+_s:'ball_'+_s})
PAI = {'head':'neck_02','hand_l':'lowerarm_l','hand_r':'lowerarm_r','ball_l':'foot_l','ball_r':'foot_r'}
CT = {5126:('f',4),5125:('I',4),5123:('H',2),5121:('B',1)}; NC = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def _le(arq):
    d = open(arq,'rb').read(); n = struct.unpack('<I',d[12:16])[0]; return json.loads(d[20:20+n]), bytearray(d[28+n:])
def _faixa(g,i):
    a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; c,t = CT[a['componentType']]; n = NC[a['type']]
    return v.get('byteOffset',0)+a.get('byteOffset',0), a['count'], n, c
def _pega(g,b,i):
    o,q,n,c = _faixa(g,i); l = struct.unpack_from('<%d%s'%(q*n,c),b,o); return [l[k*n:k*n+n] for k in range(q)]
def _poe(g,b,i,l):
    o,q,n,c = _faixa(g,i); struct.pack_into('<%d%s'%(q*n,c),b,o,*[x for p in l for x in p]); a = g['accessors'][i]
    if 'min' in a: a['min'] = [min(p[k] for p in l) for k in range(n)]; a['max'] = [max(p[k] for p in l) for k in range(n)]
def _nor(v):
    m = math.sqrt(sum(x*x for x in v)) or 1.; return [x/m for x in v]
def _giro(a,b):
    a,b = _nor(a),_nor(b); c = sum(x*y for x,y in zip(a,b)); v = [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    if c > .9999999: return [[1,0,0],[0,1,0],[0,0,1]]
    k = 1/(1+c) if c > -.9999 else 0; x,y,z = v
    return [[c+x*x*k,x*y*k-z,x*z*k+y],[x*y*k+z,c+y*y*k,y*z*k-x],[x*z*k-y,y*z*k+x,c+z*z*k]]
def ossos(g):
    P = {}
    def anda(i,p):
        n = g['nodes'][i]; t = n.get('translation',[0,0,0]); q = [p[k]+t[k] for k in range(3)]; P[n['name']] = q
        for c in n.get('children',[]): anda(c,q)
    anda(g['skins'][0]['joints'][0],[0,0,0]); return P
def leva(entra, alvo, sai):
    """alvo: osso -> (x, y, z) em cm no espaco do componente da Unreal (x esquerda da pessoa, y frente, z alto)"""
    g,b = _le(entra); J = ossos(g); T = {n:[p[0]/100.,p[2]/100.,p[1]/100.] for n,p in alvo.items()}; M = {}
    falta = [n for n in J if n not in T and n != 'root']
    if falta: raise SystemExit('faltam ossos no corpo: %s' % falta)
    T.setdefault('root',[0,0,0])
    def mat(n):
        if n in M: return M[n]
        if n == 'root': M[n] = ([[1,0,0],[0,1,0],[0,0,1]],J[n],T[n]); return M[n]
        if n[:4] in('foot','ball'):   # pe: so gira no plano e fica na altura em que foi feito, para a sola encostar no chao
            s = n[-2:]; a = [J['ball'+s][k]-J['foot'+s][k] for k in range(3)]; c = [T['ball'+s][k]-T['foot'+s][k] for k in range(3)]; a[1] = c[1] = 0
            M[n] = (_giro(a,c),J[n],[T[n][0],J[n][1],T[n][2]]); return M[n]
        if n in PAI: M[n] = (mat(PAI[n])[0],J[n],T[n]); return M[n]
        a = [J[FILHO[n]][k]-J[n][k] for k in range(3)]; c = [T[FILHO[n]][k]-T[n][k] for k in range(3)]; R = _giro(a,c); e = math.sqrt(sum(x*x for x in c)/sum(x*x for x in a)); u = _nor(a)
        S = [[(1 if i==j else 0)+(e-1)*u[i]*u[j] for j in range(3)] for i in range(3)]; M[n] = ([[sum(R[i][k]*S[k][j] for k in range(3)) for j in range(3)] for i in range(3)],J[n],T[n]); return M[n]
    nomes = [g['nodes'][i]['name'] for i in g['skins'][0]['joints']]; ms = [mat(n) for n in nomes]
    for me in g['meshes']:
        for pr in me['primitives']:
            at = pr['attributes']; X,N,I,W = [_pega(g,b,at[k]) for k in('POSITION','NORMAL','JOINTS_0','WEIGHTS_0')]; X2,N2 = [],[]
            for x,n,i,w in zip(X,N,I,W):
                p = [0.,0.,0.]; m = [0.,0.,0.]
                for j,q in zip(i,w):
                    if q <= 0: continue
                    A,o,t = ms[j]; d = [x[k]-o[k] for k in range(3)]
                    for r in range(3): p[r] += q*(t[r]+A[r][0]*d[0]+A[r][1]*d[1]+A[r][2]*d[2]); m[r] += q*(A[r][0]*n[0]+A[r][1]*n[1]+A[r][2]*n[2])
                X2.append(p); N2.append(_nor(m))
            _poe(g,b,at['POSITION'],X2); _poe(g,b,at['NORMAL'],N2); at.pop('JOINTS_0'); at.pop('WEIGHTS_0')
    malhas = [n for n in g['nodes'] if 'mesh' in n]
    for n in malhas: n.pop('skin',None)
    g['nodes'] = malhas; g.pop('skins'); g['scenes'] = [dict(nodes=list(range(len(malhas))))]
    js = json.dumps(g,separators=(',',':')).encode(); js += b' '*(-len(js)%4); open(sai,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(b))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(b),b'BIN\0')+bytes(b)); return sai
# ------------------------------------------------------------------ daqui para baixo so roda na Unreal, NAO TESTADO
def na_unreal(corpo, quem, destino, pecas=None):
    import unreal as u
    ab = u.load_asset(corpo); BW = getattr(u,'GeometryScript_BoneWeights',None) or u.GeometryScript_Bones; AU = u.GeometryScript_AssetUtils
    def solto(r): return r[0] if isinstance(r,tuple) else r
    pele = u.DynamicMesh(); AU.copy_mesh_from_skeletal_mesh(ab,pele,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
    r = BW.get_all_bones_info(pele); inf = [x for x in (r if isinstance(r,(list,tuple)) else [r]) if isinstance(x,(list,u.Array))][0]
    alvo = {str(i.name):(i.world_transform.translation.x,i.world_transform.translation.y,i.world_transform.translation.z) for i in inf}
    if alvo['thigh_l'][0] < 0 or alvo['ball_l'][1] < alvo['foot_l'][1]: raise SystemExit('eixo diferente do esperado: esquerda deve ser +X e frente +Y. Mande os numeros para a Moda: %s' % {k:alvo[k] for k in('thigh_l','foot_l','ball_l')})
    tmp = os.path.join(AQUI,'_mh'); os.path.isdir(tmp) or os.makedirs(tmp)
    if not os.path.isdir(os.path.join(tmp,'tex')): import shutil; shutil.copytree(os.path.join(AQUI,'tex'),os.path.join(tmp,'tex'))
    pecas = pecas or {'ele':['calca','camiseta','tenis'],'ela':['calca','regata','tenis']}[quem]; feito = []
    for p in pecas:
        nome = '%s_%s'%(quem,p); arq = leva(os.path.join(AQUI,nome+'.glb'),alvo,os.path.join(tmp,nome+'.glb'))
        t = u.AssetImportTask(); t.filename = arq; t.destination_path = destino+'/'+nome; t.automated = True; t.replace_existing = True; t.save = True; u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
        est = [a for a in (u.load_asset(x) for x in u.EditorAssetLibrary.list_assets(destino+'/'+nome)) if isinstance(a,u.StaticMesh)][0]
        m = u.DynamicMesh(); f = getattr(AU,'copy_mesh_from_static_mesh_v2',None) or AU.copy_mesh_from_static_mesh; f(est,m,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
        o = u.GeometryScriptTransferBoneWeightsOptions(); BW.transfer_bone_weights_from_mesh(pele,m,o)
        r = u.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(m,ab.skeleton,destino+'/SK_'+nome,u.GeometryScriptCreateNewSkeletalMeshAssetOptions()); sk = solto(r)
        if sk: sk.set_editor_property('materials',[u.SkeletalMaterial(material_interface=s.material_interface,material_slot_name=s.material_slot_name) for s in est.static_materials]); u.EditorAssetLibrary.save_loaded_asset(sk)
        feito.append(sk); u.log('Moda: %s -> %s'%(nome,sk))
    return feito
