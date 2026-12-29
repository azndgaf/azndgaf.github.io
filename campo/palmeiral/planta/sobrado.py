import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as Rc, Arc
fig,ax=plt.subplots(figsize=(16.4,10.6),dpi=110); fig.patch.set_facecolor('#f6f1e7'); ax.set_facecolor('#f6f1e7'); T='#2b2620'; P=.15
def par(x,y,w,h,c=T): ax.add_patch(Rc((x,y),w,h,fc=c,ec='none',zorder=4))
def piso(x,y,w,h,c): ax.add_patch(Rc((x,y),w,h,fc=c,ec='none',zorder=1))
def tx(x,y,s,z=11,c=T,w='normal',**k): ax.text(x,y,s,fontsize=z,color=c,ha='center',va='center',weight=w,zorder=9,linespacing=1.35,**k)
def vao(x,y,w,h,c): ax.add_patch(Rc((x,y),w,h,fc=c,ec='none',zorder=5))
def janela(x,w,y): vao(x,y,w,P,'#f6f1e7'); ax.add_patch(Rc((x,y+.045),w,.06,fc='#8fb7c9',ec=T,lw=.7,zorder=6))
def porta(x,y,w,lado=1,abre=1,piso_='#f6f1e7'):
    vao(x,y,w,P,piso_); a=x if lado==1 else x+w; yy=y+(P if abre==1 else 0); ax.plot([a,a],[yy,yy+abre*w],color='#a5532c',lw=2.2,zorder=7); t=(0,90) if (lado,abre)==(1,1) else (90,180) if (lado,abre)==(-1,1) else (270,360) if (lado,abre)==(1,-1) else (180,270); ax.add_patch(Arc((a,yy),2*w,2*w,theta1=t[0],theta2=t[1],color='#a5532c',lw=.9,zorder=6))
def escada(x,y0,n,p,w,corte=False,sobe=True):
    ax.add_patch(Rc((x,y0),w,n*p,fc='#e2d3b8',ec=T,lw=1,zorder=2)); [ax.plot([x,x+w],[y0+k*p]*2,color=T,lw=.8,zorder=3) for k in range(n)]; ax.annotate('',(x+w/2,y0+n*p-.15),(x+w/2,y0+.15),arrowprops=dict(arrowstyle='->',color='#a5532c',lw=1.6),zorder=8)
W=3.40; F=8.0
def casca(ox): # paredes de fora; y cresce para o fundo
    par(ox-P,-P,P,F+2*P); par(ox+W,-P,P,F+2*P); par(ox-P,-P,W+2*P,P); par(ox-P,F,W+2*P,P)
