import pickle,json,numpy as np,cv2,sys
D=pickle.load(open('malha.pkl','rb')); T=np.load('terra.npz'); b=json.load(open('base.json')); p,x0,y1=b['p'],b['x0'],b['y1']; terra,rio,rep,serra=[T[k] for k in('terra','rio','rep','serra')]; H,W=terra.shape
from scipy.ndimage import distance_transform_edt as _e
rio=rio&(_e(~T['urb'])*p<420)
LG=dict(LOCAL=8.4,COLETORA=11,DIVISA=16,CONTORNO=16,ARTERIAL=16.4,MARGINAL=21,VTR=21,RODOVIA=21,SERRA=10); LG['VIA DE PEDESTRES']=5
CR=dict(LOCAL=(250,250,250),COLETORA=(255,255,255),DIVISA=(150,215,250),CONTORNO=(150,215,250),ARTERIAL=(130,205,250),MARGINAL=(90,170,245),VTR=(90,170,245),RODOVIA=(90,170,245),SERRA=(200,230,240)); CR['VIA DE PEDESTRES']=(215,215,215)
def vista(cx,cy,larg,w,h,ret=True):
    s=w/larg; X0=cx-larg/2; Y1=cy+larg*h/w/2; u=((X0+(np.arange(w)+.5)/s-x0)/p).astype(int).clip(0,W-1); v=((y1-(Y1-(np.arange(h)+.5)/s))/p).astype(int).clip(0,H-1); g=lambda A:A[v][:,u]
    im=np.zeros((h,w,3),np.uint8); im[:]=(96,66,30); im[g(terra)]=(176,190,197); im[g(serra)]=(110,140,108); im[g(rio)|g(rep)]=(150,140,80)
    pt=lambda l:np.round(np.c_[(l[:,0]-X0)*s,(Y1-l[:,1])*s]*16).astype(np.int32)
    vi=[a for a in D['ar'] if (np.abs(a[2][:,0]-cx)<larg*.75).any() and (np.abs(a[2][:,1]-cy)<larg*.75*h/w+200).any()]
    for ex,tt in((1.4,(0,)),(0,(0,)),(1.8,(1,3)),(0,(1,3))):
        for o in('VIA DE PEDESTRES','LOCAL','SERRA','COLETORA','DIVISA','CONTORNO','ARTERIAL','MARGINAL','VTR','RODOVIA'):
            for c,t,l in vi:
                if c==o and t in tt: cv2.polylines(im,[pt(l)],False,(60,60,60) if ex and tt!=(0,) else (120,125,130) if ex else CR[c],max(1,round(LG[c]*s+ex*2)),cv2.LINE_AA,4)
    for c,t,l in vi:
        if t==2: 
            q=pt(l)
            for k in range(0,len(q)-1): cv2.polylines(im,[q[k:k+2]],False,(200,60,160),2,cv2.LINE_AA,4)
    if ret:
        for q in D['ret']: 
            a=(int((q[0]-X0)*s),int((Y1-q[1])*s))
            if 0<a[0]<w and 0<a[1]<h: cv2.circle(im,a,max(4,int(9*s)),(60,60,230),2,cv2.LINE_AA)
    return im
if __name__=='__main__':
    J=b['jogo']; V=[(-2500,-1800,1700),(1700,2300,1700),(0,100,2600),(-1400,-900,1700),(2100,-900,1900),(-700,-7000,2600)]
    a=np.vstack([np.hstack([vista(*V[i],960,620),np.full((620,8,3),0,np.uint8),vista(*V[i+1],960,620)]) for i in(0,2,4)]); cv2.imwrite('/tmp/ol.jpg',a,[1,88])
