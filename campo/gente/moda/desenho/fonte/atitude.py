from pose import *
def ali(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);s=np.linalg.norm(v)
    if s<1e-6:return np.eye(3)
    return R(v/s,np.degrees(np.arctan2(s,a@b)))
def comp(rs):
    r=np.eye(3)
    for ax,g in rs:r=R(ax,g)@r
    return r
def atitude(w,P):
    v,f,W,nm,J,pa=carrega(w);M={}
    def ap(par,b,r):
        T=np.eye(4);T[:3,:3]=r;T[:3,3]=J[b]-r@J[b];return par@T
    pp=np.eye(4);pp[:3,3]=np.array(P.get('quadril',(0,0,0)))/100
    M['root']=np.eye(4)
    M['pelvis']=pp@ap(np.eye(4),'pelvis',comp(P.get('pelvis',[])))
    pt=lambda b,m=None:((M[b] if m is None else m)@np.r_[J[b],1])[:3]
    sp=P.get('coluna',[])
    prev='pelvis'
    for b in('spine_01','spine_02','spine_03','spine_04','spine_05'):
        M[b]=ap(M[prev],b,comp([(a,g/5) for a,g in sp]));prev=b
    for b in('neck_01','neck_02','head'):
        M[b]=ap(M[prev],b,comp([(a,g/3) for a,g in P.get('cabeca',[])]));prev=b
    def cadeia(a,b,c,parM,alvo,polo):
        """2 ossos: devolve matrizes de a,b (mundo)"""
        A=(parM@np.r_[J[a],1])[:3];l1=np.linalg.norm(J[b]-J[a]);l2=np.linalg.norm(J[c]-J[b])
        d=alvo-A;D=min(np.linalg.norm(d),(l1+l2)*.9995);d/=np.linalg.norm(d)
        x=(l1*l1-l2*l2+D*D)/(2*D);h=np.sqrt(max(l1*l1-x*x,0));p=np.array(polo,float);p-=d*(p@d);p/=np.linalg.norm(p)
        E=A+d*x+p*h;T=A+d*D
        r0=parM[:3,:3];r1=ali(r0@(J[b]-J[a]),E-A)@r0
        m1=np.eye(4);m1[:3,:3]=r1;m1[:3,3]=A-r1@J[a]
        r2=ali(r1@(J[c]-J[b]),T-E)@r1
        m2=np.eye(4);m2[:3,:3]=r2;m2[:3,3]=E-r2@J[b]
        return m1,m2,(T-E)/np.linalg.norm(T-E)
    for s in'lr':
        M['clavicle_'+s]=ap(M['spine_05'],'clavicle_'+s,comp(P.get('clav_'+s,[])))
        a=P['braco_'+s];rf=a.get('ref','quadril');hip=pt(rf,M['pelvis']) if rf.startswith('thigh') else pt('thigh_'+s,M['pelvis']) if rf=='quadril' else pt(rf)
        al=hip+np.array(a['alvo'])/100
        m1,m2,ax=cadeia('upperarm_'+s,'lowerarm_'+s,'hand_'+s,M['clavicle_'+s],al,a['polo'])
        # torcao do antebraco
        t=a.get('torce',0);h=(m2@np.r_[J['hand_'+s],1])[:3]
        def tw(m,g,o):
            r=R(ax,g);n=np.eye(4);n[:3,:3]=r;n[:3,3]=o-r@o;return n@m
        M['upperarm_'+s]=m1;M['lowerarm_'+s]=tw(m2,t*.5,h);mh=tw(m2,t,h)
        M['hand_'+s]=ap(np.eye(4),'hand_'+s,np.eye(3))
        r=comp(a.get('mao',[]))@mh[:3,:3];m=np.eye(4);m[:3,:3]=r;m[:3,3]=h-r@J['hand_'+s];M['hand_'+s]=m
        q=P['pe_'+s];an=np.array([q[0]/100,q[1]/100,J['foot_'+s][2]+q[2]/100])
        m1,m2,ax=cadeia('thigh_'+s,'calf_'+s,'foot_'+s,M['pelvis'],an,q[5] if len(q)>5 else ((.25 if s=='l' else -.25),-1,0))
        M['thigh_'+s]=m1;M['calf_'+s]=m2
        T=(m2@np.r_[J['foot_'+s],1])[:3]
        r=R(Z,q[3])@R(X,q[4]);m=np.eye(4);m[:3,:3]=r;m[:3,3]=T-r@J['foot_'+s];M['foot_'+s]=m
        M['ball_'+s]=ap(m,'ball_'+s,R(X,-q[4]) if q[4]>0 else np.eye(3))
    ms=np.stack([M[b] for b in nm]);W2=W/W.sum(1,keepdims=True)
    o=np.einsum('vb,bij,vj->vi',W2,ms[:,:3],np.c_[v,np.ones(len(v))])
    g=R(Z,P.get('giro',0));o=o@g.T
    jj={b:g@pt(b) for b in J if b in M}
    atitude.M={b:np.block([[g@M[b][:3,:3],(g@M[b][:3,3])[:,None]],[np.zeros((1,3)),1]]) for b in M}
    return o,f,np.argmax(W,1),jj,nm
