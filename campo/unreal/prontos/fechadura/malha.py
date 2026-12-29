# Malha por conta: ponto, normal e UV em METROS já saem certos. Eixos do Blender: x direita, z para cima, a frente é -y. "p" = quanto salta da porta.
import numpy as np, math
import bpy
from mathutils.geometry import tessellate_polygon
from mathutils import Vector
A=np.array; nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12); smo=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
class Peca:
    """ilhas de UV: cada uma com P, N, UV (m), QA (através e ao longo do escovado, m), K (quina, mão, fundura), F, tipo, dens"""
    def __init__(s,nome,origem=(0,0,0)): s.nome=nome; s.o=A(origem,float); s.I=[]
    def poe(s,P,N,UV,F,tipo,QA=None,quina=0,mao=0,fundo=0,dens=1.):
        P=A(P,float); n=len(P); um=lambda v:np.broadcast_to(np.asarray(v,float),(n,)); F=[tuple(int(i) for i in f) for f in F]; N=nz(A(N,float)); G=[]
        for f in F:      # face sempre virada para a normal
            q=P[list(f)]; c=np.cross(q[1]-q[0],q[2]-q[0]) if len(f)==3 else np.cross(q[2]-q[0],q[3]-q[1]); 
            if np.linalg.norm(c)<1e-14: continue
            G.append(f if c.dot(N[list(f)].sum(0))>0 else f[::-1])
        UV=A(UV,float).copy(); sg=sum(float((lambda p,q:p[0]*q[1]-p[1]*q[0])(UV[f[1]]-UV[f[0]],UV[f[2]]-UV[f[0]])) for f in G)      # UV nunca espelhada
        if sg<0: UV[:,0]*=-1
        s.I.append(dict(P=P,N=N,UV=UV,QA=A(UV if QA is None else QA,float),K=np.stack([um(quina),um(mao),um(fundo)],1),F=G,tipo=tipo,dens=dens)); return s
    def tri(s): return sum(len(f)-2 for i in s.I for f in i['F'])
def laco(P,m=None): P=A(P,float); a=(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum(); return P if a>0 else P[::-1]
def nlat(P):      # normal para fora de um contorno anti-horário
    a=nz(P-np.roll(P,1,0)); b=nz(np.roll(P,-1,0)-P); t=nz(a+b); c=np.clip((t*a).sum(1),.5,1); return np.stack([t[:,1],-t[:,0]],1),1/c
def ret(w,h,r,seg=10,c=(0,0)): return laco([(c[0]+sx*(w/2-r)+r*math.cos(math.radians(a0+90*k/seg)),c[1]+sz*(h/2-r)+r*math.sin(math.radians(a0+90*k/seg))) for sx,sz,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for k in range(seg+1)])
circ=lambda r,n=64,c=(0,0):laco([(c[0]+r*math.cos(2*math.pi*k/n),c[1]+r*math.sin(2*math.pi*k/n)) for k in range(n)])
def euro(f=0):      # perfil redondo em cima, pé reto embaixo; só contorno de fora
    R=.0085+f; w=.0050+f; h=.0245+f; a0=math.degrees(math.asin(-math.sqrt(max(0,1-(w/R)**2)))); P=[(R*math.cos(math.radians(a)),R*math.sin(math.radians(a))) for a in np.linspace(a0,180-a0,52)]; return laco(P+[(w*math.cos(math.radians(a)),-h+w+w*math.sin(math.radians(a))) for a in np.linspace(180,360,20)])
def fino(P,passo):      # divide lado comprido, para o contorno ter ponto onde precisa
    P=A(P,float); O=[]
    for a,b in zip(P,np.roll(P,-1,0)): k=max(1,int(np.linalg.norm(b-a)/passo)); O+=[a+(b-a)*i/k for i in range(k)]
    return A(O)
def extr(pc,fora,furos,p0,p1,b,tipo,c=(0,0),seg=4,dens=1.,bf=None,furo_p0=None,furo_tipo=None,mao=0,parede=True,dens_furo=None):
    c=A(c,float); bf=b if bf is None else bf; pt=lambda q,p:np.stack([q[:,0]+c[0],np.full(len(q),-p),q[:,1]+c[1]],1); P=[];N=[];U=[];Q=[];F=[];base=0; frente=[]; idx=[]
    for j,H in enumerate([fora]+list(furos)):
        H=laco(H); n,mi=nlat(H); n=n*mi[:,None]; d=n if j==0 else -n; bb=b if j==0 else bf; L=len(H); fr=H-d*bb; aneis=[]
        for k in range(seg+1):
            t=math.pi/2*(1-k/seg); pos=H-d*(bb-bb*math.cos(t)); p=p1-bb+bb*math.sin(t); arco=bb*(math.pi/2-t); aneis.append((pos,p,np.c_[nz(d)*math.cos(t),np.full(L,math.sin(t))],fr+d*arco,math.sin(2*t)))
        if j==0 and parede:
            for p in(p0,): aneis.append((H,p,np.c_[nz(d),np.zeros(L)],fr+d*(bb*math.pi/2+(p1-bb-p)),0.))
        st=base
        for pos,p,nn,uv,q in aneis: P.append(pt(pos,p)); N.append(np.stack([nn[:,0],-nn[:,2],nn[:,1]],1)); U.append(uv+c); Q.append(np.full(L,q)); base+=L
        frente.append([Vector((*v,0)) for v in fr]); idx+=list(range(st,st+L))
        for k in range(len(aneis)-1): F+=[(st+k*L+i,st+k*L+(i+1)%L,st+(k+1)*L+(i+1)%L,st+(k+1)*L+i) for i in range(L)]
        if j>0:      # parede do furo: faixa própria (comprimento x fundura)
            fp=p0 if furo_p0 is None else furo_p0; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[H,H[:1]],axis=0),axis=1))]; k=np.r_[np.arange(L),0]; pr=np.linspace(p1-bf,fp,4); WP=[pt(H[k],p) for p in pr]; wn=np.stack([nz(d)[k][:,0],0*s,nz(d)[k][:,1]],1); WU=[np.c_[s,np.full(L+1,p-fp)] for p in pr]; m=L+1
            pc.poe(np.concatenate(WP),np.concatenate([wn]*4),np.concatenate(WU),[(a*m+i,a*m+i+1,(a+1)*m+i+1,(a+1)*m+i) for a in range(3) for i in range(L)],furo_tipo or tipo+'_vao',QA=np.concatenate([np.c_[np.full(m,p),s] for p in pr]),fundo=np.repeat(p1-pr,m),dens=dens_furo or dens*.6)
    F+=[tuple(idx[i] for i in t) for t in tessellate_polygon(frente)]; P=np.concatenate(P); U=np.concatenate(U); pc.poe(P,np.concatenate(N),U,F,tipo,quina=np.concatenate(Q),mao=mao(P) if callable(mao) else mao,dens=dens); return pc
