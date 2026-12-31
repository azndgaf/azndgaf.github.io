import json,numpy as np,trimesh,pickle
from volume import *
from PIL import Image
OO=pickle.load(open('orgaos.pkl','rb')); V_=np.load('volume.npz')['V']
vt=lambda ids:np.vstack([peca(i)[0] for i in ids])
def bola(p):      # centro da cabeca do osso
    A_=np.c_[2*p,np.ones(len(p))]; x=np.linalg.lstsq(A_,(p**2).sum(1),rcond=None)[0]; return x[:3]
J={}
for L,s in(('e',1),('d',-1)):
    u='_l' if L=='e' else '_r'; hu=vt(G['umero_'+L]); fe=vt(G['femur_'+L]); ra=vt(G['radio_'+L]); ul=vt(G['ulna_'+L]); ti=vt(G['tibia_'+L]); cl=vt(G['clavicula_'+L])
    t=hu[hu[:,1]>hu[:,1].max()-.035]; t=t[t[:,0]*s<np.median(t[:,0]*s)]; J['upperarm'+u]=bola(t); J['lowerarm'+u]=hu[hu[:,1]<hu[:,1].min()+.03].mean(0); w=np.vstack([ra[ra[:,1]<ra[:,1].min()+.02],ul[ul[:,1]<ul[:,1].min()+.02]]); J['hand'+u]=w.mean(0)
    t=fe[fe[:,1]>fe[:,1].max()-.05]; k=t[t[:,0]*s<np.percentile(t[:,0]*s,35)]; J['thigh'+u]=bola(k); J['calf'+u]=fe[fe[:,1]<fe[:,1].min()+.035].mean(0); J['foot'+u]=ti[ti[:,1]<ti[:,1].min()+.02].mean(0); J['clavicle'+u]=cl[cl[:,0]*s<(cl[:,0]*s).min()+.02].mean(0)
dc=lambda rx:np.mean([vt([i]).mean(0) for i in G['discos'] if re.search(rx,N(P[i]))],0)
J['pelvis']=(J['thigh_l']+J['thigh_r'])/2+np.array([0,.06,-.02]); J['spine_01']=dc('fifth lumbar'); J['spine_02']=dc('second lumbar'); J['spine_03']=dc('twelfth thoracic|eleventh thoracic'); J['spine_04']=dc('seventh thoracic'); J['spine_05']=dc('third thoracic'); J['neck_01']=dc('seventh cervical'); J['neck_02']=dc('fourth cervical'); at=[i for i in G['coluna'] if N(P[i])=='atlas']; J['head']=vt(at).mean(0)+np.array([0,.012,0])
FIM={'head':[0,1.73,0]}
def osso_de(c):
    x,y=c[0],c[1]; u='_l' if x>0 else '_r'; ax=abs(x)
    if y>J['head'][1]: return 'head'
    if ax>.19 or (ax>.165 and y<1.25 and y>.6 and ax>.2):
        return 'hand'+u if y<J['hand'+u][1] else 'lowerarm'+u if y<J['lowerarm'+u][1] else 'upperarm'+u
    if y<J['foot'+u][1]+.01: return 'foot'+u
    if y<J['calf'+u][1]: return 'calf'+u
    if y<J['thigh'+u][1]-.03: return 'thigh'+u
    if y>J['neck_01'][1]: return 'neck_01' if y<J['neck_02'][1] else 'neck_02'
    for b in('spine_05','spine_04','spine_03','spine_02','spine_01'):
        if y>J[b][1]: return b
    return 'pelvis'
