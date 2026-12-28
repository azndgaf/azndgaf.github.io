# entrega.py <id> : GLB em 5 níveis + ficha <id>.json com pivôs, rodas e olho do motorista (contrato do dev)
import sys,json,subprocess,os,numpy as np
from projeto import projeta,CAT
import glb
id_=sys.argv[1]; D=np.load(f'/tmp/{id_}.npz'); c=projeta(id_); q=CAT[id_]; os.makedirs('saida',exist_ok=True)
p=D['p'].astype(str); v,f=D['v'],D['f']; cx=lambda a:[round(float(a[1]),4),round(float(a[2]),4),round(float(a[0]),4)]      # ateliê -> glTF
B={k:(v[f[p==k]].reshape(-1,3).min(0),v[f[p==k]].reshape(-1,3).max(0)) for k in sorted(set(p))}
pv={}
for s,y in (('e',1),('d',-1)):
    for k in ('f','t'):
        a=f'porta_{k}_{s}'; 
        if a in B: lo,hi=B[a]; pv[a]=cx([hi[0]-.035,y*(max(abs(lo[1]),abs(hi[1]))-.075),.60])
        pv[f'roda_{k}_{s}']=cx([c['ed'] if k=='f' else c['et'],y*c.get('bit_'+k,c['bit']),c['rz']])
    pv[f'retrovisor_{s}']=cx([B[f'retrovisor_{s}'][1][0]-.03,y*min(abs(B[f'retrovisor_{s}'][0][1]),abs(B[f'retrovisor_{s}'][1][1])),B[f'retrovisor_{s}'][0][2]+.04])
lo,hi=B['capo_e']; pv['capo']=cx([lo[0]+.02,0,hi[2]-.02]); lo,hi=B['tampa_e']; pv['tampa']=cx([hi[0]-.02,0,hi[2]-.015]); lo,hi=B['parachoque_f_e']; pv['parachoque_f']=cx([lo[0],0,(lo[2]+hi[2])/2]); lo,hi=B['parachoque_t_e']; pv['parachoque_t']=cx([hi[0],0,(lo[2]+hi[2])/2])
g=c['painel']; inc=np.radians(24); vo=np.array([g['x']-.205,g['yv'],g['z']-.030]); pv['volante']=cx(vo)
W=float(max(abs(B['carroceria_e'][1][1]),abs(B['porta_f_e'][1][1])))*2; alt=float(max(B['teto_e'][1][2]-.0,0)); alt=float(v[f[np.isin(p,['teto_e'])]].reshape(-1,3)[:,2].min()) if False else round(q['medidas_mm']['altura']/1000,3)
ficha=dict(id=id_,nome=q['nome'],montadora=q['montadora'],tipo=q.get('tipo',0),len=round(c['nariz_x']-c['tras_x'],3),larg=round(W,3),alt=alt,entre_eixos=round(c['ed']-c['et'],3),centro_z=round((c['nariz_x']+c['tras_x'])/2,4),
 rodas={k:dict(centro=pv[k],raio=round(c['rz'],4),largura=c['roda']['larg'],aro=round(c['roda']['aro'],4)) for k in pv if k.startswith('roda')},pivos=pv,eixo_volante=[0,round(float(np.sin(inc)),4),round(float(-np.cos(inc)),4)],
 olho=cx([c['xbanco']+.055,g['yv'],c['piso_int']+.235+.715]),cores=q['cores'],eixos='+Y cima, +Z frente, +X esquerda; metros; origem no chão, meio dos eixos',quina_do_meio='metades _e e _d têm os vértices de y=0 na mesma posição')
if os.path.exists(f'/tmp/{id_}-malas.json'):
    m=json.load(open(f'/tmp/{id_}-malas.json')); m['encaixe_bolsa']=[cx(a) for a in m['encaixe_bolsa']]; m['encaixe_arma']=[cx(a) for a in m['encaixe_arma']]; m.pop('x'); ficha['malas']=m; 
    if 'tampao_e' in B: lo,hi=B['tampao_e']; ficha['pivos']['tampao']=cx([hi[0],0,hi[2]])
    lo2,hi2=B['placa_t']; ficha['sobe_com_a_tampa']=(['tampa','vidro_t','emblema_t','tampao'] if 'tampao_e' in B else ['tampa','emblema_t'])+(['placa_t'] if (lo2[2]+hi2[2])/2>m['boca']['soleira'] else []); ficha['abre']=dict(tampa=78,tampao=52) if 'tampao_e' in B else dict(tampa=72); ficha['obs_malas']='tampa gira no eixo X do carro até 78 graus; o tampão gira junto até 52, preso pelos cordões; arma deitada ao longo de X (largura do carro)'
# níveis: some o que não se vê
some={0:(),1:('letras','malas','tampao'),2:('malas','tampao','emblema_f','emblema_t','placa_f','placa_t','motor','radiador','bateria','cofre','escapamento','quadro','centro','limpador','console','teto_int'),3:('malas','tampao','emblema_f','emblema_t','placa_f','placa_t','motor','radiador','bateria','cofre','escapamento','quadro','centro','limpador','console','teto_int','banco_f','banco_t','volante','painel','chassi','churrasqueira')}; some[4]=some[3]+('retrovisor','grade')
alvo=[118000,39000,11800,3900,880]; base=[p,D]; tot={}
for i in range(5):
    pr=np.array([a.rsplit('_',1)[0] if a.endswith(('_e','_d')) else a for a in p]); ok=~np.isin(pr,some[i]); dd={k:D[k] for k in D.files}; dd['f']=D['f'][ok]; dd['m']=D['m'][ok]; dd['p']=p[ok]; a=f'/tmp/{id_}-c{i}.glb'; n=glb.salva(a,dd); r=subprocess.run(['node','nivel.mjs',a,f'saida/{id_}-l{i}.glb',str(alvo[i]),str(i)],capture_output=True,text=True); l=[x for x in r.stdout.splitlines() if x.startswith('NIVEL')]; print(i,n,l or r.stderr[-300:]); tot[f'l{i}']=int(l[0].split()[1]) if l else 0
ficha['triangulos']=tot; json.dump(ficha,open(f'saida/{id_}.json','w'),ensure_ascii=False,indent=1); print(json.dumps(ficha,ensure_ascii=False)[:900])
