# Nossas arvores (campo/unreal/prontos/arvores) em dois pesos para o navegador; o terceiro (de longe) a pagina fotografa sozinha
import json,numpy as np,gzip,base64,io,collections
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
P='/home/claude/campo-repo/campo/unreal/prontos/'; rng=np.random.default_rng(1); BUF=[]; META=[]; off=0
CT={5126:('<f4',4),5123:('<u2',2),5125:('<u4',4),5121:('u1',1),5120:('i1',1),5122:('<i2',2)}; NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)
def abre(f):
    g=json.load(open(P+f)); B=[open(P+f.rsplit('/',1)[0]+'/'+b['uri'],'rb').read() for b in g['buffers']]
    def ac(i):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; dt,sz=CT[a['componentType']]; n=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',sz*n)
        x=np.frombuffer(B[v['buffer']],np.uint8,offset=o,count=st*(a['count']-1)+sz*n); idx=np.arange(a['count'])[:,None]*st+np.arange(sz*n); r=x[idx].copy().view(dt).reshape(a['count'],n); return r.astype(np.float32)/({5121:255,5123:65535,5120:127,5122:32767}[a['componentType']]) if a.get('normalized') else r
    return g,ac
def malha(f,nos):
    g,ac=abre(f); R=[]
    for n in g['nodes']:
        if 'mesh' in n and n['name'] in nos:
            for p in g['meshes'][n['mesh']]['primitives']:
                a=p['attributes']; R.append(dict(m=g['materials'][p['material']]['name'],i=ac(p['indices'])[:,0].astype(int),p=ac(a['POSITION']),n=ac(a['NORMAL']),u=ac(a['TEXCOORD_0']),c=ac(a['COLOR_0'])[:,:3] if 'COLOR_0' in a else None,s=ac(a['TEXCOORD_2'])[:,1] if 'TEXCOORD_2' in a else None))
    return R
def comps(q):   # pedacos soltos; solda pela posicao para achar o galho inteiro
    k=np.unique(np.round(q['p']*2000).astype(int),axis=0,return_inverse=True)[1].ravel(); t=k[q['i']].reshape(-1,3); n=k.max()+1; _,l=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(n,n)),False); return l[t[:,0]],l[k]
def junta(q,tri): t=q['i'].reshape(-1,3)[tri]; u,j=np.unique(t,return_inverse=True); r={k:(v[u] if isinstance(v,np.ndarray) and k!='i' else v) for k,v in q.items()}; r['i']=j.ravel(); return r
def ralea(q,frac,esc):
    ct,cv=comps(q); n=cv.max()+1; ok=rng.random(n)<frac; r=junta(q,ok[ct]); _,cv=comps(r); m=cv.max()+1; c=np.stack([np.bincount(cv,r['p'][:,k],m)/np.bincount(cv,minlength=m) for k in range(3)],1); r['p']=c[cv]+(r['p']-c[cv])*esc; return r
def grossos(q,frac):
    ct,cv=comps(q); m=cv.max()+1; mn=np.full((m,3),1e9); mx=-mn; np.minimum.at(mn,cv,q['p']); np.maximum.at(mx,cv,q['p']); tam=np.linalg.norm(mx-mn,axis=1); nt=np.bincount(ct,minlength=m); o=np.argsort(-tam); ac=np.cumsum(nt[o]); return junta(q,np.isin(ct,o[:max(1,np.searchsorted(ac,frac*nt.sum()))]))
def poe(a):
    global off; b=a.tobytes(); b+=b'\0'*(-len(b)%4); BUF.append(b); o=off; off+=len(b); return o
def grava(R,tex):
    p=np.concatenate([r['p'] for r in R]); esc=np.abs(p).max()/32000; gr=[];I=[];b0=0
    for r in R: gr.append([len(np.concatenate(I)) if I else 0,len(r['i']),tex[r['m']]]); I.append(r['i']+b0); b0+=len(r['p'])
    I=np.concatenate(I); n=np.concatenate([r['n'] for r in R]); u=np.concatenate([r['u'] for r in R]); s=np.concatenate([(r['s'] if r['s'] is not None else np.ones(len(r['p']))) for r in R]); c=np.concatenate([(r['c'] if r['c'] is not None else np.ones((len(r['p']),3))) for r in R])
    pa=np.zeros((len(p),4),np.int16); pa[:,:3]=np.round(p/esc); na=np.zeros((len(p),4),np.int8); na[:,:3]=np.round(n*127); ca=np.zeros((len(p),4),np.uint8); ca[:,:3]=np.clip(c*255,0,255); ca[:,3]=np.clip(s*255,0,255)
    return dict(e=float(esc),nv=len(p),ni=len(I),g=gr,o=[poe(pa),poe(na),poe(u.astype('<f4')),poe(ca),poe(I.astype('<u4'))])
