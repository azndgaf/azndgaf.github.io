# Robô das cartas e tatuagens: acha e baixa gravura em domínio público, sempre com a ficha do acervo ao lado.
# BUSCA: acervo|palavras  -> folha de miniaturas em busca/  ;  LISTA: nome|acervo|número|endereço da imagem -> obra inteira
import json,os,re,sys,time,io,urllib.parse,urllib.request
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
P=os.path.dirname(os.path.abspath(__file__));UA={'User-Agent':'CrimeHediondoFontes/1.0 (https://github.com/azndgaf/azndgaf.github.io)'}
def pega(u,js=True):
    for k in range(2):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=18).read();return json.loads(d) if js else d
        except Exception as e: err=e;time.sleep(1+2*k)
    print('falhou',u,err);return None
Q=urllib.parse.quote
def met(q,n=24):
    r=pega('https://collectionapi.metmuseum.org/public/collection/v1/search?hasImages=true&q='+Q(q)) or {};o=[]
    for i in (r.get('objectIDs') or [])[:n]:
        x=pega(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}');time.sleep(.1)
        if x and x.get('isPublicDomain') and x.get('primaryImage'): o.append(dict(acervo='met',id=str(i),titulo=x['title'],autor=x['artistDisplayName']+' '+x['artistDisplayBio'],data=x['objectDate'],direito='Met Open Access CC0 (isPublicDomain)',ficha=x['objectURL'],mini=x['primaryImageSmall'],imagem=x['primaryImage']))
    return o
def loc(q,n=40):
    r=pega(f'https://www.loc.gov/pictures/search/?q={Q(q)}&fo=json&c={n}') or pega(f'https://www.loc.gov/photos/?q={Q(q)}&fo=json&c={n}') or {};o=[]
    for x in r.get('results',[]):
        im=x.get('image') or x.get('image_url') or {};
        if isinstance(im,list): mi=im[0] if im else '';fu=im[-1] if im else ''
        else: mi=im.get('thumb') or '';fu=im.get('full') or mi
        if not fu: continue
        f=lambda u:'https:'+u if u.startswith('//') else u
        lk=x.get('links') or {};o.append(dict(acervo='loc',id=str(x.get('pk') or x.get('id')),titulo=x.get('title',''),autor=str(x.get('creator') or x.get('contributor') or ''),data=str(x.get('created_published_date') or x.get('date') or ''),direito='conferir na ficha',ficha=lk.get('item') or x.get('url') or '',mini=f(mi or fu),imagem=f(fu)))
    return o
def rijks(q,n=24):
    o=[];vis=set()
    for campo in('title','description'):
        r=pega(f'https://data.rijksmuseum.nl/search/collection?{campo}={Q(q)}&imageAvailable=true') or {}
        for it in r.get('orderedItems',[])[:n]:
            if it['id'] in vis: continue
            vis.add(it['id']);x=pega(it['id'].replace('https://id.rijksmuseum.nl/','https://data.rijksmuseum.nl/')+'?_profile=la') or pega(it['id'])
            if not x: continue
            t=json.dumps(x,ensure_ascii=False);nm=[a.get('content') for a in x.get('identified_by',[]) if a.get('type')=='Name'];nu=[a.get('content') for a in x.get('identified_by',[]) if a.get('type')=='Identifier'];pr=x.get('produced_by') or {};da=((pr.get('timespan') or {}).get('identified_by') or [{}])[0].get('content','')
            au='; '.join(a.get('content','') for a in pr.get('referred_to_by',[]))[:160];img=''
            for sh in x.get('shows',[]):
                v=pega(sh['id'])or{}
                for dg in v.get('digitally_shown_by',[]):
                    d=pega(dg['id'])or{}
                    for ap in d.get('access_point',[]): img=ap['id']
                    t+=json.dumps(v)+json.dumps(d)
            if img: o.append(dict(acervo='rijks',id=(nu or [''])[0],titulo=str((nm or [''])[0]),autor=au,data=str(da),direito='; '.join(sorted(set(re.findall(r'https?://creativecommons\.org/[^"]+',t)))),ficha=it['id'],mini=img.replace('/full/max/','/full/500,/'),imagem=img))
    return o
