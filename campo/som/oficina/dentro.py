#!/usr/bin/env python3
"""Quitanda e Hotel por dentro. Nao toca nos aprovados."""
import som_rua as sr
from som_rua import *
sr.RUA=ir('fs816877',.004,2.2)
def sala(x,k,seco=.6,lo=60,hi=16000,d=.6):
    y=filt(x,lo,hi);z=conv(y,ir(k,.0,d));z*=np.sqrt((y**2).mean()/(z**2).mean());z[:len(y)]+=seco*y;return z
q='quitanda';h='hotel'
x=sala(le('fs162322',6,55),'fs172677',.8,40,9000,.33);i=parado(x,26);grava('dentro/geladeira-quitanda',norma(laco(x[int(i*S):],24)),['fs162322','fs172677'],-14,1,7,q,nota='geladeira velha de loja')
x=le('fs400577',2,14.8);grava('dentro/ventilador-velho',norma(laco(filt(x,60,9000),12,.8)),['fs400577'],-20,1,6,q,nota='e um exaustor pequeno: nao achei ventilador velho livre')
x=le('fs513210',1.6,7.4);grava('dentro/lampada-velha',norma(laco(filt(x,90,9000),6.2,.8)),['fs513210'],-27,.5,4,q,nota='reator de lampada fluorescente')
y=0
for k,t in(('526',3),('480',2),('2728',10)):v=filt(le(k,t,24),420,2600);v=np.pad(v,((0,int(24*S)-len(v)),(0,0)),'wrap')[:int(24*S)];y=y+v/np.sqrt((v**2).mean())
c=filt(le('fs553530',44,24),500,3200);c=np.pad(c,((0,int(24*S)-len(c)),(0,0)),'wrap')[:int(24*S)];y=np.tanh(1.2*(y/3+.35*c/np.sqrt((c**2).mean())))
y=y.mean(1,keepdims=True).repeat(2,1);z=sala(y,'fs172677',.5,380,2800,.33)[:int(23.5*S)];grava('dentro/radio-baixo',norma(laco(z,21)),['526','480','2728','fs553530','fs172677'],-27,.7,6,q,nota='conversa sem palavra e sem musica, em caixinha de radio, com chiado')
x=le('fs583052');x=filt(x,40,6000);i=parado(x[:int(120*S)],27);grava('dentro/ar-hotel',norma(laco(x[int(i*S):],25)),['fs583052'],-24,0,0,h,nota='exaustor gravado em hotel de verdade')
x=sala(le('fs269721',.0,1.2),'fs172677',.8,90,8000,.33) if 0 else None
CR['passo']=('footsteps concrete by Yuval','CC0','https://freesound.org/s/205748/')
import glob
P=sorted(glob.glob('/home/claude/azndgaf.github.io/campo/som/arquivos/passo/passo-concreto-sapato*'))or sorted(glob.glob('/home/claude/azndgaf.github.io/campo/som/arquivos/passo/passo-ladrilho*'))
g=random.Random(3)
for n in range(3):
    y=np.zeros((int(6.5*S),2));t=.2
    for i in range(9+n):
        w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',g.choice(P),'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2);a=int(t*S);f=i/(9+n);v=.25+.75*np.sin(np.pi*min(1,f+.1));e=min(len(y),a+len(w));y[a:e]+=w[:e-a]*v;t+=g.uniform(.5,.6)
        if t>5.6:break
    z=sala(y,'fs269619',.25,70,1500+400*n,1.9);z=ponta(z[:int(7.5*S)],.01,1.2);z*=.7/np.abs(z).max();grava(f'dentro/hotel-passo-{n+1}',z,['passo','fs269619'],-24,2,14,h,lc=False,nota='alguem passando no corredor')
for n,(k,t,d) in enumerate((('fs494128',0,2.2),('fs538617',7.9,1.4))):
    z=sala(le(k,t,d),'fs269619',.35,60,2600,1.9);z=ponta(z,.01,1.4);z*=.7/np.abs(z).max();grava(f'dentro/hotel-porta-{n+1}',z,[k,'fs269619'],-22,2,16,h,lc=False,nota='porta no corredor, atras da parede')
# vento entre predios
x=le('fs760434',55,120);cama('rua/vento-predios','fs760434',34,-17,0,0,'rua',60,7000,t=55,ate=210)
T={'geladeira-quitanda':'Quitanda: geladeira','ventilador-velho':'Quitanda: exaustor no lugar do ventilador','lampada-velha':'Quitanda: lâmpada velha','radio-baixo':'Quitanda: rádio baixo','ar-hotel':'Hotel: ar parado com exaustor','hotel-passo':'Hotel: passo no corredor','hotel-porta':'Hotel: porta no corredor','vento-predios':'Rua: vento entre prédios'}
import re
for s in J:s['estado']='esperando';s['titulo']=T[re.sub(r'-\d+$','',s['arquivo'].split('/')[-1][:-5])]
json.dump(J,open('/tmp/ab/dentro.json','w'),ensure_ascii=False)
