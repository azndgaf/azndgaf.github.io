#!/usr/bin/env python3
"""Trombada: 75 kg contra a frente medida do Tor Quintal (1.040 kg), MuJoCo. Parte da pose do susto (toque.json) e grava o corpo a 240 Hz.
uso: trombada.py toque.json saida.json"""
import mujoco, numpy as np, json, sys
from xml.sax.saxutils import quoteattr
TQ=json.load(open(sys.argv[1]))
F=lambda v: np.array([v[0],-v[1],v[2]],float)          # dado (y direita) <-> simulador (y esquerda)
def base(ax): x=F(ax[0]); z=F(ax[2]); return np.stack([x,np.cross(z,x),z],1)
S=lambda v: ' '.join(f'{a:.5f}' for a in v)
# frente do carro: (recuo a partir do para-choque, altura), medido por raio na malha tor-quintal-l0
PERF=[(.03,.18),(.0,.45),(.0,.52),(.04,.63),(.11,.71),(.21,.775),(.31,.815),(.51,.867),(.71,.905),(1.01,.945),(1.11,1.033),(1.51,1.257),(1.91,1.436),(2.6,1.443),(3.4,1.40)]
KG=dict(bacia=9.5,lombo=11,torax=20,cabeca=5.1,coxa=8.2,canela=3.4,pe=1.05,braco=2.1,ante=1.25,mao=.45)
RIG=dict(quadril=(110,9),joelho=(110,7),tornozelo=(60,3.5),lombar=(260,18),dorsal=(300,20),pescoco=(70,3.2),ombro=(90,5),cotovelo=(80,3),punho=(16,.7))
def modelo(caso):
    P=TQ[caso]; p={k:F(P[k]) for k in P if isinstance(P[k],list) and not isinstance(P[k][0],list)}
    B,T,H=base(P['bacia']),base(P['peito']),base(P['cabeca']); hip=(p['L_Thigh']+p['R_Thigh'])/2; ombro=F(P['peito_p']); lom=hip+B@[ -.02,0,.13]; dor=(lom*.5+ombro*.5); pes=p['Neck']; cab=p['Head']
    G=[]
    def cap(a,b,r,o,m,extra=''): return f'<geom type="capsule" fromto="{S(np.array(a)-o)} {S(np.array(b)-o)}" size="{r}" mass="{m}" {extra}/>'
    J=lambda n,t,extra='': f'<joint name="{n}" type="ball" stiffness="{RIG[t][0]}" damping="{RIG[t][1]}" armature=".01" {extra}/>'
    def perna(L):
        s=1 if L=='L' else -1; a,b,c=p[L+'_Thigh'],p[L+'_Calf'],p[L+'_Foot']; E=base(P['pe'+L]); u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); fl=np.arccos(np.clip(u@v,-1,1)); fr=E[:,0]; eixo=np.cross(u,fr); eixo-=u*(eixo@u); eixo/=np.linalg.norm(eixo)
        if np.dot(np.cross(u,v),eixo)>0: eixo=-eixo
        # flexão = girar a canela para trás em torno de -eixo
        f0=c+E@[-.045,0,-.056]; f1=c+E@[.145,0,-.060]; k=KG
        return f'''<body name="{L}coxa" pos="{S(a-hip)}">{J(L+'quadril','quadril','limited="true" range="0 1.9"')}{cap(a+u*.05,b-u*.03,.086,a,k['coxa'])}
        <body name="{L}canela" pos="{S(b-a)}"><joint name="{L}joelho" type="hinge" axis="{S(-eixo)}" stiffness="110" damping="7" armature=".01" limited="true" range="{-fl-.05:.3f} {2.5-fl:.3f}"/>{cap(b,c-v*.03,.084,b,k['canela'])}
        <body name="{L}pe" pos="{S(c-b)}">{J(L+'tornozelo','tornozelo','limited="true" range="0 .8"')}{cap(f0+E@[0,.018,0],f1+E@[0,.022,0],.042,c,k['pe']/2,'friction=".85 .01 .001"')}{cap(f0+E@[0,-.018,0],f1+E@[0,-.022,0],.042,c,k['pe']/2,'friction=".85 .01 .001"')}</body></body></body>'''
    def braco(L):
        a,b,c=p[L+'_UpperArm'],p[L+'_Forearm'],p[L+'_Hand']; u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); fl=np.arccos(np.clip(u@v,-1,1)); e=np.cross(u,v); e/=np.linalg.norm(e); d=F(P['mao'+L]['d']); k=KG
        return f'''<body name="{L}braco" pos="{S(a-dor)}">{J(L+'ombro','ombro','limited="true" range="0 2.2"')}{cap(a+u*.03,b,.043,a,k['braco'])}
        <body name="{L}ante" pos="{S(b-a)}"><joint name="{L}cotovelo" type="hinge" axis="{S(e)}" stiffness="80" damping="3" armature=".006" limited="true" range="{-fl:.3f} {2.6-fl:.3f}"/>{cap(b,c,.062,b,k['ante'])}
        <body name="{L}mao" pos="{S(c-b)}">{J(L+'punho','punho','limited="true" range="0 1.2"')}{cap(c+d*.04,c+d*.13,.040,c,k['mao'])}</body></body></body>'''
    car=[]; W=.56
    for (x0,z0),(x1,z1) in zip(PERF,PERF[1:]):
        L=np.hypot(x1-x0,z1-z0); a=np.arctan2(z1-z0,x1-x0); n=np.array([np.sin(a),-np.cos(a)]); m=np.array([(x0+x1)/2,(z0+z1)/2])+n*.05
        vid='name="vidro%d"'%len(car) if x0>=1.0 and x1<=1.95 and x0>1.05 else ''
        for y,w,rec,yaw in ((0,W,0,0),(W+.13,.14,.075,-.52),(-W-.13,.14,.075,.52)):
            rec=rec if x0<.5 else 0; yaw=yaw if x0<.12 else 0
            q=np.zeros(4); mujoco.mju_euler2Quat(q,np.array([0,-(np.pi-a) if False else a,yaw*1.0]),'ZYX' if False else 'zyx') if False else None
            Ry=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); Rz=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]]); R=Rz@Ry   # eixo x local desce ao longo do perfil, para trás
            R=Rz@np.stack([[-np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,-np.cos(a)]],1); mujoco.mju_mat2Quat(q,R.flatten()); car.append(f'<geom type="box" size="{L/2+.012:.4f} {w} .05" pos="{-m[0]-rec:.4f} {y} {m[1]:.4f}" quat="{S(q)}" class="carro"/>')
    yaw=-90 if caso=='lado' else 180
    return f'''<mujoco><option timestep=".0005" integrator="implicitfast" cone="elliptic" impratio="5"/><compiler angle="radian" autolimits="true"/>
    <default><geom condim="4" friction=".55 .01 .001" solref=".008 1" solimp=".92 .98 .002" contype="1" conaffinity="3"/><default class="carro"><geom contype="2" conaffinity="1" friction=".38 .01 .001" solref=".0045 1" solimp=".93 .99 .008" mass="1"/></default></default>
    <worldbody><geom name="chao" type="plane" size="60 60 .1" friction=".75 .01 .002" contype="2" conaffinity="1"/>
    <body name="carro" pos="0 0 0" euler="0 0 {np.radians(yaw)}"><joint name="anda" type="slide" axis="1 0 0"/><inertial pos="-1.9 0 .5" mass="1040" diaginertia="400 1400 1500"/>{''.join(car)}</body>
    <body name="bacia" pos="{S(hip)}"><freejoint/>{cap(hip+B@[-.02,.075,.03],hip+B@[-.02,-.075,.03],.112,hip,KG['bacia'])}
      <body name="lombo" pos="{S(lom-hip)}">{J('lombar','lombar','limited="true" range="0 .7"')}{cap(lom+T@[.005,.05,.05],lom+T@[.005,-.05,.05],.125,lom,KG['lombo'])}
      <body name="torax" pos="{S(dor-lom)}">{J('dorsal','dorsal','limited="true" range="0 .7"')}{cap(dor+T@[.0,.075,.02],dor+T@[.0,-.075,.02],.130,dor,KG['torax']*.55)}{cap(dor+T@[-.005,.10,.115],dor+T@[-.005,-.10,.115],.098,dor,KG['torax']*.45)}
        <body name="cabeca" pos="{S(pes-dor)}">{J('pescoco','pescoco','limited="true" range="0 1.0"')}{cap(cab+H@[.030,0,.055],cab+H@[.034,0,.115],.120,pes,KG['cabeca'],'name="cranio"')}</body>
        {braco('L')}{braco('R')}</body></body>{perna('L')}{perna('R')}</body></worldbody>
    <contact>{''.join(f'<exclude body1="{a}" body2="{b}"/>' for a,b in [('bacia','torax'),('torax','Lante'),('torax','Rante'),('lombo','Lcoxa'),('lombo','Rcoxa'),('Lcoxa','Rcoxa'),('lombo','Lbraco'),('lombo','Rbraco'),('cabeca','Lbraco'),('cabeca','Rbraco'),('Lcanela','Rcanela'),('Lpe','Rpe'),('Lcanela','Rpe'),('Rcanela','Lpe')])}</contact></mujoco>''',B,T,H,P
