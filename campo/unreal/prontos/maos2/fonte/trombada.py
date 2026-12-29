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
SOLA=((.206,.040,-.094),(.201,.061,-.094),(.143,.095,-.100),(.110,.092,-.102),(.142,.097,-.084),(-.033,.043,-.102),(-.056,.031,-.100),(-.076,.026,-.013),(-.068,.009,-.098),(-.084,-.013,-.015),(-.050,-.031,-.100),(-.069,-.044,-.013),(-.033,-.034,-.102),(-.034,-.063,.0),(.140,-.010,-.102),(.197,.019,-.096))  # contorno do sapato esquerdo no eixo do pé
RIG=dict(quadril=(110,9),joelho=(110,7),tornozelo=(60,3.5),lombar=(260,18),dorsal=(300,20),pescoco=(70,3.2),ombro=(90,5),cotovelo=(80,3),punho=(16,.7))
def modelo(caso,rotula=False):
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
        <body name="{L}canela" pos="{S(b-a)}"><joint name="{L}joelho" type="hinge" axis="{S(-eixo)}" stiffness="110" damping="7" armature=".01" limited="true" range="{-fl-.05:.3f} {2.5-fl:.3f}"/>{cap(b,c-v*.03,.084,b,k['canela'])}{f'<geom type="sphere" pos="{S(fr*.026)}" size=".088" mass="0"/><geom type="capsule" fromto="{S(v*.03+fr*.026)} {S(v*.16+fr*.026*.8)}" size=".082" mass="0"/>' if rotula else ''}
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
# ---------- a 15 por hora a pessoa está acordada e segura a chapa. O que ela faz por vontade própria entra como torque e força com limite:
# vira o tronco para o carro e dobra no capô, espalma e segura com as mãos, deixa a perna pendurada, e depois solta e senta
def rot(v,a): v=np.array(v,float)/np.linalg.norm(v); K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
s3=lambda t,a,b: (lambda x: x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a))))
def quer(M,R0,f,giro,pitch,tomba=0,lat=0):      # alvo: olhar para o carro (giro 0 a 1) e curvar a frente
    x=R0[:,0]*[1,1,0]; x/=np.linalg.norm(x); al=-f; an=np.arctan2(np.cross(x,al)[2],x@al); y=rot([0,0,1],an*giro); h=y@x; T_=rot(np.cross([0,0,1],lat),np.radians(tomba)) if tomba else np.eye(3); return T_@rot(np.cross([0,0,1],h),np.radians(pitch))@np.stack([h,np.cross([0,0,1],h),[0,0,1]],1)
def torque(M,W,w,kp,kd,lim):
    E=W@M.T; a=np.arccos(np.clip((np.trace(E)-1)/2,-1,1)); ax=np.array([E[2,1]-E[1,2],E[0,2]-E[2,0],E[1,0]-E[0,1]])/(2*np.sin(a)+1e-9); t=kp*a*ax-kd*w; n=np.linalg.norm(t); return t*min(1,lim/(n+1e-9))
