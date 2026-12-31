# Volta 4: ninguém desenha o fio. Gotas saem da ferida, pesam, grudam, seguem o molhado e o relevo do rosto; o que fica para trás é o sangue.
import numpy as np, cv2
from ferida import ruido,gor,corte,U0,V0,W,H,CM,P,XX,YY
def vento(x,y):                     # relevo do rosto, em coordenada da foto: (empurrão de lado, freio 0 a 1)
    f=0.; b=.0
    f+= .30*np.exp(-((y-655)/22)**2)*np.sign(x-458)*np.exp(-((abs(x-458)-16)/10)**2)      # calha do bigode segura
    seam=691+.0022*(x-456)**2*.9
    if abs(y-seam)<3.2 and 392<x<520: b=.93; f+=.35*np.sign(x-458)
    if 695<y<724: f+=np.clip((x-458)/60,-1,1)*.75                                            # beiço de baixo é redondo: escorre para o canto
    if 733<y<745: b=max(b,.55); f+=np.clip((x-458)/60,-1,1)*.5                               # dobra debaixo do beiço
    if y>752: f+=-np.clip((x-462)/70,-1,1)*.45                                                # queixo junta no meio
    if 468<y<530 and 515<x<600: f+=np.clip((x-548)/30,-.6,1)*1.1                              # osso em volta do olho
    if 500<y<617 and abs(x-457)<52:                                                           # lombada do nariz: escolhe um lado, desce pela beirada e contorna a asa
        l=1 if x>457 else -1; f+=2.2*np.clip((457+l*np.interp(y,[530,548,566,585,600,617],[4,14,23,31,43,48])-x)/5,-1,1)
    if 530<y<820 and x>520: f+=-.22-.35*(x>578)
    borda=np.interp(y,[440,560,640,700,760,815],[588,590,584,570,544,500])                       # daqui para fora a cara vira de lado
    if x>borda-6: f-=2.6*min((x-borda+6)/6,1.6)
    return f,b
def corre(fonte,vol,sem,larg=1.,limite=9e9,espalha=1.,suor=0.,boca=1.,prende=.45):
    """fonte: lista (x,y,peso,dx). vol: gotas. Devolve espessura (mm) e hora 0..1 em meia resolução da folha"""
    r=np.random.default_rng(sem); s=2; h,w=H//s,W//s; e=np.zeros((h,w),'f4'); t=np.ones((h,w),'f4'); molh=np.zeros((h,w),'f4'); C=CM/s
    R=cv2.GaussianBlur(r.random((h,w)).astype('f4'),(0,0),5); R=(R-R.mean())/R.std(); R2=cv2.GaussianBlur(r.random((h,w)).astype('f4'),(0,0),16); R2=(R2-R2.mean())/R2.std(); gx=cv2.Sobel(R2,5,1,0,ksize=5); gx/=gx.std(); fim=[]
    ps=np.array([q[2] for q in fonte],float); ps/=ps.sum(); yy,xx=np.mgrid[0:h,0:w]
    for n in range(vol):
        T=n/vol; x,y,_,dx=fonte[r.choice(len(fonte),p=ps)]; x+=r.normal(0,.7+dx); y+=r.normal(0,.5); m=r.lognormal(0,.45)*(1.25 if T<.5 else .9); vx=0.; vy=.6; caiu=False
        for k in range(900):
            u=P(x,y)/s; i,j=int(u[1]),int(u[0])
            if not(8<i<h-9 and 8<j<w-9) or y>limite: break
            f,b=vento(x,y); q=6; mL=molh[i+3:i+9,j-q:j].sum(); mR=molh[i+3:i+9,j+1:j+q+1].sum(); a=(mR-mL)/(mR+mL+.8)*(1-np.exp(-(mL+mR)))
            seco=np.exp(-molh[i:i+4,j-1:j+2].mean()*9); atr=(.36+.17*R[i,j])*seco
            g=np.clip(m**.6-atr,0,2.2)*(1-b)
            if g<=.02 and b<.5:
                m+=.0; fim.append((x,y,m,T)); 
                break
            if b>.9 and not caiu:                                                                # chegou no risco da boca: enche para os lados antes de descer
                caiu=True; q_=r.normal(0,8.5)*boca; st=np.sign(q_) or 1
                for z in np.arange(0,abs(q_),.45):
                    X=x+st*z; Y=690.2+.0026*(X-456)**2; uu=P(X,Y)/s; ii,jj=int(uu[1]),int(uu[0]); dd=6
                    if 392<X<521: D=((xx[ii-dd:ii+dd,jj-dd:jj+dd]-uu[0])**2+((yy[ii-dd:ii+dd,jj-dd:jj+dd]-uu[1])*1.25)**2)/(1.5+1.5*r.random())**2; e[ii-dd:ii+dd,jj-dd:jj+dd]+=np.clip(1-D,0,1)*.017*(1-z/(abs(q_)+4)); t[ii-dd:ii+dd,jj-dd:jj+dd]=np.where((D<1)&(t[ii-dd:ii+dd,jj-dd:jj+dd]>T+.05),T+.05,t[ii-dd:ii+dd,jj-dd:jj+dd])
                x+=q_*r.uniform(.1,.75); y=693.5; m*=.62
                if r.random()<prende: break
            vx=.72*vx+.28*(f*.8+gx[i,j]*(.55*seco+.10)+a*.9+r.normal(0,.42)); vy=.6*vy+.4*g; px,py=x,y; x+=vx*min(vy+.3*(b>.5),.9)*.8*espalha; y+=max(vy,.05)*1.0
            ra=max((.62+.55*m**.5)*larg*(1+.20*R2[i,j]+(.55*np.exp(-((y-664)/11)**2) if abs(x-458)<45 else 0))*C/10,1.1); d=int(ra)+3; sl=(slice(i-d,i+d+1),slice(j-d,j+d+1))
            if e[sl].shape!=(2*d+1,2*d+1): break
            D=((xx[sl]-u[0])**2+(yy[sl]-u[1])**2)/ra**2; bb=np.clip(1-D,0,1); dep=.020*m**.5*(1+2.2*(b>.5)); e[sl]+=bb*dep; molh[sl]=np.minimum(molh[sl]+bb*.35,1); t[sl]=np.where((bb>0)&(t[sl]>T+k/2600),T+k/2600,t[sl]); m-=.0035*(1-.6*molh[i,j]) if b<.5 else .012
            if m<.12: break
    for x,y,m,T in fim[-60:]:                                                                # gota parada na ponta
        pass
    e=.34*(1-np.exp(-e/.30)); mol=cv2.GaussianBlur((e>.03).astype('f4'),(0,0),5.); e=np.maximum(cv2.GaussianBlur(e,(0,0),1.0),mol*.030*np.clip(.55+.75*R2+.35*R,0,1.6)*suor); e[e<.006]=0; m_=(t<1).astype('f4'); nn=cv2.GaussianBlur(m_,(0,0),6)+1e-6; t=np.where(m_>0,t,np.where(nn>.005,cv2.GaussianBlur(np.where(m_>0,t,0),(0,0),6)/nn,1))
    return cv2.resize(e,(W,H),interpolation=cv2.INTER_CUBIC).clip(0),np.minimum(cv2.resize(t,(W,H),interpolation=cv2.INTER_LINEAR),1)
