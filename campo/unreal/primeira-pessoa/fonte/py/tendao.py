"""O que aparece debaixo da pele quando a mão faz força: relevo em mm e inclinação, por vértice. Repouso, cm, z para cima, mão esquerda.
x: tendão do indicador no dorso | y: tendões dos outros três e do polegar | z: tendões do punho, lado da palma | w: músculo (antebraço, entre polegar e indicador, base do polegar)"""
import numpy as np; from scipy.spatial import cKDTree
z=np.load('/home/claude/pov/osso.npz'); X=z['X'];F=z['F'];N=[str(a) for a in z['N']];H=z['H'];T_=z['T']; l=np.load('/tmp/pv/linhas.npz'); VN=l['N']; v=np.load('/tmp/pv/v_mao.npz')['Q']; nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
MC=[v[y,x] for x,y in((228,512),(382,655),(470,652),(560,655),(640,690))]; pul=H[N.index('mao')]; cot=H[N.index('ante')]; DM=z['DM']; ea=nor(cot-pul); u=-ea; rad=nor(MC[1]-MC[4]); rad=nor(rad-ea*(rad@ea)); dp=nor(np.cross(ea,rad)); dp*=np.sign(dp@DM)      # rad: lado do polegar; dp: dorso no pulso
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
kt=cKDTree(X)
def pele(p,lado):      # ponto da pele mais perto de p, do lado pedido
    d,i=kt.query(p,k=400); m=(VN[i]@lado)>.35; return X[i[m][0]] if m.any() else X[i[0]]
def corda(P,larg,alt,lado,some=(1.2,1.2),lim=.15):      # curva por pontos na pele -> relevo com perfil de corda
    P=np.array(P); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,s[-1],240); C=np.stack([np.interp(t,s,P[:,j]) for j in range(3)],1); k=np.ones(9)/9
    C=np.stack([np.convolve(np.pad(C[:,j],4,mode='edge'),k,'valid') for j in range(3)],1); d,i=cKDTree(C).query(X); q=t[i]; return alt*np.exp(-(d/larg)**2)*sm(0,some[0],q)*sm(s[-1],s[-1]-some[1],q)*sm(lim-.2,lim+.25,VN@lado)
def monte(c,r,alt,lado,lim=0.): q=X-c; return alt*np.exp(-((q@r[0][0]/r[0][1])**2+(q@r[1][0]/r[1][1])**2+(q@r[2][0]/r[2][1])**2))*sm(lim-.3,lim+.4,VN@lado)
def dorsal(k,al):      # do nó do dedo ao dorso do pulso e daí para o antebraço
    w=pele(pul+dp*2.2+rad*al,dp); a=pele(pul+ea*5+dp*2.6+rad*al*.8,dp); m=pele(MC[k]*.5+w*.5+dp*.4,dp); return [MC[k]-u*.5,m,w,a]
R=np.zeros((len(X),4))
R[:,0]=corda(dorsal(1,.55),.20,1.35,dp,(1.0,2.4))
for k,a in((2,.25),(3,-.05),(4,-.45)): R[:,1]=np.maximum(R[:,1],corda(dorsal(k,a),.19,[0,0,1.45,1.25,1.05][k],dp,(1.0,2.4)))
pm=H[N.index('polegar_b')]; ld=nor(rad*.75+dp*.65); R[:,1]=np.maximum(R[:,1],corda([pele(pm+ld*1.2,ld),pele((pm+pul)/2+ld*1.8,ld),pele(pul+rad*2.3+dp*.9,ld),pele(pul+ea*3+rad*2.2+dp*1.4,ld)],.23,.95,ld,(1.,2.4)))
for r,al,la in((.15,2.1,.17),(1.15,1.5,.21),(-1.95,1.3,.22)): R[:,2]=np.maximum(R[:,2],corda([pele(pul-ea*.6-dp*2+rad*r*.8,-dp),pele(pul+ea*2.2-dp*2.2+rad*r,-dp),pele(pul+ea*5-dp*2.6+rad*r*.95,-dp),pele(pul+ea*8.5-dp*3+rad*r*.8,-dp)],la,al,-dp,(1.0,4.)))
c=pul*.28+cot*.72; R[:,3]+=monte(c-dp*3.2-rad*1.0,((ea,5.5),(rad,2.6),(dp,3.5)),3.2,-dp); R[:,3]+=monte(c+rad*3.4+dp*.8,((ea,5.),(rad,3.),(dp,2.2)),2.8,rad); R[:,3]+=monte(c+dp*3.2-rad*.4,((ea,5.),(rad,2.2),(dp,3.)),2.2,dp)
fd=(MC[1]*.55+pm*.45); lf=nor(dp*.7+rad*.5); R[:,3]+=monte(pele(fd*.6+pul*.4+lf*1.2,lf),((u,1.7),(rad,1.1),(dp,1.6)),2.4,lf); th=(pm+H[N.index('polegar_a')])/2-dp*1.0; R[:,3]+=monte(th,((u,1.9),(rad,1.5),(dp,1.5)),1.8,-dp)
# a cinta do punho (retináculo) segura os tendões no osso: no dorso eles somem antes da dobra; na palma só aparecem acima dela
S_=(X-pul)@ea; cinta=.28*sm(5.,1.5,S_)+.72*sm(-2.2,-4.6,S_); R[:,0]*=cinta*.85; R[:,1]*=cinta*.80; palmar=sm(.4,2.2,S_); R[:,2]*=palmar*.55
e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]; n=len(X); g=np.maximum(np.bincount(e.ravel(),minlength=n),1)
for _ in range(6): R=.5*R+.5*np.stack([(np.bincount(e[:,0],R[e[:,1],j],n)+np.bincount(e[:,1],R[e[:,0],j],n))/g for j in range(4)],1)
# inclinação na superfície: mínimos quadrados com os vizinhos, em mm por mm
G=np.zeros((n,4,3)); A=np.zeros((n,3,3)); B=np.zeros((n,3,4))
for a,b in((0,1),(1,0)): d=(X[e[:,b]]-X[e[:,a]])*10; h=R[e[:,b]]-R[e[:,a]]; np.add.at(A,e[:,a],d[:,:,None]*d[:,None,:]); np.add.at(B,e[:,a],d[:,:,None]*h[:,None,:])
A+=np.einsum('ni,nj->nij',VN,VN)*np.trace(A,axis1=1,axis2=2)[:,None,None]+np.eye(3)*1e-6; G=np.linalg.solve(A,B).transpose(0,2,1)
np.savez('/home/claude/pov/tendao.npz',R=R,G=G); print('relevo máximo mm',R.max(0).round(2),'inclinação máx',np.abs(G).max((0,2)).round(2))
if __name__=='__main__':
    import sys; sys.argv=['x']; from mao import foto
    a=np.stack([u,rad,dp],1); kd=(X[F][:,:,2].max(1)<112); L=[]
    for f in(0.,1.): Y=((X-pul)*10+VN*(R@np.array([1,1,1,1])*f)[:,None])@a; L.append(Y)
    for i,Y in enumerate(L): foto('t%d'%i,[(Y,F[kd],(.55,.33,.23),.42)],[((-.1,.2,1),(-20,0,0),620,55),((-.1,-.1,-1),(-60,0,0),560,55)],640)
    import cv2; cv2.imwrite('/tmp/r/ab.jpg',np.vstack([cv2.imread('/tmp/r/t0.jpg'),cv2.imread('/tmp/r/t1.jpg')]))
