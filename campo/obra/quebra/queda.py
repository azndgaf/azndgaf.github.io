# O poste cai por física (MuJoCo): 3 pedaços, cacos, transformador, luminária, fios como cabo que só puxa e arrebenta. Uso: queda.py carro|livre  -> /tmp/q/queda_X.pkl com a posição de cada peça a 60 quadros por segundo
import sys,pickle,bpy,numpy as np,mujoco,math
CASO=sys.argv[1]; LIB=float(sys.argv[3]) if len(sys.argv)>3 else .5; S='/tmp/q/'; R=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 5); ra=CASO=='rachado'; ce=CASO in('carro','rachado')
bpy.ops.wm.open_mainfile(filepath=S+'pecas.blend'); D=pickle.load(open(S+'poste.pkl','rb')); cacos=sorted(o.name for o in bpy.data.objects if o.name.startswith('caco_'))
def vert(n): m=bpy.data.objects[n].data; v=np.zeros(len(m.vertices)*3); m.vertices.foreach_get('co',v); return v.reshape(-1,3)
raio=lambda z:.165-.065*z/9.2
def cil(z0,z1,r,ro): m=math.pi*(r*r-max(0,r-.054)**2)*(z1-z0)*2500; return f'<geom type="cylinder" fromto="0 0 {z0} 0 0 {z1}" size="{r}" mass="{m}"/>'
ass=''; cor=''; CC={}
for n in cacos: v=vert(n); c=v.mean(0); CC[n]=c; v=(v-c)*.95; v=v[R.choice(len(v),min(400,len(v)),False)]; ass+=f'<mesh name="{n}" vertex="{" ".join(f"{x:.4f}" for x in v.ravel())}"/>'; cor+=f'<body name="{n}" pos="{c[0]} {c[1]} {c[2]}"><freejoint/><geom type="mesh" mesh="{n}" density="2400" friction=".85 .01 .002" contype="2" conaffinity="2" solref=".02 1.2" margin=".001"/></body>'
def casco(n,g,mk): v=vert(n); v=v[v[:,1]<-.24] if n=='g_luminaria' else v; v=v[R.choice(len(v),min(3000,len(v)),False)]; return f'<mesh name="{g}" vertex="{" ".join(f"{x:.4f}" for x in v.ravel())}"/>'
ass+=casco('g_trafo','mtrafo',0)+casco('g_luminaria','mlum',0)+casco('g_caixa','mcaixa',0)+casco('g_cruzeta_alta','mca',0)+casco('g_cruzeta_chaves','mch',0)+casco('g_armacao','mar',0)
MG=lambda n,m_,e='': f'<geom type="mesh" mesh="{n}" mass="{m_}" {e}/>'
troncos=''.join(cil(a,b,raio((a+b)/2),1) for a,b in((.66,1.7),(1.7,2.7),(2.7,3.66))); ponta=''.join(cil(a,b,raio((a+b)/2),1) for a,b in((3.76,5),(5,6.4),(6.4,7.8),(7.8,9.2)))
XC=-1.89 if ra else -1.665; carro=f'''<body name="carro" mocap="true" pos="-30 0 0"><geom type="box" pos="1.33 0 0.54" size="0.13 0.7 0.26" solref="0.03 1.2"/><geom type="box" pos="0.8999999999999999 0 0.67" size="0.3 0.74 0.39" solref="0.05 1.2"/><geom type="box" pos="-0.3 0 0.705" size="0.8999999999999999 0.66 0.42499999999999993" solref="0.05 1.2"/><geom type="box" pos="-1.475 0 0.615" size="0.275 0.74 0.33499999999999996" solref="0.03 1.2"/></body>''' if ce else ''
wires=[('mt%d'%i,(D['XM'],y,z),6500) for i,(y,z) in enumerate(D['MT'])]+[('bt%d'%i,(0,y,z),3200) for i,(y,z) in enumerate(D['BT'])]+[('tel%d'%i,(0,-.22,z),4800) for i,z in enumerate((5.55,5.35,5.12,4.98))]
sit=''.join(f'<site name="{n}" pos="{p[0]} {p[1]} {p[2]}"/>' for n,p,_ in wires); anc='';ten=''
for n,p,F in wires:
    for s in(-1,1): anc+=f'<site name="{n}{s}" pos="{s*35} {p[1]} {p[2]}"/>'; L=35-s*p[0]; fo=(R.uniform(1.5,4.5) if s>0 else .3) if ce else R.uniform(.25,.6)+(.35 if n[0]=='t' else .1); ten+=f'<spatial name="{n}_{s}" stiffness="{9000 if n[0]!="t" else 14000}" damping="{12}" springlength="0 {L+fo}"><site site="{n}"/><site site="{n}{s}"/></spatial>'
