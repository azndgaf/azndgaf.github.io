# O corte cresce com a briga, numa folha só; e cada golpe corta de um jeito.
from folhas5 import *; import sys
B=[(537,450,.6),(546,447.5,1.6),(556,448,2.3),(566,451.5,2.7),(574,457.5,2.3),(580,465,1.3),(583,472,.4)]
def cresce(k,ini,fim): return [(x,y,w*k) for x,y,w in ini+B[1:-1]+fim]
g1=rasgo(B,3); g2=np.maximum(rasgo(cresce(1.5,[(531,453,.6)],[(584,474,1.),(585,481,.4)]),3),rasgo([(562,450,.8),(565,443,1.3),(570,437,.5)],8))
g3=np.maximum.reduce([rasgo(cresce(1.95,[(523,457,.5),(530,453.5,1.1)],[(585,475,1.5),(586,486,1.0),(584,495,.4)]),3),rasgo([(560,451,1.4),(564,442,2.2),(571,433,1.4),(575,428,.4)],8),rasgo([(546,450,1.),(543,457,1.3),(538,463,.4)],9)])
prog=np.maximum.reduce([np.where(g1>.02,.66+.34*g1,0),np.where(g2>.02,.33+.33*g2,0),.33*g3])       # folha única: quanto mais pancada, mais ela revela
nivel=lambda d:np.clip((prog-(1-d))/.34,0,1)
cot=rasgo([(528,425,.4),(535,432,1.8),(544,440,3.0),(554,448.5,3.7),(563,458,3.2),(570,467,1.9),(574,475,.4)],31,1.0)        # cotovelo: diagonal, fundo, mais reto
def lamina(p,sem): return corte([(x,y,w) for x,y,w in p],sem,.015)
lam=lamina([(515,560,.3),(528,573,1.1),(543,590,1.9),(557,609,2.2),(567,628,1.6),(573,645,.4)],41)                                   # lâmina: fino, comprido, beirada limpa, abre no meio
fio=lambda *a,**k:corre(*a,**k)
F2=fio([(585,477,3,.8),(568,459,1,1.5)],62,25,larg=.56,boca=0,suor=1.1); F3=fio([(585,492,3,1.),(566,462,2,3.),(541,462,.8,.8)],105,29,larg=.66,boca=0,suor=1.3); FC=fio([(573,474,3,.9),(560,461,1.5,2.)],100,33,larg=.66,boca=0,suor=1.2); FL=fio([(573,645,5,.6),(553,606,.35,.6)],40,43,larg=.44,boca=0,suor=.6)
if __name__=='__main__':
    import prova5 as Q; c_=Q.cena; O=np.zeros((H,W),'f4'); V=[(.9,560,462,32,18),(.6,566,556,28,22)]; r=rosto*(XX<P(601,600)[0])
    k=[c_(nivel(.34),1,S3[0]*r,O,VV3*.4*r,V,[(.45,554,508,28,13),(.3,556,470,30,11)],[(2.8,556,462,26,13)],fecha=.25),
       c_(nivel(.67),1,np.maximum(F2[0],RE3)*r,B3,VV3*1.0*r,V+[(.5,556,480,36,30)],[(.75,554,508,31,15),(.6,556,470,33,13)],[(4.2,556,464,28,14),(2.8,568,556,24,18)],fecha=.7),
       c_(nivel(1.),1,np.maximum.reduce([F3[0],RE3,respingo(560,470,6,70,75)])*r,B3*1.2,VV3*1.6*r,V+[(.9,556,490,40,40)],[(1.05,554,508,33,18),(.9,556,470,35,15),(.4,570,556,26,20)],[(5.6,556,466,30,16),(4.2,566,552,28,22)],fecha=1.),
       c_(cot,1,FC[0]*r,O,VV3*.5*r,[(.7,556,452,30,24)],[(.4,556,470,28,14)],[(2.4,556,456,26,18)],fecha=.3),
       c_(lam,1,FL[0]*r,O,None,[(.25,548,600,22,34)],[],[(.6,546,600,14,26)])]
    J=[(840,150)]*3+[(820,60),(780,440)]; cv2.imwrite('../piora-e-tipos.jpg',np.hstack([cv2.resize(q[y:y+620,x:x+370],(400,670),interpolation=2) for q,(x,y) in zip(k,J)]),[1,92])
    def grava(n,*c):
        z=np.zeros((4096,2048,3),'f4'); z[V0:V0+H,U0:U0+W]=np.dstack(c[::-1]); cv2.imwrite(f'../{n}.png',(z.clip(0,1)*255+.5).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
    h_=lambda s:np.where(s[0]*r>.006,s[1],1); grava('T_ferida_cortes_piora',prog,cot,O); grava('T_ferida_sangue_piora_espessura',F3[0]*r/.4,FC[0]*r/.4,O); grava('T_ferida_sangue_piora_hora',h_(F3),h_(FC),O)
