# executado dentro de cena.py: veste o que roupa_sim.py simulou
j_=np.load(T+f'sim_{n}.npz')
def refina(V,Fq,campos,nv):
    m=bpy.data.meshes.new('tmp');m.from_pydata(V.tolist(),[],Fq.tolist());m.update()
    for k_,v in campos.items(): a=m.attributes.new(k_,'FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.asarray(v,'f4').ravel())
    o=bpy.data.objects.new('tmp',m);S.collection.objects.link(o);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=nv;s.boundary_smooth='PRESERVE_CORNERS';e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;le=lambda c,nm,q,d:(lambda b:(c.foreach_get(nm,b),b.reshape(-1,d))[1])(np.empty(q*d,'f4'))
    P=le(e.vertices,'co',len(e.vertices),3).astype(float);L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);r={k_:le(e.attributes[k_].data,'vector',len(e.vertices),3).astype(float) for k_ in campos};bpy.data.objects.remove(o);return P,L.reshape(-1,4),r
def nrm(V,Fq):
    f=np.cross(V[Fq[:,2]]-V[Fq[:,0]],V[Fq[:,3]]-V[Fq[:,1]]);o=np.zeros_like(V)
    for a in range(3):
        for c in range(4): o[:,a]+=np.bincount(Fq[:,c],f[:,a],len(V))
    return nor(o)
def rd(P,f,s):
    r=np.random.default_rng(s);o=0
    for _ in range(6): o=o+np.sin(P@r.normal(0,f,3)+r.random()*6.28)
    return o/2.45
def linhas(V,Nn,Fq,f,val,mas):
    """linha de nível de f sobre a malha, em ordem"""
    T_=np.concatenate([Fq[:,[0,1,2]],Fq[:,[0,2,3]]]);T_=T_[mas[T_].all(1)];g=f-val;s=g[T_]>0;T_=T_[(s.sum(1)%3)>0];ar={};seg=[]
    for t in T_:
        q=[]
        for a,c in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):
            if (g[a]>0)!=(g[c]>0): k_=(min(a,c),max(a,c));q.append(k_)
        if len(q)==2: seg.append(q)
    for a,c in seg: ar.setdefault(a,[]).append(c);ar.setdefault(c,[]).append(a)
    vis=set();sai=[]
    for ini in sorted(ar,key=lambda k_:len(ar[k_])):
        if ini in vis: continue
        cd=[ini];vis.add(ini)
        while True:
            q=[p for p in ar[cd[-1]] if p not in vis]
            if not q: break
            cd.append(q[0]);vis.add(q[0])
        if len(cd)>8: k_=np.array(cd);w=(g[k_[:,0]]/(g[k_[:,0]]-g[k_[:,1]]+1e-12))[:,None];sai.append((V[k_[:,0]]*(1-w)+V[k_[:,1]]*w,nor(Nn[k_[:,0]]*(1-w)+Nn[k_[:,1]]*w)))
    return sai
PT=[]
def ponto(lin,comp=.27,vao=.10,ra=.030):
    for P,Nn in lin:
        s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        if s_[-1]<1: continue
        a=np.arange(0,s_[-1]-comp,comp+vao);a=a+rn.normal(0,.012,len(a));t=np.linspace(0,1,5);q=(a[:,None]+comp*t[None]).clip(0,s_[-1]);pp=np.stack([np.interp(q,s_,P[:,c]) for c in range(3)],-1);nn=np.stack([np.interp(q,s_,Nn[:,c]) for c in range(3)],-1);PT.append(pp+nn*(ra*.75*np.sin(np.pi*t)**.5-.012)[None,:,None])
def fecha_pt(nome,mat,ra):
    global PT
    if not PT: return
    P=np.concatenate(PT);PT=[];m,k_,_=P.shape;c=bpy.data.hair_curves.new(nome);c.add_curves([k_]*m);c.points.foreach_set('position',V3(P).astype('f4').ravel());'radius' in c.attributes or c.attributes.new('radius','FLOAT','POINT');c.attributes['radius'].data.foreach_set('value',np.tile(np.array([.6,1,1,1,.6])*ra/100,m).astype('f4'));c.materials.append(mat);S.collection.objects.link(bpy.data.objects.new(nome,c));print(nome,m,'pontos')