def torno(pc,pf,c,tipo,n=64,ang=38,dens=1.,mao=0,quina=True):      # perfil (raio, salto) de trás para a frente; a UV abre o anel no plano, sem emenda
    pf=A(pf,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pf,axis=0),axis=1))]; R=pf[-1,0]+(s[-1]-s); sg=nz(np.diff(pf,axis=0)); sn=np.stack([sg[:,1],-sg[:,0]],1)      # normal do trecho: (raio, salto)
    an=np.arange(n)/n*2*math.pi; P=[];N=[];U=[];Q=[];K=[];F=[];b=0; rings=[]
    for i in range(len(pf)):
        a=sn[max(i-1,0)]; z=sn[min(i,len(sn)-1)]; duro=a.dot(z)<math.cos(math.radians(ang)); convexo=(sg[max(i-1,0)][0]*sg[min(i,len(sg)-1)][1]-sg[max(i-1,0)][1]*sg[min(i,len(sg)-1)][0])>1e-4
        rings.append([(a if k==0 else z) if duro else nz(a+z) for k in range(2)] if duro else [nz(a+z)]*1); 
        for nn in rings[-1]: P.append(np.stack([c[0]+pf[i,0]*np.cos(an),np.full(n,-pf[i,1]),c[1]+pf[i,0]*np.sin(an)],1)); N.append(np.stack([nn[0]*np.cos(an),np.full(n,-nn[1]),nn[0]*np.sin(an)],1)); U.append(np.stack([c[0]+R[i]*np.cos(an),c[1]+R[i]*np.sin(an)],1)); Q.append(np.stack([np.full(n,s[i]),an*max(pf[i,0],.004)],1)); K.append(np.full(n,float(convexo and quina)))
    pos=np.r_[0,np.cumsum([len(r) for r in rings])]
    for i in range(len(pf)-1): x=pos[i+1]-1; y=pos[i+1]; F+=[(x*n+k,x*n+(k+1)%n,y*n+(k+1)%n,y*n+k) for k in range(n)]
    P=np.concatenate(P); pc.poe(P,np.concatenate(N),np.concatenate(U),F,tipo,QA=np.concatenate(Q),quina=np.concatenate(K),mao=mao(P) if callable(mao) else mao,dens=dens); pc.I[-1]['pot']=7; return pc
