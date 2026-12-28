# acessorios.py: barra de luz de LED (giroflex) e luminoso de táxi. Origem = centro do pé, no teto. Eixos do ateliê: x frente, y esquerda, z cima
import sys,json,os,numpy as np; from pecas import *; import pecas; from casca import Malha; from shapely.geometry import Polygon; import glb
B0=np.eye(3)
def rr(w,h,r,n=2): return Polygon([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]).buffer(-r).buffer(r,quad_segs=8)
def bloco(M,pol,z0,z1,mat,bis=.004,topo=True):
    """prisma em pé com quina quebrada"""
    q=densa(np.array(pol.exterior.coords)[:-1],.012); n=len(q); c=q.mean(0); lv=[(z0,0),(z0+.0008,-.0),(z1-bis,0),(z1-bis*.35,bis*.65),(z1,bis)]; P=[]; 
    from shapely.geometry import Polygon as Pg
    d=np.roll(q,-1,0)-np.roll(q,1,0); d/=np.linalg.norm(d,axis=1,keepdims=True); nn=np.c_[d[:,1],-d[:,0]]; nn*=np.sign((nn*(q-c)).sum(1)).mean() or 1
    for z,r in lv: P.append(np.c_[q-nn*r,np.full(n,z)])
    V=np.vstack(P); F=grade(len(lv),n); N=np.vstack([np.c_[nn,np.full(n,s)] for s in (0,0,.05,.6,1.)]); N/=np.linalg.norm(N,axis=1,keepdims=True); poe_ori(M,V,N,F,mat)
    if topo:
        import triangle as tr; e=q-nn*bis; T=tr.triangulate(dict(vertices=e,segments=np.stack([np.arange(n),(np.arange(n)+1)%n],-1)),'pq20a.0012'); v=T['vertices']; poe_ori(M,np.c_[v,np.full(len(v),z1)],np.tile([0,0,1.],(len(v),1)),T['triangles'],mat)
