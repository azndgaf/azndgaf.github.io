# Calçada, guia e asfalto do lado de lá, por janela da mesma régua de 75 m. Método e base de campo/interiores/blender/rua (pinta, calcada, asfalto). python3 chao.py T
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,AQ+'/../../interiores/blender/rua']; from pinta import *; import pinta; from trechos import TR_; from base import UN
TN=int(sys.argv[1]); C=TR_[TN]; X0,X1=C['x']; S=f'/tmp/pf/au/t{TN}/'; os.makedirs(S,exist_ok=True); pinta.TMP=S; MT=UN+'exporta/materiais/'; LG=76.; XG=-.5; L=X1-X0; mg=.5; P_=lambda x:x-XG
def janela(w,h,ly): k=(L+2*mg)/L; return Tela(int(w*k),h,LG,ly,(P_(X0)-mg,0,L+2*mg,ly))
def corta(a,w): e=(a.shape[1]-w)//2; return a[:,e:e+w]
def grava(T,Hh,cor,rug,met,oc,ag,nome,w,h,extra,malha,forca=1.):
    W=int(round(w)); nx,ny=int(L/malha),len(extra['s'])-1; gx=np.linspace(P_(X0),P_(X1),nx+1); gs=extra['s']; Hb=T.borra(Hh.astype(f4),malha*.35); G=cv2.remap(Hb,np.tile(((gx-T.ox)*T.px-.5).astype(f4),(ny+1,1)),np.tile((np.asarray(gs)*T.py-.5).astype(f4)[:,None],(1,nx+1)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    volta=cv2.remap(G.astype(f4),((T.X-P_(X0))/L*nx).astype(f4),np.interp(T.Y[:,:1],gs,np.arange(ny+1)).astype(f4).repeat(T.w,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); N=T.normal(Hh-volta,forca)
    N=mx(N,np.array([0,0,1],f4),np.clip(ag,0,1)*.85); f=lambda a:corta(a,W); salva_n(f(N),f'T_au{TN}_{nome}_normal.jpg',(w,h),89); salva(f(l2s(cor)),f'T_au{TN}_{nome}_cor.jpg',(w,h),91); salva(f(np.stack([oc,np.clip(rug,.03,.95),met],-1)),f'T_au{TN}_{nome}_orm.jpg',(w,h),89); np.savez(S+f'{nome}.npz',x=gx+XG,s=gs,h=G); return f
# ================= calçada: s 0 na parede, 2,02 na guia, 2,17 na quina, 2,42 no pé
def calcada():
    T=janela(4096,1216,2.42); X,Y=T.X+XG,T.Y; r=T.ru; v1,v2,v3,v4=r(1.6,1,4),r(.5,2,5),r(.14,3,5),r(.034,4,4); cg=T.textura(MT+'T_cimento_gasto_cor.jpg',3.6,'s'); lum=np.clip(cg.mean(-1,keepdims=True)/cg.mean(),.5,1.7)**.8; del cg
    ctx=dict(T=T,X=X,Y=Y,r=r,v1=v1,v2=v2,v3=v3,v4=v4,lum=lum); Hh=(v1-.5)*.010; cor=lin('85806f')*lum*(.7+.4*v2[...,None]); rug=np.full_like(X,.74); met=np.zeros_like(X); mol=np.ones_like(X)
    for d in C['donos']:   # cada dono fez a sua, com degrau na divisa
        a,b,fn=d; o=fn(ctx); m=ss(-.003,.003,X-a-.006*(r(.25,int(a*10)+77,4)-.5)*2)*ss(-.003,.003,b-X) if a>X0 else ss(-.003,.003,b-X); Hh=Hh*(1-m)+o['h']*m; cor=mx(cor,o['c'],m); rug=rug*(1-m)+o['r']*m; met=met*(1-m)+o.get('m',0)*m; mol=mol*(1-m)+o.get('mol',1)*m
        if a>X0+.1: k=np.exp(-((X-a-.004)/.016)**2)*ss(.25,.5,v2+.1); Hh+=k*.005; cor=mx(cor,lin('6a655b')*(.7+.5*v3[...,None]),k*.9)
    for fn in C['extra']: Hh,cor,rug,met=fn(ctx,Hh,cor,rug,met)
    # guia de granito, na régua: bloco de um metro com altura e tom próprios
    gu=ss(2.018,2.022,Y+.002*(v3-.5)); bl=np.array([x+.07*np.sin(x*5.3) for x in np.arange(-1,77,1.02)]); ib=np.clip(np.searchsorted(bl,X[0]),0,len(bl)-1); tb=np.random.default_rng(23).random((3,90)).astype(f4); p1,p2=r(.0055,41,2,.8),r(.008,42,2); cG=mx(np.broadcast_to(lin('9b948a'),cor.shape),lin('5e5955'),ss(.52,.78,p1)*.8); cG=mx(cG,lin('b9b0a6'),ss(.60,.75,p2)*.7); cG=cG*(.60+.42*tb[0][ib])[None,:,None]*(.7+.5*v2[...,None]); hG=((tb[1][ib]-.5)*.012)[None]+(v2-.5)*.006+(v3-.5)*.0045+(p1-.5)*.0016
    jG=np.zeros_like(X); [np.maximum(jG,np.exp(-((X-x-.008*(v3-.5))/.0055)**2),out=jG) for x in bl if X0-1<x<X1+1]; hG=hG-jG*.016; cG=mx(cG,lin('2a251e'),jG*.8); las=ss(.50,.74,r(.16,43,5)+.16*jG)*ss(.055,0,np.abs(Y-2.175)); hG-=las*(.014+.010*v3); cG=mx(cG,cG*1.25+.02,las*.7); cal=ss(.50,.64,r(.35,44,6,.65)+.10*(v4-.5))*ss(2.40,2.34,Y)*(1-las*.9)*.7*C.get('caiada',1); cG=mx(cG,lin('b8b2a2')*(.7+.3*v3[...,None]),cal*.7); lodo=ss(2.32,2.41,Y+.03*(v2-.5)); cG=mx(cG,lin('1f1c14'),lodo*.85)
    Hh=Hh*(1-gu)+hG*gu; cor=mx(cor,cG,gu); jg=np.exp(-((Y-2.018-.006*(v3-.5))/.008)**2); Hh-=jg*.010; cor=mx(cor,lin('231c14'),jg*.85); rug=rug*(1-gu)+.72*gu; met*=1-gu
    # sujeira: junta, rodapé, chiclete, limo
    jt=np.clip(T.borra(Hh.astype(f4),.012)-Hh,0,.02); fun=ss(.0008,.006,jt); cor=mx(cor,lin('1d1811'),fun*.62*(1-gu*.5)); enc=ss(.20,0,Y+.10*(v2-.5))*.5+ss(1.84,2.02,Y+.1*(v2-.5))*.35*(1-gu); cor=mx(cor,lin('241d15'),np.clip(enc,0,.8)); mus=ss(.54,.74,r(.12,51,5))*np.clip(ss(.10,0,Y)+fun*.45+jg*.7,0,1); cor=mx(cor,lin('2a3818'),mus*.7); Hh+=mus*.002; cor*=(1-.30*ss(.55,.8,r(.6,52,5)))[...,None]
    g=np.random.default_rng(5); go=np.zeros_like(X)
    for px,py,R in zip(g.uniform(-.5,75.5,1500),g.beta(1.3,1.6,1500)*1.95,g.uniform(.007,.014,1500)):
        if not X0-.1<px<X1+.1: continue
        i0,i1,j0,j1=int(max(0,(P_(px)-.03-T.ox)*T.px)),int((P_(px)+.03-T.ox)*T.px),int(max(0,(py-.03)*T.py)),int((py+.03)*T.py); w=(slice(j0,j1),slice(i0,i1))
        if X[w].size: go[w]=np.maximum(go[w],ss(R,R*.75,np.hypot(X[w]-px,(Y[w]-py)*1.05)+.003*(v4[w]-.5)))
    cor=mx(cor,lin('2b2927'),go*.75); Hh+=go*.0012
    # chuva: seca embaixo da aba do prédio não há; poça onde é baixo
    mo=np.clip(mol*(.85+.3*(v2-.3)),.1,1); liso=T.borra(Hh.astype(f4),.09); nivel=liso-.0034-.0028*(r(.7,63,3)-.5)*2; prof=np.clip(nivel-Hh,0,.03); ag=ss(0,.0014,prof)*ss(.55,.9,mo)*(1-gu)*ss(.47,.58,r(.9,64,4)); Hh=Hh*(1-ag)+np.maximum(nivel,Hh)*ag; cor*=np.array([.95,1.,1.07],f4); cor*=(1-.42*mo)[...,None]; rm=.27+.12*v3+(rug-.74)*.55; rug=rug*(1-mo)+rm*mo+mus*.15; rug=rug*(1-ag)+.035*ag; oc=np.clip(1-.75*ss(0,.012,np.clip(T.borra(Hh.astype(f4),.010)-Hh,0,1)),.2,1)
    sv=np.concatenate([np.linspace(0,2.0,150),np.linspace(2.0,2.42,41)[1:]]); f=grava(T,Hh,cor,rug,met*.85*(1-ag),oc,ag,'calcada',4096,1024,dict(s=sv),.009,1.2); salva(f(np.stack([ag,ag*0,mo],-1)),f'M_au{TN}_agua_calcada.png',(2048,512)); salva(f(l2s(cor*1.9)),'olha_cal.jpg',(2000,594))
# ================= asfalto: s 0 no pé da guia, 6,0 no eixo da rua
def asfalto():
    T=janela(4096,2560,6.); X,Y=T.X+XG,T.Y; r=T.ru; v1,v2,v3=r(3.,1,4),r(.9,2,4),r(.25,3,4); t=ss(.42,.58,v2); q=lambda a,e,c,k:T.textura(MT+a,e,c)*(1-(t[...,None] if c=='s' else t))+T.textura(MT+a,e,c,.37,.61,k)*(t[...,None] if c=='s' else t)
    cor=q('T_asfalto_velho_cor.jpg',4.,'s',.65)*.45+q('T_brita_detalhe_cor.jpg',1.,'s',.93)*.55; cor*=(.72+.56*v1)[...,None]; h=q('T_asfalto_velho_altura.jpg',4.,'c',.65); b=q('T_brita_detalhe_altura.jpg',1.,'c',.93); Hh=(h-.5)*.0050+(b-.5)*.0045+(v1-.5)*.020+(v2-.5)*.007; rug=.80+.10*(v3-.5); grao=np.ones_like(X); met=np.zeros_like(X)
    tr=sum(np.exp(-((Y-e-.05*(v1-.5))/.24)**2) for e in(1.15,2.70,4.35,5.7)); Hh-=tr*.006; cor*=(1-.12*tr)[...,None]; grao*=1-.25*tr
    # trincas da rua inteira, uma lista só: passam de um trecho para o outro
    lt=[(-.4,5.0,5.5,4.2,11),(5.5,4.2,13.,4.6,12),(3.2,.36,2.7,3.3,13),(13.,4.6,21.,3.9,14),(9.4,.36,10.2,3.0,15),(21.,3.9,30.,4.7,16),(17.5,.36,16.8,2.6,17),(25.,.36,26.1,3.6,18),(30.,4.7,42.,4.1,19),(36.,.36,35.,3.2,20),(42.,4.1,56.,4.8,21),(48.,.36,49.2,3.,22),(56.,4.8,70.,4.2,23),(61.,.36,60.2,3.4,24)]
    tk=sum((T.trinca((P_(a),bb),(P_(c),d),s,.10,90,4) for a,bb,c,d,s in lt if max(a,c)>X0-1 and min(a,c)<X1+1),[]); m=T.risca(tk,.006); m=np.maximum(m*ss(.25,.55,v3),T.risca(tk,.003)); Hh-=m*.009; cor*=(1-.75*m)[...,None]
    # emenda da pavimentadora no eixo, selada com piche: é onde este lado encontra o de lá
    d=6.-Y+.012*(r(.6,22,4)-.5); pi=ss(.055,.030,d+.030*(r(.4,23,4)-.5)); cor=mx(cor,lin('17161a'),pi*.85); Hh=Hh*(1-.6*pi)-pi*.0025; rug=rug*(1-pi)+.42*pi; grao*=1-.65*pi
    for x0,x1,y0,y1,a,tom,sem,al in C['remendos']:
        cx,cy=(x0+x1)/2,(y0+y1)/2; u=(X-cx)*np.cos(a)+(Y-cy)*np.sin(a); w=-(X-cx)*np.sin(a)+(Y-cy)*np.cos(a); d=np.minimum((x1-x0)/2-np.abs(u),(y1-y0)/2-np.abs(w))+.010*(r(.12,sem,4)-.5)*2; q_=ss(0,.006,d); fino=T.textura(MT+'T_brita_detalhe_altura.jpg',.62,'c',sem*.13%1,.2,sem); cor=mx(cor,(np.array([.031,.030,.029],f4)*(.55+.9*fino[...,None])+.004)*(tom/.55),q_*.92); Hh=Hh*(1-.75*q_)+q_*(al+(fino-.5)*.0038+(r(.35,sem+5,3)-.5)*.010); bd=np.exp(-(d/.016)**2)*ss(.35,.55,r(.5,sem+9,3)); Hh=Hh*(1-bd)+bd*(al+.004); cor=mx(cor,lin('121114'),bd*.9); rug=rug*(1-bd)+.38*bd; grao*=1-.7*bd
    for fn in C.get('pista',[]): Hh,cor,rug,met,grao=fn(dict(T=T,X=X,Y=Y,r=r,v1=v1,v2=v2,v3=v3,b=b,h=h),Hh,cor,rug,met,grao)
    # sarjeta de cimento: água desce, e desce para x menor
    sj=ss(.345,.335,Y+.012*(r(.3,71,4)-.5)); cs=lin('6d675b')*(.62+.55*r(.5,72,5)[...,None]); cs=mx(cs,lin('2d2a22'),ss(.2,.95,r(.5,73,6,.7))*.8); mus=ss(.5,.75,r(.10,74,5))*ss(.09,.02,Y); cs=mx(cs,lin('26331a'),mus*.8); cor=mx(cor,cs,sj); hs=(r(.5,75,5)-.5)*.006+(r(.02,76,3)-.5)*.0018+mus*.003
    for xj in np.arange(-.3,76,1.02):
        if X0-.6<xj<X1+.6: hs-=np.exp(-((X-xj-.04*np.sin(xj*9)-.008*(v3-.5))/.005)**2)*.006
    Hh=Hh*(1-sj)+hs*sj; rug=rug*(1-sj)+.72*sj; grao*=1-.55*sj; em=np.exp(-((Y-.342)/.007)**2); Hh-=em*.006; cor*=(1-.55*em)[...,None]; Hh-=.026*ss(.62,.05,Y)
    Hh=Hh*(1-.7*ss(5.9,6.,Y)); Hh=Hh.astype(f4)
    fio=.13+.05*(r(.9,91,3)-.5)*2; ch=Y-fio-.018*(r(.10,92,3)-.5); ag=ss(.012,-.012,ch); liso=T.borra(Hh,.16); pf=liso-T.borra(Hh,.75); nivel=liso-.0012-.0016*(r(1.1,93,3)-.5); prof=np.clip(nivel-Hh,0,.03); onde=ss(.0002,.0036,-pf+.0014*tr+.0045*(r(.8,94,4)-.50)*2)*ss(.36,.55,Y)*(1-met); poca=ss(0,.0016,prof)*onde; rio=(r(.11,95,3,.5,2.6,.55)-.5)*.0052+(r(.035,96,2,.5,2.0,.7)-.5)*.0024; Hh=Hh*(1-ag)+(T.borra(Hh,.10)+.0035+rio)*ag; Hh=Hh*(1-poca)+np.maximum(nivel,Hh)*poca; agt=np.clip(ag+poca,0,1); esp=ss(.62,.80,r(.05,97,4,.6,2.2,.7))*np.exp(-(ch/.020)**2)
    cor*=np.array([.93,1.,1.09],f4); cor*=(1-.50*(1-agt*.25))[...,None]; cor=mx(cor,lin('8a8474'),esp*.25); rug=np.clip(rug*.155+sj*(1-ag)*.13+pi*.02+met*.10+.05*(v3-.5),.085,.6); rug=rug*(1-agt)+.035*agt+esp*.3; oc=np.clip(1-2.2*np.clip(T.borra(Hh,.008)-Hh,0,.01)/.01,.25,1)
    sv=np.concatenate([np.linspace(0,.7,45),np.linspace(.7,6.,266)[1:]]); f=grava(T,Hh,cor,rug,met*(1-agt),oc,ag*0+poca,'asfalto',4096,2048,dict(s=sv),.02,1.15); salva(f(np.stack([agt,ag,ss(0,.02,prof)],-1)),f'M_au{TN}_agua_asfalto.png',(2048,1024)); salva(f(l2s(cor*3)),'olha_asf.jpg',(2000,1470))
q=sys.argv[2:] or ['c','a']
if 'c' in q: calcada(); print('ok calcada',flush=True)
if 'a' in q: asfalto(); print('ok asfalto',flush=True)
