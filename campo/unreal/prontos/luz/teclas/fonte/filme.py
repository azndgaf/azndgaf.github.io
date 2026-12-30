"""Curva de fabrica da Unreal (Filmic: Slope .88, Toe .55, Shoulder .26, Black clip 0, White clip .04), da formula publica. 18% entra, 18% sai."""
import numpy as np
S,T,H,B,W=.88,.55,.26,0.,.04
AP1=np.array([[.6131324,.3395381,.0474166],[.0701243,.9163940,.0134515],[.0205877,.1095746,.8697855]]); INV=np.linalg.inv(AP1); LU=np.array([.2722287,.6740818,.0536895])
def curva(x):
    ts=1+B-T; ss=1+W-H; bt=(.18+B)/ts-1; tm=np.log10(.18)-.5*np.log((1+bt)/(1-bt))*(ts/S); st=(1-T)/S-tm; sh=H/S-st; l=np.log10(np.maximum(x,1e-10)); a=S*(l+st)
    toe=-B+2*ts/(1+np.exp(-2*S/ts*(l-tm))); sho=1+W-2*ss/(1+np.exp(2*S/ss*(l-sh))); toe=np.where(l<tm,toe,a); sho=np.where(l>sh,sho,a); t=np.clip((l-tm)/(sh-tm),0,1); t=1-t if sh<tm else t; t=(3-2*t)*t*t; return toe+(sho-toe)*t
def tela(lin):
    """lin: 709 linear ja exposto (1 = 2^EV nits). devolve 0-255"""
    c=np.maximum(lin@AP1.T,0); y=(c@LU)[...,None]; c=np.maximum(y+(c-y)*.96,0); c=curva(c); y=(c@LU)[...,None]; c=np.maximum(y+(c-y)*.93,0); r=np.clip(c@INV.T,0,1); return np.where(r<=.0031308,r*12.92,1.055*r**(1/2.4)-.055)*255
if __name__=='__main__':
    for v in(.01,.02,.05,.1,.18,.36,.5,1,2,4): print(v,tela(np.array([[v]*3])).round().astype(int)[0,0])
