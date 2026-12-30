#!/usr/bin/env python3
"""Som da rua para a Unreal: chuva, noite, dentro e depois da chuva. Uso: python3 som_rua.py"""
from rua_lib import *
import rua_lib as rl,csv,random,sys
for a in list('fs'+l[3:].strip() for l in open(F+'LISTA-CREDITO') if l.startswith('fs ')):CR.setdefault(a,(a,'CC0 ou CC BY, a conferir',f'https://freesound.org/s/{a[2:]}/'))
tem=lambda k:any(os.path.exists(d+x) for d in(F,F+'credito/') for x in(k+'.ogg',k+'.flac'))
def ir(k,corta=.0,d=1.6):
    x=le(k);e=np.abs(x).max(1);i=int(e.argmax());y=x[i+int(corta*S):i+int(d*S)].copy();n=len(y);y*=np.linspace(1,0,n)[:,None]**1.5;return y/np.sqrt((y**2).sum(0).mean())
def conv(x,h):
    m=len(x)+len(h);n=nf(m);return sf.irfft(sf.rfft(x,n,axis=0)*sf.rfft(h.astype('f4'),n,axis=0),n,axis=0)[:m]
RUA=ir('fs816877',.004,2.2) if tem('fs816877') else None
def longe(x,seco=.35,hi=1800):
    if RUA is None:return filt(x,45,hi)
    # manda para longe com o eco medido de uma rua de predios
    y=filt(x,45,hi);z=conv(y,RUA);z[:len(y)]+=seco*y/np.sqrt((y**2).mean())*np.sqrt((z**2).mean());return z
def ponta(y,a=.03,b=.4):
    y=y.copy();n=int(a*S);m=int(b*S);y[:n]*=np.linspace(0,1,n)[:,None];y[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None]**2;return y
def evento(nome,k,t,d,ganho,perto,far,grupo,lo=30,hi=18000,dist=None,a=.03,b=.4,pico=-3,**z):
    x=filt(le(k,t,d),lo,hi);x=longe(x,**dist) if dist is not None else x;y=ponta(x,a,b);y*=10**(pico/20)/np.abs(y).max();ks=[k]+(['fs816877'] if dist is not None and RUA is not None else []);grava(nome,y,ks,ganho,perto,far,grupo,lc=False,**z)