def varre(pc,C,a,b,e,tipo,M=32,lado=(0,0,1),dens=1.,mao=0,quina=None,pontas=True):      # corpo por uma linha: meia largura a (no lado), meia grossura b, e = quadratura
    C=A(C,float); n=len(C); a,b,e=[np.broadcast_to(np.asarray(v,float),(n,)) for v in(a,b,e)]; T=nz(np.gradient(C,axis=0)); S=np.zeros_like(C); S0=A(lado,float)
    for i in range(n): S0=S0-T[i]*S0.dot(T[i]); S0/=np.linalg.norm(S0); S[i]=S0
    B=np.cross(T,S); t=np.linspace(0,2*math.pi,M+1)+math.pi/2; cs,sn=np.cos(t),np.sin(t); f=lambda v,ee:np.sign(v)[None]*np.abs(v)[None]**(2/ee[:,None]); X=f(cs,e)*a[:,None]; Y=f(sn,e)*b[:,None]; P=C[:,None]+S[:,None]*X[...,None]+B[:,None]*Y[...,None]
    dv=P[:,np.r_[1:M+1,1]]-P[:,np.r_[M-1,0:M]]; du=np.gradient(P,axis=0); N=np.cross(dv,du); r=P-C[:,None]; N=nz(N); N*=np.sign((N*r).sum(-1,keepdims=True)+1e-15)
    fim=np.linalg.norm(N,axis=-1)<.5; N[fim]=np.broadcast_to(T[:,None],N.shape)[fim]
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; pe=np.linalg.norm(np.diff(P,axis=1),axis=2); v=np.concatenate([np.zeros((n,1)),np.cumsum(pe,1)],1); v=v-v[:,-1:]/2; U=np.stack([np.broadcast_to(u[:,None],(n,M+1)),v],-1); m=M+1
    cv=np.abs(cs*sn)[None]*2*(e[:,None]>2.6); K=cv**3 if quina is None else quina; pc.poe(P.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),[(i*m+k,i*m+k+1,(i+1)*m+k+1,(i+1)*m+k) for i in range(n-1) for k in range(M)],tipo,QA=np.stack([U[...,1],U[...,0]],-1).reshape(-1,2),quina=np.broadcast_to(K,(n,m)).ravel(),mao=mao(P.reshape(-1,3)) if callable(mao) else mao,dens=dens); return pc
