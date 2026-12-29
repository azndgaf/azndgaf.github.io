"""Retrato: python3 cena.py ela|ele saida.exr. Variáveis: LUZ=neutra|noite CAM=... ALTA=1 (malha de 4 milhões) W= AM= """
import bpy,numpy as np,cv2,sys,os,math,re
from mathutils import Vector
from scipy.spatial import cKDTree
n,saida=sys.argv[1:3];ELA=n=='ela';EV=lambda k,d:type(d)(os.environ.get(k,d));T='/home/claude/tmp/ret/';A='/home/claude/jogo/campo/personagem/';LUZ=EV('LUZ','neutra');ALTA=EV('ALTA',0);rn=np.random.default_rng(7)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
b=np.load(T+f'base_{n}.npz');X,Q,N,F,D=[b[k] for k in('X','Q','N','F','D')]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
# ---- pose: cabeça vira sobre o pescoço, olhar e expressão
EX=dict(ela=dict(dentro=.10,fora_E=.18,franze=.10,aperta_E=.45,aperta_D=.30,sorri_E=.10,fecha=.0,abre=.05,narina=.10),ele=dict(dentro=.05,fora_D=.12,franze=.38,aperta_E=.38,aperta_D=.55,sorri_D=.07,fecha=.12,narina=.15))[n];NO=['dentro','fora_E','fora_D','franze','aperta_E','aperta_D','sorri_E','sorri_D','fecha','abre','narina','engole']
DE=sum(D[NO.index(k)]*v for k,v in EX.items()).astype('f4');GIRO=dict(ela=(14,-3,4),ele=(-13,2,-3))[n];OLHO=dict(ela=(-9,1),ele=(9,1))[n]      # graus: vira, levanta, tomba
def R3(y,p,r):
    y,p,r=np.radians([y,p,r]);cy,sy,cp,sp,cr,sr=np.cos(y),np.sin(y),np.cos(p),np.sin(p),np.cos(r),np.sin(r);return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cp,sp],[0,-sp,cp]])@np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])
PV=np.array([0,-11.5,-8.5])
def pose(P,topo=False):
    sh=P.shape;P=P.reshape(-1,3).astype(float);w=sm(-17.5,-9.5,P[:,1]+np.clip(-P[:,2]-4,0,14)*.30);o=np.empty_like(P)
    # interpola o ângulo, não a posição: o pescoço torce sem afinar
    passos=np.round(w*40).astype(int)
    for i in np.unique(passos): k=passos==i;o[k]=(P[k]-PV)@R3(*[a*i/40 for a in GIRO]).T+PV
    return o.reshape(sh)
V3=lambda P:np.stack([P[...,0],-P[...,2],P[...,1]],-1)/100      # cm, y alto -> metros do Blender
KQ=cKDTree(np.c_[Q,N*.5]);KP=cKDTree(Q)
def leva(P):      # expressão levada para um ponto solto (fio, gota)
    d,i=KP.query(P,k=4);w=1/(d+.03);return P+(DE[i]*(w/w.sum(-1,keepdims=True))[...,None]).sum(-2)
def malha(nome,V,Fc,mat,uv=None,suave=True):
    m=bpy.data.meshes.new(nome);Fc=np.asarray(Fc);k=Fc.shape[1];m.vertices.add(len(V));m.vertices.foreach_set('co',V3(np.asarray(V)).astype('f4').ravel());m.loops.add(Fc.size);m.loops.foreach_set('vertex_index',Fc.astype('i4').ravel());m.polygons.add(len(Fc));m.polygons.foreach_set('loop_start',np.arange(0,Fc.size,k,dtype='i4'));m.update()
    if uv is not None: l=m.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.asarray(uv).astype('f4').ravel())
    if suave: m.shade_smooth()
    if mat: m.materials.append(mat)
    o=bpy.data.objects.new(nome,m);S.collection.objects.link(o);return o