C15=dict(lado=dict(agacha=600,giro=.80,bacia=(24,8),torax=(58,14),flexe=(38,30),segura=400,larga=(.74,1.02),joelho=(45,95),empurra=300,cai=26),frente=dict(giro=1,bacia=(24,8),torax=(56,14),flexe=(38,22),segura=310,larga=(.70,.92),joelho=(95,40),empurra=300,cai=26))
def acordado(m,d,t,caso,f,lat,P,A0,car,est):
    c=C15[caso]; b=lambda n:m.body(n).id; d.xfrc_applied[:]=0; z=np.array([0,0,1.]); v6=np.zeros(6)
    def vel(i): mujoco.mj_objectVelocity(m,d,mujoco.mjtObj.mjOBJ_BODY,i,v6,0); return v6[:3].copy(),v6[3:].copy()
    if t<.03: return
    vai=s3(t,.03,.30); volta=s3(t,.70,1.20); fim=1-s3(t,1.25,1.7)*.75
    for n,kp,kd,lim in(('bacia',260,26,150),('torax',260,24,130)):
        i=b(n); M=d.xmat[i].reshape(3,3)@A0[n]; g,pt=c['giro']*vai,c[n][0]*vai*(1-volta)+c[n][1]*volta; d.xfrc_applied[i,3:]=torque(M,quer(M,A0[n],f,g,pt,c['cai']*s3(t,.42,.85)*(1-.7*s3(t,1.15,1.6))+.01,lat),vel(i)[0],kp,kd,lim)*fim
    i=b('cabeca'); M=d.xmat[i].reshape(3,3)@A0['cabeca']; d.xfrc_applied[i,3:]=torque(M,quer(M,A0['torax'],f,c['giro']*vai,20*vai),vel(i)[0],16,1.4,11)*fim
    Rc=d.xmat[car].reshape(3,3)
    for k,L in enumerate('LR'):
        i=b(L+'mao'); M=d.xmat[i].reshape(3,3); R0=M; dd=R0@F(P['mao'+L]['d']); pp=R0@F(P['mao'+L]['p']); pal=d.xpos[i]+dd*.085; w,v=vel(i); rec=-(Rc.T@(pal-d.xpos[car]))[0]; solta_=c['larga'][k]
        if t>solta_:   # soltou: a esquerda procura o asfalto do lado para onde cai, a direita vem para o joelho
            g=s3(t,solta_,solta_+.22); pv=d.xpos[b('bacia')]; jo=d.xpos[b('Rcanela')]; co=d.xpos[b('Rcoxa')]
            alvo=pv+lat*.36+f*.06 if L=='L' else jo*.78+co*.22; alvo=alvo*[1,1,0]+z*.060 if L=='L' else alvo+z*.125
            F_=420*(alvo-pal)-24*v; nn=z if L=='L' else np.cross(np.cross(jo-co,z),jo-co); nn=nn/(np.linalg.norm(nn)+1e-9); d.xfrc_applied[i,:3]=F_*min(1,75/(np.linalg.norm(F_)+1e-9))*g
            tq=9*np.cross(pp,-nn)-.32*w; d.xfrc_applied[i,3:]=tq*min(1,7/(np.linalg.norm(tq)+1e-9))*g; continue
        zs=np.interp(rec,[x for x,_ in PERF[2:]],[h for _,h in PERF[2:]]); incl=(np.interp(rec+.05,[x for x,_ in PERF[2:]],[h for _,h in PERF[2:]])-np.interp(rec-.05,[x for x,_ in PERF[2:]],[h for _,h in PERF[2:]]))/.1; nn=z+f*incl; nn/=np.linalg.norm(nn)
        if L not in est and rec>.10 and pal[2]-zs<.075: est[L]=Rc.T@(pal-nn*(pal[2]-zs-.030)-d.xpos[car])
        alvo=Rc@est[L]+d.xpos[car] if L in est else d.xpos[car]+Rc@np.array([-.42,0,0])+np.array([0,0,.835])+np.cross(z,-f)*(.24 if L=='L' else -.24)+(d.xpos[b('bacia')]-d.xpos[car])@np.cross(z,-f)*np.cross(z,-f)
        vc=np.array(f)*d.qvel[m.joint('anda').dofadr[0]]; F_=(1500 if L in est else 220)*(alvo-pal)-(42 if L in est else 14)*(v-vc); n_=np.linalg.norm(F_); F_*=min(1,(230 if L in est else 60)/(n_+1e-9))*vai; d.xfrc_applied[i,:3]=F_
        tq=9*np.cross(pp,-nn)+3*np.cross(dd,(-f)-(-f@nn)*nn*1.)-.32*w; d.xfrc_applied[i,3:]=tq*min(1,8/(np.linalg.norm(tq)+1e-9))
    for L,fo in(('R',260),('L',150)):  # procura o chão com o pé: um raspa, o outro quase
        i=b(L+'pe'); w,v=vel(i); h=d.xpos[i][2]-.102; F_=np.array([0,0,-1600*max(0,h-(.0 if L=='R' else .05))-45*v[2]]); d.xfrc_applied[i,:3]=F_*min(1,fo/(abs(F_[2])+1e-9))*s3(t,.02,.08)*(1-s3(t,.75,1.0))
        if caso=='lado' and L=='R': d.xfrc_applied[i,:3]+=(-f*150+[0,0,-300])*s3(t,.02,.07)*(1-s3(t,.18,.27))  # sola agarra no asfalto: o pé fica para trás
        M=d.xmat[i].reshape(3,3)@base(P['pe'+L]); bico=np.radians(48)*min(1,max(0,h-.01)/.09)*(1 if L=='R' else .6); up=rot(M[:,1],bico)@z; tq=45*np.cross(M[:,2],up)-.6*w; d.xfrc_applied[i,3:]=tq*(1-s3(t,.8,1.1))  # no ar, o bico do pé desce e raspa
    d.xfrc_applied[b('bacia'),:3]+=lat*c['empurra']*s3(t,.34,.55)*(1-s3(t,.85,1.10)); d.xfrc_applied[b('bacia'),2]-=c.get('agacha',0)*s3(t,.02,.07)*(1-s3(t,.17,.27)); d.xfrc_applied[b('bacia'),2]+=c['segura']*s3(t,.30,.42)*(1-s3(t,.62,1.12))  # as pernas ainda aguentam: desce, não despenca
