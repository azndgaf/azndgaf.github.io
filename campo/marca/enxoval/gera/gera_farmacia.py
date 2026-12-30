import colorsys
from monta import *
from farmacia import P
from artes import lum
import sinal_farmacia as SF
S='/tmp/x/farmacia/';Q='/tmp/x/sinal_farmacia/';D=os.path.abspath('../farmacia');os.makedirs(D,exist_ok=True)
RUG=dict(estrela=.30,popular=.30,diagonal=.32,pe=.42,banda=.40,retro=.46,fino=.50)
F=[Folha('caixas1',4096,6.0),Folha('frascos',4096,5.4),Folha('casa',4096,2.7),Folha('caixas2',4096,6.0),Folha('etiquetas',2048,4.8)];miudo=lambda n:n.split('-')[0] in('etiqueta','cracha','bordado');CX=[p['id'] for p in P if p['forma'] in('caixa','sache')];CX2=set(sorted(CX,key=lambda i:-[(q['med'][0]*q['med'][1]) for q in P if q['id']==i][0])[1::2]);onde={}
for p in P:
    f=(F[3] if p['id'] in CX2 else F[0]) if p['forma'] in('caixa','sache') else F[1];onde[p['id']]=f
    for a in glob.glob(S+p['id']+'__*.png'):
        if a.endswith('__base.png'): f.poe(p['id']+'/base',p['cor'][0],.5);continue
        f.poe(p['id']+'/'+os.path.basename(a)[:-4].split('__')[1],a,RUG[p['lay']] if p['forma']!='aerosol' else .28,.0)
    if f is F[1]: f.poe(p['id']+'/corpo',p.get('corpo') or p.get('liq') or p['cor'][0],.30);f.poe(p['id']+'/tampa',p.get('tampa','#ffffff'),.36);f.poe(p['id']+'/metal','#C9CDD0',.30,1.);f.poe(p['id']+'/miolo','#F7F6F2',.95)
for n,W,H,_ in SF.A: F[4 if miudo(n) else 2].poe(n,Q+n+'.png',.38 if 'etiqueta' in n or 'cartaz' in n else .45,ppm=2.0 if 'testeira' in n else None)
for n,c,r in(('petroleo','#0B4F6C',.4),('branco','#F2F3F0',.42),('coral','#F0694B',.4),('gelo','#E8F4F2',.45),('grafite','#25282B',.5)): F[2].poe('liso-'+n,c,r)
F[4].poe('liso-branco','#F2F3F0',.42)
for f in F: f.fecha(D,'T_fa')
MT={}
for k,f in enumerate(F):
    T='T_fa_'+f.nome
    for m,x in dict(papel={},plastico=dict(pbr=dict(roughnessFactor=.62)),metal=dict(pbr=dict()),liquido=dict(pbr=dict(roughnessFactor=.45)),vidro=dict(tex=None,pbr=dict(baseColorFactor=[.30,.085,.012,.86],metallicFactor=0,roughnessFactor=.06),mais=dict(alphaMode='BLEND'))).items(): MT[f'fa_{f.nome}_{m}']=dict(tex=T,**x) if 'tex' not in x else x
gl=GL(MT);reg=[];cat={}
def poe(id,nome,m,f,massa,forma,med,pre=None,ex=None):
    v,n,uv,T=m;T={f'fa_{f.nome}_{k}':t for k,t in T.items()};gl.poe('fa_'+id,v,n,uv,T);b=(v.max(0)-v.min(0))/1000;tri=sum(len(t) for t in T.values());cat[id]=b;reg.append(dict(malha='fa_'+id,id=id,nome=nome,forma=forma,medida_m=[round(float(x),4) for x in b],massa_kg=round(massa/1000,3),triangulos=tri,preco_id=pre,colisao='caixa' if forma=='caixa' else 'cilindro' if forma not in('sache','bisnaga','cartao') else 'convexo',**(ex or {})))
for p in P:
    f=onde[p['id']];R={k.split('/')[1]:r for k,r in f.pos.items() if k.startswith(p['id']+'/')};poe(p['id'],p['nome']+(' '+p['sub'].split(', ')[1] if p['nome']=='Suor' else ''),malha_de(p,R),f,p['g'],p['forma'],p['med'],p['preco'],dict(rotulo=p['sub'],conteudo=p['qtd'],frase=p['tag'],laboratorio=__import__('artes').lab(p)))
R2=F[2].pos;c=F[2]
def fim(m): v,n,uv,T=m.fim();return v,n,uv,T
# a caneta fora da caixa
r=dict(corpo=R2['liso-branco'],viva=R2['liso-coral'],preto=R2['liso-grafite']);cn=torno([('preto','papel',[(.01,0),(5,0),(6.2,1),(6.4,46)],0),('corpo','papel',[(6.4,46),(7.4,46.4),(7.6,48),(7.6,132)],0),('preto','papel',[(7.6,132),(7.2,132.4),(7.2,134)],0),('viva','papel',[(7.2,134),(7.7,134.4),(7.7,146),(7.2,147.4),(.01,147.4)],0)],r,64,frisa([3],36,.02));v,n,uv,T=cn.fim();v-=np.array([0,73.7,0]);v=v[:,[1,0,2]]*np.array([1,-1,1]);n=n[:,[1,0,2]]*np.array([1,-1,1]);poe('caneta-ziper','Zíper, a caneta',(v,n,uv,T),c,34,'caneta',None)
for n_,W,H,_ in SF.A:
    if n_=='sacola-verso': continue
    e=dict(sacola=1.2,bordado=1.0,camiseta=.6,cracha=.8,testeira=6,placa=4,etiqueta=.5,cartaz=.35)[n_.split('-')[0]];vs=R2['sacola-verso'] if n_=='sacola' else R2['liso-branco'];poe('casa-'+n_,n_.replace('-',' '),fim(placa(W,H,e,((F[4].pos if miudo(n_) else R2)[n_],F[4].pos['liso-branco'] if miudo(n_) else vs))),F[4] if miudo(n_) else c,W*H*e*.001*1.1,'cartao',None)
gl.salva(D+'/solto_farmacia.gltf')
json.dump(dict(loja='Farmácia Anchieta',id='enxoval-farmacia',versao='29/12',medida='metros, Y para cima, frente do produto para +Z, pivô no meio da peça, todas no zero',licenca='desenho e texto nossos; letras OFL em campo/marca/letras',malhas=reg),open(D+'/enxoval.json','w'),ensure_ascii=False,indent=1)
np.save('/tmp/x/cat.npy',cat,allow_pickle=True);print(len(reg),'malhas',sum(r['triangulos'] for r in reg),'triângulos')
