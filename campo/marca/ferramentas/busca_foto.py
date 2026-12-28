"""Roda no GitHub Actions. Lê fonte/BUSCA (nome|frase) e monta folhas de contato com foto CC0, domínio público ou CC BY (com crédito); lê fonte/LISTA (nome|endereço) e baixa a escolhida."""
import json,os,io,sys,time,urllib.request,urllib.parse,re
from PIL import Image,ImageDraw
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonte'); UA={'User-Agent':'crime-hediondo-jogo/1.0 (https://github.com/azndgaf/azndgaf.github.io)'}
T0=time.time()
def pega(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except Exception as e: print('  falhou',u[:110],e); time.sleep(4*(i+1))
        if time.time()-T0>600: return
def commons(q,lic_='unrestricted'):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrnamespace=6,gsrlimit=30,gsrsearch=q+' filetype:bitmap haslicense:'+lic_,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330))
    d=pega(u); o=[]
    for p in (json.loads(d).get('query',{}).get('pages',{}) if d else {}).values():
        i=p['imageinfo'][0]; m=i.get('extmetadata',{}); lic=m.get('LicenseShortName',{}).get('value','')
        if not re.search(r'CC0|public domain|^PD|^CC BY \d',lic,re.I) or i['width']<900: continue
        o.append(dict(fonte='Wikimedia Commons',titulo=p['title'],pagina=i['descriptionurl'],arquivo=i['url'],mini=i.get('thumburl',i['url']),licenca=lic,autor=re.sub('<[^>]*>','',m.get('Artist',{}).get('value',''))[:80],w=i['width'],h=i['height']))
    return o
def openverse(q):
    d=pega('https://api.openverse.org/v1/images/?'+urllib.parse.urlencode(dict(q=q,license='cc0,pdm',page_size=20,category='photograph'))); o=[]
    for r in (json.loads(d).get('results',[]) if d else []):
        if (r.get('width') or 0)<900: continue
        o.append(dict(fonte=r['source'],titulo=r['title'],pagina=r['foreign_landing_url'],arquivo=r['url'],mini=r['thumbnail'],licenca=r['license'],autor=r.get('creator'),w=r['width'],h=r['height']))
    return o
def linhas(n): p=os.path.join(F,n); return [l.strip().split('|') for l in open(p) if '|' in l] if os.path.exists(p) else []
cand=json.load(open(F+'/candidatas.json')) if os.path.exists(F+'/candidatas.json') else {}
for nome,*qs in linhas('BUSCA'):
    if len(cand.get(nome,[]))>5: continue
    o=[]; v=set()
    for q in qs:
        time.sleep(3)
        for r in commons(q)+commons(q,'attribution')+(openverse(q) if 'incategory' not in q else []):
            if r['arquivo'] not in v: v.add(r['arquivo']); o.append(r)
    S=Image.new('RGB',(1500,((min(len(o),36)+5)//6)*250),'#333'); k=0; bons=[]
    for r in o[:44]:
        time.sleep(.6); b=pega(r['mini'])
        try: i=Image.open(io.BytesIO(b)).convert('RGB')
        except Exception: continue
        i.thumbnail((246,228)); S.paste(i,((k%6)*250,(k//6)*250)); ImageDraw.Draw(S).text(((k%6)*250+4,(k//6)*250+232),f'{k} {r["w"]}x{r["h"]} {r["licenca"][:14]}',fill='white'); bons.append(r); k+=1
        if k==36: break
    if k: S.save(f'{F}/folha-{nome}.jpg',quality=80)
    cand[nome]=bons; print(nome,len(o),k); json.dump(cand,open(F+'/candidatas.json','w'),ensure_ascii=False,indent=1)
if cand: json.dump(cand,open(F+'/candidatas.json','w'),ensure_ascii=False,indent=1)
for nome,u in linhas('LISTA'):
    p=f'{F}/{nome}.jpg'
    if os.path.exists(p): continue
    b=pega(u)
    if b: i=Image.open(io.BytesIO(b)).convert('RGB'); i.thumbnail((2400,2400)); i.save(p,quality=90); print(nome,i.size)