def com(q,n=30):
    r=pega('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=%d&gsrsearch=%s&prop=imageinfo&iiprop=url|extmetadata|size&iiurlwidth=500'%(n,Q(q))) or {};o=[]
    for x in (r.get('query',{}).get('pages') or {}).values():
        i=x['imageinfo'][0];e={k:re.sub('<[^>]+>','',str(v.get('value',''))).strip()[:200] for k,v in i.get('extmetadata',{}).items()};l=e.get('LicenseShortName','')
        if not re.search('public domain|cc0',l,re.I) or not i.get('thumburl'): continue
        o.append(dict(acervo='com',id=x['title'],titulo=e.get('ObjectName',''),autor=e.get('Artist',''),data=e.get('DateTimeOriginal',''),direito=l,ficha=i['descriptionurl'],mini=i['thumburl'],imagem=i['url'],tam=[i['width'],i['height']]))
    return o
def wel(q,n=60):
    r=pega('https://api.wellcomecollection.org/catalogue/v2/images?pageSize=%d&locations.license=pdm,cc-0&include=source.contributors&query=%s'%(n,Q(q))) or {};o=[]
    for x in r.get('results',[]):
        b=x['thumbnail']['url'].replace('/info.json','');s=x['source'];o.append(dict(acervo='wel',id=x['id'],titulo=s.get('title',''),autor='; '.join(c['agent']['label'] for c in s.get('contributors',[])),data='',direito=x['thumbnail']['license']['label'],ficha='https://wellcomecollection.org/works/'+s['id'],mini=b+'/full/500,/0/default.jpg',imagem=b+'/full/full/0/default.jpg'))
    return o
def cle(q,n=40):
    r=pega('https://openaccess-api.clevelandart.org/api/artworks/?cc0=1&has_image=1&limit=%d&q=%s'%(n,Q(q))) or {};return [dict(acervo='cle',id=x['accession_number'],titulo=x['title'],autor='; '.join(c['description'] for c in x.get('creators',[])),data=x.get('creation_date',''),direito=x.get('share_license_status',''),ficha=x['url'],mini=x['images']['web']['url'],imagem=(x['images'].get('full') or x['images']['print'])['url'] if 0 else x['images'].get('print',x['images']['web'])['url']) for x in r.get('data',[]) if x.get('images') and x['images'].get('web')]
def folha(nome,o):
    C,T=6,330;W=C*T;L=(len(o)+C-1)//C;f=Image.new('RGB',(W,max(1,L)*(T+34)),'white');d=ImageDraw.Draw(f)
    for k,x in enumerate(o):
        b=pega(x['mini'],False);X,Y=(k%C)*T,(k//C)*(T+34)
        try: i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((T-8,T-8));f.paste(i,(X+4,Y+4))
        except Exception as e: print('mini',x['mini'],e)
        d.text((X+4,Y+T),f"{k} {x['acervo']} {x['id'][-40:]}\n{x['data'][:20]} {x['titulo'][:38]}".encode('latin1','replace').decode('latin1'),fill='black')
    f.save(f'{P}/busca/{nome}.jpg',quality=82)
os.makedirs(P+'/busca',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor
def um(l):
    if '|' not in l: return
    a,q=l.strip().split('|',1);n=a+'-'+re.sub(r'\W+','-',q)
    if os.path.exists(f'{P}/busca/{n}.json'): return
    try:
        o=dict(met=met,loc=loc,rijks=rijks,com=com,wel=wel,cle=cle)[a](q);print(n,len(o),flush=True)
        if o: json.dump(o,open(f'{P}/busca/{n}.json','w'),ensure_ascii=False,indent=0);folha(n,o)
    except Exception as e: print(l,repr(e),flush=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(um,open(P+'/BUSCA')))
if os.path.exists(P+'/LISTA'):
    for l in open(P+'/LISTA'):
        if l.count('|')<2 or l[0]=='#': continue
        n,ac,u=l.strip().split('|',2);s=f'{P}/{n}.jpg'
        if os.path.exists(s): continue
        b=pega(u,False)
        if b:
            i=Image.open(io.BytesIO(b)).convert('RGB');print(n,i.size)
            if max(i.size)>6000: i.thumbnail((6000,6000),Image.LANCZOS)
            i.save(s,quality=93)