def giroflex(L=1.12,P=.285):
    M=Malha(); M.peca='base'
    cor=lambda a,b:Polygon([(-P/2+a,-L/2+b),(P/2-a,-L/2+b),(P/2-a,L/2-b),(-P/2+a,L/2-b)]).buffer(-.045).buffer(.045,quad_segs=10)
    bloco(M,cor(0,0),.022,.040,'plastico',.003); bloco(M,cor(.012,.012),.040,.046,'preto_liso',.001,False); bloco(M,cor(0,0),.082,.094,'plastico',.007); bloco(M,cor(.030,.10),.094,.099,'preto_liso',.003)
    # módulos: cada um é um bloco de lente com três LEDs e refletor atrás
    n=9; w=(L-.10)/n
    for lado in (1,-1):
        for k in range(n):
            y=-(L-.10)/2+w*(k+.5); cor_='branco' if (lado>0 and k in (0,n-1)) else ('ambar' if lado<0 and k==n//2 else 'vermelho'); x=lado*(P/2-.006); M.peca=f"luz_{cor_}_{'f' if lado>0 else 't'}_{k}"
            B=np.array([[0,lado*1.,0],[0,0,1.],[lado*1.,0,0]]); relevo(M,rr(w-.006,.036,.005),lambda a,b:.004+.0012*np.cos(np.clip(b/.018,-1,1)*np.pi/2),(x,y,.064),B,'lente',passo=.012,lado=.010,bisel=.0015)
            for j in (-1,0,1):
                o=(x-lado*.004,y+j*(w-.006)*.30,.064); revolve(M,[[(.0130,0),(.0095,-.005),(.0050,-.009),(.0034,-.010)]],o,(lado,0,0),'refletor',n=14); revolve(M,[[(.0034,-.0095),(.0030,-.0070),(.0016,-.0056),(.0002,-.0052)]],o,(lado,0,0),'led_'+cor_,n=10)
            relevo(M,rr(w-.004,.038,.004),lambda a,b:0*a,(x-lado*.013,y,.064),B,'preto',passo=.03,lado=.002)
    for s in (1,-1):      # pontas: módulo lateral
        M.peca='luz_vermelho_l_'+('e' if s>0 else 'd'); B=np.array([[-s*1.,0,0],[0,0,1.],[0,s*1.,0]]); o=(0,s*(L/2-.006),.064); relevo(M,rr(P-.11,.036,.006),lambda a,b:.004+0*a,o,B,'lente',passo=.014,lado=.010,bisel=.0015); relevo(M,rr(P-.108,.038,.005),lambda a,b:0*a,(0,s*(L/2-.019),.064),B,'preto',passo=.03,lado=.002)
        for j in (-1.5,-.5,.5,1.5): q=(j*.040,s*(L/2-.010),.064); revolve(M,[[(.0130,0),(.0095,-.005),(.0050,-.009),(.0034,-.010)]],q,(0,s,0),'refletor',n=14); revolve(M,[[(.0034,-.0095),(.0030,-.0070),(.0016,-.0056),(.0002,-.0052)]],q,(0,s,0),'led_vermelho',n=10)
    M.peca='base'
    for s in (1,-1):      # pés e tirantes até a canaleta
        y=s*(L/2-.17); esculpe(M,lambda p,y=y:suave_min(caixa(p,(0,y,.011),(.055,.026,.012),.006),caixa(p,(0,y,.020),(.040,.020,.010),.004),.004),(-.07,y-.04,-.003),(.07,y+.04,.032),.006,'borracha')
        a=np.array([[.0,s*(L/2-.10),.028],[.0,s*(L/2-.03),.020],[.0,s*(L/2+.012),-.012],[.0,s*(L/2+.020),-.034]]); varre(M,a,oval(.013,.0012,10,3),'aco',cima=(1,0,0))
    # antena em aleta e cabo
    M.peca='antena'; esculpe(M,lambda p:np.maximum(capsula(p*[1,2.2,1],np.array([-.22,0,.0])*[1,2.2,1],np.array([-.30,0,.045])*[1,2.2,1],.020),-p[:,2]),(-.36,-.03,0),(-.17,.03,.08),.005,'preto_liso')
    return M
def luminoso(L=.34):
    M=Malha(); M.peca='base'; bloco(M,rr(.115,L+.02,.02),.0,.020,'plastico',.004); M.peca='luminoso'
    f=lambda p:caixa(p,(0,0,.066),np.stack([.044-.16*(p[:,2]-.066)*.55,np.full(len(p),L/2)-.16*(p[:,2]-.066),np.full(len(p),.046)],-1),.012) if False else caixa(p*[1,1,1],(0,0,.066),(.040,L/2,.047),.013)-.10*np.clip(.066-p[:,2],-.05,.05)*.5
    esculpe(M,f,(-.07,-L/2-.03,.012),(.07,L/2+.03,.125),.0065,'acrilico')
    import plaquinha
    for lado in (1,-1):
        M.peca='letra_'+('f' if lado>0 else 't'); pol=plaquinha.contorno('TÁXI',.050,larg=1.15,esp=.012)
        if pol is not None:
            from shapely import affinity; b_=pol.bounds; pol=affinity.translate(pol,-(b_[0]+b_[2])/2,-(b_[1]+b_[3])/2)
            B=np.array([[0,lado*1.,0],[0,0,1.],[lado*1.,0,0]]); relevo(M,pol,lambda a,b:.0006+0*a,(lado*.0405,0,.066),B,'serigrafia',passo=.01,lado=.0008,bisel=.0002,borda=.0004)
    return M
if __name__=='__main__':
    for n,g in (('giroflex',giroflex),('luminoso-taxi',luminoso)):
        M=g(); v,nn,uv,f,m=M.junta(); u=sorted(set(m)); ix={a:i for i,a in enumerate(u)}; np.savez(f'/tmp/{n}.npz',v=v,n=nn,uv=uv,f=f,m=np.array([ix[a] for a in m]),nomes=np.array(u),p=np.array([str(a) for a in M.p])); print(n,len(f),u,v.min(0).round(3),v.max(0).round(3))
        for k,(alvo) in enumerate((14000,1800) if n=='giroflex' else (3000,300)):
            import subprocess; glb.salva(f'/tmp/{n}-c.glb',f'/tmp/{n}.npz'); r=subprocess.run(['node','nivel.mjs',f'/tmp/{n}-c.glb',f'saida/{n}-l{k*2}.glb',str(alvo),str(k*2)],capture_output=True,text=True); print([l for l in r.stdout.splitlines() if 'NIVEL' in l] or r.stderr[-300:])
