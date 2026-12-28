import cv2,numpy as np
def gc(n,ret,fg=(),bg=(),it=6,pre=None):
    g=cv2.imread(n+'.jpg'); h,w=g.shape[:2]; f=1024/w; s=cv2.resize(g,(1024,int(h*f)),interpolation=cv2.INTER_AREA); m=np.full(s.shape[:2],cv2.GC_BGD,np.uint8); x0,y0,x1,y1=ret; m[y0:y1,x0:x1]=cv2.GC_PR_FGD
    if pre is not None: m=pre(s,m)
    for P in fg: cv2.fillPoly(m,[np.int32(P)],cv2.GC_FGD)
    for P in bg: cv2.fillPoly(m,[np.int32(P)],cv2.GC_BGD)
    cv2.grabCut(s,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); o=((m==1)|(m==3)).astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(o); o=(l==1+np.argmax(st[1:,4])).astype(np.uint8); inv=1-o; k,l,st,_=cv2.connectedComponentsWithStats(inv); 
    for i in range(1,k):
        if st[i,4]<700: o[l==i]=1
    a=cv2.GaussianBlur(o.astype(np.float32),(0,0),1.6); a=np.clip((a-.5)*2.2+.5,0,1); cv2.imwrite(n+'_m.png',(a*255).astype(np.uint8)); v=(s*a[...,None]+np.array([200,60,200])*(1-a[...,None])).astype(np.uint8); return cv2.resize(v,(640,int(640*v.shape[0]/1024)))[:480]
R=[]
def beta(s,m): L=cv2.GaussianBlur(s.max(2),(0,0),2); m[L>40]=cv2.GC_FGD; m[L<22]=cv2.GC_BGD; return m
R.append(gc('beta',(230,140,900,640),pre=beta))
R.append(gc('pombo_b',(50,90,770,835),fg=[[(500,140),(640,170),(560,420),(560,700),(120,700),(130,520),(330,420)]],bg=[[(612,258),(584,266),(556,312),(543,350),(540,395),(549,440),(558,466),(700,470),(720,262)]]))
R.append(gc('galinha',(60,20,990,683),fg=[[(180,170),(260,230),(500,420),(760,470),(800,640),(300,660),(200,480)],[(120,110),(200,110),(200,200),(130,190)]],bg=[[(1000,0),(1023,0),(1023,330),(1000,330)],[(330,60),(335,215),(400,322),(520,372),(730,382),(790,326),(850,272),(860,60)],[(40,300),(168,320),(180,400),(182,480),(204,552),(296,683),(40,683)],[(862,655),(965,630),(965,683),(850,683)]]))
R.append(gc('gorila',(90,15,1010,683),fg=[[(400,80),(650,80),(700,300),(690,560),(960,670),(130,670),(330,400)]]))
R.append(gc('gato',(370,300,870,580),fg=[[(420,440),(520,340),(690,350),(840,400),(740,540),(400,560)]],bg=[[(824,490),(850,468),(870,560),(806,532),(784,512)]]))
R.append(gc('piranha',(50,20,950,640),fg=[[(110,250),(300,110),(600,110),(860,260),(900,380),(700,560),(300,560),(130,400)]],bg=[[(98,120),(186,120),(184,172),(135,200),(103,204)]]))
R=[cv2.copyMakeBorder(r,0,480-r.shape[0],0,0,cv2.BORDER_CONSTANT) for r in R]; cv2.imwrite('/tmp/ms.jpg',np.vstack([np.hstack(R[:3]),np.hstack(R[3:])]))
