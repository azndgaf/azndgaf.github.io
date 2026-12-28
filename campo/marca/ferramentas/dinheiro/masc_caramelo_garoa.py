import cv2,numpy as np
from talho import *
# caramelo
g=cv2.imread('caramelo.jpg'); g=cv2.resize(g,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); h,w=g.shape[:2]
lab=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32)
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8); bg=np.median(lab[:200,:200].reshape(-1,3),0); d=np.linalg.norm(lab-bg,axis=2)
m[d>38]=cv2.GC_PR_FGD; m[d>70]=cv2.GC_FGD; m[d<9]=cv2.GC_PR_BGD
s=w/664.; pol=lambda P,v:cv2.fillPoly(m,[np.int32(np.array(P)*s)],v)
pol([(300,330),(400,300),(470,420),(440,560),(385,670),(310,590),(290,420)],1); pol([(262,215),(345,112),(320,290),(258,300)],1); pol([(445,815),(485,815),(490,925),(440,925)],1)
m[:int(70*s)]=0; m[:,:int(50*s)]=0; m[:,int(560*s):]=0; m[int(945*s):]=0
cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); M=((m==1)|(m==3)).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(M); M=(l==1+np.argmax(st[1:,4])).astype(np.uint8); M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((9,9)))
M=cv2.GaussianBlur(M.astype(np.float32),(0,0),2); cv2.imwrite('caramelo_m.png',(M*255).astype(np.uint8))
o=(g*M[...,None]+60*(1-M[...,None])).astype(np.uint8); cv2.imwrite('m1.jpg',cv2.resize(o,None,fx=.5,fy=.5))
b=cv2.imread('garoa.jpg'); H,W=b.shape[:2]; q=W/740.
m=np.full((H,W),cv2.GC_PR_FGD,np.uint8); P=lambda L,v:cv2.fillPoly(m,[np.int32(np.array(L)*q)],v)
P([(0,0),(70,0),(150,5),(60,80),(22,160),(0,170)],0);P([(300,0),(740,0),(740,80),(690,90),(620,70),(560,75),(500,35),(400,8)],0); P([(740,300),(735,520),(660,530),(655,640),(610,650),(570,700),(565,770),(640,880),(650,987),(740,987)],0); P([(0,540),(66,540),(75,600),(130,740),(195,850),(195,900),(150,987),(0,987)],0)
P([(120,120),(300,90),(500,200),(560,600),(400,800),(200,780),(90,500),(60,300)],1)
cv2.grabCut(b,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); M=((m==1)|(m==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(M); M=(l==1+np.argmax(st[1:,4])).astype(np.uint8); M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((25,25))); M=cv2.GaussianBlur(M.astype(np.float32),(0,0),3); cv2.imwrite('garoa_m.png',(M*255).astype(np.uint8))
o=(b*M[...,None]+60*(1-M[...,None])).astype(np.uint8); cv2.imwrite('m2.jpg',cv2.resize(o,None,fx=.42,fy=.42))
