"""A pele da foto: subdivide, pinta, dobra e amassa a polpa na peça."""
from pega import *
TOM=dict(ele=((.52,.30,.20),(.60,.34,.245)),ela=((.42,.225,.135),(.55,.31,.215)))
def fina(M):
    if hasattr(M,'fi'): return M.fi
    F,A=M.F,np.concatenate([M.V,M.W],1)
    for _ in range(2): F,A=catmull(F,A)
    V,W=A[:,:3],A[:,3:]; W=W/W.sum(1)[:,None]; n=np.zeros_like(V); P=V[F]; fn=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1])
    for a in range(4): np.add.at(n,F[:,a],fn)
    n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    if (n*M.n[np.zeros(len(V),int)]).sum()is None: pass
    from scipy.spatial import cKDTree; j=cKDTree(M.V).query(V)[1]
    if (n*M.n[j]).sum()<0: n=-n
    k=M.k; ix=M.ix; un_=np.zeros(len(V)); ru=np.zeros(len(V)); verm=np.zeros(len(V)); rng=np.random.default_rng(4)
    for d in('thumb',)+DD:
        for kk in(1,2,3):
            i=ix[f'{d}_0{kk}']; a=M.J[i]; c=M.tip[d] if kk==3 else M.J[ix[f'{d}_0{kk+1}']]; b=un(c-a); L=np.linalg.norm(c-a); pol=un(np.cross(M.e[i],b)); lat=np.cross(b,pol); X=V-a; u=X@b; w=W[:,i]; dor=np.clip(-(n@pol)*1.6,0,1); pal=np.clip((n@pol)*1.6,0,1); lt=X@lat
            if kk==3:
                r=[c_[3] for c_ in M.cap if c_[0]==i][0]; nl=.0125*k*(1.15 if d=='thumb' else .85 if d=='pinky' else 1); nw=r*(.80 if d!='thumb' else .86); u0=L+.003*k-nl*.5; q=(abs((u-u0)/(nl*.56))**3.2+abs(lt/nw)**3.2); un_=np.maximum(un_,(q<1)*(n@pol<-.25)*(w>.6)); s=(q>=1)*(q<1.9)*(n@pol<-.2)*(w>.6); ru-=.35*s*np.exp(-((q-1.15)/.3)**2)
            viz=w+W[:,i-1]; o=(viz>.8)
            am=dict(thumb=(0,.6,1),).get(d,(0.,1,.7))[kk-1]
            if am: 
                on=.0016*np.sin(lt*900+kk)+.0006*np.sin(lt*2600); z=u+on; g=np.exp(-(u/(.0062*k))**2); ru-=o*dor*am*g*(.5+.5*np.cos(z*2*np.pi/.0021))**2*.9
                for off in(-.0012,.0011): ru-=o*pal*am*np.exp(-((u+off+on*.5)/.00055)**2)*.9
                verm+=o*dor*g*.55
            if kk==3: verm+=w*np.clip((u-L*.45)/(L*.5),0,1)*.45
            if kk==1 and d!='thumb':
                verm+=o*dor*np.exp(-(X**2).sum(1)/(.011*k)**2)*.7; z=u-(.021 if d!='pinky' else .017)*k; 
                ru-=pal*sm(.45,.8,W[:,i])*np.exp(-((z+.0003*np.sin(lt*700))/.0007)**2)*.6
    # linhas da palma
    x,y=V[:,0]/k,V[:,2]/k; pl=np.clip(n[:,1]*1.8,0,1)*(W[:,ix['lowerarm']]<.5)*(W[:,[ix[d+'_01'] for d in DD]].sum(1)<.6)
    for f in(lambda x,y:x-(.082-.010*np.clip((y+.035)/.05,0,1.4)**2+.012*np.clip((y-.0)/.03,0,1)),lambda x,y:x-(.070-.35*np.clip(y+.01,-1,.0)+.10*y),lambda x,y:np.hypot(x-.030,(y-.040)*1.0)-.040):
        ru-=pl*np.exp(-(f(x,y)/.0009)**2)*.5
    for q in(.0,.0055): ru-=np.exp(-((V[:,0]/k-q+.0007*np.sin(V[:,2]*170))/.0008)**2)*np.clip(n[:,1]*1.8,0,1)*.28
    palma=np.clip(n[:,1]*.9+.35,0,1)*(W[:,ix['lowerarm']]<.6); 
    for d in('thumb',)+DD:
        for kk in(1,2,3): i=ix[f'{d}_0{kk}']; a=M.J[i]; c=M.tip[d] if kk==3 else M.J[ix[f'{d}_0{kk+1}']]; pol=un(np.cross(M.e[i],un(c-a))); s=W[:,i]>.5; palma[s]=np.clip((n@pol)[s]*.9+.35,0,1)
    t0,t1=[np.array(c) for c in TOM[M.q]]; cor=t0*(1-palma[:,None])+t1*palma[:,None]; v=np.clip(verm,0,1)[:,None]*(.55 if M.q=='ele' else .4); cor=cor*(1-v)+cor*np.array([1.06,.72,.66])*v
    f=lambda e,s:np.sin(V[:,0]*e+s)*np.sin(V[:,1]*e*1.1+2*s)*np.sin(V[:,2]*e*.93+3*s); m_=f(170,1)*.05+f(410,2)*.035+f(900,3)*.02; cor=cor*(1+m_[:,None]*np.array([.6,1,1])); cor*=(1+np.clip(ru,-1,0)*.16)[:,None]
    un_=un_[:,None]; cu=t1*np.array([1.12,1.12,1.10]); cor=cor*(1-un_)+cu*un_; M.fi=dict(V=V,W=W,F=F,n=n,cor=np.clip(cor,0,1),mascara=np.concatenate([un_,un_*0,palma[:,None]],1),ruga=ru); return M.fi
def amassa(V,F,mV,mF,folga=.00006):
    lo,hi=V.min(0)-.01,V.max(0)+.01; d,_,cp=igl.signed_distance(V.astype(float),np.asarray(mV,float),np.asarray(mF,np.int64),sign_type=igl.SIGNED_DISTANCE_TYPE_FAST_WINDING_NUMBER)[:3]; d=np.asarray(d);cp=np.asarray(cp); s=d<folga; U=V.copy(); L_=np.linalg.norm(cp-V,axis=1); g=(cp-V)/np.maximum(L_,1e-9)[:,None]*np.where(d<0,1,-1)[:,None]; g[L_<2e-5]=0; U[s]=cp[s]+g[s]*folga; return U,d
def salva(f,M,x,c,info,malha,espelho=False,mostra=True):
    fi=fina(M); P,R,O,p,El,fal=posa(M,x,c,fi['V'],fi['W']); U,d=amassa(P,fi['F'],*malha); np.savez(f,maos=1,V0=U,F0=fi['F'],cor0=fi['cor'],mascara0=fi['mascara'],repouso0=fi['V'],ruga0=fi['ruga'],info=json.dumps(info)); return P,d,p
import json
