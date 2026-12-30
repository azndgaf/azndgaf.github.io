# Rosto vivo: grava, a partir da animação de corpo, a mesma animação com o pescoço virado para um alvo e um rosto que pisca e olha.
import math, random, unreal as X
E=X.EditorAssetLibrary; AP=X.AnimPoseExtensions; LOC=X.AnimPoseSpaces.LOCAL; WLD=X.AnimPoseSpaces.WORLD
def qm(a,b): ax,ay,az,aw=a; bx,by,bz,bw=b; return (aw*bx+ax*bw+ay*bz-az*by,aw*by-ax*bz+ay*bw+az*bx,aw*bz+ax*by-ay*bx+az*bw,aw*bw-ax*bx-ay*by-az*bz)
def qi(a): return (-a[0],-a[1],-a[2],a[3])
def qv(q,v): r=qm(qm(q,(v[0],v[1],v[2],0.)),qi(q)); return r[:3]
def qe(e,g): s=math.sin(g/2); return (e[0]*s,e[1]*s,e[2]*s,math.cos(g/2))
def qt(q): return (q.x,q.y,q.z,q.w)
def ve(v): return (v.x,v.y,v.z)
def som(a,b): return tuple(x+y for x,y in zip(a,b))
def dif(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
CAD=['neck_01','neck_02','head']; PARTE=[.3,.62,1.]
def grava(q, origem, body, face, alvo_mundo, destino, semente=1, vira=.65, K=(40.,40.,30.,30.), fps=30):
    r={}; src=E.load_asset(origem); op=X.AnimPoseEvaluationOptions(); op.optional_skeletal_mesh=body.get_skeletal_mesh_asset(); op.should_retarget=True
    comuns=[str(face.get_bone_name(i)) for i in range(face.get_num_bones())]; comuns=[b for b in comuns if not b.startswith('FACIAL')]
    n=X.AnimationLibrary.get_num_frames(src); T=body.get_world_transform(); alvo=ve(T.inverse_transform_location(X.Vector(*alvo_mundo)))
    p0=AP.get_anim_pose_at_frame(src,0,op); tem={str(b) for b in AP.get_bone_names(p0)}; comuns=[b for b in comuns if b in tem]
    Href=qt(AP.get_ref_bone_pose(p0,'head',WLD).rotation); eix={k:qv(qi(Href),v) for k,v in dict(f=(0,1,0),e=(1,0,0),c=(0,0,1)).items()}
    # olho dentro da cabeça, medido na malha do rosto
    hw=face.get_socket_transform('head'); olho={s:ve(hw.inverse_transform_location(face.get_socket_location('FACIAL_%s_Eye'%s))) for s in 'LR'}
    L=[]; C=[]
    for i in range(n+1):
        p=AP.get_anim_pose_at_frame(src,min(i,n),op); L.append({b:AP.get_bone_pose(p,b,LOC) for b in comuns}); C.append({b:AP.get_bone_pose(p,b,WLD) for b in CAD+['spine_05']})
    # quanto falta virar, na média do ciclo
    ya=pi=0.
    for c in C:
        H=qt(c['head'].rotation); o=som(ve(c['head'].translation),qv(H,tuple((a+b)/2 for a,b in zip(olho['L'],olho['R'])))); d=dif(alvo,o); f=qv(H,eix['f']); ya+=math.atan2(-d[0],d[1])-math.atan2(-f[0],f[1]); pi+=math.atan2(d[2],math.hypot(d[0],d[1]))-math.atan2(f[2],math.hypot(f[0],f[1]))
    ya/=len(C); pi/=len(C); lim=math.radians(32); gy,gp=max(-lim,min(lim,ya*vira)),pi*vira; r['falta graus']=[round(math.degrees(v),1) for v in (ya,pi)]; r['pescoco']=[round(math.degrees(v),1) for v in (gy,gp)]
    lado=math.atan2(-(alvo[0]),alvo[1]); lat=(math.cos(lado),math.sin(lado),0.)
    novo={b:[] for b in CAD}; curva={}
    rnd=random.Random(semente); dur=n/fps
    def poe(nome,t,v): curva.setdefault(nome,[]).append((t,v))
    # piscadas: fora de compasso, uma dupla, fecha rápido e abre devagar, um olho um triz depois
    pis=[]; t=rnd.uniform(.9,1.8)
    while t<dur-.6: pis.append(t); t+=rnd.choice([.42,2.1,2.9,3.6,4.4])*rnd.uniform(.9,1.1)
    r['piscadas']=[round(t,2) for t in pis]
    def fecha(t):
        m=0.
        for b in pis:
            u=t-b
            if 0<=u<.07: m=max(m,(u/.07)**1.4)
            elif .07<=u<.11: m=1.
            elif .11<=u<.34: k=(u-.11)/.23; m=max(m,(1-k)**2*(1+2*k))
        return m
    # olho treme e pula pouco: alvos pequenos dentro do rosto de quem olha
    sal=[(0.,0.,0.)]; t=0.
    while t<dur-1: t+=rnd.uniform(.5,1.5); sal.append((t,rnd.gauss(0,1.1),rnd.gauss(0,.7)))
    sal.append((dur-.4,0.,0.))
    def pulo(t):
        k=max(i for i,s in enumerate(sal) if s[0]<=t); a=sal[k-1] if k else sal[0]; b=sal[k]; u=min(1,(t-b[0])/.045); return [a[j]+(b[j]-a[j])*u for j in (1,2)]
    mx=[0,0]
    for i,c in enumerate(C):
        cq={'spine_05':qt(c['spine_05'].rotation)}; cp=ve(c['spine_05'].translation); pai='spine_05'
        for b,k in zip(CAD,PARTE):
            D=qm(qe((0,0,1),gy*k),qe(lat,gp*k)); N=qm(D,qt(c[b].rotation)); lr=qm(qi(cq[pai]),N); cp=som(cp,qv(cq[pai],ve(L[i][b].translation))); cq[b]=N; novo[b].append(X.Quat(*lr)); pai=b
        H=cq['head']; t=i/fps; j=pulo(min(t,dur))
        for s in 'LR':
            o=som(cp,qv(H,olho[s])); d=qv(qi(H),dif(alvo,o)); y=math.degrees(math.atan2(dot(d,eix['e']),dot(d,eix['f'])))+j[0]; u=math.degrees(math.atan2(dot(d,eix['c']),math.hypot(dot(d,eix['e']),dot(d,eix['f']))))+j[1]; mx=[max(mx[0],abs(y)),max(mx[1],abs(u))]
            for nome,v in (('Left',y/K[0]),('Right',-y/K[1]),('Up',u/K[2]),('Down',-u/K[3])): poe('CTRL_expressions_eyeLook%s%s'%(nome,s),t,max(0.,min(1.,v)))
    r['olho max']=[round(v,1) for v in mx]
    for i in range(n*2+1):
        t=i/(fps*2.); a=fecha(t); b=fecha(t-.008)
        poe('CTRL_expressions_eyeBlinkL',t,a*.98+.03); poe('CTRL_expressions_eyeBlinkR',t,b*.98+.05); poe('CTRL_expressions_browLateralL',t,a*.06+.03*(1+math.sin(2*math.pi*t/dur))); poe('CTRL_expressions_eyeCheekRaiseL',t,a*.12); poe('CTRL_expressions_eyeCheekRaiseR',t,b*.10); poe('CTRL_expressions_noseNostrilDilateL',t,.05*(1+math.sin(2*math.pi*3*t/dur))); poe('CTRL_expressions_noseNostrilDilateR',t,.05*(1+math.sin(2*math.pi*3*t/dur)))
    # corpo: cópia com o pescoço novo
    c1=destino+'/AS_%s_corpo'%q; c2=destino+'/AS_%s_rosto'%q
    co=E.load_asset(c1) if E.does_asset_exist(c1) else E.duplicate_asset(origem,c1); k=co.controller if hasattr(co,'controller') else co.get_editor_property('controller'); um=X.Vector(1,1,1); k.open_bracket(X.Text('pescoco'),False)
    for b in CAD: k.add_bone_curve(b,False); k.set_bone_track_keys(b,[l[b].translation for l in L],novo[b],[um]*len(L),False)
    k.close_bracket(False); r['corpo']=E.save_loaded_asset(co)
    if E.does_asset_exist(c2): ro=E.load_asset(c2)
    else:
        fa=X.AnimSequenceFactory(); fa.set_editor_property('target_skeleton',face.get_skeletal_mesh_asset().skeleton); ro=X.AssetToolsHelpers.get_asset_tools().create_asset('AS_%s_rosto'%q,destino,X.AnimSequence,fa)
    k=ro.controller if hasattr(ro,'controller') else ro.get_editor_property('controller'); k.open_bracket(X.Text('rosto'),False); k.set_frame_rate(X.FrameRate(fps,1),False); k.set_number_of_frames(X.FrameNumber(n),False)
    for b in comuns: k.add_bone_curve(b,False); k.set_bone_track_keys(b,[l[b].translation for l in L],novo.get(b) or [l[b].rotation for l in L],[l[b].scale3d for l in L],False)
    k.close_bracket(False); AL=X.AnimationLibrary
    for nome,v in curva.items():
        if AL.does_curve_exist(ro,nome,X.RawCurveTrackTypes.RCT_FLOAT): AL.remove_curve(ro,nome,False)
        AL.add_curve(ro,nome,X.RawCurveTrackTypes.RCT_FLOAT,False); AL.add_float_curve_keys(ro,nome,[a for a,_ in v],[float(b) for _,b in v])
    r['rosto']=E.save_loaded_asset(ro); r['curvas']=len(curva); return r
def peca(a,n): return [c for c in a.get_components_by_class(X.SkeletalMeshComponent) if c.get_name()==n][0]
def arma(a,destino,q):                                   # grava no mapa quem toca o quê. Mexer na propriedade recria o boneco: buscar a peça de novo a cada vez
    for n,s in (('Body','corpo'),('Face','rosto')):
        peca(a,n).set_animation_mode(X.AnimationMode.ANIMATION_SINGLE_NODE); d=X.SingleAnimationPlayData(); d.set_editor_property('anim_to_play',E.load_asset('%s/AS_%s_%s'%(destino,q,s))); d.set_editor_property('saved_looping',True); d.set_editor_property('saved_playing',True); peca(a,n).set_editor_property('animation_data',d)
def toca(a,roupa,destino,q,pos=0.):                      # para no instante pedido, para foto
    b,f=peca(a,'Body'),peca(a,'Face'); f.set_leader_pose_component(None)
    for c,s in ((b,'corpo'),(f,'rosto')): c.set_update_animation_in_editor(True); c.play_animation(E.load_asset('%s/AS_%s_%s'%(destino,q,s)),True); c.set_position(float(pos),False); c.set_play_rate(0.)
    roupa.detach_from_actor(X.DetachmentRule.KEEP_WORLD,X.DetachmentRule.KEEP_WORLD,X.DetachmentRule.KEEP_WORLD); roupa.set_actor_transform(b.get_world_transform(),False,True)
    c=roupa.skeletal_mesh_component; c.set_leader_pose_component(None); c.set_leader_pose_component(b); c.set_update_animation_in_editor(True); return b,f