# ---- materiais
class No:
    def __init__(s,nome): s.m=bpy.data.materials.new(nome);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF'];s.o=s.t.nodes['Material Output']
    def n(s,tipo,en={},**k):
        x=s.t.nodes.new('ShaderNode'+tipo)
        for a,v in k.items(): setattr(x,a,v)
        for a,v in en.items(): s.liga(v,x.inputs[a])
        return x
    def liga(s,v,e):
        if hasattr(v,'bl_idname') and v.bl_idname.startswith('ShaderNode'): v=v.outputs[0]
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,e)
        else: e.default_value=v
    def p(s,**k):
        for a,v in k.items(): s.liga(v,s.b.inputs[a.replace('_',' ')])
    def mt(s,op,a,c=0.,d=None,lim=False): x=s.n('Math',{0:a,1:c},operation=op,use_clamp=lim);(d is not None) and s.liga(d,x.inputs[2]);return x
    def mapa(s,v,a,c,d,e): return s.n('MapRange',{0:v,1:a,2:c,3:d,4:e})
    def img(s,arq,dado): i=bpy.data.images.load(arq);i.colorspace_settings.name='Non-Color' if dado else 'sRGB';return s.n('TexImage',image=i)
def agua(nome='agua',cor=(1,1,1,1)):
    a=No(nome);g=a.n('BsdfGlass',{'Color':cor,'Roughness':0.,'IOR':1.333});t=a.n('BsdfTransparent',{'Color':(.93,.93,.93,1)});l=a.n('LightPath');a.liga(a.n('MixShader',{0:l.outputs['Is Shadow Ray'],1:g,2:t}),a.o.inputs[0]);return a.m
