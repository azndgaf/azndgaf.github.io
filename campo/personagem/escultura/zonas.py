"""Onde fica cada coisa no rosto, no quadro da base (cm): linha do cabelo, sobrancelha, lábio, barba. Usado pela cor e pelo cabelo."""
import numpy as np
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
LINHA=dict(ela=([0,18,30,40,49,58,66,72,77,82,90,107,118,130,145,180],[5.95,6.05,5.7,4.9,3.4,1.9,.3,-1.2,-.7,.6,1.0,.6,-1.8,-4.6,-6.6,-7.4]),
           ele=([0,14,26,36,45,55,64,69,75,80,88,108,118,130,145,180],[6.0,6.2,6.65,6.15,4.7,3.0,1.2,-2.4,-2.6,1.0,1.7,1.2,-1.6,-4.4,-6.0,-6.6]))
def linha(nome,x,y,z):
    """cm para dentro do cabelo (negativo: pele)"""
    f=np.degrees(np.arctan2(np.abs(x),z+7.5));return (y-np.interp(f,*LINHA[nome]))*np.interp(f,[0,40,60,70,80,180],[1,.8,.55,.5,.9,1])
def sobr(nome,x,y,z):
    """(dentro 0..1, posição ao longo, altura relativa, direção do pelo em graus)"""
    ax=np.abs(x);sx=[1.15,1.7,2.6,3.6,4.6,5.45]
    ey=np.interp(ax,sx,[1.34,1.44,1.62,1.76,1.68,1.28] if nome=='ela' else [1.12,1.27,1.46,1.62,1.54,1.12])+np.where(x>0,.05,-.03)
    lg=np.interp(ax,sx,[.18,.32,.34,.28,.18,.06] if nome=='ela' else [.26,.38,.38,.33,.22,.08])
    r=(y-ey)/lg;return np.exp(-r**4)*sm(1.02,1.75,ax)*sm(5.7,5.0,ax)*(z>-3),ax,r
CX=dict(ela=2.62,ele=2.98)
SU=dict(ela=[-5.95,-5.84,-5.74,-5.95,-6.42,-6.95],ele=[-6.56,-6.38,-6.28,-6.48,-6.88,-7.25]);SB=dict(ela=[-7.9,-7.84,-7.62,-7.30,-6.95],ele=[-8.15,-8.10,-7.95,-7.65,-7.25])
def labio(nome,x,y,z):
    ax=np.abs(x)*2.62/CX[nome];su=np.interp(ax,[0,.3,.6,1.2,1.9,2.62],SU[nome]);sb=np.interp(ax,[0,.8,1.5,2.1,2.62],SB[nome]);return su-y,y-sb,(ax<2.68)&(z>.6)
def barba(x,y,z):
    """onde ele tem barba: 0..1"""
    ax=np.abs(x);cima=np.interp(ax,[0,1.2,2.6,3.6,4.6,5.6,6.6,7.4],[-4.95,-5.0,-5.2,-6.3,-6.4,-5.2,-3.2,-2.0]);d=sm(0,.9,cima-y)
    d*=sm(-14.2,-11.6,y+np.clip(-z-1.5,0,9)*.62)*sm(-8.2,-6.6,z);m=1-np.exp(-((ax-2.1)/.75)**2-((y+8.6)/.7)**2)*.65;return d*m
FALHA=(-4.05,.11)          # falha pequena na sobrancelha direita dela: marca de nascença, ajuda a reconhecer
RISCA=1.5          # a risca dela sai da linha do cabelo, do lado esquerdo, e vai até o alto
def risca(x,y,z):
    """1 em cima da risca, 0 fora: couro à vista"""
    c=RISCA-.35*sm(0,-9,z)+.07*np.sin(z*.9)+.05*np.sin(z*2.7+1)+.03*np.sin(z*6.1);return np.exp(-((x-c)/.062)**2)*sm(-8.5,-5.5,z)*(y>4.5)
