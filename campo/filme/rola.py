# Física da lata: queda, quique e rolagem até a guia. Bullet, 960 passos/s, guarda 240 por segundo. Eixos z para cima.
import pybullet as B,numpy as np,json,sys
P0=json.load(open('lata240.json')); q0=np.array(P0['q'])
def conv(a): return np.array([a[0],-a[2],a[1]]),np.array([a[3],-a[5],a[4],a[6]])
p0,o0=conv(q0[0]); RB=.0342
def deitada(tom,vira):
    a=np.array([np.cos(tom)*np.cos(vira),np.cos(tom)*np.sin(vira),np.sin(tom)]); z=np.array([0,0,1.]); v=np.cross(z,a); w=1+z@a; q=np.array([*v,w]); return q/np.linalg.norm(q)
def corre(sem,ver=False):
    g=np.random.default_rng(sem); B.resetSimulation(); B.setGravity(0,0,-9.81); B.setTimeStep(1/960); B.setPhysicsEngineParameter(numSolverIterations=80,enableConeFriction=1)
    ang=np.arctan(.012)                                    # caimento da sarjeta
    ch=B.createMultiBody(0,B.createCollisionShape(B.GEOM_PLANE)); B.changeDynamics(ch,-1,lateralFriction=.55,restitution=.42,rollingFriction=0)
    B.setGravity(9.81*np.sin(ang)*g.uniform(-.2,.4),-9.81*np.sin(ang),-9.81)      # rola para a câmera, que fica em y negativo
    # guia de concreto
    yg=p0[1]-g.uniform(2.7,3.1); gx=B.createCollisionShape(B.GEOM_BOX,halfExtents=[6,.15,.02]); gu=B.createMultiBody(0,gx,basePosition=[p0[0],yg-.15,.02]); B.changeDynamics(gu,-1,lateralFriction=.6,restitution=.25)
    # pedrinhas do asfalto
    for _ in range(90):
        r=g.uniform(.0012,.0030); s=B.createCollisionShape(B.GEOM_SPHERE,radius=r); b=B.createMultiBody(0,s,basePosition=[p0[0]+g.uniform(-1.2,1.2),p0[1]-g.uniform(0,2.9),r*.05]); B.changeDynamics(b,-1,lateralFriction=.6,restitution=.2)
    sh=[B.GEOM_CYLINDER]*4; rr=[.0325,RB,RB,.0165]; hh=[.146,.004,.004,.020]; zz=[-.018,-.0925,.059,.082]
    c=B.createCollisionShapeArray(shapeTypes=sh,radii=rr,lengths=hh,halfExtents=[[0,0,0]]*4,collisionFramePositions=[[0,0,z] for z in zz]); bi=B.createCollisionShape(B.GEOM_CYLINDER,radius=.0074,height=.014)
    can=B.createMultiBody(.24,c,basePosition=p0.tolist(),baseOrientation=deitada(g.uniform(-.34,.34),g.uniform(-.16,.16)).tolist()); B.changeDynamics(can,-1,lateralFriction=.5,restitution=.42,rollingFriction=.00075,spinningFriction=.0006,linearDamping=.02,angularDamping=.03,localInertiaDiagonal=[8.2e-4,8.2e-4,1.55e-4])
    B.resetBaseVelocity(can,[g.uniform(-.12,.12),g.uniform(-1.9,-1.3),.15],[g.uniform(5,14),g.uniform(-1.2,1.2),g.uniform(-.9,.9)])
    Q=[];I=[];
    for i in range(int(7*960)):
        # líquido e bolinha: atrito viscoso com o giro próprio, um pouco irregular
        w=np.array(B.getBaseVelocity(can)[1]); B.applyExternalTorque(can,-1,(-w*4e-6).tolist(),B.WORLD_FRAME)
        B.stepSimulation()
        im=sum(k[9] for k in B.getContactPoints(can));
        if im>24: 
            if not I or i/960-I[-1][0]>.03: I.append([round(i/960,4),round(im/960/.24,2)])
        if i%4==0: a,b=B.getBasePositionAndOrientation(can); Q.append([*a,*b])
    return np.array(Q),I,yg
def avalia(Q,yg):
    p=Q[:,:3]; x,y,z,w=Q[:,3:].T; ax=np.stack([2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y)],1); t=np.arange(len(Q))/240; rol=(np.abs(ax[:,2])<.12)&(p[:,2]<.05); v=np.gradient(p[:,1],1/240)
    par=np.where(np.linalg.norm(p-p[-1],axis=1)>.002)[0]; par=par[-1]/240 if len(par) else 0; i0=np.argmax([rol[k:k+48].all() for k in range(len(rol)-48)])
    al=np.abs(ax[i0:,1]); return dict(rola=i0/240,para=par,dist=float(p[i0,1]-p[-1,1]),v0=float(-v[i0]),torto=float(al.max()),bico=float(ax[-1,0]),altura=float(ax[-1,2]),ybase=float(p[-1,1]-yg))
if __name__=='__main__':
    B.connect(B.DIRECT); R=[]
    for s in range(int(sys.argv[1]),int(sys.argv[2])):
        Q,I,yg=corre(s); a=avalia(Q,yg); R.append((s,a,I[:3]))
        if a['torto']<.30 and a['dist']>1.2 and a['para']<5.5: print(s,{k:round(v,2) for k,v in a.items()},I[:4],flush=True)
