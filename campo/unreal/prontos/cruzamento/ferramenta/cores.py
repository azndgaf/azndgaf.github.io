# Tira do script da Rua (campo/obra/perto) a cor, a rugosidade e o metal que não foram no .glb. python3 cores.py
import re,json,os; AQ=os.path.dirname(os.path.abspath(__file__)); P=os.path.abspath(AQ+'/../../../../obra/perto'); D={}
for f in('semaforo','banca','lixeira','poste','poste_alto','orelhao','arvore'):
    s=open(f'{P}/{f}.py').read(); d={}
    for m in re.finditer(r"mat\('(\w+)',\(([^)]*)\),([\d.]+)(?:,([\d.]+))?(?:,([\d.]+))?(?:,\(([^)]*)\))?",s): c=[float(v) for v in m[2].split(',')]; d.setdefault(m[1],dict(cor=c,rugosidade=float(m[3]),metal=float(m[4] or 0),sujeira=float(m[5] or .25),cor_da_sujeira=[float(v) for v in m[6].split(',')] if m[6] else [.05,.04,.03]))
    if f=='semaforo':
        for m in re.finditer(r"led\('(\w+)',\(([^)]*)\),(\d)\)",s): c=[float(v) for v in m[2].split(',')]; n='lente_'+m[1] if m[1] in('vermelha','amarela','verde') else m[1]; d[n]=dict(cor=[round(v*.22+.004,4) for v in c],rugosidade=.16,metal=0,sujeira=0,cor_da_sujeira=[0,0,0],emissao=c)
    D[f]=d
if __name__=='__main__':
    import struct
    for f in('semaforo','banca','lixeira'): b=open(f'{AQ}/../../../exporta/rua/{f}.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; print(f,'sem cor no script:',[m['name'] for m in json.loads(b[20:20+n])['materials'] if m['name'] not in D[f]])
    json.dump(dict(leia='Cor linear. O .glb da Rua não traz cor nem rugosidade; a sujeira dele está em COLOR_1, que a Unreal não importa.',**D),open(AQ+'/../pecas/cores_da_rua.json','w'),ensure_ascii=False,indent=1); print({k:len(v) for k,v in D.items()})
