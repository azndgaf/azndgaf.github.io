"""MF_Molhado (MOLHADO.md) em nos do Blender, na mesma rua. Troca so o chao e a parede dos trechos.   python3 molhado.py MOLHADO SECANDO LARG AMOSTRAS SAIDA
   o eixo da rua sai do proprio chao: sarjeta = perto da guia"""
import sys,os,math; AQ=os.path.dirname(os.path.abspath(__file__))
def liga(bpy,pos,M,sec,textura):
    """troca cor e rugosidade de cada material que bebe agua. pos: converte o eixo da folha (x ao longo, y para a loja, z) para o mundo"""
    from mathutils import Vector
    o=pos((0,0,0)); ex,ey=(pos((1,0,0))-o),(pos((0,1,0))-o); TAB={'asfalto':(.55,.34,1),'calcada':(.62,.45,1),'parede':(.62,.50,0),'pista':(.55,.34,1),'cimento':(.58,.42,1),'pedra':(.62,.50,0)}; img=bpy.data.images.load(textura,check_existing=True); img.colorspace_settings.name='Non-Color'; n_=0
    for m in bpy.data.materials:
        T=m.node_tree; b=T and next((n for n in T.nodes if n.type=='BSDF_PRINCIPLED'),None); nome=m.name.split('.')[0]
        k=next((q for q in TAB if nome.endswith('_'+q) or nome.startswith('R_') and (q in nome)),None)
        if not b or not k: continue
        cm,rm,chao=TAB[k]; veio=nome.startswith(('M_rua','M_hotel','M_cantina')); N,L=T.nodes.new,T.links.new; n_+=1
        def mt(op,a,c=0.,d=None,cl=False):
            n=N('ShaderNodeMath'); n.operation=op; n.use_clamp=cl
            for i,v in enumerate((a,c)+((d,) if d is not None else ())): (L(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',v))
            return n.outputs[0]
        def ss(a,c,x):
            t=mt('DIVIDE',mt('SUBTRACT',x,a),mt('SUBTRACT',c,a),cl=True); return mt('MULTIPLY',mt('MULTIPLY',t,t),mt('SUBTRACT',3.,mt('MULTIPLY',t,2.)))
        g=N('ShaderNodeNewGeometry').outputs['Position']; s_=N('ShaderNodeSeparateXYZ'); L(g,s_.inputs[0])
        dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; r=N('ShaderNodeVectorMath'); r.operation='SUBTRACT'; L(g,r.inputs[0]); r.inputs[1].default_value=o; L(r.outputs[0],dt.inputs[0]); dt.inputs[1].default_value=ey; Y=dt.outputs['Value']
        dx=N('ShaderNodeVectorMath'); dx.operation='DOT_PRODUCT'; L(r.outputs[0],dx.inputs[0]); dx.inputs[1].default_value=ex; X=dx.outputs['Value']
        def var(met,giro):      # M_variacao, canal G, em duas escalas que nao casam: uma so faz bolinha
            mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/met,)*3; mp.inputs['Rotation'].default_value=(0,0,giro); L(g,mp.inputs[0]); i=N('ShaderNodeTexImage'); i.image=img; i.projection='BOX'; i.projection_blend=.3; L(mp.outputs[0],i.inputs[0]); c=N('ShaderNodeSeparateColor'); L(i.outputs[0],c.inputs[0]); return mt('SUBTRACT',c.outputs[1],.5)
        V=mt('ADD',mt('MULTIPLY',var(23.,.6),.62),mt('MULTIPLY',var(7.3,1.9),.38))
        subida=mt('SUBTRACT',s_.outputs[2],mt('ADD',o.z+.1,mt('MULTIPLY',X,-.062)))        # altura acima da rua em ladeira
        if chao: sar=mt('SUBTRACT',1.,mt('DIVIDE',mt('ABSOLUTE',mt('SUBTRACT',Y,-10.35)),2.6),cl=True); ordem=mt('ADD',mt('ADD',.12,mt('MULTIPLY',sar,.52)),mt('ADD',.15,mt('MULTIPLY',V,.5)))
        else: ordem=mt('ADD',mt('SUBTRACT',.80,mt('MULTIPLY',mt('DIVIDE',subida,5.,cl=True),.62)),mt('MULTIPLY',V,.9))
        if sec: a=mt('MULTIPLY',ordem,.86); w=mt('SUBTRACT',1.,ss(a,mt('ADD',a,.14),1-M))
        else: ch=mt('ADD',mt('MULTIPLY',mt('ADD',V,.5),.30),0. if chao else mt('MULTIPLY',mt('DIVIDE',subida,5.,cl=True),.25)); w=ss(ch,mt('ADD',ch,.45),M)
        esc,bri=ss(0.,.55,w),ss(.35,1.,w)
        s=b.inputs['Base Color']; 
        if s.is_linked:
            cor=s.links[0].from_socket; f=mt('ADD',mt('MULTIPLY',esc,(1-2. if chao else 1-1.22) if veio else cm-1),(2. if chao else 1.22) if veio else 1.); v=N('ShaderNodeVectorMath'); v.operation='SCALE'; L(cor,v.inputs[0]); L(f,v.inputs[3]); L(v.outputs[0],s)
        s=b.inputs['Roughness']; ru=s.links[0].from_socket if s.is_linked else s.default_value; a_,b_=(mt('MAXIMUM',ru,.75),ru) if veio else (mt('MAXIMUM',mt('DIVIDE',ru,rm),.75),ru); L(mt('ADD',mt('MULTIPLY',a_,mt('SUBTRACT',1.,bri)),mt('MULTIPLY',b_,bri)),s)
    print('materiais que bebem',n_)
if __name__=='__main__':
    # a cena, a camera, o ceu e a luz de sempre (prova24), com o molhado de la desligado e este ligado
    M,sec=float(sys.argv[1]),int(sys.argv[2]); resto=sys.argv[3:]; sys.argv=[sys.argv[0]]+resto; import prova24 as P       # molhado.py M SECANDO COND LARG AM CAM
    P.roda(antes=lambda bpy,pos:liga(bpy,pos,M,sec,AQ+'/../../../../exporta/materiais/M_variacao.png'),sufixo='-m%d'%round(M*100),mol=1.)
