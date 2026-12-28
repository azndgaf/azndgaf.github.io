# junta as fichas em jogo.json, CREDITOS.md e confere tudo
import json,glob,re,html,os,sys,warnings;warnings.filterwarnings('ignore')
R='/home/claude/azndgaf.github.io/campo/som/'
BSB=dict(l.split('|') for l in open('/home/claude/som/bsb.txt').read().strip().split('\n'))
FS={}
for l in open(R+'fonte/FREESOUND.txt'):
    p=[a.strip() for a in l.split('|')];t=html.unescape(html.unescape(re.sub('<title>Freesound - ','',p[1])))
    if 'zero/1.0' in p[2]:n,a=t.rsplit(' by ',1);FS[p[0]]=(n,a)
for l in open(R+'fonte/FREESOUND-OGG.txt'):
    p=[a.strip() for a in l.split(' | ')]
    if p[-1]=='CC0':n,a=p[1].rsplit(' by ',1);FS.setdefault(p[0],(n,a))
import openpyxl
W={str(r[0]):str(r[5]) for r in list(openpyxl.load_workbook('/home/claude/ffsl/sheet.xlsx').active.iter_rows(values_only=True))[1:] if r[0]}
FFA='Ben Jaszczak, Brian Nelson, Kevin Heras e Matthew Nanney';FFP='https://github.com/buddingmonkey/FreeFirearmsSFXLibrary'
def fonte(f):
    a,i=f.split(':')
    if a=='BSB':return dict(b='BigSoundBank',t=BSB[i],a='Joseph Sardin',p=f'https://bigsoundbank.com/search?q={i}' if False else f'https://bigsoundbank.com/detail-{int(i):04d}.html',n=i)
    if a=='FS':return dict(b='Freesound',t=FS[i][0],a=FS[i][1],p=f'https://freesound.org/s/{i}/',n=i)
    return dict(b='Free Firearm Sound Library',t=re.sub(r'\s+',' ',W[i]),a=FFA,p=FFP,n=i)
ET={'interface':1,'passo':1,'motor':2,'pneu':2,'carro':2,'buzina':2,'batida':2,'ambiente':1,'chuva':2,'veiculo':3,'arma':3,'capsula':3,'impacto':3,'luta':3,'sirene':3,'trovao':3}
O=['motor','arma','capsula','impacto','pneu','batida','carro','buzina','luta','passo','chuva','trovao','sirene','veiculo','ambiente','interface']
L=[json.load(open(f)) for f in glob.glob('/home/claude/som/reg/*.json')];AR=['pistola','revolver','submetralhadora','fuzil-','fuzil762','calibre12','bala'];AO=['-tiro-','-longe-']
def arma(r):
    if r['tipo']!='arma':return (0,0)
    return ([i for i,a in enumerate(AR) if r['id'].startswith(a)]+[9])[0],([i for i,a in enumerate(AO) if a in r['id']]+[5])[0]
L.sort(key=lambda r:(O.index(r['tipo']),arma(r),re.sub(r'\d+',lambda m:m.group().zfill(6),r['id'])))
MESA=lambda r:10**((6 if r['id'].find('-tiro-')>0 or '-longe-' in r['id'] else -7 if r['tipo']=='ambiente' else -3 if r['tipo']=='motor' else 0)/20)
usa={};s=[]
for r in L:
    F=[fonte(f) for f in r['fontes']]
    for f,q in zip(r['fontes'],F):usa.setdefault(f,(q,[]))[1].append(r['id'])
    r['ganho']=round(r['ganho']*MESA(r),3)
    r.update(licenca='CC0',autor='; '.join(dict.fromkeys(q['a'] for q in F)),pagina=F[0]['p'],etapa=r.get('etapa',ET[r['tipo']]));r.update(laco=[r['ini'],r['fim']]) if r['loop'] else 0;r['kb']=round(os.path.getsize(R+r['arquivo'])/1024);r.pop('texto',None);s.append(r)
LD=json.load(open(R+'juiz/laudo-arquivos.json'))
for r in s:
    q=LD.get(r.get('evento') or r['id'])
    if q:r['cego']=q['nota'];r['cego_passa']=q['passa'];r.update(cego_cravado=q['cravado']) if 'cravado' in q else 0
