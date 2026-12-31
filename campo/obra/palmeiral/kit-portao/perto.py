# O que se vê a 20 cm (Interiores). Pega o material do kit e põe por cima: acabamento, mão, graxa, aço gasto, poeira. A malha não muda.
# Quem é ferrolho e quem é dobradiça sai da cor do vértice, que já vem no glTF; trinco e puxador são ponto, em metros, no vão.
import bpy,portoes as K
O=K.O
TRINCO=dict(basculante=lambda L,H:[(L-.12,-.004,.95),(L/2,-.02,.62)],duas_folhas=lambda L,H:[(L/2+.10,-.036,1.10),(L/2,-.02,1.32)],correr=lambda L,H:[(.10,.028,1.26),(.13,.01,.99)],social=lambda L,H:[(1.09,-.036,1.15),(.80,-.05,1.04)],grade_lanca=lambda L,H:[(L/2+.09,-.03,1.10),(L/2,0,1.30)],aluminio=lambda L,H:[(.24,.02,1.05),(.24,.02,.95)])
DOBRA=dict(duas_folhas=lambda H:(.30,H*.52,H-.30),social=lambda H:(.28,H*.5,H-.28),grade_lanca=lambda H:(.28,1.30,1.30))
# acabamento: rugosidade, verniz (0 a 1), rugosidade do verniz, força da cerda, quanto desbotou, metal
ACAB=dict(esmalte=(.30,1.,.055,1.,0.,0.),acetinado=(.40,.45,.24,.8,.05,0.),fosco=(.74,.0,.4,.55,.55,0.),aluminio=(.40,.0,.3,.0,0.,1.),eletrostatica=(.42,.30,.30,.45,0.,0.),zinco=(.34,.0,.3,.0,0.,1.),cromado=(.13,.0,.1,.0,0.,1.),plastico=(.5,.0,.4,.2,.1,0.))
def acabamento(r,desenho):      # quando a receita não diz: sai do estado e da cor
    if desenho=='aluminio': return 'aluminio' if r['metal']==1 else 'eletrostatica'
    if r['metal']>=.9: return 'zinco'
    return 'esmalte' if r['idade']<.02 else 'acetinado' if r['idade']<.06 else 'fosco'
