# Árvore de rua (inspirada na sibipiruna, comum em São Paulo): casca em placa, raiz que levanta a calçada, folha composta de verdade. Um ramo só, repetido por instância
import sys,os,json; import numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from base import *
comeca(); CAS=mat('casca',(.120,.104,.086),.88,0,.45,(.022,.017,.012),.35,0,1.6,1.6); FOL=mat('folha',(.045,.125,.018),.34,0,.35,(.11,.105,.015),.9,.15,0,2); RAQ=mat('talo',(.10,.115,.030),.5,0,.2,gota=0); TER=mat('terra',(.030,.019,.012),.75,0,.6,(.008,.006,.004),.5,0,2,4); CIM=mat('cimento',(.135,.130,.120),.70,0,1.0,(.030,.028,.022),.35,0,1.6,3.2); SEC=mat('folha_seca',(.23,.11,.025),.6,0,.6,(.05,.02,.008),.4)
random.seed(21)
eixo=lambda z:V((.10*math.sin(z*.9+.4)-.039+.05*z*.4,.07*math.sin(z*1.25),z))
def placa(a,z,r):   # casca de sibipiruna: fissura fina e comprida, plaquinha solta, grão
    x,y=math.cos(a)*r,math.sin(a)*r; w=V((noise.noise(V((x*9,y*9,z*2.2))),noise.noise(V((x*9+7,y*9,z*2.2))),0)); p=V((x*34,y*34,z*5.5))+w*1.5
    f1=abs(noise.noise(p)); f2=abs(noise.noise(p*2.1+V((5,3,1)))); q=V((x*30,y*30,z*17))+w*2.2; d,pt=noise.voronoi(q); e=d[1]-d[0]; lasca=noise.noise(pt[0]*2.7)
    k=lambda v,l:(1-min(1,v/l))**1.5
    return -.0080*k(f1,.17)-.0036*k(f2,.15)-.0022*k(e,.10)+.0030*lasca+.0018*noise.noise(V((x*70,y*70,z*50)))+.0009*noise.noise(V((x*230,y*230,z*170)))
RAIZ=[(-1.9,1.0),(-.75,.8),(.55,1.1),(1.7,.75),(2.75,.9)]
def r0(a,z): 
    r=.185-.012*z+.012*noise.noise(V((math.cos(a)*1.2,math.sin(a)*1.2,z*.8))); k=math.exp(-max(0,z)/.17)
    for q,f in RAIZ: d=(a-q+pi)%(2*pi)-pi; r+=k*f*(.21*math.exp(-(d/.30)**2)+.03)
    for q,zz,s in((-1.35,1.62,.075),(-2.3,.95,.05)):   # nó de galho podado
        d=math.hypot(((a-q+pi)%(2*pi)-pi)*.18,(z-zz)*.85); r+=.030*math.exp(-(d/s)**2)-.034*math.exp(-(d/(s*.48))**2)
    return r
ALT=3.0; COS=2.36; na=460; Z=[-.05+i*(COS+.05)/830 for i in range(831)]; # daqui para cima quem desenha é a forquilha
vs=[];fs=[]
for z in Z:
    c=eixo(z)
    for k in range(na): a=2*pi*k/na-pi; r=r0(a,z); r+=placa(a,z,.19); vs.append(c+V((math.cos(a)*r,math.sin(a)*r,0)))
for i in range(len(Z)-1):
    for k in range(na): fs.append((i*na+k,i*na+(k+1)%na,(i+1)*na+(k+1)%na,(i+1)*na+k))
