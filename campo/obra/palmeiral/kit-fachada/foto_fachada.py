# Quatro ruas de prova. python3 foto_fachada.py modo LARG ALT AM cam,cam ; RUA=jardins|ipiranga|heliopolis|novo|antigo
import sys,os,json,math; AF_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AF_); from portaria import *; from mathutils import Vector as V; import portoes as K
AK=AF_; _=open(AF_+'/../kit-portao/foto_kit.py').read(); exec(_[_.index("modo=sys.argv"):_.index("COR=dict(")]); AF=AF_; RUA=os.environ.get('RUA','jardins'); B=basicos(noite); LZ=[]; LF=[]; cont=[0]
chao=mat('cimento_rua',(.80,.77,.71)); asf=mat('asfalto_rua',(.62,.61,.60)); lj=mat('cimento_rua',(.78,.74,.68)); gr=mat('cimento_rua',(.22,.32,.12))
B.update(cobogo=B['cimento'],hera=None,floreira=B['cimento'],conduite=liso('F_cd','#c98a2a',.5),agua2=liso('F_cd2','#c07a26',.5),fibro=K_mat('F_fb','#8a877e',1.),latao=liso('F_lt','#5a4a30',.36,.85),galvanizado=K_mat('F_gv','#84888a'),aceso=liso('F_ac','#ffdca8',.4,0,14 if noite else .4),cromado=liso('F_cr','#a9abac',.3,.8),sinal_vermelho=liso('F_sv','#8e1912',.3,0,8 if noite else .6),sinal_verde=liso('F_sg','#1b5a2c',.3)); B['vidro']=B['vidro_fume']
def folhagem(nome,a,b):   # cor sorteada no vértice, um pouco de luz atravessa
    m=bpy.data.materials.new(nome); m.use_nodes=True; T=m.node_tree; bs=T.nodes['Principled BSDF']; at=T.nodes.new('ShaderNodeAttribute'); at.attribute_name='Col'; se=T.nodes.new('ShaderNodeSeparateColor'); T.links.new(at.outputs[0],se.inputs[0]); r=T.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=hx(a); r.color_ramp.elements[1].color=hx(b); T.links.new(se.outputs[0],r.inputs[0]); T.links.new(r.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.5; return m
B['hera']=folhagem('F_he','#1d2e15','#52692f'); B['folha']=folhagem('F_fo2','#28401d','#5d7538')
def tel(): m=folhagem('F_te','#4a2c20','#8a5a42'); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.85; return m
B['telha']=tel(); CO=['#b8ae9a','#8c9aa3','#b48c86','#cfc8b8','#7e8a78','#a5a09a']
def poe(D,x,y=0.,z=0.,cor='#cfc8b8',velha='#a39a86',idade=.03,limo=.6,cam=.02,**k):
    cont[0]+=1; n=cont[0]; PM={'pintura':lambda:mat_muro(f'P{n}',cor,velha,idade,limo,cam),'pintura2':lambda:mat_muro(f'Q{n}',k.get('moldura','#ddd8ca'),velha,idade,limo,cam),'baiano':lambda:mat_muro(f'T{n}',cor,velha,0.,1.,0.,'baiano',True),'bloco':lambda:mat_muro(f'L{n}',cor,velha,0.,1.,0.,'concreto',True),'concreto_ap':lambda:mat_muro(f'C{n}',cor,'#8f8b82',.0,.9,.0),'pastilha':lambda:pastilha(f'A{n}',cor,limo),'cortina':lambda:liso(f'O{n}',CO[(n*5+2)%6],.9),'madeira':lambda:K_mat(f'M{n}',k.get('madeira','#6b4a2f')),'ferro':lambda:K_mat(f'F{n}',k.get('ferro','#2f3336')),'aluminio':lambda:liso(f'Z{n}',k.get('alum','#b5b5b0'),.35,.6)}; c={}
    for kk,p in D.items():
        if not p.f: continue
        o=faz(p); o.location=V(o.location)+V((x,y,z)); m=p.mat; c[m]=c.get(m) or (PM[m]() if m in PM else B[m]); o.data.materials.append(c[m])
    if noite and R.random()<k.get('acesa',.55) and 'cortina' in D: q=np.array(D['cortina'].v); a=q.mean(0); LZ.append((x+a[0],y+a[1]+.10,z+a[2]))
R=random.Random({'jardins':3,'ipiranga':5,'heliopolis':8,'novo':4,'antigo':9,'vila':6,'ladeira':6,'longe':6}[RUA])
def rua(x0,x1,cal=2.4): cx((x0,-cal,-.2),(x1,7,0),chao); cx((x0,-cal-.14,-.25),(x1,-cal,.005),lj); cx((x0-14,-16,-.3),(x1+14,-cal-.14,-.14),asf)
if RUA=='jardins':
    rua(-8,26); poe(jardins_muro(5.4,3.2,2),-5.4,cor='#cbc6b9',idade=.0,limo=.55,acesa=0); poe(jardins_portao(),0,cor='#cbc6b9',idade=0.,limo=.35,ferro='#3d4a47'); poe(jardins_muro(5.4,3.2,1),6.3,cor='#cbc6b9',idade=.0,limo=.6); poe(jardins_muro(8.1,2.9,4),11.7,cor='#7d6a58',idade=0.,limo=.5); poe(jardins_casa(),1,6.8,.4,cor='#a29e95',madeira='#7a5232',acesa=1); cx((-8,.4,0),(24,18,.25),gr)
    LF=[(.22,-.12,2.15),(4.3,-.12,2.15),(5.78,-.12,2.15)]
elif RUA=='ipiranga':
    rua(-4,22,5.2); J=[('#b3a47f','#8f9688','#46543f','#5e2f28'),('#9ba49e','#aca288','#cfcabd','#2f4339'),('#a5806f','#b5ab96','#5a402b','#2b2e30'),('#bdb7a9','#958b78','#34475a','#c4c1b8')]
    for i,(c,v,m,f) in enumerate(J): poe(ipiranga_sobrado(5.4,5.9,i,((2.6,2.2),(0,2.5),(2.8,2.7),(0,0))[i],i in(1,3)),i*5.4,0,0,c,v,(.02,.09,.05,.13)[i],.8,.05,madeira=m,ferro=f); poe(ipiranga_mureta(5.4,i),i*5.4,-3.,0,c,v,(.02,.09,.05,.13)[i],.9,.05,ferro=f); cx((i*5.4-.07,-3.,0),(i*5.4+.07,-.02,1.3),lj)
elif RUA in('ladeira','longe'):
    lg=RUA=='longe'; it=[(lambda:heliopolis_terreo(seed=1),4.5,'#95634a',2.8,lambda:heliopolis_andar(seed=2),'#ffffff'),(lambda:ipiranga_sobrado(platibanda=True,seed=1),5.4,'#9ba49e',0,None,0),(lambda:heliopolis_terreo(seed=2),4.5,'#b1a78a',2.8,lambda:casa_janelas(seed=2),'#b1a78a'),(lambda:ipiranga_sobrado(seed=2),5.4,'#a5806f',0,None,0)]; inc=0. if lg else .14
    def solta(fn,*a,**k):
        REG.clear(); D=fn(); D=longe() if lg else D; poe(D,*a,**k)
    x=0.
    for fn,L,c,h,f2,c2 in it:
        z=x*inc+(L*inc); solta(fn,x,0,z,c,idade=.06,limo=.9,acesa=.4); f2 and solta(f2,x,0,z+h,c2,idade=.06,limo=.8); cx((x+.02,.2,z+.1),(x+L-.02,4.,z+(5.6 if f2 else 5.5)),lj)
        if not lg: [poe(embasamento(),x+.9*k,0,z,c,idade=.08,limo=1.) for k in range(round(L/.9))]; f2 and poe(embasamento_degraus(n=max(1,math.ceil(L*inc/.175))),x+.35,-.36,z-.02,'#8f8a7c'); f2 or poe(embasamento_degraus(L=1.3,n=2),x+.35,-.75,z-.02-.0,'#8f8a7c')
        x+=L
    for m_,a,b,dz in((chao,-2.4,.3,0),(asf,-16,-2.4,-.14)): me=bpy.data.meshes.new('r'); me.from_pydata([(-6,a,-6*inc+dz),(26,a,26*inc+dz),(26,b,26*inc+dz),(-6,b,-6*inc+dz)],[],[(0,1,2,3)]); o=bpy.data.objects.new('r',me); s.collection.objects.link(o); me.materials.append(m_)
elif RUA=='vila':
    rua(-4,20); MO=[('basculante','#5f7f93'),('aluminio','#c4c4be'),('duas_folhas','#4b4f52')]
    for i,(fn,c,v,id_) in enumerate(((casa_janelas,'#a3a89a','#b8ae92',.07),(casa_balaustre,'#b89a86','#c9c0a8',.03),(casa_laje,'#ffffff','#a39a86',0.))):
        x=i*4.5; k_=dict(cor=c if i<2 else '#8f8a7c',velha=v,idade=id_); L_,H_=K.MED[MO[i][0]]['L'],K.MED[MO[i][0]]['H']; e=.075; D={'parede':muro('p',0,.45-e,0,3.,0,.16,mat='pintura')}; poe(D,x,.08,**k_); poe({'a':muro('a',.45+L_+e,4.5,0,3.,0,.16,mat='pintura')},x,.08,**k_); poe({'b':muro('b',.45-e,.45+L_+e,H_+.08,3.,0,.16,pe=False,mat='pintura')},x,.08,**k_)
        cx((x-.0,.17,2.9),(x+4.5,5,3.),lj); cx((x+.01,4.9,0),(x+4.49,5,2.9),lj); obs,_d=K.monta(MO[i][0],i+3,**K.MED[MO[i][0]]); M_={q:K.material(f'g{i}_{q}',**(dict(cor=MO[i][1],velha='#a9a493',idade=.05,camada=.04,metal=.0,limo=.6,lustro=.45) if q=='ferro' else K.FIXO[q])) for q in('ferro','cromado','plastico')}
        for o in obs: o.location=V(o.location)+V((x+.45,.08,.012)); o.data.materials.append(M_[o['mat']])
        poe(fn(),x,0,3.02,**k_)
elif RUA=='heliopolis':
    rua(-6,23,1.5); C=[('#95634a',2),('#73878f',1),('#b1a78a',2),('#848b72',1),('#9d8580',2)]
    for i,(c,n) in enumerate(C):
        x=i*4.5; y=(0,.35,0,.5,.1)[i]; z=0; poe(heliopolis_terreo(4.5,2.8,i),x,y,z,c,'#a79b84',(.06,.12,.03,.16,.08)[i],1.,.05,ferro=('#5b2c27','#c9c6bd','#3a4b5c','#2f3336','#46574a')[i])
        for k in range(n): par=('baiano','bloco','baiano','baiano','pintura')[i] if k==n-1 or i==4 else ('baiano','bloco','pintura','baiano','baiano')[i]; poe(heliopolis_andar(4.5,2.8,i*2+k+1,par=par),x,y-.12*k,z+2.8*(k+1),'#c9c2ac' if par=='pintura' else '#ffffff',idade=.08)
        poe(heliopolis_cobertura(4.5,i,('baiano','bloco')[i%2]),x,y-.12*(n-1),z+2.8*(n+1),'#ffffff')
        for xx in(x,x+4.5): cx((xx-(.0 if xx==x else .1),y+.17,0),(xx+(.1 if xx==x else 0),6,z+2.8*(n+1)),lj)
else:
    novo_=RUA=='novo'; rua(-10,30,2.8); y0=6. if novo_ else 0.
    if novo_:
        P1='#d8d4c8'; P2='#6a6864'; col=[(predio_quarto,{}),(predio_pilar,{}),(predio_sacada,{'tipo':'vidro','av':1.3}),(predio_sacada,{'tipo':'vidro','av':1.3}),(predio_pilar,{}),(predio_quarto,{}),(predio_servico,{}),(predio_pilar,{}),(predio_sacada,{'tipo':'grade','av':.8})]
        for fl in range(5):
            x=-1.
            for i,(fn,k) in enumerate(col):
                L=.9 if fn is predio_pilar else 2.7
                if fl==0: D=predio_pilotis(L,2.8) if L>1 else predio_pilar(L,2.8)
                else: D=fn(L=L,H=2.8,par='pintura',**({'seed':i*3+fl,**k} if L>1 else {})) if fn is not predio_quarto else predio_quarto(2.7,2.8,R.choice((0,.3,.6,1.)),R.random()<.5,i+fl,'pintura')
                c=P2 if L<1 else ('#8a5545' if i in(5,) else P1); poe(D,x,y0,2.8*fl+.4,c,idade=0.,limo=.35,acesa=.5); x+=L
        cx((-1,y0-.02,0),(x,y0+5,.4),lj); cx((-10,.3,0),(30,y0-.4,.06),gr); cx((-1.02,y0+.02,0),(-.98,y0+9,14.4),lj); D=dict(cor='#6a6864',idade=0.,limo=.35); x=-1.
        for fn,L in((portao_garagem,5.4),(guarita,3.6),(gaiola,2.7),(gradil_vidro,2.7),(gradil_vidro,2.7),(gradil_ferro,2.7),(gradil_ferro,2.7)): poe(fn(),x,0,0,**{**D,'cor':'#8a5545' if fn is guarita else '#6a6864'},alum='#d8d8d4'); x+=L
        LF=[(6.1,-.45,2.7),(7.3,-.45,2.7),(9.1,.9,2.45)]
    else:
        cor='#8fa49c'; X=[('q',2.7),('v',2.7),('h',4.5),('v',2.7),('q',2.7)]
        for fl in range(5):
            x=-1.
            for i,(t,L) in enumerate(X):
                if fl==0: D=hall_antigo() if t=='h' else casa_janelas(3.,3.4,i,'pastilha') if 0 else predio_servico(2.7,3.4,i) if t=='v' else predio_quarto(2.7,3.4,.5,False,i); c='#3c5a50' if t=='h' else '#d9d2bf'
                else: D=predio_sacada(L,2.8,('parede','grade')[fl%2==0 and 0],.9,i+fl) if t=='h' else predio_servico(L,2.8,i+fl) if t=='v' else predio_quarto(L,2.8,R.choice((0,.35,.7,1.)),R.random()<.4,i*3+fl); c=cor if t!='h' else '#d9d2bf'
                poe(D,x,0,(0,3.4,6.2,9.,11.8)[fl],c,limo=.7,idade=.02,acesa=.5); x+=L
        x=-1.
        for t,L in X: poe(predio_topo(L),x,0,14.6,'#d9d2bf',limo=.9,idade=.06); x+=L
        LF=[(2.1-.8+5,-.5,2.75),(2.9+5,-.5,2.75),(7.1,1.2,2.8)]
T=open(AF_+'/../fileira/foto.py').read(); exec(T[T.index("nos=lambda m"):T.index("for m in list(bpy.data.materials)")]); C=T[T.index("s.render.engine='CYCLES'"):].replace('/tmp/pf/fi/f_',f'/tmp/pf/fi/F{RUA}_'); a=C.index("if noite:"); b=C.index("elif modo=='tarde'"); C=C[:a]+"""if noite:
    [luz(p,24,(1,.70,.43) if i%3 else (.92,.96,1.),.06) for i,p in enumerate(LZ)]; [luz(p,22,(1,.74,.46),.06) for p in LF]; [luz((x_,-6.4,6.4),420,(1.,.84,.62),.12) for x_ in(-1,11,23)]
"""+C[b:]
exec(C)
