# As folhas da volta 4. Rode este arquivo para gravar em ../
from escorre import *
S1=corre([(437,620,1,.5)],38,5,larg=.52,prende=.80,limite=735,suor=.7); V1=np.maximum(esfrega(440,655,368,638,5.5,4,.055),pingos(452,668,16,20,5,5,.3,.6)*.6)
c3=corte([(533,456,.8),(546,452,1.5),(560,453,1.9),(573,460,1.0)],3,.2); S3=corre([(549,455,.5,2),(566,458,1,2.2),(572,461,2.2,.8)],58,17,larg=.50,boca=0,suor=1.4); V3=np.maximum(esfrega(566,470,598,505,9,14,.05),pingos(575,560,14,60,9,15,.3,.8)*.8)
S4a=corre([(485,620,1,1.2)],92,41,larg=.74,boca=1.25,prende=.70,suor=1.3); S4c=corre([(437,620,1,.6)],26,5,larg=.50,boca=.8,prende=.92,suor=.9); S4=(np.maximum(S4a[0],S4c[0]),np.minimum(S4a[1],S4c[1])); V4=np.maximum.reduce([esfrega(446,662,366,634,7,31,.06),esfrega(494,670,548,650,6,33,.04,.7),pingos(470,745,26,24,12,35)*.8])
c4=corte([(477,697,.7),(478,705,1.3),(476,713,.9),(475,719,.4)],5); S4b=corre([(477,706,1,.9)],9,24,larg=.44,boca=0,suor=1.2,limite=745)
c5=corte([(449,534,.4),(453,535,1.0),(458,537,1.25),(463,540,1.0),(467,542,.4)],11,.10); S5=corre([(463,541,1,.7)],22,8,larg=.40,boca=.5,prende=.9,limite=700,suor=1.3); V5=np.maximum(esfrega(470,548,500,566,5,51,.045,.7),pingos(480,585,10,16,3,52,.3,.6)*.5)
a_,b_=P(454,815)[1],P(596,600)[0]; rosto=np.clip((a_+10-YY)/14,0,1)*np.clip((b_+16-XX)/22,0,1)      # dali para fora é queixo por baixo e lado da cabeça
if __name__=='__main__':
    def grava(n,*c):
        z=np.zeros((4096,2048,3),'f4'); z[V0:V0+H,U0:U0+W]=np.dstack(c[::-1]); 
        if 'sangue' in n: q=np.ones((4096,2048),'f4'); q[V0:V0+H,U0:U0+W]=c[1]; z[...,1]=q
        cv2.imwrite(f'../{n}.png',(z.clip(0,1)*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
    from ferida import pinta; _,Bx,I,_=pinta(); O=0*XX; hora=lambda s:np.where(s[0]*rosto>.006,s[1],1)
    grava('T_ferida_corte_roxo_inchaco',np.maximum.reduce([c3,c4,c5]),np.max(list(Bx.values()),0),sum(I.values())/8)
    for n,s,v,c in (('nariz_vasinho',S1,V1,O),('nariz_quebrado',S4,V4,O),('supercilio',S3,V3,c3),('boca',S4b,O,c4),('ponte_do_nariz',S5,V5,c5)): grava('T_ferida_sangue_'+n,s[0]*rosto/.4,hora(s),np.maximum(v/.12,0)); 
    grava('T_ferida_cortes',c3,c4,c5)
