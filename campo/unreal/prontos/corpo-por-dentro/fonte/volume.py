# O miolo em 3D: em cada cubinho de 3 mm, que tecido existe ali. O furo le daqui.
import numpy as np,json
from orgaos import *
q=.003; lo=np.array([-.345,-.012,-.156]); S=np.array([230,588,104]); Vv=np.zeros(S,np.uint8)
T=['fora','pele','gordura','musculo','osso','miolo do osso','cartilagem','cerebro','coracao','sangue do coracao','pulmao','figado','estomago','baco','rim','intestino grosso','intestino fino','bexiga','ar','arteria','veia','dente','esofago','pancreas','nervo','olho','vesicula','tendao']
ID={n:i for i,n in enumerate(T)}
def cheio(ids=None,m=None,fecha=1,pads=8):
    B=np.zeros(S,bool)
    for p in ([malha([i],True) for i in ids] if m is None else [m]):
        a=lo+np.floor((p.bounds[0]-lo)/q-pads)*q; n=np.ceil((p.bounds[1]-a)/q).astype(int)+pads; b=np.zeros(n,bool); k=min(int(p.area/(q*q)*16)+600,6000000)
        for t in(p.sample(k),p.vertices): w=((t-a)/q+.5).astype(int); w=w[np.all((w>=0)&(w<n),1)]; b[tuple(w.T)]=1
        c=nd.binary_fill_holes(nd.binary_closing(b,iterations=fecha) if fecha else b); c|=b; z=np.argwhere(c)+np.round((a-lo)/q).astype(int); z=z[np.all((z>=0)&(z<S),1)]; B[tuple(z.T)]=1
    return B
if __name__=='__main__':
    pele_=[p['id'] for p in sis('integumentary') if N(p)=='skin']; C=cheio(pele_,fecha=3); C=nd.binary_fill_holes(C); print('corpo litros',C.sum()*q**3*1e3); Vv[C]=ID['gordura']; Vv[C&(nd.distance_transform_edt(C)<1.4)]=ID['pele']
    def pinta(n,B): Vv[B&C]=ID[n]; print(n,int(B.sum()),flush=True)
    mu=[p['id'] for p in sis('muscular')]; pinta('musculo',cheio(mu)); pinta('tendao',cheio([p['id'] for p in sis('connective') if re.search('tendon|tract|ligament|tensor',N(p))],fecha=0))
    OO=pickle.load(open('orgaos.pkl','rb')); M_=lambda k:trimesh.Trimesh(*OO[k],process=False)
    for n,k in(('pulmao','pulmao_e'),('pulmao','pulmao_d'),('esofago','esofago'),('pancreas','pancreas'),('intestino fino','fino'),('intestino grosso','grosso'),('estomago','estomago'),('figado','figado'),('vesicula','vesicula'),('baco','baco'),('rim','rim_e'),('rim','rim_d'),('bexiga','bexiga'),('coracao','coracao')): pinta(n,cheio(m=M_(k)))
    pinta('sangue do coracao',nd.binary_erosion(cheio(acha('^cavity of (left|right) (atrium|ventricle)')),iterations=1)); os=[i for k,v in G.items() if k not in('garganta','discos','sobra') and not re.match('dente|gengiva',k) for i in v]; ca=[i for i in os if re.search('cartilage|xiphoid',N(P[i]))]; B=cheio([i for i in os if i not in ca],fecha=1); dentro=nd.distance_transform_edt(B)>1.7
    pinta('osso',B); pinta('miolo do osso',dentro); pinta('cartilagem',cheio(ca+G['discos']+G['garganta'])); pinta('dente',cheio(G['dentes_cima']+G['dentes_baixo'],fecha=0)); pinta('cerebro',cheio(m=M_('cerebro'))|cheio(m=M_('cerebelo')))
    cc=nd.binary_closing(Vv==ID['cerebro'],iterations=6)&(Vv==ID['gordura']); Vv[cc]=ID['cerebro']; pinta('olho',cheio(acha('sclera$|vitreous'))); big=lambda s,mn:[p['id'] for p in sis(s) if np.subtract(p['bounds'][1],p['bounds'][0]).max()>mn and not re.search('skin|network|hepatovenous|penis',N(p))]
    pinta('veia',cheio(big('venous',.02),fecha=0)&~B); pinta('arteria',cheio(big('arterial',.02),fecha=0)&~B); tr=cheio(m=M_('traqueia')); pinta('cartilagem',tr); pinta('ar',nd.binary_erosion(tr,iterations=1)); pinta('nervo',cheio(acha('optic nerve|spinal cord|medulla oblongata')))
    X_=lo[0]+np.arange(S[0])*q; Y_=lo[1]+np.arange(S[1])*q; Z_=lo[2]+np.arange(S[2])*q; fora=(np.abs(X_)<.062)[:,None,None]&((Y_>.70)&(Y_<.905))[None,:,None]&(Z_[None,None,:]>(.052+.10*np.clip(Y_-.845,0,1))[None,:,None]); Vv[fora]=0
    np.savez_compressed('volume.npz',V=Vv); print('MB',Vv.nbytes/1e6)
