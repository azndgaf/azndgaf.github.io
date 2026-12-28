"""Tira a mão direita de uma pessoa da Gente, fecha os dedos em pinça e grava em mm, com a origem na pinça."""
import json,struct,numpy as np,sys,base64
def carrega(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
    T={5120:'i1',5121:'u1',5122:'i2',5123:'u2',5125:'u4',5126:'f4'}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    def ac(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=np.dtype('<'+T[a['componentType']]); k=K[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or t.itemsize*k
        x=np.stack([np.frombuffer(B,t,k,o+r*st) for r in range(a['count'])]); return x/ (np.iinfo(t).max) if a.get('normalized') else x
    return j,ac
def rot(ax,g): ax=ax/np.linalg.norm(ax); a=np.radians(g); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def mao(f,pose):
    j,ac=carrega(f); N=j['nodes']; nm={x.get('name'):i for i,x in enumerate(N)}; m=[m for m in j['meshes'] if m['name']=='corpo'][0]['primitives'][0]; at=m['attributes']; P,No,UV,J,Wt=[ac(at[k]).astype(np.float64) for k in('POSITION','NORMAL','TEXCOORD_0','JOINTS_0','WEIGHTS_0')]; J=J.astype(int); I=ac(m['indices']).reshape(-1,3).astype(int)
    sk=j['skins'][0]; ib=ac(sk['inverseBindMatrices']).astype(np.float64).reshape(-1,4,4).transpose(0,2,1); jo=sk['joints']; bind={N[q]['name']:np.linalg.inv(ib[k]) for k,q in enumerate(jo)}; ks={N[q]['name']:k for k,q in enumerate(jo)}
    n=lambda s:'Bip01 R '+s; pos=lambda s:bind[n(s)][:3,3]; no_mao=[k for a,k in ks.items() if a.startswith('Bip01 R Finger') or a=='Bip01 R Hand']+[ks['Bip01 R Forearm']]
    w=np.where(np.isin(J,no_mao),Wt,0).sum(1); ok=w>.5; d0=pos('Finger2')-pos('Hand'); u=d0/np.linalg.norm(d0); ok&=((P-pos('Hand'))@u>-pose.get('corte',.075))
    lado=pos('Finger1')-pos('Finger4'); palma=np.cross(u,lado); palma/=np.linalg.norm(palma)              # normal da mão
    c=np.mean([pos('Finger02')-pos('Finger1')],0); palma*=np.sign(palma@(pos('Finger02')-pos('Finger0'))) or 1
    M={a:np.eye(4) for a in bind}
    def gira(junta,R,filhos):
        p=pos(junta); A=np.eye(4); A[:3,:3]=R; A[:3,3]=p-R@p
        for q in filhos: M[n(q)]=M[n(q)]@A if False else M[n(q)]
        return A
    ac_={}
    if 'pulso' in pose:
        A=np.eye(4); R=rot(np.cross(u,palma),pose['pulso'])@rot(palma,pose.get('desvio',0)); p=pos('Hand'); A[:3,:3]=R; A[:3,3]=p-R@p
        for q in bind:
            if 'Finger' not in q and q!='Bip01 R Hand': M[q]=A
    for f_ in '01234':
        ch=['Finger'+f_,'Finger'+f_+'1','Finger'+f_+'2']; Ac=np.eye(4)
        for k,s in enumerate(ch):
            pr=pos(ch[k+1]) if k<2 else pos(s)+(pos(s)-pos(ch[k-1])); d=pr-pos(s); d/=np.linalg.norm(d); fx,ab,tw=pose[f_][k] if isinstance(pose[f_][k],(tuple,list)) else (pose[f_][k],0,0)
            if f_=='0': eix=np.cross(d,palma*.35+(-lado/np.linalg.norm(lado))*.95)
            else: eix=np.cross(d,palma)
            R=rot(eix,fx)@rot(palma,ab)@rot(d,tw); p=pos(s); A=np.eye(4); A[:3,:3]=R; A[:3,3]=p-R@p; Ac=Ac@A; M[n(s)]=Ac.copy()
    names=[N[q]['name'] for q in jo]; MM=np.stack([M[a] for a in names]); S=np.einsum('vk,vkab->vab',Wt/Wt.sum(1,keepdims=True),MM[J]); h=np.c_[P,np.ones(len(P))]; Q=np.einsum('vab,vb->va',S,h)[:,:3]; G=np.einsum('vab,vb->va',S[:,:3,:3],No); G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-9
    ponta=lambda f_:(M[n('Finger'+f_+'2')]@np.r_[pos('Finger'+f_+'2')+(pos('Finger'+f_+'2')-pos('Finger'+f_+'1'))*.62,1])[:3]
    t=I[ok[I].all(1)]; us=np.unique(t); mp=-np.ones(len(P),int); mp[us]=np.arange(len(us)); return dict(P=Q[us],N=G[us],UV=UV[us],I=mp[t],u=u,lado=lado/np.linalg.norm(lado),palma=palma,pol=ponta('0'),ind=ponta('1'),med=ponta('2'))
def ve(m,out):
    from PIL import Image,ImageDraw
    P=m['P']; T=[]; im=Image.new('RGB',(1500,520),(60,62,66)); d=ImageDraw.Draw(im); L=np.array([.3,.8,.5])
    for k,(a,b,c) in enumerate(((m['lado'],m['u'],m['palma']),(m['palma'],m['u'],-m['lado']),(-m['lado'],m['u'],-m['palma']))):
        o=P.mean(0); q=np.c_[(P-o)@a,(P-o)@b,(P-o)@c]*2300; nn=np.c_[m['N']@a,m['N']@b,m['N']@c]; f=m['I']; z=q[f][:,:,2].mean(1)
        for i in np.argsort(z):
            s=nn[f[i]].mean(0); 
            v=int(60+170*max(0,s@np.array([-.4,.5,.75]))); d.polygon([(250+500*k+x,260-y) for x,y in q[f[i]][:,:2]],fill=(v,int(v*.8),int(v*.7)))
        for w,cor in((m['pol'],(255,0,0)),(m['ind'],(0,255,0)),(m['med'],(0,120,255))): e=(w-o)*2300; x,y=250+500*k+e@a,260-e@b; d.ellipse((x-4,y-4,x+4,y+4),fill=cor)
    im.save(out)
POSE={'0':[(18,0,0),(10,0,0),(12,0,0)],'1':[(48,0,0),(52,0,0),(22,0,0)],'2':[(58,0,0),(58,0,0),(26,0,0)],'3':[(64,0,0),(62,0,0),(30,0,0)],'4':[(66,0,0),(62,0,0),(30,0,0)]}
ARQ='/home/claude/repo/campo/personagem/pessoas/%s/%s-l0.glb'
if __name__=='__main__':
    m=mao(ARQ%('nelson','nelson'),POSE); print(len(m['P']),len(m['I']),np.linalg.norm(m['pol']-m['ind'])*1000,((m['ind']-m['pol'])@np.c_[m['lado'],m['u'],m['palma']])*1000); ve(m,'/tmp/m.png')
