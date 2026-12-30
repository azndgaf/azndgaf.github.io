import numpy as np,cv2
rng=np.random.default_rng(7)
TINTA='#1d1a1c'
def curva(p,fecha=False,n=14):
    """Catmull-Rom centripeta; ponto com 3o valor =canto"""
    P=[(q[0],q[1]) for q in p];cant=[len(q)>2 and q[2] for q in p];m=len(P);P=np.array(P,float)
    if m<3 and not fecha:return P
    out=[];r=range(m if fecha else m-1)
    for i in r:
        a,b=P[i],P[(i+1)%m]
        z=P[(i-1)%m] if (fecha or i>0) else 2*a-b
        c=P[(i+2)%m] if (fecha or i+2<m) else 2*b-a
        if cant[i]:z=2*a-b
        if cant[(i+1)%m]:c=2*b-a
        d1=max(np.hypot(*(a-z)),1e-3)**.5;d2=max(np.hypot(*(b-a)),1e-3)**.5;d3=max(np.hypot(*(c-b)),1e-3)**.5
        m1=(a-z)/d1-(b-z)/(d1+d2)+(b-a)/d2;m2=(b-a)/d2-(c-a)/(d2+d3)+(c-b)/d3
        m1*=d2;m2*=d2
        t=np.linspace(0,1,n,endpoint=False)[:,None]
        out.append((2*t**3-3*t**2+1)*a+(t**3-2*t**2+t)*m1+(-2*t**3+3*t**2)*b+(t**3-t**2)*m2)
    o=np.concatenate(out)
    return o if fecha else np.vstack([o,P[-1]])
def dd(p,z=True):return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+('Z' if z else '')
def fita(c,w0,w1=None,perfil='dobra'):
    """traco de largura variavel -> poligono"""
    c=np.asarray(c,float);n=len(c)
    if n<2:return c
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];t=s/max(s[-1],1e-6)
    if perfil=='dobra':w=w0*(np.clip(t/.12,0,1)**.7)*(1-t)**.75
    elif perfil=='meio':w=w0*np.sin(np.pi*t)**.6
    elif perfil=='mecha':w=w0*(.55+.45*np.sin(np.pi*np.clip(t*1.1,0,1)))*np.clip((1-t)/.35,0,1)**.8
    else:w=np.full(n,w0)
    g=np.gradient(c,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9;nn=np.c_[-g[:,1],g[:,0]]
    return np.vstack([c+nn*w[:,None]/2,(c-nn*w[:,None]/2)[::-1]])
class Folha:
    def __init__(s,W=1200,H=2150):s.W,s.H=W,H;s.o=[];s.defs=[];s.sil=[];s.k=0;s.clip=None
    def add(s,x):s.o.append(x)
    def poly(s,p,cor,op=1,extra=''):s.add(f'<path d="{dd(p)}" fill="{cor}"'+(f' opacity="{op}"' if op<1 else '')+f' {extra}/>')
    def contorno(s,c,w=4.2,cor=TINTA,fecha=True):
        """tinta com pressao: grossa embaixo e do lado da sombra (direita)"""
        c=np.asarray(c,float)
        if fecha:c=np.vstack([c,c[:2]])
        g=np.gradient(c,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9;nn=np.c_[-g[:,1],g[:,0]]
        # orientacao
        A=np.sum(c[:-1,0]*c[1:,1]-c[1:,0]*c[:-1,1]);fora=nn*(-1 if A>0 else 1)
        w=w*(.72+.5*np.clip(fora@np.array([.6,.8]),-.4,1))
        s1=np.cumsum(np.r_[0,np.hypot(*np.diff(c,axis=0).T)]);w=w*(1+.16*np.sin(s1/47)+.1*np.sin(s1/19+1))
        s.poly(np.vstack([c+nn*w[:,None]/2,(c-nn*w[:,None]/2)[::-1]]),cor)
    def linha(s,p,w=2.6,cor=TINTA,op=1,perfil='meio',cru=False):
        s.poly(fita(p if cru else curva(p),w,perfil=perfil),cor,op)
    def abre(s,nome,p,cor,sombra,luz=None,desl=(-16,-7),borrao=5,w=4.2,sil=True,bruto=False,contorna=True):
        """peca: preenche, nucleo de sombra do lado direito/baixo, fio de luz. deixa o recorte aberto ate fecha()"""
        c=np.asarray(p,float) if bruto else curva(p,True);s.k+=1;id=f'c{s.k}'
        s.defs.append(f'<clipPath id="{id}"><path d="{dd(c)}"/></clipPath>')
        if sil:s.sil.append(c)
        s.add(f'<g id="{nome}"><g clip-path="url(#{id})">')
        s.poly(c,sombra)
        s.add(f'<path d="{dd(c)}" fill="{cor}" transform="translate({desl[0]} {desl[1]})" filter="url(#b{borrao})"/>')
        s.pilha=getattr(s,'pilha',[])+[(c,w,contorna)]
    def fecha(s):
        c,w,t=s.pilha.pop();s.add('</g>')
        if t:s.contorno(c,w)
        s.add('</g>')
    def mancha(s,p,cor,op=.5,b=3):
        s.add(f'<path d="{dd(curva(p,True))}" fill="{cor}" opacity="{op}" filter="url(#b{b})"/>')
    def dobra(s,p,w=9,esc='#000',cla='#fff',lado=1,oe=.45,oc=.35,tinta=True,lt=2.6):
        """dobra com volume: fita de sombra + risco de tinta + crista de luz ao lado"""
        c=curva(p)
        s.add(f'<path d="{dd(fita(c,w*2.4))}" fill="{esc}" opacity="{oe}" filter="url(#b3)"/>')
        g=np.gradient(c,axis=0);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9;nn=np.c_[-g[:,1],g[:,0]]*lado
        s.add(f'<path d="{dd(fita(c+nn*w*1.25,w*1.3,perfil="meio"))}" fill="{cla}" opacity="{oc}" filter="url(#b2)"/>')
        if tinta:s.poly(fita(c[:max(3,int(len(c)*.8))],lt*1.5),TINTA,.9)
    def ponto(s,p,cor='#fff',op=.8,w=1.6,tr='5 3.4',cru=False):
        s.add(f'<path d="{dd(p if cru else curva(p),False)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-dasharray="{tr}" opacity="{op}"/>')
    def svg(s,fundo=None,corpo=None):
        d=''.join(s.defs)+''.join(f'<filter id="b{b}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{b}"/></filter>' for b in range(1,15))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}"><defs>{d}</defs>'+(fundo or '')+''.join(corpo or s.o)+'</svg>'
def contornos(m,eps=.6,minA=30):
    cs,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    r=[]
    for c in cs:
        if cv2.contourArea(c)<minA:continue
        q=c[:,0].astype(float);k=5
        if len(q)>20:
            w=np.vstack([q[-k:],q,q[:k]]);q=np.stack([np.convolve(w[:,i],np.ones(2*k+1)/(2*k+1),'valid') for i in(0,1)],1)
        q=cv2.approxPolyDP(q.astype(np.float32)[:,None],eps,True)[:,0]
        if len(q)>2:r.append(q)
    return r