def material(nome,peca='',desenho='social',L=3.,H=2.2,acab=None,**k):
    acab=acab or acabamento(k,desenho); ro0,ve,vr0,ce,des,met=ACAB[acab]; m=K.material(nome,**k); T=m.node_tree; N,Lk=T.nodes,T.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); vem=lambda s:b.inputs[s].links[0].from_socket; cor,rug,mt,nrm=vem('Base Color'),vem('Roughness'),vem('Metallic'),vem('Normal'); no=lambda t,**a:(lambda n:([setattr(n,x,y) for x,y in a.items()],n)[1])(N.new('ShaderNode'+t))
    def ma(op,a,b_=0.,c=None,cl=False):
        n=no('Math',operation=op,use_clamp=cl)
        for i,q in enumerate((a,b_,c)):
            if q is not None: (setattr(n.inputs[i],'default_value',q) if isinstance(q,(int,float)) else Lk.new(q,n.inputs[i]))
        return n.outputs[0]
    X=lambda *a:__import__('functools').reduce(lambda p,q:ma('MULTIPLY',p,q),a); soma=lambda *a:__import__('functools').reduce(lambda p,q:ma('ADD',p,q),a)
    def mi(f,a,c,modo='MIX'):
        n=no('Mix',data_type='RGBA',blend_type=modo)
        for i,q in((0,f),(6,a),(7,c)): (setattr(n.inputs[i],'default_value',(*q,1) if isinstance(q,tuple) else q) if isinstance(q,(int,float,tuple)) else Lk.new(q,n.inputs[i]))
        return n.outputs[2]
    def ram(x,a,c): n=no('MapRange',interpolation_type='SMOOTHSTEP'); Lk.new(x,n.inputs[0]); n.inputs[1].default_value=min(a,c); n.inputs[2].default_value=max(a,c); return n.outputs[0] if a<c else ma('SUBTRACT',1.,n.outputs[0])
    sep=lambda s,t='SeparateColor':(lambda n:(Lk.new(s,n.inputs[0]),n.outputs)[1])(no(t)); perto_=lambda x,c,l:ma('LESS_THAN',ma('ABSOLUTE',ma('SUBTRACT',x,c)),l)
    uv=no('UVMap'); mp=no('Mapping'); mp.inputs['Scale'].default_value=(4,4,4); Lk.new(uv.outputs[0],mp.inputs[0])
    def tx(f,cs='Non-Color'): t=no('TexImage'); t.image=bpy.data.images.load(O+f,check_existing=True); t.image.colorspace_settings.name=cs; Lk.new(mp.outputs[0],t.inputs[0]); return t.outputs[0]
    ris,dedo,flor=sep(tx('T_kit_perto.jpg'))[:3]; va=no('VertexColor',layer_name='Col'); vr,vg,vb=sep(va.outputs[0])[:3]; ge=no('NewGeometry'); tc=no('TexCoord'); ob=bpy.data.objects.get(peca); pv=ob.location if ob else (0,0,0); px,py,pz=sep(tc.outputs['Object'],'SeparateXYZ'); nz=sep(ge.outputs['Normal'],'SeparateXYZ')[2]; ida=k['idade']; uso=min(1.,.22+ida*8) if acab not in('esmalte',) else .16
    # quem é quem, pela cor do vértice que o kit já grava
    ferro=nome is not None and k.get('metal') is not None and acab not in('cromado','plastico'); barra=X(perto_(vr,.9,.03),perto_(vg,.1,.03),perto_(vb,.5,.05)) if ferro else None; dob=X(perto_(vr,.55,.02),perto_(vg,.5,.03),perto_(vb,.9,.03)) if ferro else None
    # ---- acabamento
    if acab=='aluminio':      # perfil extrudado: cor limpa, fio da matriz ao comprido, sem mancha de zinco
        fio=X(ram(ris,.0,.5),1.); cor=mi(X(dedo,.10),tuple(min(.86,1.25*x) for x in li(k['cor'])),(.60,.60,.59)); rug=soma(ro0-.02,X(ris,.08),X(dedo,.06)); mt=ma('ADD',.88,0.)
    elif acab=='zinco':
        vivo=ram(mt,.2,.6); cor=mi(X(vivo,.85),cor,mi(flor,(.24,.255,.265),(.56,.58,.59))); rug=mi(vivo,rug,soma(.52,X(flor,-.27),X(dedo,.10))); rug=sep(rug)[0]; mt=X(vivo,.92)
    elif acab=='cromado': cor=mi(X(ris,.35),(.60,.59,.57),(.40,.39,.37)); rug=soma(ro0,X(ris,.22),X(dedo,.16)); mt=ma('ADD',1.,0.)
    else:
        if ida<.02: cor=mi(.72,cor,li(k['cor']))      # pintado agora: cor lisa, sem nuvem
        tinta=ma('SUBTRACT',1.,ram(rug,.70,.84)); alto=ram(ma('ADD',pz,float(pv[2])),.3,2.2); giz=X(des,soma(.35,X(alto,.45),X(dedo,.35)),tinta); hs=no('HueSaturation'); hs.inputs['Saturation'].default_value=.80; hs.inputs['Value'].default_value=1.16; Lk.new(cor,hs.inputs['Color']); cor=mi(giz,cor,hs.outputs[0]); rug=sep(mi(tinta,rug,soma(ro0,X(giz,.18),X(dedo,.05))))[0]
        b.inputs['Coat IOR'].default_value=1.5; b.inputs['Coat Roughness'].default_value=vr0; Lk.new(X(ve,tinta),b.inputs['Coat Weight'])
    # ---- a mão: escurece, engordura e lustra em volta do trinco e do puxador
    if acab!='plastico':
        ds=None
        for t in TRINCO[desenho](L,H): d=no('VectorMath',operation='DISTANCE'); Lk.new(tc.outputs['Object'],d.inputs[0]); d.inputs[1].default_value=[t[i]-pv[i] for i in range(3)]; ds=d.outputs[1] if ds is None else ma('MINIMUM',ds,d.outputs[1])
        mao=X(.30 if acab in('aluminio','zinco','cromado') else 1.,ram(ma('SUBTRACT',ds,X(dedo,.07)),.115,.0),soma(.35,X(dedo,.65)),uso); cor=mi(X(mao,.62),cor,mi(1.,cor,(.34,.27,.20),'MULTIPLY')); rug=soma(rug,X(mao,-.34 if acab in('fosco','zinco') else .16))
        coc=b.inputs['Coat Weight'].links; coc and Lk.new(X(coc[0].from_socket,ma('SUBTRACT',1.,X(mao,.8))),b.inputs['Coat Weight'])
    if ferro:
        # ---- ferrolho: a barra corre, a tinta não aguenta. Sobra tinta só no fundo do risco
        resto=ram(soma(dedo,X(ris,-.25)),.66 if acab!='esmalte' else .58,.74 if acab!='esmalte' else .66); aco=X(barra,ma('SUBTRACT',1.,resto)); osso=ram(ma('SUBTRACT',X(ma('SUBTRACT',1.,dedo),.9),.86-ida*3.2),-.05,.12); ca=mi(ris,(.37,.36,.345),(.60,.59,.57)); ca=mi(osso,ca,(.11,.042,.018)); cor=mi(aco,cor,ca); rug=sep(mi(aco,rug,soma(.27,X(ris,.20),X(osso,.42))))[0]; mt=soma(X(mt,ma('SUBTRACT',1.,aco)),X(aco,ma('SUBTRACT',1.,X(osso,.9))))
        # ---- dobradiça: graxa preta na junta, que escorre pela chapa
        if desenho in DOBRA:
            g_=None; a=ma('ABSOLUTE',px)
            for h in DOBRA[desenho](H): dz=ma('SUBTRACT',pz,h-float(pv[2])); an=ram(ma('ABSOLUTE',dz),.036,.004); fim=X(ram(dz,-.045,-.060),ram(dz,-.26,-.06),ram(ma('ADD',a,X(dedo,-.012)),.060,.012)); q=ma('MAXIMUM',X(an,dob),X(fim,.75)); g_=q if g_ is None else ma('MAXIMUM',g_,q)
            gx=X(g_,soma(.45,X(dedo,.75)),min(1.,.75+ida*6)); gx=ma('MINIMUM',gx,1.); cor=mi(X(gx,.9),cor,(.018,.014,.010)); rug=sep(mi(gx,rug,(.38,.38,.38)))[0]; mt=X(mt,ma('SUBTRACT',1.,gx))
    if 'corrente' in peca:      # cadeado de latão; a corrente fica de aço
        lat=X(ma('LESS_THAN',ma('ABSOLUTE',px),.022),ma('LESS_THAN',ma('ABSOLUTE',ma('ADD',pz,.062)),.019),ma('LESS_THAN',py,-.042)); cor=mi(lat,cor,mi(X(dedo,.6),(.58,.40,.15),(.23,.14,.055))); rug=soma(rug,X(lat,.16))
    # ---- poeira: só deita no que olha para cima
    po=X(ram(nz,.45,.85),soma(.25,X(dedo,.9)),min(.75,.10+k['limo']*.55),ma('SUBTRACT',1.,X(barra,.85)) if ferro else 1.); cor=mi(po,cor,(.30,.245,.18)); rug=soma(rug,X(po,.35)); mt=X(mt,ma('SUBTRACT',1.,po)); coc=b.inputs['Coat Weight'].links; coc and Lk.new(X(coc[0].from_socket,ma('SUBTRACT',1.,po)),b.inputs['Coat Weight'])
    # ---- relevo miúdo por cima do do kit
    def rel(f,fo,base):
        n=no('NormalMap'); n.inputs[0].default_value=fo; Lk.new(tx(f),n.inputs[1]); a=no('VectorMath',operation='SUBTRACT'); Lk.new(n.outputs[0],a.inputs[0]); Lk.new(ge.outputs['Normal'],a.inputs[1]); c=no('VectorMath',operation='ADD'); Lk.new(a.outputs[0],c.inputs[0]); Lk.new(base,c.inputs[1]); z=no('VectorMath',operation='NORMALIZE'); Lk.new(c.outputs[0],z.inputs[0]); return z.outputs[0]
    if ce: nrm=rel('T_kit_esmalte_normal.jpg',ce,nrm); ve and Lk.new(rel('T_kit_esmalte_normal.jpg',ce*.8,ge.outputs['Normal']),b.inputs['Coat Normal'])
    if acab=='zinco': nrm=rel('T_kit_flor_normal.jpg',.9,nrm)
    if acab in('aluminio','cromado'): bu=no('Bump'); bu.inputs['Distance'].default_value=.00004; bu.inputs['Strength'].default_value=.6; Lk.new(ma('SUBTRACT',1.,ris),bu.inputs['Height']); nrm=bu.outputs[0]
    for s,v in(('Base Color',cor),('Roughness',ma('MAXIMUM',ma('MINIMUM',rug,1.),.05)),('Metallic',ma('MINIMUM',mt,1.)),('Normal',nrm)): Lk.new(v,b.inputs[s])
    return m
li=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))
