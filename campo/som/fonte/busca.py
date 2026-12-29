# Baixa a prévia OGG de cada id do Freesound em LISTA-OGG. Só guarda se a página do som disser CC0. Anota tudo em FREESOUND-OGG.txt.
import re,os,time,html,urllib.request as U
D=os.path.dirname(os.path.abspath(__file__));A={'User-Agent':'Mozilla/5.0'}
def pega(u,t=60):return U.urlopen(U.Request(u,headers=A),timeout=t).read()
P=D+'/FREESOUND-OGG.txt';J=dict((l.split(' | ')[0],l) for l in open(P)) if os.path.exists(P) else {}
for i in reversed(open(D+'/LISTA-OGG').read().split()):  # os pedidos mais novos primeiro
    f=f'{D}/fs{i}.ogg'
    if os.path.exists(f) or 'NAO' in J.get(i,''):continue
    try:
        h=pega(f'https://freesound.org/s/{i}/').decode('utf8','ignore');t=html.unescape(re.search(r'<title>Freesound - ([^<]*)',h).group(1)).strip();lic=re.findall(r'creativecommons\.org/([a-z]+/[a-z0-9-]+)',h);cc0='publicdomain/zero' in lic and not any(l.startswith('licenses/') for l in lic)
        m=re.search(r'https://cdn\.freesound\.org/previews/[0-9]+/'+i+r'_[0-9]+-(?:lq|hq)\.(?:mp3|ogg)',h)
        if not cc0 or not m:J[i]=f'{i} | {t} | NAO: licença {sorted(set(lic))}\n';print('fora',i,t,lic);time.sleep(1);continue
        b=pega(re.sub(r'-(lq|hq)\.(mp3|ogg)$','-hq.ogg',m.group(0)),180);assert b[:4]==b'OggS' and len(b)<16e6,len(b);open(f,'wb').write(b);J[i]=f'{i} | {t} | CC0\n';print('ok',i,t,len(b))
    except Exception as e:print('FALHOU',i,e)
    time.sleep(1)
open(P,'w').writelines(J[k] for k in sorted(J,key=int))
# BigSoundBank: o acervo inteiro é CC0 (bigsoundbank.com/licenses.html). Guarda até 60 s em FLAC, como os do sons.yml
import subprocess,tempfile
FB=open(D+'/BSB-FALHOU.txt').read().split() if os.path.exists(D+'/BSB-FALHOU.txt') else []
for i in (open(D+'/LISTA-BSB').read().split() if os.path.exists(D+'/LISTA-BSB') else []):
    f=f'{D}/{i}.flac'
    if os.path.exists(f) or i in FB:continue
    for e in('wav','flac','mp3'):
        ok=False
        for d in(f'UPLOAD/{e}','UPLOAD/bwf-en','UPLOAD/bwf-fr'):
            for n in(i.zfill(4),i):
                try:
                    b=pega(f'https://bigsoundbank.com/{d}/{n}.{e}',40);assert len(b)>8000
                    with tempfile.NamedTemporaryFile(suffix='.'+e) as t:t.write(b);t.flush();subprocess.run(['ffmpeg','-v','error','-y','-i',t.name,'-t','60',f],check=True)
                    ok=True;print('ok BSB',i,len(b));break
                except Exception as x:pass
            if ok:break
        if ok:break
    else:print('FALHOU BSB',i);open(D+'/BSB-FALHOU.txt','a').write(i+'\n')
    time.sleep(.6)