def tecido(nome,tipo,cor,cor2):
    k=No(nome);uv=k.n('UVMap');x=k.n('SeparateXYZ',{0:uv.outputs[0]});tc=k.n('TexCoord');at=k.n('SeparateColor',{0:k.n('Attribute',attribute_name='zona').outputs[0]});g=k.n('NewGeometry');mo=at.outputs[0];na=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':22.,'Detail':6.});u,v=x.outputs[0],x.outputs[1]
    sen=lambda e:k.mt('SINE',e)
    if tipo=='jeans':
        fi=k.n('TexNoise',{'Vector':k.n('CombineXYZ',{0:k.mt('MULTIPLY',u,14.),1:k.mt('MULTIPLY',v,.55)}),'Scale':1.,'Detail':3.});dg=k.mt('ADD',k.mt('MULTIPLY',u,62.),k.mt('MULTIPLY',v,38.));tw=k.mapa(sen(dg),-1.,1.,0.,1.);al=k.mt('MULTIPLY',tw,k.mapa(sen(k.mt('MULTIPLY',v,150.)),-1.,1.,.55,1.))
        gas=k.mt('ADD',k.mapa(g.outputs['Pointiness'],.50,.545,0.,.55),k.mt('MULTIPLY',at.outputs[1],.55));mx=k.mt('ADD',k.mt('MULTIPLY',al,.30),k.mt('ADD',k.mt('MULTIPLY',gas,k.mapa(na,.3,.7,.5,1.2)),k.mapa(fi,.42,.72,0.,.38)),lim=True);h=k.mt('ADD',al,k.mt('MULTIPLY',fi,.8));bd,bs=.00022,.55
    elif tipo=='cotele':
        w=k.mt('ABSOLUTE',sen(k.mt('MULTIPLY',u,math.pi/.33)));w=k.mt('POWER',w,.55);fi=k.n('TexNoise',{'Vector':k.n('CombineXYZ',{0:k.mt('MULTIPLY',u,9.),1:k.mt('MULTIPLY',v,3.)}),'Scale':2.5,'Detail':5.});mx=k.mt('MULTIPLY',w,k.mapa(fi,.3,.7,.55,1.),lim=True);h=k.mt('ADD',w,k.mt('MULTIPLY',fi,.25));bd,bs=.0011,.9
    else:
        a=k.mt('ADD',k.mt('MULTIPLY',u,72.),k.mt('MULTIPLY',sen(k.mt('MULTIPLY',v,88.)),.9));al=k.mapa(sen(a),-1.,1.,0.,1.);fi=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':420.,'Detail':3.});mx=k.mt('ADD',k.mt('MULTIPLY',al,.55),k.mt('MULTIPLY',fi,.4),lim=True);h=al;bd,bs=.00018,.5
    c=k.n('Mix',{0:mx,6:cor,7:cor2},data_type='RGBA').outputs[2];mh=k.mt('MULTIPLY',mo,(k.mapa(na,.25,.75,.75,1.2) if tipo=='malha' else k.mapa(na,.36,.60,.25,1.35)),lim=True) if MOL else 0.
    if MOL: c=k.n('Mix',{0:mh,6:c,7:k.n('Mix',{0:1.,6:c,7:(.36,.36,.38,1)},data_type='RGBA',blend_type='MULTIPLY').outputs[2]},data_type='RGBA').outputs[2]
    k.p(Base_Color=c,Roughness=k.mapa(mh,0.,1.,.92,.62 if tipo!='jeans' else .5) if MOL else .88,Sheen_Weight=dict(jeans=.12,cotele=.55,malha=.18)[tipo],Sheen_Roughness=.35,Specular_IOR_Level=.35,Normal=k.n('Bump',{'Strength':bs,'Distance':bd,'Height':h}));
    if MOL: k.liga(k.mt('MULTIPLY',mh,.07 if tipo!='jeans' else .15),k.b.inputs['Coat Weight']);k.b.inputs['Coat Roughness'].default_value=.25
    return k.m