S='arvores/sibipiruna/sibipiruna-'; TX=dict(M_caiada=0,M_casca=1,M_folha=2); TI=dict(M_casca=1,M_folha=3)
for nome,f,nos,tx,fr in(('adulta',S+'adulta-l1.gltf',('madeira','folhas_verao'),TX,(.62,1.25,.10,2.9)),('larga',S+'larga-l1.gltf',('madeira','folhas_verao'),TX,(.65,1.22,.11,2.8)),('nova',S+'nova-l1.gltf',('madeira','folhas_verao'),TX,(1,1,.28,1.9)),('ipe','arvores/ipe/ipe-adulto-l1.gltf',('madeira','folhas_verao'),TI,(1,1,.24,2.0))):
    R=malha(f,nos); perto=[ralea(r,fr[0],fr[1]) if r['m']=='M_folha' and fr[0]<1 else grossos(r,.75) if r['m']=='M_casca' else r for r in R]; meio=[ralea(r,fr[2],fr[3]) if r['m']=='M_folha' else grossos(r,.16) if r['m']=='M_casca' else r for r in R]
    al=max(r['p'][:,1].max() for r in R); ra=max(np.hypot(r['p'][:,0],r['p'][:,2]).max() for r in R); META.append(dict(n=nome,alt=float(al),raio=float(ra),l=[grava(perto,tx),grava(meio,tx)])); print(nome,'altura %.1f raio %.1f'%(al,ra),[sum(len(r['i'])//3 for r in x) for x in(R,perto,meio)])
g,ac=abre('base/mata-1/mata.gltf'); i=next(k for k,m in enumerate(g['meshes']) if m.get('name')=='jeriva_1'); no=dict(mesh=i,name='j'); g['nodes']=[no]
R=[]
for p in g['meshes'][i]['primitives']:
    a=p['attributes']; R.append(dict(m=g['materials'][p['material']]['name'],i=ac(p['indices'])[:,0].astype(int),p=ac(a['POSITION']),n=ac(a['NORMAL']),u=ac(a['TEXCOORD_0']),c=ac(a['COLOR_0'])[:,:3].astype(float) if 'COLOR_0' in a else None,s=None)); c=R[-1]['c']; print('jeriva',R[-1]['m'],len(R[-1]['i'])//3,None if c is None else (c.max(),c.mean(0)),R[-1]['p'].min(0),R[-1]['p'].max(0))
    if c is not None and c.max()>1: R[-1]['c']=c/(65535 if c.max()>255 else 255)
TJ={m:(1 if 'casca' in m else 4) for m in {r['m'] for r in R}}; q=grava(R,TJ); al=max(r['p'][:,1].max() for r in R); ra=max(np.hypot(r['p'][:,0],r['p'][:,2]).max() for r in R); META.append(dict(n='jeriva',alt=float(al),raio=float(ra),l=[q,q])); print(TJ)
def img(f,s,al):
    im=Image.open(P+f); im=im.convert('RGBA' if al else 'RGB')
    if al:      # cor vaza para fora do recorte, para nao dar borda escura
        a=np.asarray(im).astype(np.float32); from scipy.ndimage import distance_transform_edt as edt
        im=im.resize((s,s),Image.LANCZOS) if im.size[0]!=s else im; a=np.array(im); m=a[...,3]<215; ii=edt(m,return_distances=False,return_indices=True); a[...,:3]=a[...,:3][ii[0],ii[1]]; im=Image.fromarray(a)
    else: im=im.resize((s,s),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=84,method=6,exact=True) if al else im.save(b,'WEBP',quality=80,method=6); print(f,s,len(b.getvalue())//1024,'KB'); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
A='arvores/'; IM=[img(A+'sibipiruna/T_sib_caiada_cor.jpg',512,0),img(A+'sibipiruna/T_sib_casca_cor.jpg',512,0),img(A+'sibipiruna/T_sib_folha_cor.png',2048,1),img(A+'ipe/T_ipe_folha_cor.png',1024,1),img('base/conjunto-comum/T_conj_folhas.png',1024,1)]
gz=gzip.compress(b''.join(BUF),9); print('malha MB',off/1e6,'gz',len(gz)/1e6)
open('dist/d/arvores.js','w').write('window.ARVM='+json.dumps(META,separators=(',',':'))+';window.ARVB="'+base64.b64encode(gz).decode()+'";window.ARVT='+json.dumps(IM)+';')
