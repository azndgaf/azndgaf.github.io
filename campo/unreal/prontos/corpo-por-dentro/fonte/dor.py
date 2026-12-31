# Onde fica o cotovelo quando a mao aperta o furo. Resolve no corpo medido: palma na pele, braco sem entrar no tronco, junta dentro do limite.
import numpy as np,json,pickle
from scipy import ndimage as nd
from skimage.measure import marching_cubes
J={k:np.array(v) for k,v in json.load(open('saida/corpo.json'))['juntas'].items()}; V=np.load('volume.npz')['V']; q=.003; lo=np.array([-.345,-.012,-.156]); C=V>0
g=np.stack(np.meshgrid(*[np.arange(n) for n in V.shape],indexing='ij'),-1).astype(np.float32)*q+lo.astype(np.float32); br=np.zeros(V.shape,bool)
def seg(p,a,b): ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab),0,1); return np.linalg.norm(p-(a+t[...,None]*ab),axis=-1)
for u in('_l','_r'):
    s=1 if u=='_l' else -1; S,E,W=J['upperarm'+u],J['lowerarm'+u],J['hand'+u]; F=W+(W-E)*.95; d=np.minimum(np.minimum(seg(g,S,E),seg(g,E,W)),seg(g,W,F)); br|=(d<.075)&(g[...,0]*s>.158+np.clip(1.40-g[...,1],0,.1)*.35)
br=nd.binary_dilation(br,iterations=3); Tn=C&~br; L,n=nd.label(Tn); Tn=L==np.argmax(np.bincount(L.ravel())[1:])+1; Tn=nd.binary_closing(np.pad(Tn,6),iterations=4)[6:-6,6:-6,6:-6]; D=nd.distance_transform_edt(~Tn)*q-nd.distance_transform_edt(Tn)*q; D=nd.gaussian_filter(D,1.5); G=np.stack(np.gradient(D,q),-1)
def dist(P): w=np.clip((np.atleast_2d(P)-lo)/q,0,np.array(V.shape)-1.01); return nd.map_coordinates(D,w.T,order=1,mode='nearest')
def normal(p): w=np.clip(((p-lo)/q).round().astype(int),0,np.array(V.shape)-1); n=G[tuple(slice(max(0,i-5),i+6) for i in w)].mean((0,1,2)); return n/np.linalg.norm(n)
def pele(x,y,de,vai):       # atira e acha a pele
    p=np.array(de,float); v=np.array(vai,float); v/=np.linalg.norm(v)
    for k in range(700):
        if dist(p)[0]<=.0: return p
        p=p+v*.001
    return None
UL=np.linalg.norm(J['lowerarm_l']-J['upperarm_l']); FL=np.linalg.norm(J['hand_l']-J['lowerarm_l']); PL=.085; print('braco',UL,FL)
def resolve(alvo,mao):
    u='_l' if mao=='esq' else '_r'; s=1 if mao=='esq' else -1; n=normal(alvo); pal=alvo+n*.016; best=None
    S0=J['upperarm'+u]; dr=pal-S0; S=S0+dr/np.linalg.norm(dr)*.03*np.array([.8,.4,1])     # a clavicula acompanha ate 3 cm
    t1=np.cross(n,[0,1,0]); t1/=np.linalg.norm(t1); t2=np.cross(n,t1)
    for a in np.arange(0,360,15):
        h=np.cos(np.radians(a))*t1+np.sin(np.radians(a))*t2; W=pal-h*PL+n*.012; r=W-S; L_=np.linalg.norm(r)
        if L_>(UL+FL)*.995 or L_<.10: continue
        r/=L_; x=(UL**2-FL**2+L_**2)/(2*L_); R=np.sqrt(max(0,UL**2-x**2)); b1=np.cross(r,[0,1,0]); b1/=np.linalg.norm(b1)+1e-9; b2=np.cross(r,b1)
        for f in np.arange(0,360,8):
            E=S+r*x+R*(np.cos(np.radians(f))*b1+np.sin(np.radians(f))*b2); k=np.linspace(.35,1,8)[:,None]; A=S+(E-S)*k; B=E+(W-E)*np.linspace(0,1,10)[:,None]
            pen=np.clip(.047-dist(A),0,1).sum()+np.clip(np.linspace(.042,.028,10)-dist(B),0,1).sum(); fa=(W-E)/FL; bu=(E-S)/UL; dob=np.degrees(np.arccos(np.clip(fa@h,-1,1))); cot=180-np.degrees(np.arccos(np.clip(-bu@fa,-1,1)))
            tras=max(0,-bu[2]-.55); cima=max(0,bu[1]+.15); cruza=max(0,-bu[0]*s-.62); c=pen*60+max(0,dob-55)/12+max(0,cot-145)/6+tras*9+cima*7+cruza*10+.35*max(0,-bu[0]*s)+.004*dob+.9*max(0,((E-(S+W)/2)/(np.linalg.norm(E-(S+W)/2)+1e-9))[1]+.55)
            if best is None or c<best[0]: best=(c,pen,E,W,h,S,dob,cot,n,pal)
    return best
AL=[('peito, lado esquerdo',(.07,1.29,.15),(0,0,-1),'dir'),('peito, meio',(0,1.24,.15),(0,0,-1),'dir'),('barriga, meio',(0,1.03,.15),(0,0,-1),'dir'),('barriga, lado esquerdo',(.09,1.05,.15),(0,0,-1),'esq'),('flanco esquerdo',(.30,1.08,.0),(-1,0,0),'esq'),('ombro esquerdo',(.14,1.385,.15),(0,0,-1),'dir'),('pescoço',(.03,1.475,.15),(0,0,-1),'dir'),('quadril esquerdo',(.12,.93,.15),(0,0,-1),'esq'),('testa',(.02,1.655,.15),(0,0,-1),'dir'),('costas, lado esquerdo',(.09,1.10,-.15),(0,0,1),'esq'),('coxa esquerda',(.10,.70,.15),(0,0,-1),'esq')]
if __name__=='__main__':
    OUT=[]
    for nome,de,vai,mao in AL:
        p=pele(0,0,de,vai); b=resolve(p,mao); s=1 if mao=='esq' else -1
        if b is None: r=np.linalg.norm(p-J['upperarm_l'])-(UL+FL+PL); print(nome,'nao alcanca, faltam %.0f cm'%(r*100)); OUT.append(dict(onde=nome,alcanca=False,faltam_cm=round(r*100))); continue
        c,pen,E,W,h,S,dob,cot,n,pal=b; me=(S+W)/2; po=E-me; po/=np.linalg.norm(po); loc=lambda v:[round(float(v[0]*s),2),round(float(v[1]),2),round(float(v[2]),2)]
        OUT.append(dict(onde=nome,mao='direita' if mao=='dir' else 'esquerda',cotovelo_para=loc(po),dedos_para=loc(h),palma_contra=loc(-n),cotovelo_graus=round(cot),punho_graus=round(dob),entra_no_tronco_cm=round(float(pen/18*100),1),_p=[x.tolist() for x in(S,E,W,pal,pal+h*.09)])); o=OUT[-1]; print({k:v for k,v in o.items() if k!='_p'})
    Tn[:,:int((.90-lo[1])/q)]=0; v,f,_,_=marching_cubes(nd.gaussian_filter(Tn.astype(np.float32),1.2),.5); pickle.dump((v*q+lo,f,OUT),open('dor.pkl','wb')); json.dump([{k:v for k,v in o.items() if k!='_p'} for o in OUT],open('saida/mao-na-ferida.json','w'),ensure_ascii=False,indent=1)