def roda(caso,kmh,solta,tom,mole=.05,dur=3.2,lado_carro=.22,freia=6.5,ver=False):
    x,B,T,H,P=modelo(caso,kmh>20); m=mujoco.MjModel.from_xml_string(x)
    if kmh>20:   # batida forte: chapa dura e passo menor, senão a perna entra no para-choque antes de o contato segurar
        m.opt.timestep=.00025; cg=[g for g in range(m.ngeom) if m.geom_bodyid[g]==m.body('carro').id]; m.geom_solref[cg]=[.001,1]; m.geom_solimp[cg,:3]=[.97,.995,.003]; m.geom_priority[cg]=1
    d=mujoco.MjData(m); mujoco.mj_forward(m,d); bid=lambda n:m.body(n).id; car=bid('carro'); pessoa=[i for i in range(1,m.nbody) if i!=car]
    # encosta o carro: anda até faltar 5 mm
    f=np.array([0,-1,0.]) if caso=='lado' else np.array([-1,0,0.]); lat=np.array([-1,0,0.]) if caso=='lado' else np.array([0,1.,0]); ini=-f*2.2-lat*lado_carro*(-1); ini[2]=0
    m.body_pos[car]=ini; g0=[g for g in range(m.ngeom) if m.geom_bodyid[g]==car]; gp=[g for g in range(m.ngeom) if m.geom_bodyid[g] in pessoa]; fr=np.zeros(6)
    for _ in range(12):
        mujoco.mj_forward(m,d); dm=min(mujoco.mj_geomDistance(m,d,a,b,3.0,fr) for a in g0 for b in gp); m.body_pos[car]+=f*(dm-.004)*(1 if dm>.004 else 1)
        if abs(dm-.004)<.002: break
    v0=kmh/3.6; d.qvel[0]=v0; K0=m.jnt_stiffness.copy(); D0=m.dof_damping.copy(); K0[m.joint('anda').id]=0; Q=[]; dt=m.opt.timestep; n=int(dur/dt); info={'toques':{},'fundo':0,'forca':0}; est={}; A0={'bacia':B,'torax':T,'cabeca':H}; ac=kmh<=20; jc=m.joint('anda').dofadr[0]; ch=m.geom('chao').id
    if ac:
        for L,g in zip('LR',C15[caso]['flexe']):
            j=m.joint(L+'quadril').qposadr[0]; q4=np.zeros(4); mujoco.mju_axisAngle2Quat(q4,B[:,1],-np.radians(g)); m.qpos_spring[j:j+4]=q4
    qs=m.qpos_spring.copy()
    for i in range(n):
        t=i*dt
        if ac:
            k=1.0; m.jnt_stiffness[:]=K0; m.dof_damping[:]=D0
            for j in range(m.njnt):
                nm=m.joint(j).name; fc=1
                if 'joelho' in nm: fc=.30+.10*s3(t,.6,1.0) 
                elif 'quadril' in nm: fc=.55*(1-.70*s3(t,.6,1.0))
                elif 'tornozelo' in nm: fc=.45 if t>1.1 else .18
                elif 'cotovelo' in nm or 'ombro' in nm: fc=.30
                m.jnt_stiffness[j]=K0[j]*fc; a=m.jnt_dofadr[j]; nd=3 if m.jnt_type[j]==1 else 1
                if nm!='anda' and m.jnt_type[j]!=0: m.dof_damping[a:a+nd]=D0[a:a+nd]*max(.45,fc)
            for L,a1 in zip('LR',C15[caso]['joelho']):   # desce com um joelho mais dobrado que o outro
                m.qpos_spring[m.joint(L+'joelho').qposadr[0]]=np.radians(a1)*s3(t,.45,.95)
            if i%2==0: acordado(m,d,t,caso,f,lat,P,A0,car,est)
        else: k=tom*(1-min(1,max(0,(t-solta*.55)/(solta*.45))))+mole
        if not ac: m.jnt_stiffness[:]=K0*k; m.dof_damping[:]=D0*max(.22,k**.5*.8)
        if d.qvel[jc]>0: d.qfrc_applied[jc]=-1040*freia*min(1,t/.15)
        else: d.qfrc_applied[jc]=0; d.qvel[jc]=0
        if i%round(.004/dt)==0:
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
        if kmh<=20:   # sola, bico do pé e ponta dos dedos do corpo desenhado passam da cápsula: sobe o que faltar para não entrar no asfalto
            for s_ in 'LR':
                M=R[b(s_+'pe')]@A0[s_+'pe']; h=float(xp[b(s_+'pe')][2]+min((M@np.array([x_,y_*(1 if s_=='L' else -1),z_]))[2] for x_,y_,z_ in SOLA)); e[s_+'pe']['p'][2]=round(e[s_+'pe']['p'][2]+max(0,-h),4)
                m_=e[s_+'mao']; h=min(m_['p'][2]+k_*m_['d'][2]+j_*m_['n'][2]-.008 for k_,j_ in((.0,.03),(.09,.04),(.15,.055),(.175,.062))); m_['p'][2]=round(m_['p'][2]+max(0,-h),4)
        q.append(e)
    # velocidade de cada osso ao soltar: linear na junta (m/s) e angular (rad/s), para o corpo solto continuar sem tranco
    def velo(solta):
      i=min(range(len(Q)),key=lambda i:abs(Q[i][0]-solta)); vel={}
      for n in ['bacia','lombo','torax','cabeca']+[s+x for s in 'LR' for x in('coxa','canela','pe','braco','ante','mao')]:
          w=(Q[i+1][2][b(n)]@Q[i-1][2][b(n)].T); a=np.arccos(np.clip((np.trace(w)-1)/2,-1,1)); ax=np.array([w[2,1]-w[1,2],w[0,2]-w[2,0],w[1,0]-w[0,1]])/(2*np.sin(a)+1e-12); dt=Q[i+1][0]-Q[i-1][0]; lin=(Q[i+1][1][b(n)]-Q[i-1][1][b(n)])/dt; an=ax*a/dt
          vel[n]={'v':un(lin),'w':[round(float(-an[0]),3),round(float(an[1]),3),round(float(-an[2]),3)]}
      return vel
    vel=velo(solta)
    if kmh<=20: info['antes']={'em':.45,'velocidades':velo(.45)}
    cm=np.array([x[6][b('bacia')] for x in Q]); f=np.array([0,-1,0]) if caso=='lado' else np.array([-1,0,0]); info['arremessado_m']=round(float((cm[-1]-cm[0])@f),2); info['v_corpo_max']=round(float(np.max(np.gradient(cm@f,1/250.))),2); info['alto_m']=round(float(cm[:,2].max()),2); info['fundo_mm']=round(info.pop('fundo')*1000,1); info.pop('forca'); info['carro_x0']=un(m.body_pos[b('carro')]); info['velocidades']=vel
    return {'info':info,'q':q}
MODPOS={}
for c in('lado','frente'):
    P=TQ[c]; hip=(F(P['L_Thigh'])+F(P['R_Thigh']))/2; lom=hip+base(P['bacia'])@[-.02,0,.13]; MODPOS[c]={'dor':lom*.5+F(P['peito_p'])*.5}
if __name__=='__main__':
    out={}
    for c in('lado','frente'):
        for v,s,tom in((15,1.50,1.0),(40,.10,.9)):
            r=grava(c,v,s,tom); out[f'{c}_{v}']=r; i=dict(r['info']); i.pop('velocidades'); i.pop('antes',0); print(i)
    json.dump(out,open(sys.argv[2],'w'))
