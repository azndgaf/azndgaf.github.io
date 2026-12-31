"""O pulso como ele é: achatado, com o caroço da ulna, e dobrando em quatro cm, não num ponto. cm, repouso, mão esquerda."""
import numpy as np
z=np.load('/home/claude/pov/osso.npz'); X=z['X'];N=[str(a) for a in z['N']];H=z['H'];W0=z['W']; v=np.load('/tmp/pv/v_mao.npz')['Q']; nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
MC=[v[y,x] for x,y in((228,512),(382,655),(470,652),(560,655),(640,690))]; pul=H[N.index('mao')]; cot=H[N.index('ante')]; ea=nor(cot-pul); rad=nor(MC[1]-MC[4]); rad=nor(rad-ea*(rad@ea)); dp=nor(np.cross(ea,rad)); dp*=np.sign(dp@z['DM'])
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# centro da seção ao longo do braço, e largura/fundo de hoje
S=np.arange(-6,22,.5); C=[];LG=[];FD=[]
for s in S: q=X[abs((X-pul)@ea-s)<.2]; r,d=(q-pul)@rad,(q-pul)@dp; C.append([(r.max()+r.min())/2,(d.max()+d.min())/2]); LG.append(np.ptp(r)); FD.append(np.ptp(d))
C=np.array(C);LG=np.array(LG);FD=np.array(FD)
# fundo dividido pela largura que queremos: pulso bem achatado, antebraço arredondando
ALVO=lambda s:np.interp(s,[-2,0,1.5,4,8,13,20],[.72,.70,.70,.74,.82,.87,.76])
def forma(p):
    p=np.asarray(p,float); q=p-pul; s=q@ea; r=q@rad; d=q@dp; cr=np.interp(s,S,C[:,0]); cd=np.interp(s,S,C[:,1]); lg=np.interp(s,S,LG); fd=np.interp(s,S,FD)
    w=sm(-2.6,-.4,s)*sm(15.,9.,s); k=np.sqrt(np.clip(ALVO(s)*lg/fd,.6,1.05)); kd=1+(k**1.7-1)*w; kr=1+(k**-.30-1)*w; r2=cr+(r-cr)*kr; d2=cd+(d-cd)*kd; o=q-np.outer(r,rad)-np.outer(d,dp)+np.outer(r2,rad)+np.outer(d2,dp)
    # caroço da ulna: dorso, lado do dedinho, 1,6 cm acima da dobra. Ossinho do rádio, do lado do polegar
    lgv=nor(np.stack([r2-cr,d2-cd],1)); lado=lambda a:sm(.35,1.,lgv@np.array([np.cos(a),np.sin(a)])); u=np.outer(lgv[:,0],rad)*0+lgv[:,:1]*rad+lgv[:,1:]*dp
    b=.24*np.exp(-((s-1.7)/.95)**2)*lado(np.radians(142))-.10*np.exp(-((s-.9)/1.1)**2)*lado(np.radians(8))+.20*np.exp(-((s+2.1)/1.1)**2)*lado(np.radians(22))-.07*np.exp(-((s-.1)/.7)**2)*lado(np.radians(100)); R=np.hypot(r2-cr,d2-cd)
    return pul+o+u*(b*np.clip(R/2.,0,1.2))[:,None]
def normal(p,n):
    a=nor(np.cross(n,np.where(abs(n[:,:1])<.8,[[1.,0,0]],[[0,1.,0]]))); b=np.cross(n,a); e=.02; f0=forma(p); m=nor(np.cross(forma(p+a*e)-f0,forma(p+b*e)-f0)); return m*np.sign((m*n).sum(1))[:,None]
# pesos: mão + antebraço viram mão, dois ossos do carpo e antebraço, ao longo de 6 cm
def peso(p,W):
    # antebraço é osso até a junta: ele não dobra. Mão rígida, fileira de ossinhos no meio, antebraço rígido. Dobra em 3,6 cm
    s=(p-pul)@ea; iM,iA=N.index('mao'),N.index('ante2'); T=W[:,iM]+W[:,iA]; c=-.75; l=1.75; fm=sm(c+.15,c-l,s); fa=sm(c-.15,c+l,s); perto=sm(5.2,3.6,abs(s-c)); O=np.c_[W,np.zeros((len(W),2))]
    O[:,iM]=T*fm*perto+W[:,iM]*(1-perto); O[:,iA]=T*fa*perto+W[:,iA]*(1-perto); O[:,-2]=T*(1-fm-fa)*perto; return O
if __name__=='__main__':
    Y=forma(X)
    for s in(-2,-1,0,1,2,3,4,6,8,12):
        q=Y[abs((Y-pul)@ea-s)<.2]; r,d=np.ptp(q@rad),np.ptp(q@dp); i=list(S).index(s); print(s,'antes %.1f x %.1f'%(LG[i],FD[i]),'| agora %.1f x %.1f razão %.2f'%(r,d,d/r))
    dH=nor(z['T'][N.index('mao')]-pul); print('mão em repouso, ângulo com o antebraço',np.degrees(np.arccos(dH@-ea)).round(1),'para o polegar',np.degrees(np.arcsin(dH@rad)).round(1),'para o dorso',np.degrees(np.arcsin(dH@dp)).round(1))