def curva(pts,n):      # spline lisa pelos pontos, passo igual
    from scipy.interpolate import CubicSpline; pts=A(pts,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; q=CubicSpline(s,pts)(np.linspace(0,s[-1],600)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; return np.stack([np.interp(np.linspace(0,s[-1],n),s,q[:,k]) for k in range(q.shape[1])],1)
def canto(pts,raios,passo=.004,k=10):      # linha com dobra redonda de raio certo
    P=A(pts,float); O=[P[0]]
    for i in range(1,len(P)-1): a=nz(P[i-1]-P[i]); b=nz(P[i+1]-P[i]); h=math.acos(np.clip(a.dot(b),-1,1))/2; r=raios[i-1]; d=r/math.tan(h); ce=P[i]+nz(a+b)*r/math.sin(h); p0=P[i]+a*d; p1=P[i]+b*d; u=p0-ce; w=p1-ce; g=math.acos(np.clip(nz(u).dot(nz(w)),-1,1)); O+=[ce+(u*math.sin(g*(1-t))+w*math.sin(g*t))/math.sin(g) for t in np.linspace(0,1,k)]
    O.append(P[-1]); R=[O[0]]
    for q in O[1:]: L=np.linalg.norm(q-R[-1]); m=max(1,int(round(L/passo))); a=R[-1]; R+=[a+(q-a)*j/m for j in range(1,m+1)] if L>1e-7 else []
    return A(R)
def redonda(C,a,b,r,k=7,fim=True):      # fecha a ponta em arco de raio r
    C=A(C,float); T=nz(C[-1]-C[-2]); t=np.linspace(0,math.pi/2,k+1)[1:]; s=np.r_[np.ones(len(C)),1-(1-np.cos(t))*r/min(a[-1],b[-1])]; C2=np.r_[C-T*0,[C[-1]+T*r*math.sin(q) for q in t]]; a=np.r_[a,np.full(k,a[-1])]-(1-s)*min(a[-1],b[-1]); b=np.r_[b,np.full(k,b[-1])]-(1-s)*min(a[-1],b[-1])*(1 if len(b) else 1); C3=np.r_[C2,[C2[-1]]]; return np.r_[C2,[C2[-1]+T*1e-6]],np.r_[a,1e-6],np.maximum(np.r_[b,1e-6],1e-6)
def empacota(ilhas,res,marg=5):      # retângulos no quadrado, maior escala possível; devolve px por metro e a posição
    R=[]
    for i in ilhas: lo,hi=i['UV'].min(0),i['UV'].max(0); R.append(((hi-lo)*i['dens'],lo))
    def tenta(e):
        liv=[(0,0,res,res)]; pos={}
        for j in sorted(range(len(R)),key=lambda j:-max(R[j][0])*1e3-min(R[j][0])):
            w,h=[int(math.ceil(v*e))+2*marg for v in R[j][0]]; best=None
            for (x,y,W,H) in liv:
                for g,(a,b) in enumerate(((w,h),(h,w))):
                    if a<=W and b<=H: k=(min(W-a,H-b),max(W-a,H-b)); best=min(best,(k,x,y,a,b,g)) if best else (k,x,y,a,b,g)
            if not best: return None
            _,x,y,a,b,g=best; pos[j]=(x,y,g,w,h); N=[]
            for (X,Y,W,H) in liv:
                if x>=X+W or x+a<=X or y>=Y+H or y+b<=Y: N.append((X,Y,W,H)); continue
                if x>X: N.append((X,Y,x-X,H))
                if x+a<X+W: N.append((x+a,Y,X+W-x-a,H))
                if y>Y: N.append((X,Y,W,y-Y))
                if y+b<Y+H: N.append((X,y+b,W,Y+H-y-b))
            N=list(set(N)); liv=[r for r in N if not any(o!=r and o[0]<=r[0] and o[1]<=r[1] and o[0]+o[2]>=r[0]+r[2] and o[1]+o[3]>=r[1]+r[3] for o in N)]
        return pos
    lo,hi=100.,60000.
    for _ in range(22): m=(lo+hi)/2; lo,hi=(m,hi) if tenta(m) else (lo,m)
    pos=tenta(lo)
    for j,i in enumerate(ilhas):
        x,y,g,w,h=pos[j]; q=(i['UV']-R[j][1])*i['dens']*lo+marg; q=np.stack([h-q[:,1],q[:,0]],1) if g else q; i['T']=(q+[x,y])/res; i['ppm']=lo*i['dens']      # v para cima
    return lo
def pinta_mapa(ilhas,res):      # por texel: P, N, UV m, QA, K, ilha
    M={k:np.zeros((res,res,d),np.float32) for k,d in(('P',3),('N',3),('UV',2),('QA',2),('K',3))}; I=np.full((res,res),-1,np.int16)
    for j,i in enumerate(ilhas):
        V=np.concatenate([i['P'],i['N'],i['UV'],i['QA'],i['K']],1); px=np.stack([i['T'][:,0]*res-.5,(1-i['T'][:,1])*res-.5],1)
        for f in i['F']:
            for t in range(1,len(f)-1):
                a,b,c=(f[0],f[t],f[t+1]); A_,B_,C_=px[a],px[b],px[c]; x0,x1=int(max(0,math.floor(min(A_[0],B_[0],C_[0])))),int(min(res-1,math.ceil(max(A_[0],B_[0],C_[0])))); y0,y1=int(max(0,math.floor(min(A_[1],B_[1],C_[1])))),int(min(res-1,math.ceil(max(A_[1],B_[1],C_[1])))); D=(B_[1]-C_[1])*(A_[0]-C_[0])+(C_[0]-B_[0])*(A_[1]-C_[1])
                if abs(D)<1e-9: continue
                X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); u=((B_[1]-C_[1])*(X-C_[0])+(C_[0]-B_[0])*(Y-C_[1]))/D; v=((C_[1]-A_[1])*(X-C_[0])+(A_[0]-C_[0])*(Y-C_[1]))/D; w=1-u-v; m=(u>-.002)&(v>-.002)&(w>-.002)
                if not m.any(): continue
                Y,X,u,v,w=Y[m],X[m],u[m],v[m],w[m]; q=u[:,None]*V[a]+v[:,None]*V[b]+w[:,None]*V[c]; I[Y,X]=j; o=0
                for k,d in(('P',3),('N',3),('UV',2),('QA',2),('K',3)): M[k][Y,X]=q[:,o:o+d]; o+=d
    M['N']=nz(M['N']).astype(np.float32); return M,I