AG=agua()
# pele
arq=T+f'{n}_cor.png'
if not os.path.exists(arq):
    c=cv2.imread(A+f'protagonistas/{n}_cabeca_cor.webp').astype('f4')/255;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);l=(c@np.array([.0722,.7152,.2126],'f4'))[...,None];c=np.maximum(l+(c-l)*1.16,0)*np.array([1.06,1.075,1.13],'f4');c=np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055);t=cv2.imread(A+f'protagonistas/{n}_cabeca_det.webp')[...,0];lv=np.load(f'/home/claude/tmp/{n}_leve.npz');mk=np.zeros(c.shape[:2],'u1')
    for q_ in (lv['U']*4096*16).round().astype('i4'): cv2.fillConvexPoly(mk,q_,255,cv2.LINE_8,4)
    mk=cv2.erode(mk,np.ones((3,3),'u1'));_,lb=cv2.distanceTransformWithLabels(255-mk,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.nonzero(mk);vy=np.zeros(lb.max()+1,'i4');vx=vy.copy();vy[lb[yy,xx]]=yy;vx[lb[yy,xx]]=xx;c=c[vy[lb],vx[lb]];t=t[vy[lb],vx[lb]]
    cv2.imwrite(arq,(np.clip(c,0,1)*255+.5).astype('u1'));cv2.imwrite(T+f'{n}_rug.png',t)
MOL=EV('MOLHADO',1. if LUZ=='noite' else .0)
k=No('pele');cor=k.img(arq,0);rug=k.img(T+f'{n}_rug.png',1);ob=k.n('Attribute',attribute_name='zona');sep=k.n('SeparateColor',{0:ob.outputs[0]})
tc=k.n('TexCoord');n1=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':38.,'Detail':5.});n2=k.n('TexNoise',{'Vector':tc.outputs['Object'],'Scale':900.,'Detail':2.})
oleo=k.mt('MULTIPLY',sep.outputs[0],k.mapa(n1,.35,.65,.55,1.1));ru=k.mt('SUBTRACT',k.mt('MULTIPLY_ADD',rug,.72,.055),k.mt('MULTIPLY',oleo,.17));ru=k.mt('MULTIPLY_ADD',n2,.10,k.mt('SUBTRACT',ru,.05),lim=True)
_o=tc.outputs['Object'];_v=k.n('TexVoronoi',{'Vector':k.n('Mix',{0:.0006,4:_o,5:n2.outputs[1]},data_type='VECTOR').outputs[1],'Scale':1050.,'Randomness':1.});_p=k.mapa(_v,.0,.42,0.,1.);_e=k.n('TexVoronoi',{'Vector':_o,'Scale':1900.},feature='DISTANCE_TO_EDGE');_q=k.mapa(_e,0.,.10,0.,1.);_m=k.n('TexNoise',{'Vector':_o,'Scale':260.,'Detail':3.});_h=k.mt('ADD',k.mt('ADD',k.mt('MULTIPLY',_p,k.mapa(n1,.3,.7,.55,1.2)),k.mt('MULTIPLY',_q,.35)),k.mt('MULTIPLY',_m,1.3));PORO=EV('PORO',1.);bp=k.n('Bump',{'Strength':.75,'Distance':.000085*PORO,'Height':_h});bc=k.n('Bump',{'Strength':.75,'Distance':.000040*PORO,'Height':_h});k.liga(bc,k.b.inputs['Coat Normal'])
corc=k.n('Mix',{0:k.mt('MULTIPLY',sep.outputs[1],.86),6:cor,7:(.030,.017,.011,1)},data_type='RGBA').outputs[2]
k.p(Normal=bp,Base_Color=corc,Roughness=ru,IOR=1.42,Subsurface_Weight=1.,Subsurface_Radius=(1.,.36,.20),Subsurface_Scale=.0042,Subsurface_Anisotropy=.78,Coat_IOR=1.34,Coat_Roughness=.17);k.b.subsurface_method='RANDOM_WALK_SKIN'
k.liga(k.mt('ADD',k.mt('MULTIPLY',oleo,.10),k.mt('MULTIPLY',k.mapa(n1,.38,.66,.06,.46),MOL)),k.b.inputs['Coat Weight']);PELE=k.m
def fio(nome,mel,verm,rug,rad,rand=.25,cor=None):
    a=No(nome);h=a.n('BsdfHairPrincipled',{},parametrization='COLOR' if cor else 'MELANIN')
    for i,v in{'Roughness':rug,'Radial Roughness':rad,'Coat':.0,'Random Roughness':.2}.items(): h.inputs[i].default_value=v
    if cor: h.inputs['Color'].default_value=cor
    else: h.inputs['Melanin'].default_value=mel;h.inputs['Melanin Redness'].default_value=verm;h.inputs['Random Color'].default_value=rand
    h.inputs['IOR'].default_value=1.40;a.liga(a.n('HairInfo').outputs['Random'],h.inputs['Random']);a.liga(h,a.o.inputs[0]);return a.m
# ---- cabeça
if ALTA:
    cx=T+f'alta_{n}.npz'
    if not os.path.exists(cx):
        d=np.load(f'/home/claude/tmp/{n}.npz');s=open(A+'escultura/assa.py').read();i=s.index('LUG={') if 'LUG={' in s else s.index('def empac');j=s.index('d=np.load(');g={'np':np,'NOME':n,'ELA':ELA};exec(s[i:j],g);U=g['empac'](d['uv']);V=d['V'];ff=d['F'];nn=np.zeros_like(V);fn=np.cross(V[ff[:,2]]-V[ff[:,0]],V[ff[:,3]]-V[ff[:,1]])
        for a in range(3):
            for c in range(4): nn[:,a]+=np.bincount(ff[:,c],fn[:,a],len(V)).astype('f4')
        nn=nor(nn);e,i=KQ.query(np.c_[V,nn*.5],k=3,workers=2);w=1/(e+.01);w/=w.sum(1,keepdims=True);W_=np.zeros_like(V)
        for a in range(3): W_[:,a]=(DE[i,a]*w).sum(1)
        kf=V[ff][:,:,1].min(1)>-26;ff=ff[kf];U=U[kf];us=np.unique(ff);nv=np.full(len(V),-1);nv[us]=np.arange(len(us));np.savez(cx,V=(V+W_)[us],F=nv[ff],U=U.astype('f4'),r=d['ref'][us])
    a=np.load(cx);V,FF,UU,ref=a['V'],a['F'],a['U'],a['r']
else:
    s=open(A+'escultura/assa.py').read();i=s.index('LUG={') if 'LUG={' in s else s.index('def empac');j=s.index('d=np.load(');g={'np':np,'NOME':n,'ELA':ELA};exec(s[i:j],g);UU=g['empac'](np.load(f'/home/claude/tmp/base_{"female" if ELA else "male"}.npz')['uv']);V,FF,ref=Q+DE,F,X
UU=UU.copy();UU[...,1]=1-UU[...,1];ru_=np.ptp(UU,axis=1).max(1)>(.004 if ALTA else .012);UU[ru_]=UU[ru_][:,:1];print('faces na emenda',ru_.sum());oc=malha('cabeca',pose(V),FF,PELE,UU);x,y,z=ref.T;ax=np.abs(x);g=lambda cx,cy,rx,ry:np.exp(-((ax-cx)/rx)**2-((y-cy)/ry)**2)*(z>-4)
zo=np.clip(.85*g(0,4.3,3.4,1.9)+.95*g(0,-2.6,1.25,2.0)+.45*g(3.4,-2.2,1.4,1.0)+.55*g(0,-9.7,1.5,1.0)+.35*g(3.4,1.0,1.5,.5),0,1);sys.path.insert(0,A+'escultura');Zc=__import__('zonas');cou_=Zc.sm(.0,1.1,Zc.linha(n,x,y,z))*~((ax>6.9)&(y<1.6)&(y>-7)&(z<-5.5)&(z>-11.5))*(1. if ELA else .8);at=oc.data.attributes.new('zona','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.stack([zo,cou_,zo*0,zo*0+1],1).astype('f4').ravel())
# ---- olho
def tex_olho():
    im=cv2.imdecode(np.frombuffer(os.popen(f'cd /home/claude/jogo && git show origin/campo:campo/unreal/exporta/gente/{n}_olho_cor.jpg').buffer.read() if 0 else __import__('subprocess').run(['git','-C','/home/claude/jogo','show',f'origin/campo:campo/unreal/exporta/gente/{n}_olho_cor.jpg'],capture_output=True).stdout,'u1'),1);W=im.shape[0];im=cv2.resize(im,(4096,4096),interpolation=cv2.INTER_CUBIC);W=4096;v=np.zeros((W,W),'f4')
    for lado in(0,np.pi):
        for _ in range(46):
            a=lado+rn.normal(0,.50);r=.475;gr=rn.uniform(2.,6.5);pil=[(a,r,gr,rn.uniform(.10,.24))]
            while pil:
                a,r,gr,L=pil.pop();q=[]
                for _ in range(60):
                    q.append((W/2+W*r*np.cos(a),W/2-W*r*np.sin(a)));r-=L/60;a+=rn.normal(0,.013)
                    if r<.245: break
                    if rn.random()<.035 and gr>1.4: pil.append((a+rn.normal(0,.02),r,gr*.6,L*rn.uniform(.3,.7)))
                t=np.zeros((W,W),'u1');cv2.polylines(v,[np.int32(np.array(q)*16)],False,float(min(1,.25+gr*.10)),max(1,int(gr)),cv2.LINE_AA,4)
    v=np.maximum(cv2.GaussianBlur(v,(0,0),1.6),.45*cv2.GaussianBlur(v,(0,0),7));yy,xx=np.mgrid[0:W,0:W].astype('f4');rr=np.hypot(xx-W/2,yy-W/2)/W;esc=sm(.215,.235,rr);c=(im/255.).astype('f4')**2.2;c=c*(1+esc*.25)[...,None];c+=(np.array([.045,.06,.42],'f4')-c)*(np.clip(v*.62,0,.62)*esc)[...,None];c+=(np.array([.16,.18,.42],'f4')-c)*(.32*sm(.37,.47,rr)*np.abs(np.cos(np.arctan2(yy-W/2,xx-W/2)))**3)[...,None];an=np.pi*np.minimum(rr*2,1)**(1/.6);ri=np.where(an<1.6,np.sin(np.minimum(an/1.135,1.57)),2)/.468;ang=np.arctan2(yy-W/2,xx-W/2)
    def fb(ka,kr,s): q=np.random.default_rng(s).random((kr,ka)).astype('f4');q=np.concatenate([q,q[:,:1]],1);G=cv2.resize(q,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC);return cv2.remap(G,((ang/np.pi+1)/2*ka*8).astype('f4'),(np.clip(ri/1.1,0,1)*(kr*8-1)).astype('f4'),cv2.INTER_LINEAR)
    f=.5*fb(150,3,1)+.32*fb(330,5,2)+.28*fb(60,4,3)-.05;cr=fb(26,5,4);PU=.40;t=np.clip((ri-PU)/(1-PU),0,1);co=np.exp(-((t-.20-(cr-.5)*.16)/.15)**2)
    am=np.array([.030,.105,.235] if ELA else [.040,.125,.250],'f4');me=np.array([.013,.048,.120] if ELA else [.018,.060,.135],'f4');es=np.array([.004,.009,.018],'f4');i_=me+(am-me)*np.clip(co*1.05,0,1)[...,None];i_=i_*(.28+1.45*np.clip(f,0,1)**1.35)[...,None];i_*=(1-.55*sm(.60,.35,cr)*sm(.3,.6,t))[...,None];i_+=(es-i_)*(sm(.72,.98,ri))[...,None];i_+=(np.array([.0008]*3,'f4')-i_)*sm(PU+.025,PU-.02,ri)[...,None]
    lim_=sm(1.05,.93,ri+(cr-.5)*.03)[...,None];c=c*(1-lim_)+i_*(.80 if ELA else .72)*lim_;cv2.imwrite(T+f'{n}_olho.png',(np.clip(c,0,1)**(1/2.2)*255).astype('u1'))
if not os.path.exists(T+f'{n}_olho.png'): tex_olho()
k=No('esclera');k.p(Base_Color=k.n('Mix',{0:1.,6:k.img(T+f'{n}_olho.png',0),7:k.n('Attribute',attribute_name='zona').outputs[0]},data_type='RGBA',blend_type='MULTIPLY').outputs[2],Roughness=.35,Subsurface_Weight=.35,Subsurface_Radius=(1,.45,.3),Subsurface_Scale=.0018);ESC=k.m
k=No('cornea');gl=k.n('BsdfGlass',{'Roughness':0.,'IOR':1.376});tr=k.n('BsdfTransparent');lp=k.n('LightPath');k.liga(k.n('MixShader',{0:lp.outputs['Is Shadow Ray'],1:gl,2:tr}),k.o.inputs[0]);COR=k.m
k=No('mucosa');k.p(Base_Color=(.52,.20,.16,1),Roughness=.18,Subsurface_Weight=1.,Subsurface_Radius=(1,.3,.2),Subsurface_Scale=.002,Coat_Weight=1.,Coat_Roughness=.05);MUC=k.m
R=(1.2451741857 if ELA else 1.2100988906);LIM=np.arcsin(.468);car=b['CAR']
def esfera(raio,na=128,nb=110,ini=0.,q=1.6):
    th=ini+(np.pi-ini)*np.linspace(0,1,nb+1)**q;ph=np.linspace(0,2*np.pi,na,endpoint=False);TH,PH=np.meshgrid(th,ph,indexing='ij');d=np.stack([np.sin(TH)*np.cos(PH),np.sin(TH)*np.sin(PH),np.cos(TH)],-1).reshape(-1,3);i,j=np.meshgrid(np.arange(nb),np.arange(na),indexing='ij');i,j=i.ravel(),j.ravel();j2=(j+1)%na;return d,TH.ravel(),PH.ravel(),np.stack([i*na+j,(i+1)*na+j,(i+1)*na+j2,i*na+j2],1)
for i,s in((0,1),(1,-1)):
    ce=b[f'c{i}'].astype(float);Mo=R3(OLHO[0]+(-1.5*s),OLHO[1],0);d,th,ph,fe=esfera(R);rr=np.full(len(d),R);P=d*R;ii=th<LIM;r_=np.sin(th)*R;zl=np.cos(LIM)*R;P[ii,2]=zl-.075*sm(1.,.62,r_[ii]/(np.sin(LIM)*R));uvr=.5*(th*(1+.135*sm(1.7,.7,th))/np.pi)**.6;uv=np.stack([.5+uvr*np.cos(ph),.5+uvr*np.sin(ph)],1)
    oe=malha(f'olho{i}',pose(P@Mo.T+ce),fe,ESC,uv[fe]);q=P@Mo.T;uu=np.clip(q[:,0]*s,b[f'u{i}'][0],b[f'u{i}'][-1]);yc_=np.interp(uu,b[f'u{i}'],b[f'y{i}1'])-.03;yb_=np.interp(uu,b[f'u{i}'],b[f'y{i}0'])+.05;so=(.30+.70*sm(-.02,.30,yc_-q[:,1]))*(.62+.38*sm(-.02,.13,q[:,1]-yb_))*(.62+.38*sm(1.12,.72,np.abs(q[:,0])));a=oe.data.attributes.new('zona','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.stack([so,so,so,so*0+1],1).astype('f4').ravel())
    l_=LIM*1.06;a_=R*np.sin(l_);rc=.82;zc=R*np.cos(l_)-np.sqrt(rc*rc-a_*a_);ct=np.cos(th);cap=zc*ct+np.sqrt(np.maximum(rc*rc-zc*zc*(1-ct*ct),0));h=.004+np.where(th<l_,np.maximum(cap-R,0),0);malha(f'cornea{i}',pose((d*(R+h)[:,None])@Mo.T+ce),fe,COR)
    # filete de lágrima: enche o canto entre a pálpebra de baixo e o globo
    u=b[f'u{i}'];yb,zb=b[f'y{i}0'],b[f'z{i}0'];q=np.stack([ce[0]+u*s,ce[1]+yb+.012,ce[2]+zb-.012],1)[2:-2];q=leva(q);tan=nor(np.gradient(q,axis=0));m=10;a=np.linspace(0,2*np.pi,m,endpoint=False);e1=nor(np.cross(tan,[0,0,1.]));e2=np.cross(tan,e1);rt=.030*np.interp(np.linspace(0,1,len(q)),[0,.05,.9,1],[.3,1,1,.4]);tb=(q[:,None]+(e1[:,None]*np.cos(a)[None,:,None]+e2[:,None]*np.sin(a)[None,:,None])*rt[:,None,None]).reshape(-1,3);I,J=np.meshgrid(np.arange(len(q)-1),np.arange(m),indexing='ij');I,J=I.ravel(),J.ravel();malha(f'lagrima{i}',pose(tb),np.stack([I*m+J,I*m+(J+1)%m,(I+1)*m+(J+1)%m,(I+1)*m+J],1),AG)
    d2,_,_,f2=esfera(1.,40,30,q=1.);c_=car[[j for j in range(2) if car[j][0]*s>0][0]];malha(f'caruncula{i}',pose(leva(d2*np.array([.26,.15,.12])+c_)),f2,MUC)
# ---- fios
fz=np.load(T+f'fios_{n}.npz');MF=dict(cabelo=fio('cabelo',.93 if ELA else .92,.50,EV('RF',.20 if LUZ=='noite' else .30),.45),sobrancelha=fio('sobr',.80,.45,.34,.40),cilio=fio('cilio',.985,.2,.22,.35),barba=fio('barba',.93,.42,.34,.45,.5),penugem=fio('penugem',.0,.0,.40,.5,cor=(.62,.44,.32,1)));MF['solto']=MF['curto']=MF['cabelo']
GOT=[]
for g_ in('cabelo','solto','curto','barba','sobrancelha','cilio','penugem'):
    if g_+'_P' not in fz.files or g_ in EV('SEM','').split(','): continue
    P=fz[g_+'_P'].astype(float);m,kk,_=P.shape
    if g_ in('sobrancelha','cilio','barba','penugem','curto'):
        r0=P[:,0];P=P+(leva(r0)-r0)[:,None]
    PP=pose(P);c=bpy.data.hair_curves.new(g_);c.add_curves([kk]*m);c.points.foreach_set('position',V3(PP).astype('f4').ravel());ra=(fz[g_+'_r0'][:,None]*(1-np.linspace(0,1,kk)**1.5)+fz[g_+'_r1'][:,None]*np.linspace(0,1,kk)**1.5)/100
    if 'radius' not in c.attributes: c.attributes.new('radius','FLOAT','POINT')
    c.attributes['radius'].data.foreach_set('value',ra.astype('f4').ravel());c.materials.append(MF[g_]);o=bpy.data.objects.new(g_,c);S.collection.objects.link(o)
    if MOL and g_ in('cabelo','solto','curto','sobrancelha'): i=rn.choice(m,min(m,{'cabelo':5200,'solto':240,'curto':900,'sobrancelha':130}[g_]));j=rn.integers(2,kk,len(i));GOT.append((PP[i,j],rn.gamma(2.2,.0085,len(i)).clip(.008,.055)*(.7 if g_=='sobrancelha' else 1)))
if ELA:
    TT=fz['elastico'];d,_,_,_=esfera(1);na,nb=48,16;a,c=np.meshgrid(np.linspace(0,2*np.pi,na,endpoint=False),np.linspace(0,2*np.pi,nb,endpoint=False),indexing='ij');P=np.stack([(.92+.24*np.cos(c))*np.cos(a),(.92+.24*np.cos(c))*np.sin(a),.30*np.sin(c)],-1).reshape(-1,3)+TT-[0,0,.25];I,J=[q.ravel() for q in np.meshgrid(np.arange(na),np.arange(nb),indexing='ij')];k=No('elastico');k.p(Base_Color=(.012,.012,.014,1),Roughness=.7);malha('elastico',pose(P),np.stack([I*nb+J,((I+1)%na)*nb+J,((I+1)%na)*nb+(J+1)%nb,I*nb+(J+1)%nb],1),k.m)
# ---- gota na pele e filete que escorre
def gotas(C,NN,ra,ach,nome):
    d,_,_,f=esfera(1.,14,10,q=1.);NN=nor(NN);t1=nor(np.cross(NN,[.3,1,.2]));t2=np.cross(NN,t1);P=C[:,None]+(d[None,:,0:1]*t1[:,None]+d[None,:,1:2]*t2[:,None])*ra[:,None,None]+d[None,:,2:3]*NN[:,None]*(ra*ach)[:,None,None];malha(nome,P.reshape(-1,3),(f[None]+(np.arange(len(C))*len(d))[:,None,None]).reshape(-1,4),AG)
if MOL:
    Z=__import__('importlib').import_module('zonas') if not sys.path.insert(0,A+'escultura') else None;fc=X[F].mean(1);QF=(Q+DE)[F].mean(1);NF=nor(N[F].mean(1));h=Z.linha(n,*fc.T);w=(h<.3)*(fc[:,1]>-19)*(fc[:,2]>-12)*(np.hypot(np.abs(fc[:,0])-3.3,fc[:,1]*1.5)>1.45)*(~((np.abs(fc[:,0])<3)&(np.abs(fc[:,1]+6.9)<1.3)&(fc[:,2]<1)))*(.25+sm(-.2,.9,NF[:,1]*.6+NF[:,2]*.6))*np.linalg.norm(np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]]),axis=1);i=rn.choice(len(F),1500,p=w/w.sum());r_=rn.gamma(1.9,.021,1500).clip(.012,.135);PP=pose(QF[i]);nn=nor(pose(QF[i]+NF[i]*.1)-PP);gotas(PP+nn*(r_*.02)[:,None],nn,r_,.48,'gotas')
    KS=cKDTree(Q+DE)
    for u in range(16):
        c=QF[rn.choice(len(F),p=w/w.sum())].copy();L=rn.uniform(1.5,6);q=[c.copy()]
        for _ in range(int(L/.06)):
            _,i=KS.query(c,k=4);nn=nor(N[i].mean(0));g=np.array([.12*np.sin(len(q)*.13+u),-1.,0]);g-=nn*(g@nn);c=c+nor(g)*.06;_,i=KS.query(c,k=4);nn=nor(N[i].mean(0));c=c-nn*((c-(Q+DE)[i].mean(0))@nn);q.append(c.copy())
        q=np.array(q);_,i=KS.query(q);nn=nor(N[i]);tn=nor(np.gradient(q,axis=0));bi=np.cross(nn,tn);s_=np.linspace(0,1,len(q));lg=(.030+.045*sm(.90,1,s_)+.012*np.sin(s_*23+u))*sm(0,.12,s_)*np.where(s_>.985,.5,1);a=np.linspace(0,np.pi*2,10,endpoint=False);P=(q[:,None]+bi[:,None]*(np.cos(a)[None,:,None]*lg[:,None,None])+nn[:,None]*(np.sin(a)[None,:,None]*lg[:,None,None]*.42)).reshape(-1,3);I,J=[v.ravel() for v in np.meshgrid(np.arange(len(q)-1),np.arange(10),indexing='ij')];malha(f'filete{u}',pose(P),np.stack([I*10+J,I*10+(J+1)%10,(I+1)*10+(J+1)%10,(I+1)*10+J],1),AG)
    C=np.concatenate([g[0] for g in GOT]);r_=np.concatenate([g[1] for g in GOT]);gotas(C,np.tile([0,1.,0],(len(C),1)),r_,1.1,'gotas_fio')