def roda(caso,kmh,solta,tom,mole=.05,dur=3.2,lado_carro=.22,freia=6.5,ver=False):
    x,B,T,H,P=modelo(caso); m=mujoco.MjModel.from_xml_string(x); d=mujoco.MjData(m); mujoco.mj_forward(m,d); bid=lambda n:m.body(n).id; car=bid('carro'); pessoa=[i for i in range(1,m.nbody) if i!=car]
    # encosta o carro: anda até faltar 5 mm
    f=np.array([0,-1,0.]) if caso=='lado' else np.array([-1,0,0.]); lat=np.array([-1,0,0.]) if caso=='lado' else np.array([0,1.,0]); ini=-f*2.2-lat*lado_carro*(-1); ini[2]=0
    m.body_pos[car]=ini; g0=[g for g in range(m.ngeom) if m.geom_bodyid[g]==car]; gp=[g for g in range(m.ngeom) if m.geom_bodyid[g] in pessoa]; fr=np.zeros(6)
    for _ in range(12):
        mujoco.mj_forward(m,d); dm=min(mujoco.mj_geomDistance(m,d,a,b,3.0,fr) for a in g0 for b in gp); m.body_pos[car]+=f*(dm-.004)*(1 if dm>.004 else 1)
        if abs(dm-.004)<.002: break
    v0=kmh/3.6; d.qvel[0]=v0; K0=m.jnt_stiffness.copy(); D0=m.dof_damping.copy(); K0[m.joint('anda').id]=0; Q=[]; dt=m.opt.timestep; n=int(dur/dt); info={'toques':{},'fundo':0,'forca':0}; t0=None; jc=m.joint('anda').dofadr[0]; ch=m.geom('chao').id
    for i in range(n):
        t=i*dt; k=tom*(1-min(1,max(0,(t-solta*.55)/(solta*.45))))+mole; m.jnt_stiffness[:]=K0*k; m.dof_damping[:]=D0*max(.22,k**.5*.8)
        if d.qvel[jc]>0: d.qfrc_applied[jc]=-1040*freia*min(1,t/.15)
        else: d.qfrc_applied[jc]=0; d.qvel[jc]=0
        if i%8==0:
            Q.append((t,d.xpos.copy(),d.xmat.reshape(-1,3,3).copy(),d.cvel.copy(),d.qpos[0],d.qvel[jc],d.subtree_com.copy()))
        mujoco.mj_step(m,d)
        for c in d.contact[:d.ncon]:
            a,b=m.geom_bodyid[c.geom1],m.geom_bodyid[c.geom2]
            if car in (a,b): o=m.body(b if a==car else a).name; info['toques'].setdefault(o,round(t,4)); info['fundo']=max(info['fundo'],-c.dist)
            elif ch in (c.geom1,c.geom2):
                o=m.body(b if c.geom1==ch else a).name
                if o in('cabeca','torax','bacia','Lmao','Rmao'): info['toques'].setdefault('chao_'+o,round(t,3))
    info.update(caso=caso,kmh=kmh,solta=solta); return m,Q,info,(B,T,H,P)