rim=''.join(f'<geom type="capsule" name="rim{i}" fromto="{.13*math.cos(a)} {.13*math.sin(a)} .30 {.13*math.cos(a)} {.13*math.sin(a)} {h-.025}" size=".025"/>' for i,(a,h) in enumerate((2*math.pi*i/10,.42+.17*max(0,math.cos(2*math.pi*i/10))**.6) for i in range(10)))
XML=f'''<mujoco><option timestep=".001" integrator="implicitfast" cone="elliptic" impratio="5"/><size memory="400M"/><default><geom friction=".75 .01 .002" solref=".008 1.0" condim="4"/></default><asset>{ass}</asset><worldbody><geom name="chao" contype="3" conaffinity="3" type="plane" size="40 40 .1" friction=".7 .01 .004"/>
<geom name="toco" type="cylinder" fromto="0 0 -.2 0 0 .42" size=".160"/>{rim}{anc}{carro}
<body name="tronco"><freejoint/>{troncos}<geom type="cylinder" fromto=".1036 -.0739 .7 .0990 -.0706 3.6" size=".0165" mass="1"/></body>
<body name="ponta"><freejoint/>{ponta}{MG('mca',28)}{MG('mch',22)}{MG('mcaixa',4)}{MG('mar',6)}{sit}</body>
<body name="trafo"><freejoint/>{MG('mtrafo',358)}</body>
<body name="luminaria"><joint type="free" armature=".05" damping="1.2"/>{MG('mlum',14,'solref=".02 1.4"')}</body>{cor}</worldbody>
<tendon>{ten}</tendon><equality><connect name="pe" body1="tronco" anchor="{'-.05' if ce else '0'} 0 .62" solref=".02 1"/><weld name="meio" body1="tronco" body2="ponta" solref=".004 1"/><connect name="ferro" body1="tronco" body2="ponta" anchor="0 0 3.71" solref=".06 1.2" active="false"/><weld name="trafo" body1="ponta" body2="trafo" solref=".006 1"/><weld name="lum" body1="ponta" body2="luminaria" solref=".006 1"/></equality></mujoco>'''
m=mujoco.MjModel.from_xml_string(XML); d=mujoco.MjData(m); mujoco.mj_forward(m,d); bid=lambda n:mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_BODY,n); eid=lambda n:mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_EQUALITY,n); nomes=['tronco','ponta','trafo','luminaria']+cacos; B={n:bid(n) for n in nomes}; dof={n:m.body_dofadr[B[n]] for n in nomes}; qa={n:m.jnt_qposadr[m.body_jntadr[B[n]]] for n in nomes}
# o anexo de cada solda é a posição de inteiro
def vel(n,v,w=(0,0,0)): # velocidade do centro de massa
    k=dof[n]; c=d.xipos[B[n]]-d.xpos[B[n]]; Rm=d.xmat[B[n]].reshape(3,3); d.qvel[k:k+3]=np.array(v)-np.cross(w,c); d.qvel[k+3:k+6]=Rm.T@np.array(w)
TI=.25 if ce else .05; T=6.5; FPS=60; quad=[]; ev=[]; vivos={t:True for t in range(m.ntendon)}; forca={}
for n,p,F in wires:
    for s in(-1,1): forca[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_TENDON,f'{n}_{s}')]=(n,s,F*R.uniform(.75,1.15)*(.28 if ce and s>0 else 1))
Vc=12.5 if ra else 18.; parado=False; b_solta=False
def car_x(t):   # vem a 65 km/h, 0,11 s para parar
    if t<TI: return XC-.40-Vc*(TI-t)
    u=min(1,(t-TI)/.11); return XC-.40+.40*(1-(1-u)**2)
GC={c:m.body_geomadr[B[c]] for c in cacos}; CH=mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_GEOM,'chao')
# bits: 1 = mundo e peças grandes; 2 = caco com chão. O caco só bate no poste depois de sair dele
m.geom_contype[CH]=3; m.geom_conaffinity[CH]=3
def liga(c,b):
    if b==3: m.geom_contype[GC[c]]=3; m.geom_conaffinity[GC[c]]=3; m.body_contype[B[c]]=3; m.body_conaffinity[B[c]]=3
TG=[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_GEOM,n) for n in ['toco']+['rim%d'%i for i in range(10)]]
if ra:
    for n in('tronco','ponta','trafo','luminaria'):
        for g_ in range(m.body_geomadr[B[n]],m.body_geomadr[B[n]]+m.body_geomnum[B[n]]): m.geom_contype[g_]=m.geom_conaffinity[g_]=0
        m.body_contype[B[n]]=m.body_conaffinity[B[n]]=0
