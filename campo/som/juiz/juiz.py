# Teste cego: dois modelos abertos de reconhecimento de áudio dizem o que ouvem, sem saber o que o arquivo deveria ser.
#   EfficientAT mn40_as_ext (MIT) e PaSST-S (Apache 2.0), os dois treinados no AudioSet (527 rótulos). Nenhum usa rede depois de baixado.
# O gabarito (o que era para ser) só entra depois, na hora da nota. Uso: python3 juiz.py --arquivos | --cenas pasta | som1.wav som2.wav
import sys,os,json,csv,subprocess,argparse,urllib.request,numpy as np,warnings;warnings.filterwarnings('ignore')
AQUI=os.path.dirname(os.path.abspath(__file__));SOM=os.path.join(AQUI,'..');EAT=os.environ.get('EAT','/home/claude/juiz/eat');PESO=os.environ.get('PESO','/home/claude/juiz')
import torch
torch.set_num_threads(int(os.environ.get('FIOS','2')))
ROT=[r[2] for r in list(csv.reader(open(EAT+'/metadata/class_labels_indices.csv')))[1:]]
IX={n:i for i,n in enumerate(ROT)};SR=32000
def le(p,sr=SR):
    ch=2;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2);return x.mean(1).astype(np.float32)
_m={}
def modelos():
    if _m:return _m
    sys.path.insert(0,EAT);cwd=os.getcwd();os.chdir(EAT)
    from models.mn.model import get_model;from models.preprocess import AugmentMelSTFT;import contextlib,io
    with contextlib.redirect_stdout(io.StringIO()):
        a=get_model(width_mult=4.0,pretrained_name=None);a.load_state_dict(torch.load(PESO+'/mn40_as_ext_mAP_487.pt',map_location='cpu',weights_only=True));a.eval();ma=AugmentMelSTFT(n_mels=128,sr=SR,win_length=800,hopsize=320).eval()
        from hear21passt.models.passt import get_model as gp;from hear21passt.models.preprocess import AugmentMelSTFT as MP
        b=gp(arch='passt_s_swa_p16_128_ap476',pretrained=False,n_classes=527,in_channels=1,fstride=10,tstride=10,input_fdim=128,input_tdim=998,u_patchout=0,s_patchout_t=0,s_patchout_f=0);sd=torch.load(PESO+'/passt-s-f128-p16-s10-ap.476-swa.pt',map_location='cpu',weights_only=True);f=b.load_state_dict(sd,strict=False);b.eval();mb=MP(n_mels=128,sr=SR,win_length=800,hopsize=320,n_fft=1024,freqm=0,timem=0,htk=False,fmin=0.0,fmax=None,norm=1,fmin_aug_range=1,fmax_aug_range=1).eval()
    assert len(f.missing_keys)<3,f
    os.chdir(cwd)
    with contextlib.redirect_stdout(io.StringIO()),torch.no_grad():b(mb(torch.zeros(1,SR*10)).unsqueeze(1)[:,:,:,:998])
    _m.update(a=(a,ma),b=(b,mb));return _m