def pano(nome,V,Fq,uv,mat,zona,gr):
    o=malha(nome,V,Fq,mat,uv[Fq]);a=o.data.attributes.new('zona','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([zona,np.ones((len(V),1))],1).astype('f4').ravel());s=o.modifiers.new('g','SOLIDIFY');s.thickness=gr/100;s.offset=-1;return o
def calmo(V,Fq,fix,ni,q=.62):
    Ej=np.sort(np.concatenate([Fq[:,[0,1]],Fq[:,[1,2]],Fq[:,[2,3]],Fq[:,[3,0]]]),1);u_,c_=np.unique(Ej,axis=0,return_counts=True);na=np.bincount(u_.ravel(),minlength=len(V)).astype(float);be=u_[c_==1];nb=np.bincount(be.ravel(),minlength=len(V)).astype(float);W_=np.array(V,float)
    for it in range(ni*2):
        M=np.zeros_like(W_);np.add.at(M,u_[:,0],W_[u_[:,1]]);np.add.at(M,u_[:,1],W_[u_[:,0]]);M/=na[:,None];B_=np.zeros_like(W_);np.add.at(B_,be[:,0],W_[be[:,1]]);np.add.at(B_,be[:,1],W_[be[:,0]]);M=np.where((nb>0)[:,None],B_/np.maximum(nb,1)[:,None],M);W_=W_+(M-W_)*(q if it%2==0 else -q*1.04)*fix[:,None]
    return W_
# ---- camiseta
KQ_=cKDTree(Q)
def fora(P,K,A,Na,fo,al):
    e,i=K.query(P,k=4,workers=2);w=1/(e+.05);w/=w.sum(1,keepdims=True);nn=nor((Na[i]*w[...,None]).sum(1));q=(A[i]*w[...,None]).sum(1);d=((P-q)*nn).sum(1);return P+nn*(np.maximum(0,fo-d)*(e[:,0]<al))[:,None],d,e[:,0]
def mede(nm,P,K,A,Na,al): _,d,e=fora(P,K,A,Na,0,al);m=e<al;print('ATRAVESSA',nm,int((d[m]<-.02).sum()),'de',int(m.sum()),'pior %.3f cm'%min(0,d[m].min()))
gct=j_['t_g'];TV=calmo(j_['t_v'],j_['t_f'],np.exp(-(np.maximum(0,-gct-2.)/3.)**2)*.95+.05,30)
TV=calmo(TV,j_['t_f'],np.exp(-(TV[:,0]/3.4)**2-(np.maximum(0,-gct-1.)/4.)**2)*(TV[:,2]>-9),110)
for _ in range(2): TV=fora(TV,KQ_,Q,N,.20,2.)[0]
V,FF_,r=refina(TV,j_['t_f'],dict(r=j_['t_r'],c=np.stack([j_['t_g'],0*j_['t_g'],0*j_['t_g']],1)),2);rp=r['r'];gc=r['c'][:,0];Nn=nrm(V,FF_);uv=np.stack([rp[:,0],rp[:,1]-np.abs(rp[:,2]+10.5)],1);mol=sm(.15,.95,Nn[:,1])*.45+.10
for _ in range(2): V=fora(V,KQ_,Q,N,.12,2.)[0]
lo_=max(linhas(V,Nn,FF_,gc,-.05,np.ones(len(V),bool)),key=lambda q:len(q[0]))[0];s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(lo_,axis=0),axis=1))];q=np.linspace(0,s_[-1],720,endpoint=False);L0_=np.stack([np.interp(q,s_,lo_[:,c]) for c in range(3)],1)
from scipy.ndimage import gaussian_filter1d as gf1
DL=gf1(L0_,24,axis=0,mode='wrap')-L0_;e,i=cKDTree(L0_).query(V,k=6,workers=2);w=1/(e+.1);w/=w.sum(1,keepdims=True);V=V+(DL[i]*w[...,None]).sum(1)*np.exp(-(e[:,0]/2.2)**2)[:,None];Nn=nrm(V,FF_)
for _ in range(2): V=fora(V,KQ_,Q,N,.14,2.)[0]
V=V+Nn*(.035*np.exp(-((gc+.45)/.5)**2)*rd(rp,2.6,5))[:,None]
CT=((.34,.32,.28,1),(.62,.59,.53,1)) if ELA else ((.020,.045,.052,1),(.055,.105,.118,1));MT=tecido('malha','malha',*CT);mede('camiseta x corpo',V,KQ_,Q,N,1.5);VT=V.copy();NT=nrm(V,FF_);KT2=cKDTree(VT);pano('camiseta',V,FF_,uv,MT,np.stack([mol,0*mol,0*mol],1),.09);mk=np.ones(len(V),bool)
for d_ in(-.28,-.62): ponto(linhas(V,Nn,FF_,gc,d_,mk),.20,.07,.016)
k=No('linha_t');k.p(Base_Color=(.50,.47,.42,1) if ELA else (.045,.085,.095,1),Roughness=.6);fecha_pt('ponto_camiseta',k.m,.016)
# ribana: aro grosso canelado
lo=linhas(V,Nn,FF_,gc,-.05,mk);lo=max(lo,key=lambda q:len(q[0]));L,LN=lo;s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];cp=s_[-1];nr=720;q=np.linspace(0,cp,nr,endpoint=False);from scipy.ndimage import gaussian_filter1d as gf1
L=np.stack([np.interp(q,s_,L[:,c]) for c in range(3)],1);L=gf1(L,7,axis=0,mode='wrap');KT_=cKDTree(Q);e,i=KT_.query(L,k=6);bn=nor(N[i].mean(1));tn=nor(np.gradient(np.concatenate([L[-1:],L,L[:1]]),axis=0)[1:-1]);up=np.cross(bn,tn);up*=np.sign(up[:,1:2].mean()) if abs(up[:,1].mean())>.1 else 1;up=nor(up);lgr=1.75;pr=[(-.42,.05),(-.16,.17),(0,.26),(.25,.33),(.7,.34),(1.2,.33),(1.6,.29),(lgr,.18),(lgr+.02,.02),(lgr-.1,-.06),(1.,-.06),(.2,-.05)];base=None;RW=[]
for a,c in pr:
    p=L+up*a;e,i=KT_.query(p,k=6);w=1/(e+.05);w/=w.sum(1,keepdims=True);nn=nor((N[i]*w[...,None]).sum(1));qq=(Q[i]*w[...,None]).sum(1);p=p-nn*np.minimum(((p-qq)*nn).sum(1),0)[:,None];cur=np.maximum(((p-qq)*nn).sum(1),.22);p=p-nn*((p-qq)*nn).sum(1)[:,None]+nn*(np.minimum(cur,.55)+c+.05*np.sin(q*.5+1))[:,None];p=gf1(p,20,axis=0,mode='wrap');p=fora(p,KQ_,Q,N,max(.10,.10+c*.5),2.)[0];RW.append(gf1(p,3,axis=0,mode='wrap')+nn*(.045*np.sin(q*2*np.pi/.27))[:,None]*(c>.1))
