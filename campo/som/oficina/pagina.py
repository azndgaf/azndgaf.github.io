# Monta campo/som/ouvir-materiais.html com todos os sons embutidos. Uso: python3 pagina.py
import json,base64,os
R='/home/claude/azndgaf.github.io/campo/som/';J=json.load(open(R+'arquivos/material/material.json'))['sons'];b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D={}
for f in J:D.setdefault(f['material'],{}).setdefault(f['evento']+f"-{f['forca']}",[]).append(dict(g=f['ganho'],l=int(f['laco']),d=b(R+'arquivos/material/'+f['arquivo'])))
B={str(k):[b(R+f'arquivos/batida/batida-{k}-{i}.flac') for i in(1,2,3)] for k in(2,3,4,5)}
T=dict(chapa=['Chapa de carro','porta, capô, teto, porta de enrolar'],plastico_duro=['Plástico duro','para-choque, retrovisor, farol, lixeira'],ferro=['Ferro','roda, escape, poste, grade'],temperado=['Vidro temperado','vidro lateral, vitrine'],plastico_mole=['Plástico mole','garrafa, copo, sacola'],borracha=['Borracha','pneu, vedação'],lata=['Lata','latinha, placa, calota'],laminado=['Vidro laminado','para-brisa'],garrafa=['Garrafa de vidro','garrafa, copo de vidro'],madeira=['Madeira','caixote, cavalete'],papelao=['Papelão','caixa'],saco=['Saco de lixo','saco cheio'])
H=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pagina-modelo.html')).read()
H=H.replace('/*DADOS*/','const D='+json.dumps(D,separators=(',',':'))+';const CORPO='+json.dumps(B,separators=(',',':'))+';const T='+json.dumps(T,ensure_ascii=False)+';')
open(R+'ouvir-materiais.html','w').write(H);print(round(len(H)/1e6,1),'MB',len(J),'sons')
