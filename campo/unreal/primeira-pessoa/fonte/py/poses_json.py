# escreve poses.json (o que o PC lê) a partir das poses resolvidas; confere o formato com o arquivo anterior
from mao import *; import json
P='/home/claude/campo-repo/campo/unreal/primeira-pessoa/poses.json'; d=json.load(open(P)); e=np.load('/home/claude/pov/esquerda.npz')
D=['indicador','medio','anelar','minimo']
def faz(p): return dict(angulos_base_abre_meio_ponta={k:[round(float(np.degrees(v)),1) for v in (p[11+4*i]+REP[k][0],p[12+4*i],p[13+4*i]+REP[k][1],p[14+4*i]+REP[k][2])] for i,k in enumerate(D)},polegar=np.degrees(p[6:11]).round(1).tolist(),matrizes=fk(p)[:,:3,:4].round(4).tolist())
for k in ('solta','apoio','pente','puxa'):
    n=faz(e[k]); a=d['poses']['esquerda_'+k]; print(k,'mudou no máximo',np.abs(np.array(n['matrizes'])-np.array(a['matrizes'])).max().round(3),n['angulos_base_abre_meio_ponta']['indicador'],a['angulos_base_abre_meio_ponta']['indicador']); assert set(a)==set(n),set(a); d['poses']['esquerda_'+k]=n
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':')); print(os.path.getsize(P))