def esfrega(x0,y0,x1,y1,larg,sem,forca=.07,falha=.5):   # costas da mão arrastando: risco na direção do gesto, começa cheio e acaba falhado
    a,b=P(x0,y0),P(x1,y1); d=b-a; L=np.linalg.norm(d); d/=L; u=((XX-a[0])*d[0]+(YY-a[1])*d[1])/L; v=(-(XX-a[0])*d[1]+(YY-a[1])*d[0]); v=v+L*.10*(u-.5)**2*4-L*.05; w=larg*CM/10
    r=np.random.default_rng(sem); n=600; f=cv2.GaussianBlur(r.standard_normal((n,1)).astype('f4'),(1,0),0,sigmaY=3.); f=f/f.std(); f2=cv2.GaussianBlur(r.standard_normal((n,40)).astype('f4'),(0,0),sigmaX=5,sigmaY=4.5); f2/=f2.std()
    mx=np.clip((v/w+1)*.5*(n-1),0,n-1).astype('f4'); mu=np.clip(u*39,0,39).astype('f4'); fi=cv2.remap(f2,mu,mx,1)+.5*cv2.remap(f,np.zeros_like(mx),mx,1); bord=np.clip((1-np.abs(v)/w)*3+.4*ruido(30,sem+3,3),0,1)*np.clip((u+.02)*14,0,1)*np.clip((1-u)*2.6,0,1)
    return forca*bord*np.clip(1.15-u*.9+fi*falha,0,1.7)*np.clip(1+.35*ruido(7,sem+5,2),.2,2)
def pingos(cx,cy,sx,sy,n,sem,lo=.35,hi=1.3):
    r=np.random.default_rng(sem); e=np.zeros((H,W),'f4')
    for _ in range(n):
        c=P(cx+r.normal(0,sx),cy+r.normal(0,sy)); a=np.clip(r.lognormal(-.45,.45),lo,hi)*CM/20; q=int(a*2)+3; i,j=int(c[1]),int(c[0])
        if not(q<i<H-q-1 and q<j<W-q-1): continue
        sl=(slice(i-q,i+q),slice(j-q,j+q)); D=np.hypot(XX[sl]-c[0]+r.normal(0,.5),(YY[sl]-c[1])*r.uniform(.7,1))/a; e[sl]=np.maximum(e[sl],np.clip(1-D**3,0,1)*.22)
    return e