def grava(caso,kmh,solta,tom,**k):
    m,Q,info,(B,T,H,P)=roda(caso,kmh,solta,tom,**k); b=lambda n:m.body(n).id; un=lambda v:[round(float(v[0]),4),round(float(-v[1]),4),round(float(v[2]),4)]
    A0={'bacia':B,'torax':T,'cabeca':H,'Lpe':base(P['peL']),'Rpe':base(P['peR'])}; q=[]
    for t,xp,R,cv,cx,cv1,com in Q:
        e={'t':round(t,4),'carro':round(float(cx),4),'v_carro':round(float(cv1),3)}
        for n in('bacia','torax','cabeca','Lpe','Rpe'):
            M=R[b(n)]@A0[n]; e[n]={'p':un(xp[b(n)]),'fr':un(M[:,0]),'ci':un(M[:,2])}
        e['peito_p']=un(xp[b('torax')]+R[b('torax')]@(F(P['peito_p'])-np.array(MODPOS[caso]['dor'])))
        for L in 'LR':
            e[L+'canela']=un(xp[b(L+'canela')]); e[L+'ante']=un(xp[b(L+'ante')]); e[L+'mao']={'p':un(xp[b(L+'mao')]),'d':un(R[b(L+'mao')]@F(P['mao'+L]['d'])),'n':un(R[b(L+'mao')]@F(P['mao'+L]['p']))}
            e[L+'coxa']=un(xp[b(L+'coxa')]); e[L+'braco']=un(xp[b(L+'braco')])
        q.append(e)
    # velocidade de cada osso ao soltar: linear na junta (m/s) e angular (rad/s), para o corpo solto continuar sem tranco
    i=min(range(len(Q)),key=lambda i:abs(Q[i][0]-solta)); vel={}
    for n in ['bacia','lombo','torax','cabeca']+[s+x for s in 'LR' for x in('coxa','canela','pe','braco','ante','mao')]:
        w=(Q[i+1][2][b(n)]@Q[i-1][2][b(n)].T); a=np.arccos(np.clip((np.trace(w)-1)/2,-1,1)); ax=np.array([w[2,1]-w[1,2],w[0,2]-w[2,0],w[1,0]-w[0,1]])/(2*np.sin(a)+1e-12); dt=Q[i+1][0]-Q[i-1][0]; lin=(Q[i+1][1][b(n)]-Q[i-1][1][b(n)])/dt; an=ax*a/dt
        vel[n]={'v':un(lin),'w':[round(float(-an[0]),3),round(float(an[1]),3),round(float(-an[2]),3)]}
    cm=np.array([x[6][b('bacia')] for x in Q]); f=np.array([0,-1,0]) if caso=='lado' else np.array([-1,0,0]); info['arremessado_m']=round(float((cm[-1]-cm[0])@f),2); info['v_corpo_max']=round(float(np.max(np.gradient(cm@f,1/250.))),2); info['alto_m']=round(float(cm[:,2].max()),2); info['fundo_mm']=round(info.pop('fundo')*1000,1); info.pop('forca'); info['carro_x0']=un(m.body_pos[b('carro')]); info['velocidades']=vel
    return {'info':info,'q':q}
MODPOS={}
for c in('lado','frente'):
    P=TQ[c]; hip=(F(P['L_Thigh'])+F(P['R_Thigh']))/2; lom=hip+base(P['bacia'])@[-.02,0,.13]; MODPOS[c]={'dor':lom*.5+F(P['peito_p'])*.5}
if __name__=='__main__':
    out={}
    for c in('lado','frente'):
        for v,s,tom in((15,.45,1.0),(40,.10,.9)):
            r=grava(c,v,s,tom); out[f'{c}_{v}']=r; i=dict(r['info']); i.pop('velocidades'); print(i)
    json.dump(out,open(sys.argv[2],'w'))