# alvo do braco: cm a partir da articulacao do quadril do mesmo lado (x=esq da pessoa, y<0 frente, z cima)
POSES={
'ele1':('ele',dict(giro=22,quadril=(-5,0,-1.2),pelvis=[(Y,6),(Z,-6)],coluna=[(Y,-13),(X,-5),(Z,-8)],cabeca=[(X,14),(Y,7),(Z,-22)],
  clav_l=[(Y,3)],clav_r=[(Y,4)],
  braco_r=dict(alvo=(-12,-7,6),polo=(-1,.9,0),torce=-25,mao=[(X,-5)]),braco_l=dict(alvo=(17,-6,-3),polo=(.5,1,0),torce=35),
  pe_r=(-7,14,0,-12,0),pe_l=(17,2,0,14,0))),
'ele2':('ele',dict(giro=-18,quadril=(3,0,-2.0),pelvis=[(Y,-4),(Z,8)],coluna=[(Y,7),(X,7),(Z,-8)],cabeca=[(X,16),(Y,-5),(Z,12)],
  clav_l=[(Y,-7)],clav_r=[(Y,7)],
  braco_r=dict(alvo=(4,-19,15),polo=(-1,.5,0),torce=-60),braco_l=dict(alvo=(3,-19,15),polo=(1,.5,0),torce=60),
  pe_r=(-9,-14,0,-10,0),pe_l=(7,28,4.5,8,28))),
'ele3':('ele',dict(giro=14,quadril=(5,0,-1.2),pelvis=[(Y,-7),(Z,5)],coluna=[(Y,14),(X,-7),(Z,4)],cabeca=[(X,4),(Y,-12),(Z,-18)],
  clav_l=[(Y,6)],clav_r=[(Y,18)],
  braco_l=dict(alvo=(15,-3,-2),polo=(.6,1,0),torce=25),braco_r=dict(ref='head',alvo=(-7,9,1),polo=(-1,-.35,.35),torce=60,mao=[]),
  pe_l=(7,14,0,12,0),pe_r=(-19,1,0,-20,0))),
'ela1':('ela',dict(giro=-20,quadril=(6,0,-1.3),pelvis=[(Y,-9),(Z,6)],coluna=[(Y,17),(X,-6),(Z,6)],cabeca=[(X,4),(Y,-12),(Z,20)],
  clav_l=[(Y,4)],clav_r=[(Y,3)],
  braco_r=dict(alvo=(-13,-3,-1),polo=(-.7,1,0),torce=-20),braco_l=dict(alvo=(11,-5,6),polo=(1,.9,0),torce=25),
  pe_l=(6,14,0,10,0),pe_r=(-14,-1,0,-16,0))),
'ela2':('ela',dict(giro=24,quadril=(-3,0,-3.4),pelvis=[(Y,7),(Z,-14)],coluna=[(Y,-11),(X,-4),(Z,16)],cabeca=[(X,2),(Y,6),(Z,-14)],
  clav_l=[],clav_r=[],
  braco_l=dict(alvo=(12,-16,1),polo=(.5,1,0),torce=10),braco_r=dict(alvo=(-12,11,2),polo=(-.5,1,0),torce=-10),
  pe_r=(-14,-12,0,-8,0),pe_l=(11,30,5,12,34))),
'ela3':('ela',dict(giro=-14,quadril=(-5,0,-1.6),pelvis=[(Y,8),(Z,-5)],coluna=[(Y,-14),(X,-8),(Z,-4)],cabeca=[(X,-6),(Y,9),(Z,12)],
  clav_l=[(Y,-2)],clav_r=[(Y,4)],
  braco_l=dict(alvo=(12,-4,7),polo=(1,.8,0),torce=20),braco_r=dict(ref='thigh_r',alvo=(-13,-1,-2),polo=(-.6,1,0),torce=-15),
  pe_r=(-5,14,0,-10,0),pe_l=(20,3,0,18,0))),
}
if __name__=='__main__':
    from PIL import Image
    im=[]
    for k,(w,P) in POSES.items():
        o,f,b,jj,nm=atitude(w,P);z,O,I=rende(o,f,b)
        s=np.clip(O@np.array([-.45,-.7,.55]),0,1);im.append(np.where(I<0,255,60+180*s).astype(np.uint8)[100:2050,150:1050])
    a=np.hstack(im);Image.fromarray(a).resize((a.shape[1]//2-300,int(975*(a.shape[1]//2-300)/(a.shape[1]//2))),1).save('po.png')