RW=np.stack(RW);nl=len(RW);I,J=[v_.ravel() for v_ in np.meshgrid(np.arange(nl-1),np.arange(nr),indexing='ij')];fr_=np.stack([I*nr+J,I*nr+(J+1)%nr,(I+1)*nr+(J+1)%nr,(I+1)*nr+J],1);uvr=np.stack([np.tile(q,nl),np.repeat(np.arange(nl)*.3,nr)],1);o=malha('ribana',RW.reshape(-1,3),fr_,MT,uvr[fr_]);a=o.data.attributes.new('zona','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile(np.array([.55,0,0,1],'f4'),nl*nr))
# ---- casaco
gl=j_['j_gl'];jn=int(j_['j_nj'])
VJ=calmo(j_['j_v'],j_['j_f'],np.where(j_['j_gl'][:,0]>0,.45,1.),85);NT_=nrm(TV,j_['t_f']);KTe=cKDTree(TV);UM=np.ones(len(VJ))
for _ in range(4): VJ=fora(VJ,KTe,TV,NT_,.45,2.)[0];VJ=calmo(VJ,j_['j_f'],UM,4)
VJ=fora(VJ,KTe,TV,NT_,.42,2.)[0]
V,FF_,r=refina(VJ,j_['j_f'],dict(r=j_['j_r'],c=np.stack([j_['j_gf'],j_['j_gg'],0*j_['j_gg']],1),g=np.concatenate([gl,(gl[:,:1]>0)*1.],1)),2);rp=r['r'];df=-r['c'][:,0];gg=-r['c'][:,1];Nn=nrm(V,FF_);col=r['g'][:,2]>.5;x_,y_,z_=rp.T;ax_=np.abs(x_);fren=(z_>-10.3);cor_p=~col;CX_=13.6 if ELA else 15.2
arm=ax_-(CX_-.0*(y_+20));tor=cor_p&(arm<0)
CS=[]   # (campo, máscara, linhas de ponto, lado do relevo)
CS.append((df,cor_p&fren&(df<8),(.30,3.5),None));CS.append((df-3.8,cor_p&fren&(df>.5)&(df<8),(),1))
CS.append((-(y_+27.8+.10*ax_),tor&fren&(df>3.7),(-.22,-.85),-1));CS.append((-(y_+27.0),tor&~fren,(-.22,-.85),-1));CS.append((z_+9.6,tor&(y_>-22)&(gg>.2),(-.22,-.80),-1));CS.append((arm,cor_p&(y_>-40)&(np.abs(arm)<3),(-.22,-.85),-1));CS.append((ax_-(8.9+.05*(y_+28)),tor&fren&(y_<-28.9-.10*ax_),(.22,.85),1));CS.append((gg,cor_p&(gg<2)&(df>.0),(.30,),None))
lc=(jn-1-r['g'][:,0]);cpg=46.;pg=np.minimum(r['g'][:,1],1-r['g'][:,1])*cpg;edg=np.minimum(lc*.72,pg);CS.append((np.where(col&(r['g'][:,0]>6.5),edg,-9),col&(r['g'][:,0]>6.5),(.55,),None))
rel=np.zeros(len(V));gas=np.zeros(len(V));fz1=rd(rp*[1,1,1],2.3,61);fz2=rd(rp,4.4,62)
for f_,m_,pts_,la_ in CS:
    if la_ is not None: t_=f_*la_ if la_>0 else -f_;rel+=m_*.085*sm(-.06,.06,t_)*sm(1.25,1.10,t_)
    c0=np.mean(pts_) if pts_ else .3;pk=np.exp(-((f_-c0)/.75)**2)*m_;rel+=pk*(.035*fz1+.018*fz2);gas=np.maximum(gas,pk*np.clip(.5+.6*fz1,0,1)*.8)
gas=np.maximum(gas,np.maximum(np.exp(-(df/.22)**2)*(cor_p&fren),np.exp(-(edg/.25)**2)*(col&(r['g'][:,0]>6.5)))*1.0)
rel+=.030*rd(rp,1.2,63);V=V+Nn*rel[:,None]
mx_=np.exp(-((ax_-10.)/5.5)**4)*sm(-26,-31,y_)*cor_p*.97
V=calmo(V,FF_,mx_,320);U1=np.ones(len(V))
for _ in range(7): D_=fora(V,KT2,VT,NT,.34,1.6)[0]-V;V=V+calmo(D_,FF_,U1,14)*1.7
V=fora(V,KT2,VT,NT,.21,1.2)[0]
Nn=nrm(V,FF_);mede('casaco x camiseta',V-Nn*(.16 if ELA else .20),KT2,VT,NT,1.5);mede('casaco x corpo',V-Nn*.2,KQ_,Q,N,1.2)
ce=np.array([(CX_+3.0),-24.,-10.5]);dr_=nor(np.array([.16,-1.,.03]) if ELA else np.array([.24,-1.,.03]));pp=np.stack([ax_,y_,z_],1)-ce;al_=pp@dr_;pe=pp-al_[:,None]*dr_;an_=np.arctan2(pe[:,2],pe[:,0]);uv=np.where(col[:,None],np.stack([r['g'][:,1]*cpg,r['g'][:,0]*.72],1),np.where((arm>0)[:,None],np.stack([an_*5.2,al_],1),np.stack([x_,y_-np.abs(z_+10.)],1)))
mol=np.clip(sm(-.05,.85,Nn[:,1])*1.15+.14+.25*sm(-24,-16,y_)*cor_p,0,1.2);zn=np.stack([mol,gas,0*mol],1)
MC=tecido('casaco',*(('jeans',(.012,.021,.052,1),(.20,.25,.33,1)) if ELA else ('cotele',(.012,.011,.006,1),(.105,.082,.040,1))));pano('casaco',V,FF_,uv,MC,zn,.16 if ELA else .20)
for f_,m_,pts_,la_ in CS:
    for d_ in pts_: ponto(linhas(V,Nn,FF_,f_,d_,m_),.28 if ELA else .24,.11 if ELA else .09,.032 if ELA else .024)
k=No('linha');k.p(Base_Color=(.46,.235,.055,1) if ELA else (.12,.092,.045,1),Roughness=.5);fecha_pt('ponto_casaco',k.m,.032 if ELA else .024)
# botão: metal martelado nela, massa nele
KV=cKDTree(rp);la_=1 if ELA else -1
for yb in(-25.6,-33.4,-41.5):
    xo_=np.interp(yb,[-60,-40,-22],[7.6,6.6,5.0] if ELA else [7.8,6.8,5.0])+1.8;_,i=KV.query([la_*xo_,yb,-3.]);cand=np.nonzero((np.abs(ax_-xo_)<.4)&(np.abs(y_-yb)<.4)&(x_*la_>0)&fren&cor_p)[0]
    if not len(cand): continue
    i=cand[np.argmin(np.abs(ax_[cand]-xo_)+np.abs(y_[cand]-yb))];nn=Nn[i];c0=V[i];t1=nor(np.cross(nn,[0,1.,0]));t2=np.cross(nn,t1);pf=np.array([(0,.17),(.30,.185),(.42,.20),(.50,.23),(.62,.25),(.72,.22),(.78,.12),(.76,0),(.3,-.02)]) if ELA else np.array([(0,.12),(.35,.11),(.45,.14),(.60,.21),(.70,.19),(.74,.10),(.70,0),(.2,-.02)]);A_=np.linspace(0,2*np.pi,56,endpoint=False);P=(c0+t1*(pf[:,0][:,None,None]*np.cos(A_)[None,:,None])+t2*(pf[:,0][:,None,None]*np.sin(A_)[None,:,None])+nn*pf[:,1][:,None,None]).reshape(-1,3);I,J=[v_.ravel() for v_ in np.meshgrid(np.arange(len(pf)-1),np.arange(56),indexing='ij')]
    if 'botao' not in bpy.data.materials: k=No('botao');nz=k.n('TexNoise',{'Vector':k.n('TexCoord').outputs['Object'],'Scale':700.});k.p(Base_Color=(.42,.20,.10,1) if ELA else (.045,.03,.02,1),Metallic=1. if ELA else 0.,Roughness=k.mapa(nz,.3,.7,.22,.48),Normal=k.n('Bump',{'Strength':.35,'Distance':.0002,'Height':nz}))
    malha('botao',P,np.stack([I*56+J,I*56+(J+1)%56,(I+1)*56+(J+1)%56,(I+1)*56+J],1),bpy.data.materials['botao'])
if MOL:
    c=V[FF_].mean(1);nn=nor(Nn[FF_].mean(1));w=np.clip(.12+nn[:,1]*.7+nn[:,2]*.25,0,1)*(c[:,1]>-42);i=rn.choice(len(FF_),2600,p=w/w.sum());r_=rn.gamma(2.,.020,2600).clip(.015,.11);gotas(c[i]+nn[i]*(r_*.3)[:,None],nn[i],r_,.75,'gotas_pano')
# fio não entra na roupa: empurra para fora do casaco
KJ=cKDTree(V)
for g_ in('cabelo','solto'):
    o=bpy.data.objects.get(g_)
    if o is None or not ELA: continue
    pt_=o.data.points;b_=np.empty(len(pt_)*3,'f4');pt_.foreach_get('position',b_);b_=b_.reshape(-1,3)*100;P=np.stack([b_[:,0],b_[:,2],-b_[:,1]],1).astype(float);k_=np.nonzero(P[:,1]<-9)[0]
    for _ in range(3): e,i=KJ.query(P[k_],k=3,workers=2);nn=nor(Nn[i].mean(1));d_=((P[k_]-V[i].mean(1))*nn).sum(1);P[k_]+=nn*(np.maximum(0,.16-d_)*(e[:,0]<5))[:,None]
    pt_.foreach_set('position',V3(P).astype('f4').ravel())