if os.path.exists(T+'roupa.py') and not EV('NU',0): exec(open(T+'roupa.py').read())
if EV('EXPORTA',''): exec(open(T+'exporta_roupa.py').read())
# ---- luz
def luz(p,alvo,e,t,c,tipo='AREA',t2=None,nome='l'):
    l=bpy.data.lights.new(nome,tipo);l.energy=e;l.color=c
    if tipo=='AREA': l.shape='RECTANGLE';l.size=t;l.size_y=t2 or t
    elif tipo=='SPOT': l.shadow_soft_size=t;l.spot_size=math.radians(50);l.spot_blend=.6
    else: l.shadow_soft_size=t
    o=bpy.data.objects.new(nome,l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];FX=1. if ELA else -1.
if LUZ=='neutra': bg.inputs[0].default_value=(.36,.38,.42,1);bg.inputs[1].default_value=.5;luz((-.9*FX,-1.1,.7),(0,0,-.04),20,.5,(1,.97,.93));luz((1.2*FX,-.5,.1),(0,0,-.04),5,.8,(.9,.95,1));luz((.5,1.2,.7),(0,0,0),12,.4,(1,1,1))
else: exec(open(T+'noite.py').read())
# ---- câmera
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.sensor_fit='HORIZONTAL';c.sensor_width=24;c.lens=EV('MM',85.)
OL=V3(pose(b['c0' if (GIRO[0]<0)==(1>0) else 'c1'].astype(float)+[0,0,R]));OL=Vector(OL)
cam=EV('CAM','retrato')
VS=dict(retrato=((.13*FX,-1.22,.005),(.0*FX,0,-.062)),frente=((0,-1.7,0),(0,0,-.05)),perfil=((-1.7*FX,-.05,0),(0,.06,-.05)),costas=((.9*FX,1.5,.15),(0,.09,-.08)),olho=((.05*FX,-.60,.01),(OL.x,OL.y,OL.z)),lado=((1.15*FX,-1.25,.05),(0,.03,-.05)))
p,al=VS[cam];co.location=p;co.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.dof.use_dof=LUZ=='noite' and cam in('retrato','olho');c.dof.aperture_fstop=EV('F',2.0);fw=co.rotation_euler.to_matrix()@Vector((0,0,-1));c.dof.focus_distance=(OL-Vector(p)).dot(fw)+.002
W=EV('W',480);S.render.resolution_x=W;S.render.resolution_y=int(W*(1.25 if cam!='olho' else .7));S.render.engine='CYCLES';cy=S.cycles;cy.samples=EV('AM',48);cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.use_adaptive_sampling=True;cy.adaptive_threshold=EV('RU',.02);cy.max_bounces=12;cy.transparent_max_bounces=24;cy.transmission_bounces=10;cy.sample_clamp_indirect=6;cy.caustics_refractive=False;cy.caustics_reflective=False;cy.blur_glossy=.5;S.cycles_curves.shape='RIBBONS';S.cycles_curves.subdivisions=2;S.render.film_transparent=False
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' if LUZ=='noite' else 'None';S.view_settings.exposure=EV('EXP',0.)
S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.filepath=saida;bpy.ops.render.render(write_still=True)
# ---- revelação: brilho que vaza da luz forte, vinheta e grão, depois AgX
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1';i=bpy.data.images.load(saida);W_,H_=i.size;a=np.empty(W_*H_*4,'f4');i.pixels.foreach_get(a);a=a.reshape(H_,W_,4)
if LUZ=='noite':
    r=a[...,:3];f=np.minimum(np.maximum(r-.9,0),25.);br=sum(cv2.GaussianBlur(f,(0,0),W_*s)*p for s,p in((.004,.10),(.016,.07),(.06,.045)));r=r+br*np.array([1.05,1.,.95],'f4');yy,xx=np.mgrid[0:H_,0:W_];v=1-.30*np.clip(((xx/W_-.5)**2+(yy/H_-.5)**2)*2,0,1);r=r*v[...,None];r=r*(1+rn.normal(0,.030,(H_,W_,1)))+rn.normal(0,.0012,(H_,W_,3));a[...,:3]=np.maximum(r,0)
j=bpy.data.images.new('f',W_,H_,float_buffer=True);j.colorspace_settings.name='Linear Rec.709';j.pixels.foreach_set(a.astype('f4').ravel());S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='8';j.save_render(saida.replace('.exr','.png'),scene=S);print('feito',saida)