print('teste cego:',sum(q['passa'] for q in LD.values()),'de',len(LD))
json.dump(s,open(R+'jogo.json','w'),ensure_ascii=False,separators=(',',':'))
open(R+'jogo.json','a').write('\n')
c=['# Créditos do som','','Todas as gravações são **CC0 (domínio público)**. CC0 não exige crédito; ele fica aqui por respeito a quem gravou e para qualquer um conferir. A licença de cada som do Freesound foi lida na página dele pelo robô de download (`fonte/FREESOUND.txt`). O BigSoundBank publica o acervo em CC0. A Free Firearm Sound Library tem o texto CC0 no repositório.','','Todos os arquivos foram cortados, limpos, nivelados e, em alguns casos, somados. Feito por cálculo, sem gravação: o eco dos lugares e o zumbido no ouvido, em `som.js`.','','| Arquivo do jogo | Gravação de origem | Autor | Acervo |','|---|---|---|---|']
for r in s:
    F=[fonte(f) for f in r['fontes']];c.append(f"| `{r['arquivo'].replace('arquivos/','')}` | "+'; '.join(f"[{q['t'][:90].replace('|','/')}]({q['p']}) ({q['n']})" for q in F)+f" | {r['autor']} | "+', '.join(dict.fromkeys(q['b'] for q in F))+' |')
for k,b in json.load(open(R+'bancos.json')).items():
    if 'arquivo' in b:
        F=[fonte(f) for f in b['fontes']];c.append(f"| `motor/banco-{k}.flac` | "+'; '.join(f"[{q['t'][:90]}]({q['p']}) ({q['n']})" for q in F)+' | '+'; '.join(dict.fromkeys(q['a'] for q in F))+' | '+', '.join(dict.fromkeys(q['b'] for q in F))+' |')
open(R+'CREDITOS.md','w').write('\n'.join(c)+'\n')
from collections import Counter
n=Counter(r['tipo'] for r in s);kb=Counter();[kb.update({r['etapa']:r['kb']}) for r in s];print(len(s),'sons',dict(n));print('MB por etapa',{k:round(v/1024,2) for k,v in sorted(kb.items())},'total',round(sum(kb.values())/1024,1),'| fontes usadas',len(usa))

# qual motor e qual buzina cada carro do catálogo usa
C=json.load(open(R+'../carros/catalogo/carros.json'));C=C if isinstance(C,list) else C['carros'];o={}
B=['popular','hatch','sedan','antiga','van']
for i,c in enumerate(C):
    m=c['motor'];a=c['ano'];cc=float((re.findall(r'\d\.\d+',m) or ['0'])[0]);seis='6 cil' in m;di='diesel' in m;h=sum(map(ord,c['id']));obs=[]
    if 'elétrico' in m:t='eletrico'
    elif seis:t='seis'
    elif di:t='diesel'
    elif '3 cil' in m or 'turbo' in m:t='turbo'
    elif 'boxer' in m:t='gasto';obs.append('falta gravação de motor boxer a ar; este é provisório')
    elif cc>=1.5 and a<2000:t='gasto'
    else:t='popular'
    if 'híbrido' in m:obs.append('abaixo de 40 km/h, motor desligado: tocar só pneu e o eletrico baixo')
    af=1-(cc-1.)*.05 if t in('popular','gasto') else 1-(cc-2.6)*.04 if t in('diesel','seis') else 1;ab=(9000 if a<2000 else 6500 if a<2015 else 4200)+h%7*350
    bz='antiga' if a<1996 else 'van' if c.get('tipo') in(6,8) else B[h%3];o[c['id']]=dict(motor=t,afina=round(af+(h%9-4)*.004,3),abafa=ab,vol=round((1.15 if t=='gasto' else 1.) if a<2005 else .85,2),buzina=bz,buzina_tom=round(.9+(h*37%41)/200,3),seta='popular' if a<2016 else 'moderna',partida={'gasto':'partida-gasto','diesel':'partida-diesel','eletrico':None}.get(t,'partida-popular'))
    if obs:o[c['id']]['nota']='; '.join(obs)
json.dump(o,open(R+'carros-som.json','w'),ensure_ascii=False,indent=0);print(len(o),'carros',Counter(v['motor'] for v in o.values()),'tons de buzina distintos',len({(v['buzina'],v['buzina_tom']) for v in o.values()}))
