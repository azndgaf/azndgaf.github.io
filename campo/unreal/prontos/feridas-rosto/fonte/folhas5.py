# As folhas da volta 5. Rode para gravar em ../
from corte5 import *
c3=rasgo([(537,450,.6),(546,447.5,1.6),(556,448,2.3),(566,451.5,2.7),(574,457.5,2.3),(580,465,1.3),(583,472,.4)],3); c4=rasgo([(476,694,.6),(478.5,700,1.6),(478,707,1.9),(476,714,1.3),(474,720,.4)],5); c5=rasgo([(443,533,.5),(448,534,1.3),(454,535.5,2.0),(460,538,2.0),(465,541.5,1.3),(469,545,.4)],11)
S3=corre([(580,467,4,.6),(566,456,.5,.9)],40,22,larg=.44,boca=0,suor=.8); RE3=respingo(566,456,5,86,58,(-.12,-.05)); VV3=veu(566,520,20,42,81,.035); B3=esfrega(566,476,604,512,9,14,.04)
# nariz: o sangue junta DENTRO da narina e passa pela beirada de baixo
d1=narina(436.5,619.5,2.9,1.15,-8); d2=narina(483.5,620,2.1,.95,10); hz=lambda n,s:(np.maximum(s[0],n),np.where(n>.01,0,s[1]*.93+.07))
S1=hz(d1,corre([(438.5,622.5,1,.5)],38,5,larg=.52,prende=.80,limite=735,suor=.7)); B1=np.maximum(esfrega(440,655,368,638,5.5,4,.055),pingos(452,668,16,20,5,5,.3,.6)*.6)
S4a=corre([(483,622.5,1,.9)],92,41,larg=.74,boca=1.25,prende=.70,suor=1.3); S4c=corre([(438.5,622.5,1,.6)],26,5,larg=.50,boca=.8,prende=.92,suor=.9); S4=hz(np.maximum(d1,d2),poe_em_cima(S4a,S4c)); B4=np.maximum.reduce([esfrega(446,662,366,634,7,31,.06),esfrega(494,670,548,650,6,33,.04,.7),pingos(470,745,26,24,12,35)*.8])
S4b=corre([(476,717,1,.8)],9,24,larg=.42,boca=0,suor=1.2,limite=748); S5=corre([(465,543,1,.6)],22,8,larg=.40,boca=.5,prende=.9,limite=700,suor=1.); B5=np.maximum(esfrega(472,552,500,568,4,51,.035,.7),pingos(480,585,10,16,3,52,.3,.6)*.5)
a_,b_=P(454,815)[1],P(596,600)[0]; rosto=np.clip((a_+10-YY)/14,0,1)*np.clip((b_+16-XX)/22,0,1)
if __name__=='__main__':
    from ferida import pinta; _,Bx,I,_=pinta(); O=0*XX; hora=lambda s:np.where(s[0]*rosto>.006,s[1],1)
    def grava(n,*c):
        z=np.zeros((4096,2048,3),'f4'); z[V0:V0+H,U0:U0+W]=np.dstack(c[::-1])
        if 'sangue' in n: q=np.ones((4096,2048),'f4'); q[V0:V0+H,U0:U0+W]=c[1]; z[...,1]=q
        cv2.imwrite(f'../{n}.png',(z.clip(0,1)*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
    for n,s,v in (('nariz_vasinho',S1,B1),('nariz_quebrado',S4,B4),('supercilio',S3,B3),('boca',S4b,O),('ponte_do_nariz',S5,B5)): grava('T_ferida_sangue_'+n,s[0]*rosto/.4,hora(s),v/.12)
    grava('T_ferida_cortes',c3,c4,c5); grava('T_ferida_respingo_suor',RE3*rosto/.4,VV3/.05,O); grava('T_ferida_roxo_inchaco',O,np.max(list(Bx.values()),0),sum(I.values())/8)
