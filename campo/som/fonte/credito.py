# Motor e bicicleta: gravações CC0 ou só crédito (CC BY). 1) CONSULTA-COMMONS: buscas no Wikimedia Commons, resultado em COMMONS-ACHADOS.txt. 2) LISTA-CREDITO: "fs ID" (Freesound), "cm Título do arquivo" (Commons) ou "bsb N". Tudo anotado em CREDITO.txt.
import re,os,time,html,json,subprocess,urllib.request as U,urllib.parse as P
D=os.path.dirname(os.path.abspath(__file__));A={'User-Agent':'Cr1meHed1ondo-som/1.0 (https://github.com/azndgaf/azndgaf.github.io; gravacoes livres para jogo)'};os.makedirs(D+'/credito',exist_ok=True)
def pega(u,t=60,a=A):return U.urlopen(U.Request(u,headers=a),timeout=t).read()
def api(**q):return json.loads(pega('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(q,action='query',format='json',maxlag=5))))
def info(p):
    i=p['imageinfo'][0];m=i.get('extmetadata',{});v=lambda k:re.sub('<[^>]+>','',html.unescape(m.get(k,{}).get('value',''))).strip().replace('\n',' ');return dict(t=p['title'],u=i['url'],pg=i.get('descriptionurl'),d=round(float(i.get('duration') or 0),1),l=v('LicenseShortName'),a=v('Artist')[:80],s=v('ImageDescription')[:160])
def livre(l):l=l.lower();return l.startswith(('cc0','public domain','cc by ','cc-by ','cc by-')) and not any(k in l for k in('nc','nd','sa'))
f=D+'/CONSULTA-COMMONS'
if os.path.exists(f):
    V={}
    for q in open(f).read().splitlines():
        if not q.strip():continue
        try:
            c={}
            while True:
                r=api(generator='search',gsrsearch='filetype:audio '+q,gsrnamespace=6,gsrlimit=50,prop='imageinfo',iiprop='url|extmetadata|size|dimensions',**c)
                for p in r.get('query',{}).get('pages',{}).values():
                    if 'imageinfo' in p:V[p['title']]=info(p)
                if 'continue' not in r or len(V)>900:break
                c=r['continue'];time.sleep(.6)
        except Exception as e:print('FALHOU',q,e)
    open(D+'/COMMONS-ACHADOS.txt','w').writelines(f"{x['d']} | {x['l']} | {x['t'][5:]} | {x['a']} | {x['s']}\n" for x in sorted(V.values(),key=lambda x:x['t']));print(len(V),'achados')
C=D+'/CREDITO.txt';J=dict((l.split(' | ')[0],l) for l in open(C)) if os.path.exists(C) else {}
# as paginas do Freesound chegam tres por vez: uma por uma o robo estourava o tempo
from concurrent.futures import ThreadPoolExecutor
def pagina(i):
    for _ in range(4):
        try:return i,pega(f'https://freesound.org/s/{i}/',25,{'User-Agent':'Mozilla/5.0'})
        except Exception as e:time.sleep(2)
    return i,None
PG={}
if os.path.exists(D+'/LISTA-CREDITO'):
    with ThreadPoolExecutor(3) as ex:PG=dict(ex.map(pagina,[l[3:] for l in open(D+'/LISTA-CREDITO').read().splitlines() if l.startswith('fs ') and l not in J][:24]))
for l in (open(D+'/LISTA-CREDITO').read().splitlines() if os.path.exists(D+'/LISTA-CREDITO') else []):
    if not l.strip() or l in J:continue
    k,i=l.split(' ',1)
    try:
        if k=='fs':
            if not PG.get(i):print('sem pagina',l,flush=True);continue
            h=PG[i].decode('utf8','ignore');t=html.unescape(re.search(r'<title>Freesound - ([^<]*)',h).group(1)).strip();lic=set(re.findall(r'creativecommons\.org/([a-z]+/[a-z0-9-]+)',h));ok=lic<= {'publicdomain/zero','licenses/by'} and lic
            if not ok:J[l]=f'{l} | {t} | NAO {sorted(lic)}\n';print('fora',t,lic);continue
            if os.path.exists(f'{D}/credito/fs{i}.ogg'):J[l]=f"{l} | {t} | {'CC0' if lic=={'publicdomain/zero'} else 'CC BY'} | https://freesound.org/s/{i}/\n";open(C,'w').writelines(J[k] for k in sorted(J));continue
            m=re.search(r'https://cdn\.freesound\.org/previews/[0-9]+/'+i+r'_[0-9]+-(?:lq|hq)\.(?:mp3|ogg)',h);b=pega(re.sub(r'-(lq|hq)\.(mp3|ogg)$','-hq.ogg',m.group(0)),180);assert b[:4]==b'OggS' and len(b)<30e6;open(f'{D}/credito/fs{i}.ogg','wb').write(b);J[l]=f"{l} | {t} | {'CC0' if lic=={'publicdomain/zero'} else 'CC BY'} | https://freesound.org/s/{i}/\n"
        elif k=='cm':
            r=api(titles='File:'+i,prop='imageinfo',iiprop='url|extmetadata|size|dimensions');x=info(list(r['query']['pages'].values())[0])
            if not livre(x['l']):J[l]=f"{l} | {x['l']} | NAO\n";continue
            b=pega(x['u'],300);assert len(b)<45e6,len(b);n=re.sub(r'[^A-Za-z0-9]+','-',i.rsplit('.',1)[0])[:70].strip('-');open(f"{D}/credito/cm-{n}.{i.rsplit('.',1)[1]}",'wb').write(b);J[l]=f"{l} | {x['a']} | {x['l']} | {x['pg']}\n"
        elif k=='bsb':
            b=None
            for u in[f'UPLOAD/{d}/{n}.{e}' for e in('wav','flac','mp3') for d in(e,'bwf-en','bwf-fr') for n in(i.zfill(4),i)]:
                try:b=pega('https://bigsoundbank.com/'+u,40,{'User-Agent':'Mozilla/5.0'});assert b[:4] in(b'RIFF',b'fLaC') or b[:3]==b'ID3' or b[:2] in(b'\xff\xfb',b'\xff\xf3');break
                except Exception:b=None
            assert b;open('/tmp/x','wb').write(b);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/x','-t','90',f'{D}/credito/bsb{i}.flac'],check=True);J[l]=f'{l} | Joseph Sardin, BigSoundBank | CC0 | https://bigsoundbank.com/detail-{i.zfill(4)}.html\n'
        print('ok',l)
    except Exception as e:print('FALHOU',l,e)
    open(C,'w').writelines(J[k] for k in sorted(J))  # salva a cada item: o tempo do robo pode acabar
    time.sleep(.3)
open(C,'w').writelines(J[k] for k in sorted(J))
# de onde veio cada um do Commons: título do vídeo original e revisão da licença
FC=[]
for k in () if os.path.exists(D+'/COMMONS-FICHAS.txt') else ('Fiat Panda with','Renault Twingo (2002)','Seat Toledo','Mazda 2 ','Lada 2101','Suzuki Swift -'):
    for l in open(D+'/LISTA-CREDITO').read().splitlines():
        if l.startswith('cm '+k):
            try:r=api(titles='File:'+l[3:],prop='revisions|categories',rvprop='content',rvslots='main',cllimit=50);g=list(r['query']['pages'].values())[0];FC.append(l[3:]+'\n'+g['revisions'][0]['slots']['main']['*'][:1800]+'\n'+'; '.join(c['title'] for c in g.get('categories',[]))+'\n\n')
            except Exception as e:FC.append(l+' FALHOU '+str(e)+'\n')
            time.sleep(1)
if FC:open(D+'/COMMONS-FICHAS.txt','w').writelines(FC)
