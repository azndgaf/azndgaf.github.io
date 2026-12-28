"""Exporta modelo próprio (moto, ônibus, micro) em cinco níveis, com a ficha. Uso, de dentro de campo/carros, depois do faz_proprio: python3 catalogo/entrega_propria.py ID"""
import os,sys,json,subprocess,numpy as np
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[os.path.join(A,'catalogo'),A]
import glb
cx=lambda a:[round(float(a[1]),4),round(float(a[2]),4),round(float(a[0]),4)]          # ateliê (frente, esquerda, cima) -> glTF (+X esquerda, +Y cima, +Z frente)
def niveis(id_,D,alvo,some,saida='saida'):
    os.makedirs(saida,exist_ok=True); p=D['p'].astype(str); pr=np.array([a.rsplit('_',1)[0] if a.endswith(('_e','_d')) else a for a in p]); tot={}
    for i in range(5):
        D=np.load(f'/tmp/{id_}-longe{i}.npz') if i>1 and os.path.exists(f'/tmp/{id_}-longe{i}.npz') else D; p=D['p'].astype(str); pr=np.array([a.rsplit('_',1)[0] if a.endswith(('_e','_d')) else a for a in p])
        ok=~(np.isin(pr,some[i])|np.isin(p,some[i])); d={k:D[k] for k in D.files}; d['f']=D['f'][ok]; d['m']=D['m'][ok]; d['p']=p[ok]; a=f'/tmp/{id_}-c{i}.glb'; n=glb.salva(a,d); alvo_=alvo[i] if i<2 or not os.path.exists(f'/tmp/{id_}-longe{i}.npz') else n+9; r=subprocess.run(['node','nivel.mjs',a,f'{saida}/{id_}-l{i}.glb',str(alvo_),'0' if alvo_>n else str(i)],capture_output=True,text=True); l=[x for x in r.stdout.splitlines() if x.startswith('NIVEL')]; print(i,n,l or r.stderr[-400:]); tot[f'l{i}']=int(l[0].split()[1]) if l else 0
    return tot
EIX='+Y cima, +Z frente, +X esquerda; metros; origem no chão, meio dos eixos'
def moto_():
    D=np.load('/tmp/street160.npz'); f=json.load(open('/tmp/street160-ficha.json')); q=next(x for x in json.load(open(os.path.join(A,'catalogo','extras.json'))) if x['id']=='street160'); L,R=f['entre_eixos'],f['raio']
    s1=('manete','pedais'); s2=s1+('cavalete','mesa','corrente','capa_corrente','painel'); s3=s2+('pisca_f','pisca_t','pedaleira')
    t=niveis('street160',D,[90000,30000,9000,2800,700],[(),(),s1,s2,s3]); v=D['v']
    fi=dict(id='street160',nome=q['nome'],tipo=4,len=round(float(np.ptp(v[:,0])),3),larg=.747,alt=1.094,entre_eixos=L,centro_z=round(float(v[:,0].max()+v[:,0].min())/2,4),
      rodas=dict(roda_f=dict(centro=[0,R,L/2],raio=R,largura=.080,aro=.2286),roda_t=dict(centro=[0,R,-L/2],raio=R,largura=.100,aro=.2286)),
      guidao=dict(pivo=cx(f['cabeca']),eixo=cx(f['eixo_guidao']),graus=42,giram=f['frente'],recolhem=['roda_f','bainha','paralama_f'],curso=.120,obs='todas as peças da lista giram juntas; `recolhem` sobe ao longo do eixo quando o garfo trabalha'),
      balanca=dict(pivo=cx(f['balanca']),eixo=[1,0,0],giram=f['tras'],curso=.106),cavalete=dict(pivo=cx(f['cavalete']),eixo=[1,0,0],graus=75,obs='desenhado recolhido'),
      piloto=dict(assento=cx(f['assento']),maos=[cx(a) for a in f['maos']],pes=[cx(a) for a in f['pes']]),garupa=dict(assento=cx(f['garupa']),pes=[cx(a) for a in f['pes_garupa']]),bau=dict(arquivo='bau-entrega',base=cx(f['bau'])),
      pivos=dict(roda_f=[0,R,L/2],roda_t=[0,R,-L/2]),cores=[dict(nome='Vermelho feira',hex='#8E1B1B'),dict(nome='Preto breu',hex='#121316'),dict(nome='Cinza silo',hex='#6E7376'),dict(nome='Azul placa de rua',hex='#24488A'),dict(nome='Branco chapado',hex='#E8E6DE')],eixos=EIX,triangulos=t)
    json.dump(fi,open('saida/street160.json','w'),ensure_ascii=False,indent=1); B=np.load('/tmp/bau-entrega.npz'); t=niveis('bau-entrega',B,[4000,1500,500,150,40],[()]*5); json.dump(dict(id='bau-entrega',lado=.44,obs='origem no meio da base; encaixa em street160.bau.base',eixos=EIX,triangulos=t),open('saida/bau-entrega.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    if sys.argv[1]=='street160': moto_()
    else:
        import onibus; onibus.entrega(sys.argv[1],niveis,cx,EIX)