# ================= 1. CHUVA =================
def chuva():
    g='chuva'
    cama('chuva/chuva-asfalto-media','1289',28,-9,3,25,g,60)
    cama('chuva/chuva-asfalto-forte','fs826025',30,0,4,40,g,50,ate=200)
    cama('chuva/chuva-poca','1290',28,-10,1,10,g,120)
    cama('chuva/chuva-toldo','fs164875',30,-7,1,9,g,70,ate=360,nota='lona de barraca de verdade')
    cama('chuva/chuva-toldo-zinco','fs23087',22,-7,1,12,g,80,ate=27)
    cama('chuva/chuva-carro','1293',28,-11,1,9,g,60)
    cama('chuva/chuva-carro-forte','1294',28,-6,1,14,g,60)
    cama('chuva/chuva-lata','1291',28,-11,1,8,g,90)
    cama('chuva/chuva-guarda-chuva','2679',18,-6,.3,3,g,90,t=2,ate=24)
    cama('chuva/chuva-folha','fs836064',30,-10,2,14,g,250,ate=185)
    cama('chuva/chuva-folha-forte','fs131587',26,-7,2,18,g,260)
    cama('chuva/chuva-sarjeta','fs258187',30,-12,1.5,16,g,60)
    cama('chuva/chuva-calha','fs787956',22,-9,1,10,g,120)
    cama('chuva/chuva-beirada','fs788147',30,-10,1,12,g,150,nota='agua caindo da marquise no piso')
    cama('chuva/garoa','fs773195',30,-15,3,25,g,350,ate=118)
    cama('chuva/garoa-folha','fs751100',20,-16,2,12,g,400,t=66,ate=100)
    # goteira: gota por gota
    n=0
    for k in('1384','1386'):
        x=le(k);e=np.abs(filt(x,400,9000)).max(1);p=480;q=e[:len(e)//p*p].reshape(-1,p).max(1);i=0;c=0
        while i<len(q)-40 and c<5:
            if q[i]>.35*q.max():evento(f'chuva/goteira-{n+1}',k,max(0,i*p/S-.012),.55,-25,1,8,g,180,a=.004,b=.2);n+=1;c+=1;i+=70
            else:i+=1
    for i,(t,d) in enumerate(((0,26),(46,24),(97,24),(148,32),(228,30))):evento(f'chuva/trovao-longe-{i+1}','fs177926',t,d,-10,0,0,'trovao',28,1500,a=1.2,b=5,pico=-3)
    for i,(k,t,d) in enumerate((('fs505113',0,None),('2718',0,20),('3114',0,11),('3115',0,16.5),('fs347853',0,None))):
        d=d or min(18,len(le(k))/S);evento(f'chuva/trovao-perto-{i+1}',k,t,d,0,0,0,'trovao',25,15000,a=.02,b=2.5,pico=-1.5)
# ================= 2. NOITE =================
def vozes(ks,dur,hi=1500):  # voz sem palavra: tres multidoes desencontradas, som so ate o meio, eco de rua
    y=0
    for k,t in ks:x=filt(le(k,t,dur+3),140,hi);x=x[:int((dur+2.5)*S)];x=np.pad(x,((0,int((dur+2.5)*S)-len(x)),(0,0)),'wrap');y=y+x/np.sqrt((x**2).mean())
    return longe(y,.5,hi)[int(.2*S):int((dur+2.4)*S)]
def noite():
    g='noite'
    cama('rua/cama-madrugada','fs590763',60,-15,0,0,g,45,9000,t=60,ate=340)
    cama('rua/cama-noite','fs817792',60,-10,0,0,g,45,9000,t=155,ate=318)
    y=vozes((('526',2),('2728',5),('480',0),('480',14)),24);grava('rua/vozes-longe-noite',norma(laco(y,21.5)),['526','2728','480']+(['fs816877'] if RUA is not None else []),-20,0,0,g,nota='conversa sem palavra que se entenda')
    x=le('fs640629');e=np.abs(filt(x,1500,4000)).max(1);p=2400;q=e[:len(e)//p*p].reshape(-1,p).max(1);n=0;i=0
    while i<len(q)-30 and n<4:
        if q[i]>.5*q.max():evento(f'rua/apito-guarda-{n+1}','fs640629',max(0,i*p/S-.3),2.6,-18,15,120,g,900,6000,dist=dict(seco=.8,hi=5000),a=.1,b=1.2,nota='apito de guarda noturno, gravado em Sao Paulo');n+=1;i+=150
        else:i+=1
    evento('rua/cachorro-longe-1','fs817792',122,14,-22,20,140,g,250,5000,a=.4,b=1);evento('rua/cachorro-longe-2','fs817792',137,13,-22,20,140,g,250,5000,a=.4,b=1)
    for i,(k,t,d) in enumerate((('fs877215',5,22),('fs213564',18,13),('fs213564',66,14))):evento(f'rua/carro-longe-{i+1}',k,t,d,-20,20,150,g,45,dist=dict(seco=.3,hi=1300),a=2.5,b=4)
    for i,k in enumerate(('fs118565','fs536173','fs484486')):d=len(le(k))/S;evento(f'rua/moto-longe-{i+1}',k,0,min(d,16),-20,20,180,g,50,dist=dict(seco=.35,hi=1700),a=1,b=3)
    evento('rua/onibus-longe-1','fs213912' if 0 else 'fs175832',62,12,-21,20,150,g,40,dist=dict(seco=.3,hi=1000),a=2.5,b=4);evento('rua/onibus-longe-2','fs607820',0,min(18,len(le('fs607820'))/S),-20,20,150,g,40,dist=dict(seco=.3,hi=1300),a=1.5,b=4)
    evento('rua/sirene-longe-1','fs469411',0,min(14,len(le('fs469411'))/S),-20,60,400,g,300,dist=dict(seco=.2,hi=1500),a=3,b=5)
# ================= 3. RUA PINGANDO =================
def pingando():
    g='depois'
    cama('chuva/pingando-rua','fs455679',30,-16,0,0,g,160,14000,ate=70)
    cama('chuva/pingando-arvore','fs258165',40,-16,3,20,g,300,14000,t=145,ate=290)
    for i,(k,t,d) in enumerate((('fs399822',4,28),('fs337156',36,20),('fs258165',36,16))):evento(f'rua/carro-molhado-{i+1}',k,t,d,-18,5,60,g,50,14000,a=2.5,b=4)
if __name__=='__main__':
    chuva();noite();pingando()
    if 'dentro' in globals():dentro()
    json.dump(dict(sobre='Som da rua, da chuva e das lojas. FLAC 48 kHz 16 bits. ganho em dB sobre o arquivo; distancia em metros: ate dist_perto o som e cheio, em dist_longe some; 0 e 0 = cama sem posicao, 2D.',porta=dict(fechar_s=.5,abafa_db=-16,corta_agudos_hz=450,aberta_db=-5,aberta_hz=3500),clima=dict(passagem_s=4),sons=J),open(O+'som-rua.json','w'),ensure_ascii=False,indent=1)
    with open(O+'som-rua.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['---','Arquivo','Grupo','Laco','GanhoDb','DistPertoM','DistLongeM','DuracaoS','Canais'])
        for s in J:w.writerow([s['arquivo'].split('/')[-1][:-5],s['arquivo'],s['grupo'],s['laco'],s['ganho'],s['dist_perto_m'],s['dist_longe_m'],s['dur'],s['canais']])
    print(len(J))