# terreo
o=0; piso(o,-2.6,W,2.45,'#d9d2c4'); piso(o,0,W,4.75,'#e8c9a0'); piso(o,4.90,W,3.10,'#d6e0d2'); piso(o,F+P,W,4.2,'#c9d3b4'); casca(o); par(o,4.75,W,P); porta(o+.30,-P,.80,1,1,'#e8c9a0'); janela(o+2.10,1.0,-P); vao(o+.25,4.75,.95,P,'#d6e0d2'); porta(o+.35,F,.80,1,-1,'#d6e0d2'); janela(o+1.7,1.1,F)
escada(o+2.60,.95,14,.23,.80); tx(o+1.30,2.5,'SALA\n3,40 × 4,75',13,w='bold'); tx(o+1.75,6.4,'COZINHA\n3,40 × 3,10',13,w='bold'); tx(o+1.7,10.3,'QUINTAL\ntanque, varal,\nplanta',12); tx(o+1.7,-1.4,'frente: portão, moto, vaso',10.5)
par(o-P,-2.75,P,2.7,'#8d8375'); par(o+W,-2.75,P,2.7,'#8d8375'); par(o-P,F+P,P,4.2,'#8d8375'); par(o+W,F+P,P,4.2,'#8d8375'); par(o-P,F+4.35,W+2*P,P,'#8d8375'); tx(o+W/2,-3.25,'EM BAIXO',15,'#a5532c','bold')
# cima
o=5.6; piso(o,0,W,3.40,'#cfdbe6'); piso(o,3.55,1.45,1.45,'#bcd9dc'); piso(o+1.6,3.55,1.8,1.45,'#efe6d3'); piso(o+2.60,1.6,.80,2.57,'#b9ab93'); piso(o,5.15,W,2.85,'#dccfe2'); casca(o); par(o,3.40,2.60,P); par(o+2.50,1.45,.10,2.10); par(o+2.50,1.45,.90,.10); par(o+1.45,3.55,P,1.45); par(o,5.0,W,P)
porta(o+1.65,3.40,.75,1,-1,'#cfdbe6'); porta(o+2.3,5.0,.75,1,1,'#dccfe2'); vao(o+1.45,4.2,P,.65,'#bcd9dc'); janela(o+.7,1.4,-P); janela(o+1.0,1.3,F)
[ax.plot([o+2.6,o+3.4],[1.6+k*.23]*2,color=T,lw=.7,zorder=3) for k in range(12)]; tx(o+3.0,2.9,'desce',9,rotation=90)
tx(o+1.25,1.7,'QUARTO\nDA FRENTE\n9,8 m²',13,w='bold'); tx(o+2.95,.72,'armário',9); tx(o+.72,4.3,'BANHEIRO\nclaraboia',8.5,w='bold'); tx(o+2.5,4.55,'corredor',9); tx(o+1.7,6.6,'QUARTO\nDOS FUNDOS\n9,7 m²',12.5,w='bold'); tx(o+W/2,-3.25,'EM CIMA',15,'#a5532c','bold')
# lotes
def lote(ox,ed,tit,sub):
    e=.62; Y=lambda v:-2.6+(v+2.6)*e; w=W*e; piso(ox,Y(-2.6),w,2.6*e,'#d9d2c4'); ax.add_patch(Rc((ox,Y(0)),w,8*e,fc='#d98f6a',ec=T,lw=2,zorder=3)); ax.plot([ox,ox+w],[Y(4)]*2,color=T,lw=1,zorder=4); piso(ox,Y(8),w,6.6*e,'#c9d3b4'); ax.add_patch(Rc((ox,Y(-2.6)),w,17.2*e,fc='none',ec='#8d8375',lw=3,zorder=2)); tx(ox+w/2,Y(2),'SOBRADO',10.5,'w','bold')
    if ed: ax.add_patch(Rc((ox,Y(12.0)),w,2.6*e,fc='#e0b04c',ec=T,lw=2,zorder=3)); tx(ox+w/2,Y(13.3),'EDÍCULA',10.5,w='bold'); tx(ox+w/2,Y(10),'quintal\nmenor',10)
    else: tx(ox+w/2,Y(11.2),'só quintal',10.5)
    tx(ox+w/2,-3.25,tit,12.5,'#a5532c','bold'); tx(ox+w/2,-3.75,sub,10)
lote(11.1,False,'SÓ QUINTAL','3 em cada 4 casas'); lote(14.2,True,'COM EDÍCULA','1 em cada 4')
ax.set_xlim(-.7,18); ax.set_ylim(-4.2,13.0); ax.set_aspect('equal'); ax.axis('off'); ax.text(5.45,12.3,'Sobradinho do Palmeiral',fontsize=25,weight='bold',color=T,va='top'); ax.text(5.45,11.2,'Conjunto geminado, dois andares, 54 m² por dentro, lote de 3,70 m de frente',fontsize=13,color=T,va='top'); ax.text(5.45,10.55,'Rua embaixo, fundos em cima',fontsize=11,color='#6b6256',va='top')
plt.subplots_adjust(0,0,1,1); plt.savefig('sobrado.png',facecolor=fig.get_facecolor())
