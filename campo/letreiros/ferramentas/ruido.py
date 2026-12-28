"""Ruído pronto, 1024, repete sem emenda. R = manchas (4 a 64 ciclos), G = fino (32 a 512), B = escorrido (listra que nasce, afina e some para baixo)."""
import numpy as np, cv2, os
n=1024; rg=np.random.default_rng(11); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f,f); k=np.hypot(fx,fy); k[0,0]=1
def banda(a,b,p,sx=1,sy=1): kk=np.hypot(fx*sx,fy*sy); m=np.where((kk>=a)&(kk<=b),1/np.maximum(kk,1)**p,0); z=np.fft.ifft2(np.fft.fft2(rg.normal(size=(n,n)))*m).real; return z
def nivel(z): r=np.argsort(np.argsort(z.ravel())).reshape(z.shape)/(z.size-1); return r # histograma plano: limiar vira porcentagem de área
R=nivel(banda(3,90,1.75)); G=nivel(banda(28,512,1.1)); B=nivel(banda(5,420,.95,1,22))
cv2.imwrite(os.path.join(os.path.dirname(__file__),'..','tex','ruido.webp'),(np.stack([B,G,R],2)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,96]); print(os.path.getsize(os.path.join(os.path.dirname(__file__),'..','tex','ruido.webp'))//1024,'KB')
