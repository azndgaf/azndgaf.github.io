# junta as fichas em jogo.json, CREDITOS.md e confere tudo
import json,glob,re,html,os,sys,warnings;warnings.filterwarnings('ignore')
R='/home/claude/azndgaf.github.io/campo/som/'
BSB=dict(l.split('|') for l in open('/home/claude/som/bsb.txt').read().strip().split('\n'))
FS={}
for l in open(R+'fonte/FREESOUND.txt'):
    p=[a.strip() for a in l.split('|')];t=html.unescape(html.unescape(re.sub('<title>Freesound - ','',p[1])))
    if 'zero/1.0' in p[2]:n,a=t.rsplit(' by ',1);FS[p[0]]=(n,a)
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
    r.update(licenca='CC0',autor='; '.join(dict.fromkeys(q['a'] for q in F)),pagina=F[0]['p'],etapa=r.get('etapa',ET[r['tipo']]));r['kb']=round(os.path.getsize(R+r['arquivo'])/1024);r.pop('texto',None);s.append(r)
json.dump(s,open(R+'jogo.json','w'),ensure_ascii=False,separators=(',',':'))
open(R+'jogo.json','a').write('\n')
c=['# Créditos do som','','Todas as gravações são **CC0 (domínio público)**. CC0 não exige crédito; ele fica aqui por respeito a quem gravou e para qualquer um conferir. A licença de cada som do Freesound foi lida na página dele pelo robô de download (`fonte/FREESOUND.txt`). O BigSoundBank publica o acervo em CC0. A Free Firearm Sound Library tem o texto CC0 no repositório.','','Todos os arquivos foram cortados, limpos, nivelados e, em alguns casos, somados. Feito por cálculo, sem gravação: o eco dos lugares e o zumbido no ouvido, em `som.js`.','','| Arquivo do jogo | Gravação de origem | Autor | Acervo |','|---|---|---|---|']
for r in s:
    F=[fonte(f) for f in r['fontes']];c.append(f"| `{r['arquivo'].replace('arquivos/','')}` | "+'; '.join(f"[{q['t'][:90].replace('|','/')}]({q['p']}) ({q['n']})" for q in F)+f" | {r['autor']} | "+', '.join(dict.fromkeys(q['b'] for q in F))+' |')
open(R+'CREDITOS.md','w').write('\n'.join(c)+'\n')
from collections import Counter
n=Counter(r['tipo'] for r in s);kb=Counter();[kb.update({r['etapa']:r['kb']}) for r in s];print(len(s),'sons',dict(n));print('MB por etapa',{k:round(v/1024,2) for k,v in sorted(kb.items())},'total',round(sum(kb.values())/1024,1),'| fontes usadas',len(usa))
