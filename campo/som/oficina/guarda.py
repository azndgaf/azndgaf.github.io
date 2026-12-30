#!/usr/bin/env python3
"""Tres opcoes novas da chuva no guarda-chuva e o fechamento do lote aprovado. Nao toca nos sons ja aprovados."""
from rua_lib import *
import rua_lib as rl,csv
def realca(x,forca,ms=4):  # gota mais seca: baixa o que fica entre as gotas, sem criar nada
    m=np.abs(x).max(1);k=int(ms*S/1000);r=np.sqrt(np.convolve(m**2,np.ones(k)/k,'same'))+1e-6;K=int(.12*S);l=np.sqrt(np.convolve(m**2,np.ones(K)/K,'same'))+1e-6;g=np.clip(r/l,.25,2.2)**forca;h=np.hanning(int(.004*S));g=np.convolve(g,h/h.sum(),'same');return x*g[:,None]
def eq(x,f,db,q=.7):
    N=nf(len(x)+4800);X=sf.rfft(x.astype('f4'),N,axis=0);w=np.maximum(np.fft.rfftfreq(N,1/S),1);X*=(10**(db/20*np.exp(-.5*(np.log2(w/f)/q)**2))).astype('f4')[:,None];return sf.irfft(X,N,axis=0)[:len(x)]
A=[('chuva/guarda-chuva-A','fs575402',0,180,5000,.7,(230,8),'pano de guarda-chuva, gota media'),('chuva/guarda-chuva-B','fs429689',0,42,6500,.9,(300,5),'guarda-chuva na cidade, microfone perto do pano'),('chuva/guarda-chuva-C','fs164875',60,190,3200,1.1,(190,10),'lona de barraca esticada, gota grossa: nao e guarda-chuva')]
if __name__=='__main__':
    for n,k,a,b,hi,f,(fq,db),nota in A:
        x=realca(eq(filt(le(k,a,b-a),70,hi),fq,db),f);i=parado(x,24);y=laco(x[int(i*S):],22);y=norma(y,-21);grava(n,y,[k],-6,.3,3,'opcao',nota=nota)
        m=np.abs(y).max(1);p=int(.01*S);e=m[:len(m)//p*p].reshape(-1,p).max(1);print('   pico de gota sobre o fundo',round(20*np.log10(np.percentile(e,97)/np.median(e)),1),'dB')
    T={'A':'Guarda-chuva A: pano, gota média','B':'Guarda-chuva B: microfone no pano, na cidade','C':'Guarda-chuva C: lona esticada, gota grossa'}
    for s in J:s['estado']='esperando';s['titulo']=T[s['arquivo'][-6]]
    json.dump(J,open('/tmp/ab/guarda.json','w'),ensure_ascii=False)