def ouve(x,cego=False):
    # x: 32 kHz mono. Devolve a probabilidade média dos dois juízes, em janelas de 10 s
    m=modelos();n=SR*10;x=np.asarray(x,np.float32);p=np.abs(x).max()+1e-9;x=x/p*.5
    if len(x)<n:x=np.concatenate([x,np.zeros(n-len(x),np.float32)])
    J=[x[i:i+n] for i in range(0,len(x)-n//2,n)];J=[np.concatenate([j,np.zeros(n-len(j),np.float32)]) for j in J];P=[]
    with torch.no_grad():
        for j in J:
            t=torch.from_numpy(j[None]);a,ma=m['a'];pa=torch.sigmoid(a(ma(t).unsqueeze(1))[0].float()).numpy().ravel();b,mb=m['b'];pb=torch.sigmoid(b(mb(t).unsqueeze(1)[:,:,:,:998])[0].float()).numpy().ravel();P.append((pa,pb))
    return np.mean([p[0] for p in P],0),np.mean([p[1] for p in P],0)
# --- gabarito -----------------------------------------------------------------------------------------------------------------------------
G=json.load(open(AQUI+'/gabarito.json'))
RUIM=['White noise','Pink noise','Static','Noise','Hum','Mains hum','Mechanical fan','Video game music','Sine wave','Harmonic','Chirp tone','Synthesizer','Electronic music','Buzz','Radio','Television','Distortion','Sampler','Drum machine','Cacophony','Pulse','Vibration','Throbbing','Vacuum cleaner','Hair dryer','Air conditioning','Blender','Sewing machine','Lawn mower','Chainsaw','Music']
SEMPRE=['Outside, urban or manmade','Outside, rural or natural','Inside, small room','Inside, large room or hall','Inside, public space','Silence','Sound effect','Echo','Reverberation','Environmental noise','Field recording']
def nota(pa,pb,grupo):
    g=G[grupo];certo=[IX[c] for c in g['certo'] if c in IX];neutro=set(IX[c] for c in g.get('neutro',[])+SEMPRE if c in IX);p=np.sqrt(pa*pb);c=p[certo].max();r=[i for i in range(527) if i not in certo and i not in neutro];w=max(r,key=lambda i:p[i]);ruim=max((IX[k] for k in RUIM if k in IX and IX[k] not in certo and IX[k] not in neutro),key=lambda i:p[i])
    n=10*c/(c+p[w]+.02);passa=bool(c>=g.get('min',.05) and c>=1.5*p[w] and p[ruim]<.5*c);o=np.argsort(-p)[:4]
    return dict(nota=round(float(n),1),passa=passa,ouviu=[(ROT[i],round(float(p[i]),2)) for i in o],certo=round(float(c),2),errado=(ROT[w],round(float(p[w]),2)))
def monta(L,parado=False):  # como o som chega ao ouvido: laço rodando 10 s; som curto repetido como no jogo, uma variação de cada vez
    rng=np.random.default_rng(1);n=SR*10
    if L[0].get('loop'):
        x=le(os.path.join(SOM,L[0]['arquivo']));a,b=int(L[0]['ini']*SR),int(L[0]['fim']*SR);y=x[a:b]
        if L[0]['tipo']=='motor' and not parado:  # motor nunca fica num giro cravado: o som.js acelera e solta o laço; aqui, 10% para cima e para baixo
            t=np.arange(n)/SR;q=np.cumsum(1+.1*np.sin(2*np.pi*t/4.6)+.03*np.sin(2*np.pi*t/1.7))%(len(y)-1);k=q.astype(int);return (y[k]+(y[k+1]-y[k])*(q-k)).astype(np.float32)
        y=np.tile(y,-(-n//len(y)))[:n]
        if (L[0].get('evento') or '').endswith('-segura') or (L[0].get('evento') or '') in('pneu-chiado','pneu-canto','pneu-travada','pneu-arrasto','pneu-abs-seco','pneu-abs-molhado'):  # buzina e derrapagem nunca duram 10 s: toques de 0,5 a 2 s
            g=np.zeros(n);t0=.3;r=np.random.default_rng(2)
            while t0<9.5:d=r.uniform(.5,2);g[int(t0*SR):int((t0+d)*SR)]=1;t0+=d+r.uniform(.3,1.2)
            k=int(.012*SR);g=np.convolve(g,np.ones(k)/k,'same');y=(y*g).astype(np.float32)
        if (L[0].get('evento') or '') in('pneu-asfalto','pneu-molhado','pneu-agua','pneu-areia'):  # ouvido da calçada, os carros passam: 8 a 16 m/s, a 4 a 8 m, um a cada 1,2 a 4,6 s
            g=np.zeros(n);t0=.8;r=np.random.default_rng(4);t=np.arange(n)/SR
            while t0<10:v,d=r.uniform(8,16),r.uniform(4,8);g=np.maximum(g,4/np.sqrt(d*d+(v*(t-t0))**2));t0+=r.uniform(1.2,4.6)
            y=(y*g).astype(np.float32)
        return y
    y=np.zeros(n+SR*3,np.float32);passo={'passo':.56,'capsula':1.1,'luta':1.3}.get(L[0]['tipo'],None);t=.25;i=0;X=[le(os.path.join(SOM,a['arquivo'])) for a in L]
    while t<9.2:
        x=X[i%len(X)];k=int(t*SR);y[k:k+len(x)]+=x[:len(y)-k]*rng.uniform(.75,1);i+=1;t+=(passo or max(1.6,len(x)/SR+.5))*rng.uniform(.95,1.06)
        if len(x)>6*SR:break
    return y[:max(n,min(len(y),int(t*SR)))][:n]
def grupo_de(a):
    e=a.get('evento') or a['id']
    if a['tipo']=='arma' and '-tiro' not in e and '-longe' not in e and not e.startswith('bala'):return 'arma-mec'
    for k in (e,'motor:'+a.get('motor','')):
        if k in G:return k
    c=[k for k in G if e.startswith(k)];return max(c,key=len) if c else a['tipo']
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--arquivos',action='store_true');ap.add_argument('--cenas');ap.add_argument('--so');ap.add_argument('--grava',action='store_true');ap.add_argument('--saida');ap.add_argument('sons',nargs='*');q=ap.parse_args();R={}
    if q.arquivos:
        J=json.load(open(SOM+'/jogo.json'));E={}
        for a in J:E.setdefault(a.get('evento') or a['id'],[]).append(a)
        for e,L in E.items():
            if q.so and not any(e.startswith(s) for s in q.so.split(',')):continue
            pa,pb=ouve(monta(L));g=grupo_de(L[0]);r=nota(pa,pb,g);r['gabarito']=g;R[e]=r
            if L[0]['tipo']=='motor' and L[0].get('loop'):r['cravado']=nota(*ouve(monta(L,True)),g)['nota']
            print('PASSA ' if r['passa'] else 'REPROVA',e,r['nota'],r['ouviu'],r.get('cravado',''),flush=True)
            if q.grava:
                for a in L:a['cego']=r['nota'];a['cego_passa']=r['passa']
        if q.grava:open(SOM+'/jogo.json','w').write(json.dumps(J,ensure_ascii=False,separators=(',',':'))+'\n')
    if q.cenas:
        for f in sorted(os.listdir(q.cenas)):
            if f.split('.')[-1] not in('wav','flac','mp3'):continue
            g='cena:'+f.rsplit('.',1)[0].split('--')[0];pa,pb=ouve(le(os.path.join(q.cenas,f)));r=nota(pa,pb,g if g in G else 'cena');R[f]=r;print('PASSA ' if r['passa'] else 'REPROVA',f,r['nota'],r['ouviu'],flush=True)
    for f in q.sons:
        pa,pb=ouve(le(f));p=np.sqrt(pa*pb);o=np.argsort(-p)[:6];print(f.split('/')[-1],[(ROT[i],round(float(p[i]),2)) for i in o])
    if q.saida:json.dump(R,open(q.saida,'w'),ensure_ascii=False,indent=0)
    if R:print(sum(r['passa'] for r in R.values()),'de',len(R),'passaram')