FIXO=dict(cranio='head',dentes_cima='head',gengiva_cima='head',mandibula='FACIAL_C_Jaw',dentes_baixo='FACIAL_C_Jaw',gengiva_baixo='FACIAL_C_Jaw',bacia='pelvis')
for L,u in(('e','_l'),('d','_r')): FIXO.update({'clavicula_'+L:'clavicle'+u,'escapula_'+L:'clavicle'+u,'umero_'+L:'upperarm'+u,'radio_'+L:'lowerarm'+u,'ulna_'+L:'lowerarm'+u,'mao_'+L:'hand'+u,'femur_'+L:'thigh'+u,'patela_'+L:'calf'+u,'tibia_'+L:'calf'+u,'fibula_'+L:'calf'+u,'pe_'+L:'foot'+u})
inf=[]
def cena(arq,itens):
    s=trimesh.Scene(); tot=0
    for n,v,f,b,mat in itens:
        o=J.get(b,J['head']); m=trimesh.Trimesh(v-o,f,process=False); m.merge_vertices(digits_vertex=6); m.visual=trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(name='M_'+mat,baseColorFactor=[int(255*(c**(1/2.2))) for c in COR[mat][:3]]+[255],roughnessFactor=COR[mat][3],metallicFactor=0.)); m.vertex_normals; T4=np.eye(4); T4[:3,3]=o; s.add_geometry(m,node_name=n,geom_name=n,transform=T4); tot+=len(m.faces); inf.append(dict(peca=n,arquivo=arq,osso=b,material=mat,triangulos=len(m.faces)))
    s.export('saida/'+arq); print(arq,len(itens),'pecas',tot,'tri')
COR={'fora':(0,0,0,1),'pele':(.43,.235,.18,.46),'gordura':(.50,.32,.12,.30),'musculo':(.17,.022,.017,.16),'osso':(.62,.52,.39,.38),'miolo do osso':(.30,.075,.045,.22),'cartilagem':(.58,.56,.50,.20),'cerebro':(.46,.31,.265,.20),'coracao':(.19,.028,.024,.18),'sangue do coracao':(.030,.0020,.0022,.08),'pulmao':(.44,.24,.215,.22),'figado':(.115,.021,.014,.13),'estomago':(.42,.21,.17,.17),'baco':(.085,.010,.018,.14),'rim':(.15,.030,.022,.15),'intestino grosso':(.40,.24,.18,.19),'intestino fino':(.44,.21,.17,.15),'bexiga':(.42,.26,.20,.17),'ar':(.06,.012,.012,.25),'arteria':(.34,.035,.028,.17),'veia':(.09,.045,.085,.16),'dente':(.72,.64,.50,.12),'esofago':(.34,.13,.11,.20),'pancreas':(.52,.34,.20,.22),'nervo':(.60,.50,.34,.25),'olho':(.70,.66,.62,.06),'vesicula':(.07,.11,.035,.15),'tendao':(.60,.55,.45,.22),'gengiva':(.42,.12,.10,.20)}
# quanto o tecido segura a bala, por cm (a V9 chega com 100). Regra do jogo, nao medida
SEG={'pele':9,'gordura':1.5,'musculo':3.2,'osso':38,'miolo do osso':12,'cartilagem':9,'cerebro':2,'coracao':3.4,'sangue do coracao':2,'pulmao':.7,'figado':2.8,'estomago':2,'baco':2.6,'rim':2.8,'intestino grosso':1.6,'intestino fino':1.8,'bexiga':2,'ar':0,'arteria':3,'veia':2.4,'dente':50,'esofago':2.6,'pancreas':2.4,'nervo':2.4,'olho':1.5,'vesicula':2,'tendao':6}
SAN={'pele':.3,'gordura':.2,'musculo':1.0,'osso':.4,'miolo do osso':.8,'cartilagem':.1,'cerebro':1.6,'coracao':3.4,'sangue do coracao':3.8,'pulmao':1.5,'figado':2.4,'estomago':.8,'baco':2.6,'rim':2.0,'intestino grosso':.7,'intestino fino':.8,'bexiga':.5,'ar':0,'arteria':3.2,'veia':1.7,'dente':.3,'esofago':.6,'pancreas':1.2,'nervo':.4,'olho':.5,'vesicula':.5,'tendao':.2}
it=[]
for g,ids in G.items():
    if g=='sobra': continue
    if g in('coluna','costelas','discos','garganta'):
        for k,i in enumerate(ids): v,f=peca(i); n=N(P[i]); it.append((g+'_'+re.sub('[^a-z0-9]+','_',n),v,f,osso_de(v.mean(0)*[0 if g!='x' else 1,1,1]) if g!='garganta' else 'neck_02','cartilagem' if g in('discos','garganta') or re.search('cartilage|xiphoid',n) else 'osso'))
    else: m=malha(ids); it.append((g,np.asarray(m.vertices),np.asarray(m.faces),FIXO[g],'dente' if g.startswith('dente') else 'gengiva' if g.startswith('geng') else 'osso'))