obj('tronco',vs,fs,CAS)
# galhos: cada um nasce do anterior, afina e sobe procurando luz
pontas=[]; MESTRE=[]; SOLTA=.74   # os três galhos mestres ficam por conta da forquilha até 74 cm
def galho(p,d,r,comp,nivel):
    n=max(6,int(comp/.10)); pts=[V(p)]; q=V(d).normalized(); R=[r]
    for i in range(n):
        q=(q+V((random.gauss(0,.11),random.gauss(0,.11),random.gauss(.02,.08)))+V((0,0,.05 if nivel<2 else -.015))).normalized(); pts.append(pts[-1]+q*comp/n); R.append(max(.004,r*(1-.62*(i+1)/n)))
    S=14 if r>.03 else 4; cur=curva(pts,S); RR=[R[min(n,i//S)]+(R[min(n,i//S+1)]-R[min(n,i//S)])*(i%S)/S for i in range(len(cur))]; m=max(6,int(6+r*1000)) if r>.03 else max(6,int(6+r*170)); ac=[0]
    for a_,b_ in zip(cur,cur[1:]): ac.append(ac[-1]+(b_-a_).length)
    if nivel: RR=[q*(1+(.42 if nivel<3 else .25)*math.exp(-(a_/(r*1.5))**2)) for q,a_ in zip(RR,ac)]   # colarinho: o galho alarga onde nasce
    k0=0
    if nivel==0: MESTRE.append((cur,RR,ac)); k0=next(i for i,a_ in enumerate(ac) if a_>SOLTA-.05)
    o=tubo(cur[k0:],RR[k0:],CAS,m,nome='galho')
    if r>.03:
        for v in o.data.vertices: v.co+=v.normal*(.007*r/.09*noise.noise(V((v.co.x*26,v.co.y*26,v.co.z*9)))-.0045*min(1,r/.07)*max(0,1-abs(noise.noise(V((v.co.x*55,v.co.y*55,v.co.z*13))))/.16))
    if nivel>=3: pontas.extend([(pts[i],(pts[min(n,i+1)]-pts[i-1]).normalized()) for i in range(max(1,n//3),n+1,2)]); return
    for k in range([4,4,4][nivel]):
        t=random.uniform(.38,1) if k else 1; i=min(n,max(1,int(t*n))); dr=(pts[i]-pts[i-1]).normalized(); u=dr.orthogonal().normalized(); a=random.random()*2*pi+k*2.4; ab=random.uniform(.45,.95); galho(pts[i]-dr*.01,dr*math.cos(ab)+(u*math.cos(a)+dr.cross(u)*math.sin(a))*math.sin(ab),R[i]*.74,comp*random.uniform(.55,.75),nivel+1)
topo=eixo(ALT-.12)
for a,inc,r in((.4,.62,.115),(2.5,.55,.105),(4.4,.70,.110)): galho(topo-V((0,0,.12)),(math.cos(a)*math.sin(inc),math.sin(a)*math.sin(inc),math.cos(inc)),r,1.75,0)
# forquilha: tronco e três galhos num volume só, fundidos, com a casca seguindo cada braço e a crista enrugada onde dois se encontram
def forquilha():
    from scipy.spatial import cKDTree; from skimage.measure import marching_cubes
    passo_=.0075; lo=np.array([-.62,-.62,COS-.045]); n=[int(1.24/passo_)+1,int(1.24/passo_)+1,int(1.34/passo_)+1]; EX=[]
    for cur,RR,ac in MESTRE:   # eixo denso, com direção e referência que não torce
        P=[];Rr=[];A=[]
        for i in range(len(cur)-1):
            if ac[i]>SOLTA+.10: break
            k=max(1,int((ac[i+1]-ac[i])/.004))
            for q in range(k): t=q/k; P.append(cur[i].lerp(cur[i+1],t)); Rr.append(RR[i]+(RR[i+1]-RR[i])*t); A.append(ac[i]+(ac[i+1]-ac[i])*t)
        up=None; U=[];W=[]
        for i,p_ in enumerate(P): t=(P[min(i+1,len(P)-1)]-P[max(0,i-1)]).normalized(); up=up or t.orthogonal().normalized(); up=(up-t*up.dot(t)).normalized(); U.append(up); W.append(t.cross(up))
        EX.append((np.array(P),np.array(Rr),np.array(A),np.array(U),np.array(W),cKDTree(np.array(P))))
    zt=np.linspace(COS-.3,ALT+.1,400); et=np.array([eixo(z) for z in zt])
    def campos(X):
        z=X[:,2]; ex=np.interp(z,zt,et[:,0]); ey=np.interp(z,zt,et[:,1]); fl=np.clip((z-2.42)/.36,0,1); rt=.185-.012*z+.030*fl*fl*(3-2*fl); h=np.hypot(X[:,0]-ex,X[:,1]-ey); D=[np.where(z<2.70,h-rt,np.sqrt(h**2+np.maximum(0,z-2.70)**2)-rt)]
        for P,Rr,A,U,W,K in EX: d,i=K.query(X); q_=np.clip(A[i]/.36,0,1); cresce=(.30+.70*q_*q_*(3-2*q_))*(1+.16*np.exp(-((A[i]-.40)/.14)**2)); D.append(d-Rr[i]*cresce)
        return np.array(D)
    def junta_(D,X): q=np.clip((X[:,2]-2.50)/.42,0,1); k=.010+.050*q*q*(3-2*q); m=D.min(0); return -k*np.log(np.exp(-(D-m)/k).sum(0))+m
    gx=[lo[i]+passo_*np.arange(n[i]) for i in range(3)]; vol=np.empty(n,'f4')
    for i in range(n[0]): Yg,Zg=np.meshgrid(gx[1],gx[2],indexing='ij'); X=np.c_[np.full(Yg.size,gx[0][i]),Yg.ravel(),Zg.ravel()]; vol[i]=junta_(campos(X),X).reshape(n[1],n[2])
    v,f,_,_=marching_cubes(vol,0,spacing=(passo_,)*3); v=v+lo; f=f[:,::-1]
    # mais fina: cada triângulo vira quatro e volta à superfície
    e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); un,inv=np.unique(e,axis=0,return_inverse=True); inv=inv.ravel(); N0=len(v); m=len(f); v=np.vstack([v,(v[un[:,0]]+v[un[:,1]])/2]); a,b,c=N0+inv[:m],N0+inv[m:2*m],N0+inv[2*m:]; f=np.vstack([np.c_[f[:,0],a,c],np.c_[a,f[:,1],b],np.c_[c,b,f[:,2]],np.c_[a,b,c]])
    h=.004; jc=lambda X:junta_(campos(X),X); g=lambda X:np.stack([(jc(X+np.eye(3)[i]*h)-jc(X-np.eye(3)[i]*h))/(2*h) for i in range(3)],1)
    G_=g(v); G_/=np.linalg.norm(G_,axis=1)[:,None]; v=v-G_*jc(v)[:,None]
    D=campos(v); w=np.exp(-(D-D.min(0))/.020); w/=w.sum(0); so=np.sort(D,0); vinco=np.exp(-((so[1]-so[0])/.030)**2); braco=[]
    for P,Rr,A,U,W,K in EX: d,i=K.query(v); q=v-P[i]; braco.append((np.arctan2((q*W[i]).sum(1),(q*U[i]).sum(1)),A[i],Rr[i]))
    vs=[];cav=np.empty(len(v)); vivo=np.ones(len(v),bool)
    for i in range(len(v)):
        x,y,z=v[i]; d=0; c=eixo(z); a=math.atan2(y-c.y,x-c.x); wt=w[0,i]
        if wt>.02: d+=wt*placa(a,z,.19); base=wt*min(1,max(0,(2.75-z)/.25))*(r0(a,z)-(.185-.012*z)); 
        else: base=0
        for k,(an,ar,rr) in enumerate(braco):
            if w[k+1,i]>.02: s_=ar[i]; fim_=sua((SOLTA-.02-s_)/.42); d+=w[k+1,i]*(placa(an[i],s_+k*7.3,.13)*fim_*min(1,rr[i]/.10)*(.25+.75*sua((s_-.12)/.16))+(1-fim_)*(.007*rr[i]/.09*noise.noise(V((x*26,y*26,z*9)))-.0045*max(0,1-abs(noise.noise(V((x*55,y*55,z*13))))/.16)))
        p_=V((x,y,z)); lon=0 if z<COS+.1 else min(1,(z-COS-.1)/.1); cr=vinco[i]*lon*sua((z-2.80)/.12)*(1-sua((max(q[1][i] for q in braco)-.42)/.12)); rug=noise.noise(V((x*26,y*26,z*95)))
        d+=cr*(.0085+.0065*rug-.0050*max(0,1-abs(noise.noise(p_*42))/.13)); d+=.0016*noise.noise(p_*60)*lon*sua((SOLTA-.02-max(q[1][i] for q in braco)*1.)/.2)
        vs.append(p_+V(G_[i])*(base+d)); cav[i]=max(.16,min(1.25,1+d*(115 if cr<.05 else 62)))
        sm=max((q[1][i],w[k+1,i]) for k,q in enumerate(braco)); vivo[i]=not any(q[1][i]>SOLTA and w[k+1,i]>.5 for k,q in enumerate(braco)) and z>COS-.030
    f=f[vivo[f].all(1)]; us=np.unique(f); mp=-np.ones(len(v),int); mp[us]=np.arange(len(us)); o=obj('forquilha',[vs[i] for i in us],[tuple(int(q) for q in t) for t in mp[f]],CAS); at=o.data.attributes.new('cav','FLOAT','POINT'); at.data.foreach_set('value',cav[us].astype('f4')); print('forquilha',len(f))
sua=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
forquilha()
# canteiro: guia quebrada, terra e placa de calçada levantada pela raiz
L=.62
for i,(x0,y0,x1,y1) in enumerate(((-L,-L,L,-L),(L,-L,L,L),(L,L,-L,L),(-L,L,-L,-L))):
    n=3
    for k in range(n):
        if (i,k)==(0,2): continue
        a=V((x0,y0,0)).lerp(V((x1,y1,0)),k/n); b=V((x0,y0,0)).lerp(V((x1,y1,0)),(k+1)/n); m=(a+b)/2; h=.035*(i==0)*(k+1)/2+random.uniform(0,.006); caixa((m.x,m.y,.02+h),((b-a).length*.985 if i%2==0 else .085,.085 if i%2==0 else (b-a).length*.985,.12),CIM,.006,Matrix.Rotation(random.uniform(-.03,.03)-(.05 if i==0 else 0),3,'Y')@Matrix.Rotation(random.uniform(-.02,.02),3,'X'))
vs=[];fs=[];n=130
for i in range(n+1):
    for j in range(n+1): x,y=(i/n*2-1)*L,(j/n*2-1)*L; q=V((x,y,0)); vs.append(V((x,y,.012+.022*noise.noise(q*4)+.009*noise.noise(q*17)+.006*noise.noise(q*60)+.05*math.exp(-(q.length/.42)**2))))
for i in range(n):
    for j in range(n): fs.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
obj('terra',vs,fs,TER)
for x,y,rx,ry,h in((-.42,-.92,.09,.02,.055),(.24,-.93,.05,-.07,.032),(.90,-.90,.0,-.02,.0)):   # placa de cimento levantada, com quina quebrada
    caixa((x,y,h-.015),(.64,.50,.05),CIM,.005,Matrix.Rotation(ry,3,'Y')@Matrix.Rotation(rx,3,'X'))
# folha composta: 8 pares de penas, 12 pares de folíolos em cada
def folha(vs,fs,vt,ft,base,dirx,cima,comp,queda):
    lado=dirx.cross(cima).normalized(); cima=lado.cross(dirx).normalized(); eix=lambda t:base+dirx*comp*t+cima*(-queda*t*t*comp)
    def talo(p,q,r):
        e=(q-p).normalized(); u=e.orthogonal().normalized(); w=e.cross(u); i=len(vt); vt.extend([p+(u*math.cos(a)+w*math.sin(a))*r for a in(0,2.09,4.19)]+[q+(u*math.cos(a)+w*math.sin(a))*r*.6 for a in(0,2.09,4.19)]); ft.extend([(i+k,i+(k+1)%3,i+3+(k+1)%3,i+3+k) for k in range(3)])
    for i in range(8): talo(eix(i/8),eix((i+1)/8),.0011)
    for i in range(1,9):
        t=i/8.4; p=eix(t); cp=comp*.36*(math.sin(pi*(.18+.72*t))**.7)
        for s in(-1,1):
            d=(lado*s+dirx*.42+cima*random.uniform(-.18,.02)).normalized(); fim_=p+d*cp-cima*cp*.10; talo(p,fim_,.0005)
            n=max(6,int(cp/.0068)); lf=(d.cross(cima)).normalized(); lc=lf.cross(d).normalized()
            for k in range(1,n+1):
                tt=k/n; b=p.lerp(fim_,tt)-cima*cp*.05*math.sin(pi*tt); c=.0118*(1-.35*abs(tt-.45)); g=.0030*(1-.2*tt)
                for z in(-1,1):
                    if random.random()<.03: continue
                    e=(lf*z+d*.30+lc*random.uniform(-.25,.12)).normalized(); w=e.cross(lc).normalized(); q0=len(vs); x=lc*.0009; vs.extend([b,b+e*c*.32+w*g+x,b+e*c*.78+w*g*.82+x,b+e*c,b+e*c*.78-w*g*.82+x,b+e*c*.32-w*g+x,b+e*c*.55]); fs.extend([(q0,q0+5,q0+6),(q0,q0+6,q0+1),(q0+1,q0+6,q0+2),(q0+2,q0+6,q0+3),(q0+3,q0+6,q0+4),(q0+4,q0+6,q0+5)])
def ramo(nome,sem):
    random.seed(sem); vs=[];fs=[];vt=[];ft=[]; Q=[V((0,0,0))]; d=V((1,0,0))
    for i in range(7): d=(d+V((0,random.gauss(0,.12),random.gauss(-.05,.10)))).normalized(); Q.append(Q[-1]+d*.052)
    for i in range(11):
        t=1+i*.6; k=min(6,int(t)); b=Q[k].lerp(Q[k+1],t-k) if k<7 else Q[7]; a=i*2.399; s=V((.55+.05*i,math.cos(a),math.sin(a)*.55+.12)).normalized(); folha(vs,fs,vt,ft,b,s,(V((0,0,1))-s*s.z).normalized(),random.uniform(.19,.26),random.uniform(.25,.55))
    a=bpy.data.meshes.new(nome); n=len(vs); a.from_pydata([tuple(v) for v in vs+vt],[],fs+[tuple(i+n for i in f) for f in ft]); a.materials.append(FOL); a.materials.append(RAQ)
    for i,q in enumerate(a.polygons): q.use_smooth=i<len(fs); q.material_index=0 if i<len(fs) else 1
    a.update(); a.calc_loop_triangles(); print(nome,len(a.loop_triangles)); return a
# folhas caídas
random.seed(4); vs=[];fs=[]
for _ in range(420):
    a=random.random()*2*pi; r=.25+random.random()**.6*1.3; p=V((math.cos(a)*r,math.sin(a)*r,0)); p.z=.0335 if max(abs(p.x),abs(p.y))<L else .004; e=V((math.cos(a*7),math.sin(a*7),0)); w=V((-e.y,e.x,0)); c=random.uniform(.009,.013); i=len(vs); vs+=[p,p+e*c*.5+w*.003+V((0,0,.001)),p+e*c+V((0,0,.0025)),p+e*c*.5-w*.003+V((0,0,.001))]; fs.append((i,i+3,i+2,i+1))
obj('caidas',vs,fs,SEC)
o=fim('arvore','arvore.glb'); ul=o.data.uv_layers[0].data
for l in o.data.loops: v=o.data.vertices[l.vertex_index]; n=v.normal; a=max(range(3),key=lambda i:abs(n[i])); i,j=[(1,2),(0,2),(0,1)][a]; ul[l.index].uv=(v.co[i],v.co[j])
CV=o.data.attributes['cav'].data; ca=o.data.color_attributes['uso']; nm=[m.name for m in o.data.materials]; lq=set()   # líquen claro e musgo no pé, do lado da sombra
for q in o.data.polygons:
    if nm[q.material_index]=='casca': lq.update(q.vertices)
for i in lq:
    p=o.data.vertices[i].co; c=V(ca.data[i].color[:3])*.75; a=math.atan2(p.y-eixo(p.z).y,p.x-eixo(p.z).x); c=c*(CV[i].value if CV[i].value>0 else max(.16,min(1.25,1+placa(a,p.z,.19)*115)) if p.z<COS else .92+.3*noise.noise(p*24)); f=max(0,min(1,(noise.noise(V((p.x*7,p.y*7,p.z*4)))+.35*noise.noise(p*30)-.20)/.16)); m=max(0,1-p.z/.42)*max(0,min(1,(noise.noise(p*11)+.02)/.3)); c=c.lerp(V((c.x*1.75+.12,c.y*1.8+.13,c.z*1.75+.12)),f*.75).lerp(V((c.x*.62,c.y*.86,c.z*.22)),m*.8); c=V([min(1,q) for q in c]); ca.data[i].color=(*c,1)
def emagrece():   # a forma fica, o triângulo que não aparece sai
    md=o.modifiers.new('d','DECIMATE'); o.data.calc_loop_triangles(); md.ratio=314000/len(o.data.loop_triangles); bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='d'); o.data.calc_loop_triangles(); print('arvore magra triangulos',len(o.data.loop_triangles))
emagrece()
for mt,ea,eb in((CIM,.55,1.4),(CAS,.72,1.25)):   # grão fino na cor
    nt=mt.node_tree; P=nt.nodes['Principled BSDF']; e=P.inputs['Base Color'].links[0].from_socket; tc=nt.nodes.new('ShaderNodeTexCoord'); x=nt.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=520; nt.links.new(tc.outputs['Object'],x.inputs['Vector']); q=nt.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value=.33; q.inputs[2].default_value=.67; q.inputs[3].default_value=ea; q.inputs[4].default_value=eb; nt.links.new(x.outputs[0],q.inputs[0]); v=nt.nodes.new('ShaderNodeVectorMath'); v.operation='SCALE'; nt.links.new(e,v.inputs[0]); nt.links.new(q.outputs[0],v.inputs['Scale']); nt.links.new(v.outputs[0],P.inputs['Base Color'])
nt=CAS.node_tree; P=nt.nodes['Principled BSDF']; e=P.inputs['Base Color'].links[0].from_socket; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='uso'; mm=nt.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; ga=nt.nodes.new('ShaderNodeVectorMath'); ga.operation='SCALE'; ga.inputs['Scale'].default_value=1.75; nt.links.new(e,ga.inputs[0]); nt.links.new(ga.outputs[0],mm.inputs[6]); nt.links.new(at.outputs[0],mm.inputs[7]); nt.links.new(mm.outputs[2],P.inputs['Base Color'])
P=FOL.node_tree.nodes['Principled BSDF']; P.inputs['Subsurface Weight'].default_value=0; P.inputs['Transmission Weight'].default_value=0
tl=FOL.node_tree; tr=tl.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(.13,.30,.03,1); ms=tl.nodes.new('ShaderNodeMixShader'); ms.inputs[0].default_value=.38; sa=tl.nodes['Material Output']; tl.links.new(P.outputs[0],ms.inputs[1]); tl.links.new(tr.outputs[0],ms.inputs[2])
M=[ramo(f'ramo_{i}',30+i) for i in range(3)]; random.seed(8); inst=[]
for p,d in pontas:
    for _ in range(1+(random.random()<.55)):
        a=random.random()*2*pi; e=(V(d)*.8+V((math.cos(a),math.sin(a),random.uniform(-.25,.35)))).normalized(); X=e; Yv=V((0,0,1)).cross(X).normalized(); Zv=X.cross(Yv); s=random.uniform(.85,1.25); m=Matrix((X,Yv,Zv)).transposed().to_4x4(); k=random.randrange(3); q=bpy.data.objects.new(f'ramo{len(inst)}',M[k]); q.matrix_world=Matrix.Translation(p)@m@Matrix.Scale(s,4); bpy.context.scene.collection.objects.link(q); q.select_set(True); inst.append(q)
print('ramos',len(inst),'altura',max(q.location.z for q in inst),'raio',max(q.location.xy.length for q in inst)); o.select_set(True)
if len(sys.argv)>1 and sys.argv[-1]!='so':
    foto([((-.80,-1.30,.92),(0,-.08,.58),36,0)] if len(sys.argv)<4 else [],sys.argv[1],24 if len(sys.argv)<4 else 10,900,1100); s=bpy.context.scene
    for q in list(bpy.data.objects):
        if q.name.startswith('muro'): bpy.data.objects.remove(q)
    wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(.045,.055,.085,1); wd.inputs[1].default_value=.8
    d=bpy.data.lights.new('poste','AREA'); d.energy=3200; d.color=(1,.80,.56); d.size=.4; q=bpy.data.objects.new('poste',d); q.location=(3.4,4.2,8.6); q.rotation_euler=(V((0,0,3.4))-q.location).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
    c=s.camera; P0=V((-1.1,-1.7,1.55)); A=V((.35,.7,4.0)); c.location=P0; c.rotation_euler=(A-P0).to_track_quat('-Z','Y').to_euler(); c.data.lens=30; c.data.dof.use_dof=False; s.render.filepath=sys.argv[1]+'1.png'; len(sys.argv)<4 and bpy.ops.render.render(write_still=True)
    d=bpy.data.lights.new('perto','AREA'); d.energy=38; d.color=(1,.80,.56); d.size=.35; q=bpy.data.objects.new('perto',d); q.location=(-1.9,-.5,3.7); q.rotation_euler=(V((0,0,2.8))-q.location).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
    for i,(P0,A,ln) in enumerate((((-.55,-1.15,2.55),(.04,.05,2.86),32),((1.15,-.62,2.62),(.02,.06,2.88),32))):
        P0=V(P0);A=V(A); c.location=P0; c.rotation_euler=(A-P0).to_track_quat('-Z','Y').to_euler(); c.data.lens=ln; s.render.filepath=sys.argv[1]+f'{2+i}.png'; bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); [q.select_set(True) for q in inst]; bpy.ops.export_scene.gltf(filepath='arvore.glb',export_format='GLB',export_yup=True,use_selection=True); from compacta import compacta; compacta('arvore.glb')
