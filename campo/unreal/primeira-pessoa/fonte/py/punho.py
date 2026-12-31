from mao import *
kd=(W[:,MAOS].sum(1)>.4)[F].all(1)
print('eixos: quanto o eixo de dobrar de cada junta foge do eixo da fileira de nós (graus) e do dedo vizinho')
for k in K[1:]:
    print(k,[round(float(np.degrees(np.arccos(np.clip(abs(AX[N.index(k+'_'+s)][0]@row),0,1))))) for s in 'abc'], 'dorso x dorso da mão',[round(float(np.degrees(np.arccos(np.clip(AX[N.index(k+'_'+s)][1]@dor,-1,1))))) for s in 'abc'])
def pose(m,p,d,ab=0): 
    q=np.zeros(27); q[6:11]=[.2,.1,0,.3,.3]
    for i,k in enumerate(K[1:]): q[11+i*4:15+i*4]=[np.radians(m)-REP[k][0],np.radians([-5,-1,3,7][i])*(m<30),np.radians(p)-REP[k][1],np.radians(d)-REP[k][2]]
    q[:3]=0; return q
if __name__=='__main__':
    a=np.stack([u_h,row,dor],1)
    M=[]
    for n,(m,p,d) in enumerate(((10,15,8),(50,65,35),(75,95,50))):
        Y=(pele(fk(pose(m,p,d)),X,W))@a; foto('c%d'%n,[(Y,F[kd],(.55,.33,.23),.5)],[((.2,0,1),(110,0,0),520,55),((.3,0,-1),(110,0,0),520,55),((1,.25,.2),(100,0,-20),520,55),((.1,-1,.1),(110,0,-20),520,55)],560)
    import cv2; cv2.imwrite('/tmp/r/ab.jpg',np.hstack([cv2.imread('/tmp/r/c%d.jpg'%i) for i in range(3)]))
