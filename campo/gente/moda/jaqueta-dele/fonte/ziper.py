# ziper, puxadores e botao da jaqueta, em malha
import sys,pickle;from acess import *
def faz(q,tipo):
    import jaqueta;from atlas import Atlas;out=[];ele=q=='ele';hi=tipo=='alta'
    def add(peca,mat,V,f,uv=None,n=None,m=None):out.append(dict(peca=peca,mat=mat,x=np.asarray(V,float),f=np.asarray(f),uv=uv,n=n,m=m))
    def botao(A,p,xy,R,mat,peca,alt=.0022):
        P,n,tu,tv=[v[0] for v in A.acha(p,[xy])];V,f=torno(P,tu,tv,n,[(R*.45,.0004),(R*.9,alt*.55),(R,alt*.8),(R*.94,alt),(R*.74,alt*.86),(R*.66,alt*.95),(R*.2,alt*1.1),(0.00001,alt*1.12)] if hi or R>.005 else [(R,.0002),(R*.92,alt),(0.00001,alt*1.15)],24 if hi else(12 if R>.005 else 7));add(peca,mat,V,f)
    # jaqueta
    J=Atlas(q+'_jaqueta',256);kj=jaqueta.ELE if ele else jaqueta.ELA
    if ele:
        for p,sx in(('frente+',1),('frente-',-1)):
            y0,y1=-kj['gf']-.004,-kj['comp']+.006;pas=.0042 if not hi else .0026;ys=np.arange(y1,y0,pas);P,n,tu,tv=J.acha(p,np.c_[np.full(len(ys),.0012*sx),ys]);VV=[];FF=[];o=0
            for i in range(len(ys)):V,f=caixa(P[i]-tu[i]*sx*.0026-n[i]*.0006,tu[i],tv[i],n[i],(.0040,pas*.50,.0021));VV.append(V);FF.append(f+o);o+=8
            add('jaqueta','metal_ziper',np.concatenate(VV),np.concatenate(FF));ys=np.linspace(y1,y0,40 if not hi else 120);P,n,tu,tv=J.acha(p,np.c_[np.full(len(ys),.006*sx),ys]);a=P-n*.0014;b_=P-tu*sx*.0068-n*.0010;V=np.stack([a,b_],1).reshape(-1,3);r=np.arange(len(ys)-1);f=quad(np.stack([2*r,2*r+1,2*r+3,2*r+2],-1));f=np.r_[f,f[:,::-1]] if 0 else f;add('jaqueta','fita_ziper',V,f)
        def puxa(p,xy,dr):
            P,n,tu,tv=[v[0] for v in J.acha(p,[xy])];e=nz(tu*dr[0]+tv*dr[1]);l=np.cross(n,e);pl=lambda C,a,b_,La,Lb,H,ex:(lambda A:torno_forma(C,a,b_,n,[(1,0),(1,H*.7),(.86,H),(.00001,H)],np.sign(np.cos(A))*abs(np.cos(A))**ex*La,np.sign(np.sin(A))*abs(np.sin(A))**ex*Lb))(np.linspace(0,2*np.pi,16 if not hi else 32,endpoint=False));V,f=pl(P+n*.0004,e,l,.0055,.0036,.0034,.7);add('jaqueta','metal_ziper',V,f);z_=np.array([0,0,1.]);z_=nz(z_-(z_@n)*n);V,f=pl(P+n*.0032-z_*.0125,z_,np.cross(n,z_),.0125,.0030,.0014,.55);add('jaqueta','metal_ziper',V,f)
        puxa('frente-',(-.066,-.260),(1,.3));puxa('frente+',(.143,-.436),(.3,-1));puxa('frente-',(-.143,-.436),(.3,-1));puxa('manga+',(.075,-.625),(0,1));puxa('manga-',(-.075,-.625),(0,1));puxa('frente+',(.003,-kj['comp']+.02),(0,1))
        botao(J,'gola',(.016,.024),.0065,'metal_rebite','jaqueta',.0026)
    else:
        for i in range(5):botao(J,'frente+',(.0165,-.118-.076*i),.0082,'metal_rebite','jaqueta',.0032)
        L=kj['coscirct']+kj['coscircf'];botao(J,'cos',(-L+.0165,-.0225),.0082,'metal_rebite','jaqueta',.0032)
        for sx in(1,-1):botao(J,'frente+' if sx>0 else 'frente-',(.121*sx,-.203),.0070,'metal_rebite','jaqueta',.003)
        for sx in(1,-1):botao(J,'punho+' if sx>0 else 'punho-',(sx*(kj['punhol']-.018),-.029),.0078,'metal_rebite','jaqueta',.003)
    return out
if __name__=='__main__':pickle.dump({t:faz('ele',t) for t in('jogo','alta')},open('extras2_ele.pkl','wb'))
