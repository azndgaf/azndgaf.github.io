#!/usr/bin/env python3
"""Tranco da troca, motor.json, motor-tabela.csv (linhas prontas para Data Table) e a pagina ouvir-carro.html."""
import json,csv,base64,subprocess,os,numpy as np
from motores import *
R0='/home/claude/azndgaf.github.io/campo/som/';O=R0+'arquivos/motor-novo/';J=[s for s in json.load(open('/tmp/ab/sons.json'))]
x=le('fs669623',0).astype(float)
for c,n,t,v in(('15','1.5 (Mazda)',9.27,1.),('13','1.3 (Swift)',11.82,1.12)):
    y=x[int(t*S):int((t+.34)*S)];y=np.interp(np.arange(int(len(y)/v))*v,np.arange(len(y)),y);k=len(y);y=pinta(np.concatenate([y,np.zeros(S)]),np.interp(np.log(CB),np.log([30,140,400,15000]),[3,0,-14,-26]),28,2500)[:k];a=int(.006*S);y[:a]*=np.linspace(0,1,a);b=int(.12*S);y[-b:]*=np.cos(np.linspace(0,np.pi/2,b))**2;y*=.89/np.abs(y).max()
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-sample_fmt','s16','-map_metadata','-1',O+f'm{c}-dentro-tranco.flac'],input=y.astype('f4').tobytes(),check=True)
    J.append(dict(arquivo=f'm{c}-dentro-tranco.flac',tipo='tranco',carro=n,escuta='dentro',laco=False,ganho=-18,nota='baque do chassi na troca de marcha, microfone de contato; por fora, use 10 dB mais baixo',dur=round(len(y)/S,3),rms=round(20*np.log10(np.sqrt((y**2).mean())),1),fontes=[dict(nome='Car Engine Contact Recording-Mini Cooper S 2019_Gear Shift.wav by TheLittleCrow',licenca='CC0',pagina='https://freesound.org/s/669623/')]))
json.dump(J,open('/tmp/ab/sons2.json','w'),ensure_ascii=False)
bat=[s['batidas_por_s'] for s in J if s['tipo']=='corte'][0]
D=dict(sobre='Motores 1.5 e 1.3 para MetaSounds. FLAC mono 48 kHz 16 bits. Cada carro usa so os arquivos dele (m15-*, m13-*).',
regras=dict(tom='semitons = 12 x log2(giro do carro / giro do laco). Vale para lacos, corte, re e sofrendo.',
 volume='ganho_final_dB = ganho + 20 x log10(peso_giro x peso_carga)',peso_giro='entra: sen(90 graus x (giro - entra_de)/(entra_ate - entra_de)); sai: cos(90 graus x (giro - sai_de)/(sai_ate - sai_de)); limitar entre 0 e 1',
 peso_carga='carga 1: raiz(pedal); carga 0: raiz(1 - pedal). Alisar o pedal em 80 ms',lacos='todos tocam sem parar, cada um comecando num ponto sorteado; so o volume muda',
 marcha_lenta='abaixo de 1.100 giros e sem pedal, o laco lenta entra no lugar do 900 aliviando (cruzar em 250 ms)',
 troca=dict(corta_pedal_s=.05,buraco_s=.42,queda_do_giro_por_s=2600,volta_do_pedal_s=.12,tranco='toca tranco quando a embreagem volta',medido='na gravacao do Mazda o giro cai de 3.270 a 1.930 em 1,1 s (troca calma)'),
 corte=dict(entra_em=6500,giro_oscila=[6350,6500],batidas_por_s=bat,cruzar_s=.04),
 re='lacos re no lugar dos de carga; sem pedal, 6 dB abaixo',sofrendo='no lugar dos lacos de carga e aliviando; limitar a 3.800 giros e balancar o giro 3%. Por cima, os do jogo: arquivos/carro/biela-bate, correia-chia, agua-ferve',
 dentro_fora='os lacos de dentro e de fora saem dos mesmos ciclos: comecar os dois no mesmo ponto e so cruzar o volume em 200 ms'),sons=J)
json.dump(D,open(O+'motor.json','w'),ensure_ascii=False,indent=1)
with open(O+'motor-tabela.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['---','Arquivo','Carro','Escuta','Tipo','Carga','Giro','EntraDe','EntraAte','SaiDe','SaiAte','GanhoDb','Laco'])
    for s in J:
        z=s.get('cruza',{});w.writerow([s['arquivo'][:-5],s['arquivo'],s['carro'][:3],s['escuta'],s['tipo'],s.get('carga',''),s.get('giro',''),z.get('entra_de',''),z.get('entra_ate',''),z.get('sai_de',''),z.get('sai_ate',''),s['ganho'],str(s['laco'])])
# pagina: cada laco vai com 80 ms repetidos de cada lado, para o MP3 nao abrir a emenda
P=int(.08*S);A=[]
for s in J:
    if s['tipo']=='troca-real':continue
    y=le(O+s['arquivo'])
    if s['laco']:y=np.concatenate([y[-P:],y,y[:P]])
    m=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','112k' if s['escuta']=='fora' else '80k','-f','mp3','-'],input=y.astype('f4').tobytes(),capture_output=True,check=True).stdout
    A.append(dict(n=s['arquivo'][:-5],c=s['arquivo'][1:3],p=s['escuta'],t=s['tipo'],k=s.get('carga'),r=s.get('giro'),z=s.get('cruza'),g=s['ganho'],l=s['laco'],d=round(s['dur'],5),b=base64.b64encode(m).decode()))
for k in(1,2):A.append(dict(n=f'cambio-{k}',c='',p='dentro',t='alavanca',g=-25,l=False,b=base64.b64encode(open(R0+f'arquivos/carro/cambio-{k}.flac','rb').read()).decode()))
H=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pagina-carro-modelo.html')).read().replace('/*DADOS*/','const A='+json.dumps(A,ensure_ascii=False)+';');open(R0+'ouvir-carro.html','w').write(H);print(len(J),'sons',round(len(H)/1e6,1),'MB')
