# Gera os efeitos de PEDIDO-EFEITOS.json no ElevenLabs. Quem roda é o Dev ou o Vozes, com ELEVENLABS_API_KEY já no ambiente; a chave não é lida de arquivo nem impressa.
# Para sozinho se passar de 10.000 créditos no total, se o saldo cair a 6.200. Pode rodar de novo: pula o que já existe.
import json,os,sys,time,urllib.request as U,urllib.error
D=os.path.dirname(os.path.abspath(__file__));P=json.load(open(D+'/PEDIDO-EFEITOS.json'));K=os.environ.get('ELEVENLABS_API_KEY') or sys.exit('falta ELEVENLABS_API_KEY no ambiente');A='https://api.elevenlabs.io/v1'
def pede(c,corpo=None):return U.urlopen(U.Request(A+c,data=json.dumps(corpo).encode() if corpo else None,headers={'xi-api-key':K,'Content-Type':'application/json'}),timeout=180).read()
def saldo():
    s=json.loads(pede('/user/subscription'));return s['character_limit']-s['character_count']
G=D+'/GASTO.json';g=json.load(open(G)) if os.path.exists(G) else dict(creditos=0,arquivos={})
antes=saldo();print('saldo',antes);seg=40.
for v in range(max(a['versoes'] for a in P['itens'])):          # uma versão de cada antes da segunda: se parar no meio, há um pouco de tudo
    for a in P['itens']:
        n=f"{a['id']}-{v+1}.mp3"
        if v>=a['versoes'] or os.path.exists(D+'/'+n):continue
        preve=a['segundos']*seg
        if g['creditos']+preve>P['teto_creditos'] or antes-preve<P['piso_do_saldo']:print('parou: teto ou piso');sys.exit(0)
        c=dict(text=a['texto'],duration_seconds=max(.5,a['segundos']),prompt_influence=.55,model_id=P['modelo'])
        if a['laco']:c['loop']=True
        try:b=pede('/sound-generation?output_format='+P['formato'],c)
        except urllib.error.HTTPError as e:print('erro',n,e.code,e.read()[:200].decode('utf8','ignore'));sys.exit(1)
        open(D+'/'+n,'wb').write(b);time.sleep(1.5);agora=saldo();usou=max(0,antes-agora) or round(preve);antes=agora;g['creditos']+=usou;g['arquivos'][n]=usou;json.dump(g,open(G,'w'),indent=1);print(n,len(b)//1024,'kB,',usou,'créditos, total',g['creditos'],flush=True)
