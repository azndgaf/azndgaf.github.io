# palhaço do Tição na pele: tinta por baixo, linha aberta, cicatrizada
import cv2,numpy as np
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s);t=cv2.imread('/tmp/g/tinta_crua.png',0).astype(np.float32)/255
ys,xs=np.nonzero(t>.12);t=t[ys.min()-30:ys.max()+30,xs.min()-30:xs.max()+30];H=2400;W=int(t.shape[1]*H/t.shape[0]);t=cv2.resize(t,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);R=np.random.default_rng(5)
def n(s,k): a=np.random.default_rng(k).standard_normal((int(H/s)+3,int(W/s)+3)).astype(np.float32);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);return a/a.std()
# aguada vira sombra de agulha: metade lavada, metade em pontinho
li=np.clip((t-.62)/.25,0,1);ag=np.clip(t,0,.72)/.72;gr=G(R.random((H,W)).astype(np.float32),1.5);gr=(gr-gr.mean())/gr.std()*.21+.5;po=np.clip((ag**1.15-gr)*7+.5,0,1)*(ag>.05);som=(.50*ag+.50*G(po,1.1)*np.clip(ag*1.3,0,1))*.74
e=np.maximum(som,li);px=H/118. # pontos por mm
# a linha abre 0,3 mm e um halo fino passa dela; o pigmento nunca fica igual
e=.70*G(e,.17*px)+.30*G(e,.42*px);e=e*1.10*(1+.07*n(70,1)+.05*n(9,2)+.03*n(3,3));fa=np.clip((n(60,8)-1.6)*.12,0,.10);e=np.clip(e*(1-fa),0,1)**.94
cv2.imwrite('/tmp/g/tinta.png',(e*255).astype(np.uint8));cv2.imwrite('/tmp/g/v.png',cv2.resize(255-(e*235).astype(np.uint8),(W//2,H//2),interpolation=cv2.INTER_AREA));print(W,H)
