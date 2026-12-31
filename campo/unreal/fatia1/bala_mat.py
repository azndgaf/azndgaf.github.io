# Furo de bala desenhado por conta, na pele e no pano. Cada tiro são 8 números: BalaP (ponto de entrada em repouso, hora em que nasceu) e BalaD (caminho dentro do corpo em cm, 1+semente se saiu do outro lado).
# Nada de textura por pessoa. A mesma conta serve para qualquer boneco: a posição é a de repouso (Pre-Skinned), então o furo anda com a pele.
import unreal as X
N = 6; NOMES = tuple('Bala%s%d' % (l, i) for l in 'PDG' for i in range(N))
# u: lado e para baixo, em cm, a partir do furo; e: 1 entrada, 0 saída; t: segundos
BASE = '''
struct BL { float h(float3 p){ p=frac(p*.3183099+.1); p*=17; return frac(p.x*p.y*p.z*(p.x+p.y+p.z)); }
 float n(float3 x){ float3 i=floor(x),f=frac(x); f=f*f*(3-2*f); return lerp(lerp(lerp(h(i),h(i+float3(1,0,0)),f.x),lerp(h(i+float3(0,1,0)),h(i+float3(1,1,0)),f.x),f.y),lerp(lerp(h(i+float3(0,0,1)),h(i+float3(1,0,1)),f.x),lerp(h(i+float3(0,1,1)),h(i+float3(1,1,1)),f.x),f.y),f.z)*2-1; }
 bool acha(float3 p, float3 nn, float4 A, float4 B, float jan, out float2 u, out float e, out float t, out float sm, out float so) { so=1; u=0; e=1; t=0; sm=0; if (A.w<.01) return false; float L=max(length(B.xyz),.1); jan=clamp(L*.46,jan>8?6.5:3.6,jan); float3 d=B.xyz/L, q=p-A.xyz; float z=dot(q,d); float c=dot(nn,d);
  bool en = c<.12 && abs(z)<jan; bool sa = !en && B.w>.9 && c>-.12 && abs(z-L)<jan; if (!en && !sa) return false; e = en?1:0; so=smoothstep(jan,jan*.62,abs(en?z:z-L)); float3 r=q-d*z; float3 g=float3(0,0,-1)-d*(-d.z); g = length(g)<.15 ? normalize(cross(d,float3(1,0,0))) : normalize(g); u=float2(dot(r,cross(d,g)),dot(r,g)); t=max(0,View.GameTime-A.w)+.001; sm=frac(B.w)*37+(en?0:11); return true; }
'''
# olhar da câmera levado para o corpo em repouso: os lados do pixel no mundo e no repouso são os mesmos, então a conta é uma troca de base
OLHAR = '''float3 Vr; { float3 wx=ddx(Parameters.WorldPosition_CamRelative), wy=ddy(Parameters.WorldPosition_CamRelative), rx=ddx(P), ry=ddy(P), Vw=-Parameters.CameraVector; float3 wn=normalize(cross(wx,wy)+1e-12), rn=normalize(cross(rx,ry)+1e-12); float cz=dot(Vw,wn); float3 vt=Vw-wn*cz; float g11=dot(wx,wx),g12=dot(wx,wy),g22=dot(wy,wy),b1=dot(vt,wx),b2=dot(vt,wy); float de_=max(g11*g22-g12*g12,1e-20); Vr=normalize(rx*((b1*g22-b2*g12)/de_)+ry*((b2*g11-b1*g12)/de_)+rn*cz+1e-9); }
'''
# a cuia: segue o olhar da pele até bater na parede do buraco. CO cor, NO normal, MK máscara, FU fundo 0 a 1, LA inclinação da beira
CUIA = ''' float3 CO, NO, LA; float MK, FU;
 void zera() { CO=0; NO=float3(0,0,1); LA=0; MK=0; FU=0; }
 void cava(float2 u, float3 X, float3 Y, float3 Z, float3 V, float Rb, float H, float s, float osso, float e) { float mk=smoothstep(1.,.90,length(u)/Rb); if (mk<=MK) return; float3 v=float3(dot(V,X),dot(V,Y),max(dot(V,Z),.12)); v=normalize(v); float3 k=float3(1/Rb,1/Rb,1/H), o=float3(u,0)*k, d=v*k; float A=dot(d,d),B=dot(o,d),K=dot(o,o)-1; float t=max(0,(-B+sqrt(max(0,B*B-A*K)))/A); float3 h=float3(u,0)+v*t; float an=atan2(h.y,h.x); float ru=n(float3(h.xy*7,h.z*5+s)), fi=n(float3(cos(an)*7,sin(an)*7,h.z*1.3+s)); float F=saturate(h.z/H); float Fr=F+.07*ru;
  float3 pele=float3(.105,.022,.017), gor=osso>.5?float3(.42,.30,.21):float3(.30,.135,.062), mus=float3(.135,.0085,.0068)*(1+.75*fi), fun=float3(.022,.0014,.0012); float3 c=pele; c=lerp(c,gor*(1+.35*ru),smoothstep(.07,.13,Fr)*(.30+.55*saturate(fi*1.6+.45))); c=lerp(c,mus,smoothstep(osso>.5?.30:.21,osso>.5?.42:.29,Fr)); c=lerp(c,fun,smoothstep(.52,.86,Fr)); c*=lerp(1,.14,pow(F,.7));
  float3 w=-normalize(h*k*k); w=normalize(w+.45*float3(fi,ru,0)); NO=normalize(w.x*X+w.y*Y+w.z*Z); CO=c; MK=mk; FU=F; }
'''
PELE = BASE+CUIA+''' // x: furo, y: espessura do sangue, z: beirada ralada, w: roxo
 float fio(float2 q, float cai, float k, float s, float lado) { float y=q.y; float x=q.x-lado-.30*n(float3(y*.5,s,3))*saturate(y*.5)-.10*n(float3(y*1.7,s,5))*saturate(y); float v=saturate(y/max(cai,.1)); float w=lerp(.30,.085,pow(v,.55))*k*(1+.38*n(float3(y*1.1,s,9))); float r=smoothstep(w,w*.35,abs(x))*step(0,y)*step(y,cai)*lerp(.32,.17,v); float dt=length(float2(x,(y-cai)*.55)); return max(r,smoothstep(.21*k,.07*k,dt)*.40*step(.4,cai)); }
 float4 f(float3 p, float3 nn, float4 A, float4 B, float4 G, float3 V, float cabeca) { float2 u; float e,t,s,so; if (!acha(p,nn,A,B,7,u,e,t,s,so)) return 0; float r=length(u); if (r>18) return 0; float a=atan2(u.y,u.x); float3 c3=float3(cos(a),sin(a),0); float tor=n(c3*1.6+s), den=n(c3*5+s), fi=n(float3(u*3.1,s));
  float R = e>.5 ? .40*(1+.13*tor+.07*den) : .74*(1+.26*tor+.12*den+.40*pow(abs(cos(2.5*a+s)),6)); float3 d=normalize(B.xyz); float3 g=float3(0,0,-1)-d*(-d.z); g=length(g)<.15?normalize(cross(d,float3(1,0,0))):normalize(g); float3 X=cross(d,g);
  if (r<R*1.02) cava(u,X,g,-nn,V,R,e>.5?(cabeca>.5?.95:1.9):1.25,s,cabeca,e);
  float fu=smoothstep(R,R*.90,r); float anel=exp(-pow((r-R-.13)/.13,2)); LA+=(X*u.x+g*u.y)/max(r,.05)*(e>.5?-.85:1.05)*anel;
  float ral=smoothstep(R+.30+.12*tor,R+.02,r)*(1-fu); float ro=exp(-r*r/(3.4*(1+.6*fi+.4*tor)))*(.35+.65*saturate(t/6))*(e>.5?1:.8);
  float poca=(R+.05+(e>.5?.20:.60)*(1-exp(-t/2.2)))*(1+.30*tor+.16*fi); float sg=smoothstep(poca,poca-.14,r)*.34*smoothstep(-.35,.35,u.y/max(r,.05)+.5*tor+.25);
  float k=e>.5?1:1.35; float tq=G.w>0?max(0,G.w-1.3-A.w):1e4; float t1=min(t,tq); sg=max(sg,fio(u,14*k*(1-exp(-max(0,t1-.5)/5)),k,s,.05)); if (G.w<=0) sg=max(sg,fio(u,6.5*k*(1-exp(-max(0,t-2.2)/7)),k*.8,s+4,.42*(frac(s*.37)>.5?1:-1)));
  else if (dot(G.xyz,G.xyz)>.1) { float3 h=G.xyz-d*dot(G.xyz,d); float lh=length(h); if (lh>.12) { h/=lh; float2 m=float2(dot(h,X),dot(h,g)); float2 q=float2(u.x*m.y-u.y*m.x,dot(u,m)); float tc=max(0,View.GameTime-G.w); sg=max(sg,fio(q,15*k*lh*(1-exp(-tc/6)),k,s+2,.04)); sg=max(sg,fio(q,5*k*lh*(1-exp(-max(0,tc-1.5)/6)),k*.75,s+6,-.3)); } }
  return float4(fu,sg*(1-fu),ral,ro); }
 float4 g(float3 p, float3 nn, float4 A, float4 B, float4 G, float3 V, float cab, float4 o) { float4 v=f(p,nn,A,B,G,V,cab); return float4(max(o.xyz,v.xyz),saturate(o.w+v.w)); }
}; BL bl; bl.zera();'''
PANO = BASE+CUIA+''' // x: furo, y: sangue que o pano bebeu, z: sujeira na beirada, w: fio puxado
 float4 f(float3 p, float3 nn, float4 A, float4 B, float3 V) { float2 u; float e,t,s,so; if (!acha(p,nn,A,B,9.5,u,e,t,s,so)) return 0; float r=length(u); if (r>22) return 0; float a=atan2(u.y,u.x); float3 c3=float3(cos(a),sin(a),0); float tor=n(c3*1.5+s);
  float R=(e>.5?.44:.78)*(1+.24*tor+.12*n(c3*2.9+s)+.13*n(float3(u*7,s))+.07*n(float3(u*17,s))); float fu=smoothstep(R*1.07,R*.93,r); float fiapo=smoothstep(R*1.9,R*.8,r)*smoothstep(.10,.55,n(float3(a*9,r*2,s)));
  if (r<R*1.1) { float3 d=normalize(B.xyz); float3 g=float3(0,0,-1)-d*(-d.z); g=length(g)<.15?normalize(cross(d,float3(1,0,0))):normalize(g); float3 X=cross(d,g); float vz=max(dot(V,-nn),.25); float2 w=u+float2(dot(V,X),dot(V,g))*(.45/vz); cava(w,X,g,-nn,V,e>.5?.38:.66,e>.5?1.9:1.25,s,0,e); }
  float2 tr=float2(n(float3(u*.55,s)),n(float3(u*.55+9,s)))*1.15+float2(n(float3(u*1.7,s+3)),n(float3(u*1.7+9,s+3)))*.42; float2 z=u+tr*saturate(r*.35); float trama=n(float3(u.x*21+u.y*3,u.y*4.6,s))*.5+n(float3(u.x*4.6,u.y*21-u.x*3,s+5))*.5, gr=n(float3(u.x*3.1+u.y*1.3,u.y*3.1-u.x*1.3,s))*.6+n(float3(u.x*7+u.y*4,u.y*7-u.x*4,s+2))*.4;
  float cresce=(.9+(e>.5?5.4:7.4)*(1-exp(-max(0,t-.25)/8.)))*saturate(t*3); float2 v=float2(z.x,z.y>0?z.y/(1.25+.9*(1-exp(-t/9))):z.y*1.12); float q=length(v)*(1-.16*tor); float bd=min(2.4,cresce*.55); float sg=saturate((cresce-q)/bd+.42*gr*smoothstep(0,.5,q/cresce)+.20*trama*smoothstep(.35,.9,q/cresce)); sg=smoothstep(.02,.80,sg)*(.70+.30*smoothstep(cresce*.75,cresce*.15,q))*so*step(q,cresce*1.12);
  float suj=e>.5?exp(-pow((r-.56)/.20,2)):0; return float4(fu,sg,suj,fiapo*(1-fu)); }
}; BL bl; bl.zera();'''
laco = lambda f: ' '.join(f % dict(i=i) for i in range(N))
# o que entra no fim da pele: 'cor', 'Aspero' e 'Espelho' já prontos
PELE_COR = OLHAR+PELE+' float4 bb=0; float cabeca=step(Queixo,P.z); '+laco('bb=bl.g(P,n0,BalaP%(i)d,BalaD%(i)d,BalaG%(i)d,Vr,cabeca,bb);')+'''
Opa=OB; if (dot(bb,1)>.001) { cor*=lerp(1,float3(.60,.40,.50),saturate(bb.w*.85)); cor=lerp(cor,float3(.15,.026,.021)*(.8+.4*r2),bb.z*.85); cor=cor*exp(-bb.y*float3(3.3,14,14))+float3(.044,.0017,.0015)*(1-exp(-bb.y*9)); float ms=saturate((bb.y-.06)*9); Aspero=lerp(Aspero,.17,ms); Espelho=lerp(Espelho,.5,ms); float mk=bl.MK; cor=lerp(cor,bl.CO,mk); Aspero=lerp(Aspero,lerp(.30,.13,saturate(bl.FU*2.5))+.05*r2,mk); Espelho=lerp(Espelho,.45*(1-.8*bl.FU),mk); Opa=OB*(1-saturate(mk+ms*.6)); }
'''
# no relevo: dentro do furo vale a normal da parede da cuia; em volta, a beira vira para dentro na entrada e para fora na saída
PELE_RELEVO = OLHAR+PELE+' float4 bb=0; float cabeca=step(Queixo,P.z); '+laco('bb=bl.g(P,n0,BalaP%(i)d,BalaD%(i)d,BalaG%(i)d,Vr,cabeca,bb);')+'''
if (dot(bb,1)>.001) { d*=1-.85*saturate(bb.y*7); d+=bl.LA/max(ForcaRelevo*Forca,.05); quebra*=1-.7*saturate(bb.y*6); }
'''
RELEVO_FIM = 'float3 nf_ = normalize(float3(NB.xy*quebra+float2(dot(d,tg),dot(d,bt))*ForcaRelevo*Forca, NB.z)); if (bl.MK>.001) nf_=normalize(lerp(nf_,float3(dot(bl.NO,tg),dot(bl.NO,bt),max(dot(bl.NO,n0),.05)),bl.MK)); return nf_;'
ENT = 'BalaP%(i)d,BalaD%(i)d'
PANO_COR = OLHAR+PANO+' float4 bb=0; float3 n0=normalize(Np); '+laco('bb=max(bb,bl.f(P,n0,'+ENT+',Vr));')+''' Esp=.5*(1-.55*saturate(bb.y*1.5))*(1-lerp(1,.75,bl.MK)*bb.x); Pen=1-.98*max(bb.x,saturate(bb.y*2)); Fora=lerp(RB,.74,saturate(bb.y*1.2)); float3 c=BC*lerp(1,.45,bb.z); float lu=dot(c,float3(.3,.5,.2)); c=lerp(c,lerp(float3(.070,.0046,.0040),float3(.030,.0013,.0011),smoothstep(.35,.95,bb.y))*(.45+1.2*saturate(lu*2.2)),saturate(bb.y*1.6)*.98); c=lerp(c,BC*.55+.03,bb.w*.5*(1-bb.y)); float3 dentro=lerp(float3(.040,.0030,.0025),bl.CO*.7,bl.MK); Fora=lerp(Fora,lerp(.80,.58,bl.MK),bb.x); return lerp(c,dentro,bb.x);'''
def poe_no_pano(c='/Game/Moda/Alfaiate/M_PanoFino'):     # entra entre a conta que já existe e a saída: com zero tiros sai a mesma cor
    ML, MP, E = X.MaterialEditingLibrary, X.MaterialProperty, X.EditorAssetLibrary; m = E.load_asset(c); nos = lambda k: [o for o in X.ObjectIterator(k) if o.get_outer() == m]; novo = lambda k, x, y: ML.create_material_expression(m, k, x, y)
    velho = [e for e in nos(X.MaterialExpressionCustom) if str(e.get_editor_property('description')) == 'PanoBala']; F = {str(e.get_editor_property('parameter_name')): (e, 'RGBA') for e in nos(X.MaterialExpressionVectorParameter)}
    if velho: BC = next(e for e in nos(X.MaterialExpressionCustom) if 'return C*lerp' in str(e.get_editor_property('code'))); [ML.delete_material_expression(m, e) for e in velho]; RB = next(e for e in nos(X.MaterialExpressionTextureSampleParameter2D) if str(e.get_editor_property('parameter_name')) == 'ORM')
    else: BC = ML.get_material_property_input_node(m, MP.MP_BASE_COLOR); RB = ML.get_material_property_input_node(m, MP.MP_ROUGHNESS)
    for i, n in enumerate(NOMES):
        if n not in F: s = novo(X.MaterialExpressionVectorParameter, -900, 1800+i*160); s.set_editor_property('parameter_name', n); s.set_editor_property('default_value', X.LinearColor(0, 0, 0, 0)); F[n] = (s, 'RGBA')
    L = {n: F[n] for n in NOMES}; L.update(BC=(BC, ''), RB=(RB, 'G'))
    for n, k in (('P', X.MaterialExpressionPreSkinnedPosition), ('Np', X.MaterialExpressionPreSkinnedNormal)): a = novo(k, -900, 1600); v = novo(X.MaterialExpressionVertexInterpolator, -650, 1600); ML.connect_material_expressions(a, '', v, ''); L[n] = (v, '')
    cu = novo(X.MaterialExpressionCustom, 100, -300); cu.set_editor_property('description', 'PanoBala'); cu.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT3); cu.set_editor_property('code', PANO_COR); I = []
    for n in L: z = X.CustomInput(); z.set_editor_property('input_name', n); I.append(z)
    cu.set_editor_property('inputs', I); o = X.CustomOutput(); o.set_editor_property('output_name', 'Fora'); o.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT1); o2 = X.CustomOutput(); o2.set_editor_property('output_name', 'Pen'); o2.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT1); o3 = X.CustomOutput(); o3.set_editor_property('output_name', 'Esp'); o3.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT1); cu.set_editor_property('additional_outputs', [o, o2, o3])
    pe = [e for e in nos(X.MaterialExpressionMultiply) if str(e.get_editor_property('desc')) == 'PenBala']; mu = pe[0] if pe else novo(X.MaterialExpressionMultiply, 400, -600)
    if not pe: mu.set_editor_property('desc', 'PenBala'); ML.connect_material_expressions(ML.get_material_property_input_node(m, MP.MP_SUBSURFACE_COLOR), '', mu, 'A')      # a penugem do pano molhado deita: sem isso o sangue fica rosa
    ML.connect_material_expressions(cu, 'Pen', mu, 'B'); ML.connect_material_property(mu, '', MP.MP_SUBSURFACE_COLOR)
    es = ML.get_material_property_input_node(m, MP.MP_SPECULAR); assert es is None or es.get_class().get_name() == 'MaterialExpressionCustom', 'o pano ja tinha brilho proprio: '+es.get_name()
    ruim = [n for n, (e, s) in L.items() if not ML.connect_material_expressions(e, s, cu, n)]+[k for k, p in (('return', MP.MP_BASE_COLOR), ('Fora', MP.MP_ROUGHNESS), ('Esp', MP.MP_SPECULAR)) if not ML.connect_material_property(cu, k, p)]; ML.recompile_material(m); return dict(sem_ligar=ruim, salvo=E.save_loaded_asset(m), nos=[BC.get_name(), RB.get_name()])
