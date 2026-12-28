# Terceira opinião, só no Actions: CLAP (laion/clap-htsat-unfused, Apache 2.0) escolhe entre frases. Não sabe a resposta.
import os,sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import juiz as J,torch
from transformers import ClapModel,ClapProcessor
M=ClapModel.from_pretrained('laion/clap-htsat-unfused').eval();P=ClapProcessor.from_pretrained('laion/clap-htsat-unfused')
F={'motor':'a car engine running','pneu-estoura':'a car tyre bursting with a bang','escape-estouro':'a car exhaust backfire','correia':'a squealing car engine belt','fogo':'a fire burning','pombo':'pigeons','porta-aco':'a metal roller shutter moving','bar':'people talking in a bar','moto':'a motorcycle engine','tiro':'gunshots fired in a city street','fogos':'fireworks','pneu':'car tires screeching','batida':'a car crash','passo':'footsteps','chuva':'rain falling','trovao':'thunder','sirene':'a police siren','buzina':'a car horn','rua':'city street with traffic','gente':'a crowd of people talking','vidro':'glass breaking','metal':'metal clanking','clique':'a mechanical click','luta':'a punch hitting a body','metro':'a subway train','helicoptero':'a helicopter','agua':'splashing water','RUIDO':'white noise','VENTILADOR':'an electric fan humming','JOGO':'retro video game sound effects','SINT':'a synthesizer tone','ASPIRADOR':'a vacuum cleaner'}
K=list(F);T=P(text=['This is a sound of '+F[k] for k in K],return_tensors='pt',padding=True)
def f(o):return o if torch.is_tensor(o) else o.pooler_output
with torch.no_grad():t=f(M.get_text_features(**T));t=t/t.norm(dim=-1,keepdim=True)
def diz(x):
    x48=np.interp(np.arange(0,len(x),2/3),np.arange(len(x)),x).astype(np.float32)
    with torch.no_grad():a=f(M.get_audio_features(**P(audio=x48,sampling_rate=48000,return_tensors='pt')));a=a/a.norm(dim=-1,keepdim=True);p=(100*a@t.T).softmax(-1).numpy().ravel()
    o=np.argsort(-p)[:3];return [(K[i],round(float(p[i]),2)) for i in o]
R={};L=json.load(open(J.SOM+'/jogo.json'));E={}
for a in L:E.setdefault(a.get('evento') or a['id'],[]).append(a)
for e,q in E.items():R[e]=diz(J.monta(q))
c=J.AQUI+'/cenas'
if os.path.isdir(c):
    for n in sorted(os.listdir(c)):R['cena/'+n]=diz(J.le(c+'/'+n)[:J.SR*10])
json.dump(R,open(J.AQUI+'/laudo-clap.json','w'),ensure_ascii=False,indent=0);print(len(R))