cont_g={g:m.geom_bodyid[g] for g in range(m.ngeom)}
print('massa',{n:round(float(m.body_mass[B[n]])) for n in nomes[:4]})
solto=False; tp=None; adr=[]; adb=[]; tsol=None; congela=[c for c in cacos]
for c in cacos: m.body_gravcomp[B[c]]=1
q0=d.qpos.copy(); fica=[c for c in cacos if c[5]=='a' and d.xipos[B[c]][0]>.015]
for k in range(int(T/m.opt.timestep)):
    t=d.time
    if ce: d.mocap_pos[0]=[car_x(t),.0,0]
    if ra and k==0:
        for e_ in range(m.neq): d.eq_active[e_]=0
    if t<TI: d.qpos[:]=q0; d.qvel[:]=0
    elif not solto:   # a batida: o pé vai com o carro, os cacos espirram de lado
        solto=True; ev.append((t,'batida'))
        w=np.array([.06,-.62,0]) if ce else np.array([.62,-.10,0])
        for n in('tronco','ponta','trafo','luminaria'): c=d.xipos[B[n]]; vel(n,np.cross(w,c-np.array([0,0,.6])),w)
        for c in cacos:
            m.body_gravcomp[B[c]]=0 if c[5]=='a' else 1
            if c[5]=='a': p=d.xipos[B[c]]; e=np.array([p[0],p[1],0]); e/=np.linalg.norm(e); l=np.sign(e[1]) if abs(e[1])>.15 else R.choice((-1,1)); vel(c,[R.uniform(-.6,1.2)+(e[0] if e[0]>0 else -.2)*1.5,l*R.uniform(.2,1.9)*R.uniform(.5,1),R.uniform(0,1.6)],R.normal(0,5,3))
    if ra and solto:   # torto, pendurado nos fios: chicoteia e para em 6,5 graus
        u=t-TI; an=math.radians(6.5)*(1-math.exp(-u*3.2)*math.cos(u*7.5)); ax=np.array([.10,-1,0])/np.linalg.norm([.10,-1,0]); qq=np.r_[math.cos(an/2),ax*math.sin(an/2)]; Rm=np.zeros(9); mujoco.mju_quat2Mat(Rm,qq); pv=np.array([-.03,0,.60]); po=pv-Rm.reshape(3,3)@pv
        for n in('tronco','ponta','trafo','luminaria'): d.qpos[qa[n]:qa[n]+7]=np.r_[po,qq]; d.qvel[dof[n]:dof[n]+6]=0
        for c in cacos:
            if c in fica: d.qpos[qa[c]:qa[c]+7]=q0[qa[c]:qa[c]+7]; d.qvel[dof[c]:dof[c]+6]=0
    if not b_solta and solto:
        for c in cacos:
            if c[5]=='b':   # vão com o poste até a segunda quebra
                k_=qa[c]; j_=qa['tronco']; Rm=d.xmat[B['tronco']].reshape(3,3); d.qpos[k_:k_+3]=d.qpos[j_:j_+3]+Rm@CC[c]; d.qpos[k_+3:k_+7]=d.qpos[j_+3:j_+7]; jd=dof['tronco']; w_=Rm@d.qvel[jd+3:jd+6]; d.qvel[dof[c]:dof[c]+3]=d.qvel[jd:jd+3]+np.cross(w_,Rm@CC[c]); d.qvel[dof[c]+3:dof[c]+6]=d.qvel[jd+3:jd+6]
    mujoco.mj_step(m,d)
    for n,vm in(('trafo',2.6),('luminaria',4.)):
        if not d.eq_active[eid('trafo' if n=='trafo' else 'lum')] and solto and not ra: k_=dof[n]; a=np.linalg.norm(d.qvel[k_:k_+2]); a>vm and d.qvel.__setitem__(slice(k_,k_+2),d.qvel[k_:k_+2]*(vm+(a-vm)*.97)/a)
    if ce and not ra and b_solta and t>tb+.12: k_=dof['tronco']; d.qvel[k_:k_+6]*=.975   # afundou no teto: a lata segura
    if solto and t>TI+.35:
        for c in cacos:   # ninguém fica dentro do toco
            k_=qa[c]; x_,y_,z_=d.xipos[B[c]]; r_=math.hypot(x_,y_)
            if c not in(fica if ra else []) and z_<.72 and r_<.235: d.qpos[k_]+=x_/max(r_,.01)*.0006; d.qpos[k_+1]+=y_/max(r_,.01)*.0006
    if b_solta:   # concreto não quica: a pancada morre no que quebrou
        for n in('tronco','ponta','trafo','luminaria'):
            k_=dof[n]; d.qvel[k_+3:k_+6]*=.9955; d.qvel[k_+2]*=.988 if d.qvel[k_+2]>0 else 1
    for c in cacos:
        k_=dof[c]; a=np.linalg.norm(d.qvel[k_:k_+3]); vm=(4.5 if t<TI+3 else 2.); a>vm and d.qvel.__setitem__(slice(k_,k_+3),d.qvel[k_:k_+3]*vm/a); d.qvel[k_+3:k_+6]=np.clip(d.qvel[k_+3:k_+6],-14,14)*(1 if d.xipos[B[c]][2]>.12 else .985)
    k_=dof['luminaria']; a=np.linalg.norm(d.qvel[k_:k_+3]); a>11 and d.qvel.__setitem__(slice(k_,k_+3),d.qvel[k_:k_+3]*11/a); d.qvel[k_+3:k_+6]=np.clip(d.qvel[k_+3:k_+6],-9,9)
    if solto and k%50==0:
        for c in cacos:
            dt=t-(TI if c[5]=='a' else (tb if b_solta else 1e9)); (dt>0 and c not in(fica if ra else []) and liga(c,3 if dt>.35 else 2))
    if solto:
        for tt,(n,s,F) in forca.items():
            if vivos[tt] and not ra:
                f=max(0,d.ten_length[tt]-m.tendon_lengthspring[tt][1])*m.tendon_stiffness[tt]
                if f>F or(n[:2]=='mt' and t>TI+.75+.13*int(n[2])+(.2 if s>0 else .5)): vivos[tt]=False; m.tendon_stiffness[tt]=0; m.tendon_damping[tt]=0; ev.append((round(t,3),f'arrebenta {n} {"+" if s>0 else "-"}x {f/1000:.1f} kN'))
        toca=set(); pn=eid('pe')
        if not ra and d.eq_active[pn] and((ce and t>TI+.35 and np.linalg.norm(d.efc_force[d.efc_type==0][:3])>9000) or d.xmat[B['tronco']][8]<(.86 if ce else LIB)): d.eq_active[pn]=0; ev.append((round(t,3),'pe solta'))
        for i in range(d.ncon):
            c=d.contact[i]; a,b=cont_g[c.geom1],cont_g[c.geom2]
            for x,y in((a,b),(b,a)):
                if x in(B['ponta'],B['trafo'],B['luminaria'],B['tronco']) and(y==0 or(ce and y==bid('carro'))) and c.geom1 not in TG and c.geom2 not in TG: toca.add((mujoco.mj_id2name(m,1,x),y))
        TC=bid('carro') if ce else -1
        if not ra and not b_solta and t>TI+.3 and any(x in(('ponta','trafo') if ce else('ponta','trafo','tronco','luminaria')) for x,y in toca):
            b_solta=True; tb=t; ev.append((round(t,3),'segunda quebra')); d.eq_active[eid('meio')]=0; d.eq_active[eid('ferro')]=1; m.eq_data[eid('ferro')][5]-=.10; 
            for c in cacos:
                if c[5]=='b': m.body_gravcomp[B[c]]=0; d.qvel[dof[c]:dof[c]+3]+=R.normal(0,.5,3)
        if d.eq_active[eid('trafo')] and any(x=='trafo' for x,y in toca): d.eq_active[eid('trafo')]=0; ev.append((round(t,3),'transformador solta'))
        if d.eq_active[eid('lum')] and any(x=='luminaria' for x,y in toca): d.eq_active[eid('lum')]=0; ev.append((round(t,3),'luminaria solta'))
        if t>TI+3.2 and d.qvel.shape: d.qvel[:]*=.9985
    if k%int(1/FPS/m.opt.timestep+.5)==0: quad.append((t,{n:np.r_[d.xpos[B[n]]-(d.xmat[B[n]].reshape(3,3)@CC[n] if n in CC else 0),d.xquat[B[n]]] for n in nomes},car_x(t) if ce else None))
print('\n'.join(map(str,ev))); print('cacos',[np.round(d.xipos[B[c]],1).tolist() for c in cacos]); print('max',max(np.abs(q[1]['luminaria'][:3]).max() for q in quad)); print('fim',{n:(np.round(d.xipos[B[n]],2),round(float(np.abs(d.qvel[dof[n]:dof[n]+6]).max()),3)) for n in nomes[:4]})
for n in('tronco','ponta'): Rm=d.xmat[B[n]].reshape(3,3); print(n,[np.round(d.xpos[B[n]]+Rm@np.array([0,0,z]),2) for z in((.65,3.7) if n=='tronco' else(3.75,9.2))])
pickle.dump(dict(q=quad,ev=ev,vivos={forca[k][:2]:v for k,v in vivos.items()},TI=TI,nomes=nomes,fica=fica if ra else []),open(S+f'queda_{CASO}.pkl','wb'))
