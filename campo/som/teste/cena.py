import sys,base64,numpy as np,json,threading,http.server,os,subprocess
sys.path.insert(0,'/home/claude')
from mede import *
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        p=p.split('?')[0]
        return '/home/claude/azndgaf.github.io/campo'+p if p.split('/')[1] in ('som','sistemas','carros','paulista.json','cidade') else '/home/claude/bancada'+p
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);PT=sv.server_port;threading.Thread(target=sv.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
def roda(L):
    R={}
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.on('console',lambda m:print('C',m.text[:300]));g.on('pageerror',lambda e:print('E',str(e)[:400]));g.goto(f'http://127.0.0.1:{PT}/cena.html');g.wait_for_function('window.ok')
        for n,s in L:
            r=g.evaluate(f"cena({s},'{n}')");x=np.stack([np.frombuffer(base64.b64decode(a),np.float32) for a in r.pop('o')],1).astype(float);np.save(f'/home/claude/bancada/c_{n}',x);R[n]=(x,r)
        b.close()
    return R
st=lambda x,a,b:round(lufs(x[int(a*48000):int(b*48000)],48000),1)
if __name__=='__main__':
    R=roda([('ambiente',6),('tiro-pistola-avenida',6),('tiro-fuzil-rua',6),('tiro-calibre12-tunel',6),('longe',5),('motor-popular',7),('passa',6),('parede',4),('cabine',4),('fala',6),('carga60',5)])
    for n,(x,r) in R.items():print(n,'pico %.1f dBFS'%(20*np.log10(np.abs(x).max()+1e-9)),'LUFS',round(lufs(x,48000),1),{k:(round(v,2) if isinstance(v,float) else v) for k,v in r.items()})
    x=R['tiro-pistola-avenida'][0];print('rua antes',st(x,.5,1.4),'tiro',st(x,1.5,1.9),'cauda',[st(x,1.9+i*.4,2.3+i*.4) for i in range(8)])
    x=R['tiro-fuzil-rua'][0];print('fuzil rua: antes',st(x,.5,1.4),'tiro',st(x,1.5,1.9),[st(x,1.9+i*.4,2.3+i*.4) for i in range(6)])
    x=R['tiro-calibre12-tunel'][0];print('12 tunel',st(x,.5,1.4),st(x,1.5,1.9),[st(x,1.9+i*.4,2.3+i*.4) for i in range(6)])
    x=R['longe'][0];m=np.abs(x).max(1);print('longe: chegou em',round(np.argmax(m>m.max()*.2)/48000-.5,3),'s (conta .875)')
    x=R['passa'][0];print('passa',[st(x,i,i+.5) for i in np.arange(0,6,.5)],'lado',[round(float(20*np.log10((x[int(i*48000):int((i+.5)*48000),1].std()+1e-9)/(x[int(i*48000):int((i+.5)*48000),0].std()+1e-9))),1) for i in np.arange(0,6,.5)])
    def alto(x,a,b,f):s=S.sosfilt(S.butter(4,f,'hp',fs=48000,output='sos'),x[int(a*48000):int(b*48000)].mean(1));return round(20*np.log10(s.std()+1e-9),1)
    x=R['parede'][0];print('parede antes/depois',st(x,.5,1.9),st(x,2.5,3.9),'acima 2k',alto(x,.5,1.9,2000),alto(x,2.5,3.9,2000))
    x=R['cabine'][0];print('cabine',st(x,.5,1.9),st(x,2.5,3.9),'acima 2k',alto(x,.5,1.9,2000),alto(x,2.5,3.9,2000))
    x=R['fala'][0];print('fala',st(x,1,2),st(x,2.4,3.4),st(x,4.6,5.8))
    x=R['motor-popular'][0];print('motor',[st(x,i,i+.5) for i in np.arange(.5,6,.5)])