# furo na parede: cratera rasa de reboco, furo fundo no meio, lasca torta. E a poça, que é a mancha de sempre crescendo no chão
PAREDE = BASE+'''}; BL bl; float2 p=(UV*2-1)*3.2; float r=length(p),a=atan2(p.y,p.x); float s=Semente; float3 c3=float3(cos(a),sin(a),0); float tor=bl.n(c3*1.7+s)+.6*bl.n(c3*4.3+s); float gr=bl.n(float3(p*6,s)); float R=1.55*(1+.26*tor); float cr=smoothstep(R,R-.16,r); float fu=smoothstep(.40*(1+.10*tor),.27,r); float ang=saturate(r/max(R,.1));
float3 c=lerp(float3(.30,.285,.265),float3(.47,.455,.43),ang)*(1+.16*gr); c*=lerp(1,.62,smoothstep(.75,.35,r)); c=lerp(c,float3(.012,.011,.010),fu); float po=exp(-max(0,r-R)*1.5)*.30*(1+.5*gr)*step(r,3.1)*smoothstep(3.1,2.3,r); c=lerp(float3(.50,.485,.46),c,cr);
float2 g=(r>.01?p/r:0)*cr*(1-fu)*(.35+1.1*smoothstep(R-.5,R-.05,r)+.9*smoothstep(.75,.4,r)); g+=.35*cr*float2(gr,bl.n(float3(p*6+9,s))); Nor=normalize(float3(-g,1)); Al=max(cr,po); return c;'''
POCA = BASE+'''}; BL bl; float2 p=(UV*2-1)*1.3; float r=length(p),a=atan2(p.y,p.x),s=Semente; float3 c3=float3(cos(a),sin(a),0); float e=.80+.24*bl.n(c3*1.1+s)+.12*bl.n(c3*2.7+s)+.03*bl.n(c3*7+s); float d=e-r; float m=smoothstep(0,.030,d); Al=m*.985; float bo=exp(-max(d,0)*14); float2 g=(r>.01?p/r:0)*bo*.55*m; Nor=normalize(float3(g,1)); return lerp(float3(.030,.0011,.0010),float3(.13,.0055,.0046),exp(-max(d,0)*7)*.8);'''
def poca(): return parede(n='M_sangue_poca', cod=POCA, ro_=.10)      # sangue juntando no chão: borda redonda e mole, brilha, mais claro onde é raso
def parede(D='/Game/Gente/Ferida', n='M_furo_parede', cod=PAREDE, ro_=.92):
    ML, MP, E = X.MaterialEditingLibrary, X.MaterialProperty, X.EditorAssetLibrary; p = D+'/'+n; m = E.load_asset(p) if E.does_asset_exist(p) else X.AssetToolsHelpers.get_asset_tools().create_asset(n, D, X.Material, X.MaterialFactoryNew()); ML.delete_all_material_expressions(m); m.set_editor_property('blend_mode', X.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property('material_domain', X.MaterialDomain.MD_DEFERRED_DECAL); novo = lambda k, x, y: ML.create_material_expression(m, k, x, y)
    uv = novo(X.MaterialExpressionTextureCoordinate, -900, 0); s = novo(X.MaterialExpressionScalarParameter, -900, 200); s.set_editor_property('parameter_name', 'Semente'); cu = novo(X.MaterialExpressionCustom, -500, 0); cu.set_editor_property('output_type', X.CustomMaterialOutputType.CMOT_FLOAT3); cu.set_editor_property('code', cod); I = []
    for k in ('UV', 'Semente'): z = X.CustomInput(); z.set_editor_property('input_name', k); I.append(z)
    O = []
    for k, t in (('Nor', X.CustomMaterialOutputType.CMOT_FLOAT3), ('Al', X.CustomMaterialOutputType.CMOT_FLOAT1)): z = X.CustomOutput(); z.set_editor_property('output_name', k); z.set_editor_property('output_type', t); O.append(z)
    cu.set_editor_property('inputs', I); cu.set_editor_property('additional_outputs', O); ro = novo(X.MaterialExpressionConstant, -500, 400); ro.set_editor_property('r', ro_); r = [ML.connect_material_expressions(uv, '', cu, 'UV'), ML.connect_material_expressions(s, '', cu, 'Semente')]+[ML.connect_material_property(cu, k, q) for k, q in (('return', MP.MP_BASE_COLOR), ('Nor', MP.MP_NORMAL), ('Al', MP.MP_OPACITY))]+[ML.connect_material_property(ro, '', MP.MP_ROUGHNESS)]; ML.recompile_material(m); return r+[E.save_loaded_asset(m)]
