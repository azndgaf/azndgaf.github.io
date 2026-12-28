# O pixador: corpo, corrida capturada, moletom e calça simulados como tecido. Tempo do filme: quadro 1 = 14,4 s da abertura, 24 quadros por segundo.
import bpy,math,numpy as np,time
from mathutils import Vector
FPS=24; T0=14.4; q=lambda t:1+(t-T0)*FPS
SUSTO=16.2; TP=.6333; V=5.84; X0=2.62; Y0=-.74
def monta(sim=True,ate=17.3,log=print):
    S=bpy.context.scene; S.render.fps=FPS
    bpy.ops.import_scene.gltf(filepath='corredor.glb'); arm=bpy.data.objects['Bip01']; corpo=bpy.data.objects['m023_hipoly_81_bones_1']; cab=bpy.data.objects['m023_hipoly_81_bones_2']
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    # linha do tempo: parado, arranca, corre
    ad=arm.animation_data; ad.action=None
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    A=bpy.data.actions; fs=lambda a:a.frame_range[1]-a.frame_range[0]
    def faixa(nome,ini,rep=1,esc=1,bi=0,ext='NOTHING'):
        t=ad.nla_tracks.new(); s=t.strips.new(nome,int(ini),A[nome]); s.frame_start=ini; s.scale=esc; s.repeat=rep; s.blend_in=bi; s.extrapolation=ext
        try:
            if s.action_slot is None and A[nome].slots: s.action_slot=A[nome].slots[0]
        except Exception as e: log(e)
        s.frame_end=ini+fs(A[nome])*rep*esc; return s
    faixa('parado',q(T0)-30,rep=2,ext='HOLD'); faixa('parte',q(SUSTO),bi=3,ext='HOLD_FORWARD'); faixa('corre',q(SUSTO+TP),rep=6,ext='HOLD_FORWARD')
    raiz=bpy.data.objects.new('raiz',None); S.collection.objects.link(raiz); top=[o for o in bpy.data.objects if o.parent is None and o is not raiz and o.type=='EMPTY'][0]; top.parent=raiz
    su=lambda a,b,x:(lambda k:k*k*(3-2*k))(min(1,max(0,(x-a)/(b-a))))
    raiz.rotation_mode='XYZ'
    for f in range(-30,int(q(ate))+30):
        t=T0+(f-1)/FPS; u=t-SUSTO; x=X0 if u<TP else X0-.572-(u-TP)*V; raiz.location=(x,Y0-.10*su(0,.5,u),0); raiz.rotation_euler=(0,0,math.pi+math.pi/2*su(0,.34,u)); raiz.keyframe_insert('location',frame=f); raiz.keyframe_insert('rotation_euler',frame=f)
    if sim:
        # corpo de dentro, um pouco menor: é nele que o pano bate
        den=corpo.copy(); den.data=corpo.data.copy(); den.name='dentro'; S.collection.objects.link(den); m=den.modifiers.new('enc','DISPLACE'); m.strength=-.014; m.mid_level=0; c=den.modifiers.new('col','COLLISION'); den.collision.thickness_outer=.004; den.collision.cloth_friction=8; den.hide_render=True
        # alfinetes: punho, barra, cintura, pé, mão e gola presos; o resto quase solto
        me=corpo.data; uv=me.uv_layers.active.data; UV=np.zeros((len(me.vertices),2)); 
        for l in me.loops: UV[l.vertex_index]=uv[l.index].uv
        u,v=UV[:,0],1-UV[:,1]; w=np.full(len(u),.02)
        w[(v>.835)&((u<.30)|(u>.70))]=1                                  # mãos
        w[(v>.70)&(((u>.21)&(u<.40))|((u>.60)&(u<.80)))&~((v<.83)&(u>.31)&(u<.69))]=1   # tênis
        w[(v<.055)]=1; w[(v>.775)&(v<.84)&((u<.23)|(u>.77))]=.9          # cós e punhos
        w[(u>.31)&(u<.69)&(v>.635)&(v<.665)]=.55; w[(u>.33)&(u<.66)&(v<.045)]=.55      # barra do moletom
        w[(v>.42)&(v<.445)&((u<.30)|(u>.70))]=.7                         # barra da calça
        w[(u>.42)&(u<.58)&(v>.32)&(v<.41)]=.9                            # gola
        w[(u>.36)&(u<.64)&(v>.24)&(v<.46)]=np.maximum(w[(u>.36)&(u<.64)&(v>.24)&(v<.46)],.35) # ombros
        # pedaço de malha solto do resto e sem alfinete cairia no chão: esses ficam presos ao corpo
        pai=list(range(len(w)))
        def raizde(i):
            while pai[i]!=i: pai[i]=pai[pai[i]]; i=pai[i]
            return i
        for e in me.edges: x,y=raizde(e.vertices[0]),raizde(e.vertices[1]); pai[x]=y
        gr={}
        for i in range(len(w)): gr.setdefault(raizde(i),[]).append(i)
        for ids in gr.values():
            if len(ids)<40 or max(w[ids])<.5: w[ids]=1
        log('pedacos',len(gr),sorted(len(x) for x in gr.values())[-6:])
        g=corpo.vertex_groups.new(name='alfinete')
        for i,x in enumerate(w): g.add([i],float(x),'REPLACE')
        s=corpo.modifiers.new('sub','SUBSURF'); s.levels=s.render_levels=1; s.subdivision_type='CATMULL_CLARK'
        k=corpo.modifiers.new('pano','CLOTH'); cs=k.settings; cs.quality=5; cs.mass=.32; cs.tension_stiffness=22; cs.compression_stiffness=12; cs.shear_stiffness=5; cs.bending_stiffness=.35; cs.tension_damping=6; cs.compression_damping=6; cs.shear_damping=4; cs.bending_damping=.4; cs.air_damping=1.4; cs.shrink_min=-.055; cs.vertex_group_mass='alfinete'; cs.pin_stiffness=1.0
        k.collision_settings.use_collision=True; k.collision_settings.distance_min=.004; k.collision_settings.collision_quality=2; k.collision_settings.use_self_collision=False
        pc=k.point_cache; pc.frame_start=-14; pc.frame_end=int(q(ate))+2
        s2=corpo.modifiers.new('sub2','SUBSURF'); s2.levels=0; s2.render_levels=2
    else:
        for o in(corpo,): m=o.modifiers.new('sub','SUBSURF'); m.levels=1; m.render_levels=2
    m=cab.modifiers.new('sub','SUBSURF'); m.levels=1; m.render_levels=2
    return raiz,arm,corpo,cab