def menos(v,f,k): 
    m=trimesh.Trimesh(v,f,process=False); m.merge_vertices(digits_vertex=5); m=m.simplify_quadric_decimation(face_count=max(60,int(len(f)*k))) if len(f)>200 else m; return np.asarray(m.vertices),np.asarray(m.faces)
if __name__=='__main__':
    cena('ossos.glb',it); MT={'figado':'figado','estomago':'estomago','baco':'baco','rim_e':'rim','rim_d':'rim','bexiga':'bexiga','vesicula':'vesicula','pancreas':'pancreas','coracao':'coracao','grosso':'intestino grosso','fino':'intestino fino','traqueia':'cartilagem','esofago':'esofago','cerebelo':'cerebro','cerebro':'cerebro','pulmao_e':'pulmao','pulmao_d':'pulmao'}
    cena('orgaos.glb',[(k,v,f,'head' if k.startswith('cereb') else osso_de(v.mean(0)*[0,1,1]),MT[k]) for k,(v,f) in OO.items()])
    vs=[]
    for s,m in(('arterial','arteria'),('venous','veia')):
        gr={}
        for p in sis(s):
            if np.subtract(p['bounds'][1],p['bounds'][0]).max()<.03 or re.search('penis|pudendal|hepatovenous',N(p)): continue
            v,f=menos(*peca(p['id']),.55); gr.setdefault(osso_de(v.mean(0)),[]).append((v,f))
        for b,l in gr.items(): n=0; F=[]; [F.append(f+sum(len(x[0]) for x in l[:i])) for i,(v,f) in enumerate(l)]; vs.append((m+'_'+b,np.vstack([v for v,_ in l]),np.vstack(F),b,m))
    cena('vasos.glb',vs); gr={}
    for p in sis('muscular')+[p for p in sis('connective') if re.search('tendon|tensor',N(p))]:
        if re.search('penis|anal|bulbo|ischiocav',N(p)): continue
        v,f=menos(*peca(p['id']),.42); gr.setdefault((osso_de(v.mean(0)),'musculo' if p['system']=='muscular' else 'tendao'),[]).append((v,f))
    cena('musculos.glb',[(m+'_'+b,np.vstack([v for v,_ in l]),np.vstack([f+sum(len(x[0]) for x in l[:i]) for i,(v,f) in enumerate(l)]),b,m) for (b,m),l in gr.items()])
    X,Y,Z=256,640,104; W=np.zeros((X,Y,Z),np.uint8); W[:V_.shape[0],:V_.shape[1],:V_.shape[2]]=V_; col=13; F=np.zeros((8*Y,col*X),np.uint8)
    for z in range(Z): r,c=divmod(z,col); F[r*Y:(r+1)*Y,c*X:(c+1)*X]=W[:,::-1,z].T
    Image.fromarray(F).save('saida/miolo_256x640x104.png',optimize=True)
    json.dump(dict(credito='BodyParts3D, (c) The Database Center for Life Science licensed under CC Attribution 4.0 International. Adaptado: agrupado, orgaos refeitos como solido, pulmao esculpido por nos.',eixos='metros, Y para cima, frente +Z, esquerda da pessoa +X',altura=1.73,volume=dict(arquivo='miolo_256x640x104.png',cubo_m=q,origem=lo.tolist(),tamanho=[X,Y,Z],ladrilhos=[col,8],linha_0='topo do corpo: dentro do ladrilho, y = (639 - linha)*cubo + origem',tecidos=T),juntas={k:[round(float(x),4) for x in v] for k,v in J.items()},cor={k:v for k,v in COR.items()},segura_por_cm=SEG,sangra=SAN,pecas=inf),open('saida/corpo.json','w'),ensure_ascii=False,indent=1)
