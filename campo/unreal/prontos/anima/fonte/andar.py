"""O andar e a corridinha dos dois, feitos em conta: pé preso no chão por calcanhar, sola e ponta; o resto obedece ao pé."""
from poses import *
FPS=60
JEITO={
 ('ele','andar'):dict(T=68,passo=.735,larg=.105,abre=8,lado=.021,gira=6,cai=4.0,tomba=3,peito_y=7.5,peito_r=3.4,peito_x=3,braco=21,braco_x=-3,asym=.72,cot=(15,20),afasta=7,bate=-19,cabeca=(0,1.5,0),ombro=(1.5,3),alto=.0,atraso=.05,**{'p45':9.6,'p72':15.9,'sai':70,'dz':-.009,'sobe':.0164,'b45':23.7,'apoio':.588}),
 ('ela','andar'):dict(T=62,passo=.655,larg=.048,abre=5,lado=.027,gira=8,cai=6.0,tomba=4,peito_y=7,peito_r=2.6,peito_x=-1,braco=24,braco_x=-5,asym=1.,cot=(20,22),afasta=9,bate=-21,cabeca=(0,-1,0),ombro=(0,0),alto=.0,atraso=.06,**{'p45':8.1,'p72':15.2,'sai':70,'dz':.024,'sobe':.0102,'b45':21.9,'apoio':.585}),
 ('ele','corridinha'):dict(T=45,passo=1.02,apoio=.36,larg=.075,abre=5,sobe=.028,lado=.012,gira=8,cai=4,tomba=9,peito_y=10,peito_r=3,peito_x=9,braco=30,braco_x=-10,asym=.9,cot=(78,22),afasta=10,bate=-4,sai=62,cabeca=(0,3,0),ombro=(3,4),alto=.20,atraso=.02,corre=1),
 ('ela','corridinha'):dict(T=43,passo=.93,apoio=.36,larg=.045,abre=3,sobe=.029,lado=.014,gira=10,cai=6,tomba=8,peito_y=13,peito_r=3.5,peito_x=6,braco=27,braco_x=-8,asym=1.,cot=(88,16),afasta=13,bate=-6,sai=64,cabeca=(0,0,0),ombro=(1,3),alto=.23,atraso=.02,corre=1)}
sen=lambda f:np.sin(2*np.pi*f); co=lambda f:np.cos(2*np.pi*f)
def herm(p0,p1,m0,m1,u): u2,u3=u*u,u*u*u; return (2*u3-3*u2+1)*p0+(u3-2*u2+u)*m0+(-2*u3+3*u2)*p1+(u3-u2)*m1
def suave(xs,ys,x): from scipy.interpolate import PchipInterpolator as P; return float(P(xs,ys)(x))
MAO_SOLTA=dict(ele=pose((26,30,36,42),(38,44,50,54),(22,26,30,32),abre=(1,0,-1,-2),pol=(-.10,-.08,.10),p2=(16,22)),ela=pose((22,28,36,44),(34,40,48,54),(20,24,28,30),abre=(2,0,-1,-2),pol=(-.10,-.08,.10),p2=(14,20)))
MAO_CORRE=dict(ele=pose((44,50,54,58),(62,68,72,72),(34,38,40,40),abre=(0,0,0,0),pol=(-.22,-.15,.10),p2=(24,34)),ela=pose((38,44,50,54),(54,60,64,66),(30,34,36,36),abre=(0,0,0,0),pol=(-.20,-.15,.10),p2=(20,30)))
def dedos_de(C,x,s):
    M=C.M; c=dict(R0=np.eye(3,dtype=np.float32),ombro=np.zeros(3,np.float32),bra=C.bra); Rs=np.asarray(cinem(M,jn.asarray(x*np.r_[np.zeros(6),np.ones(NX-6)],jn.float32)+jn.asarray([.2,-.3,.1]+[0]*(NX-3),jn.float32),c['R0'],c['ombro'],c['bra'])[0]); m=ESP if s=='l' else np.eye(3); Rm=[m@R@C.B@m for R in Rs]; return {o:Rm[0].T@Rm[i] for i,o in enumerate(C.O[:-1])}
class Passo:
    def __init__(s,C,j):
        s.C=C;s.j=j;ix=C.ix;J=C.J; s.N=j['T']; s.L=2*j['passo']; s.pe={}
        for d in 'lr':
            k=1 if d=='l' else -1; yaw=np.radians(j['abre'])*k; pb=J[ix['ball_'+d]]-J[ix['foot_'+d]]; y0=np.arctan2(pb[0],pb[2]); R=RY(yaw-y0); v=C.V[(C.W[:,[ix['foot_'+d],ix['ball_'+d]]].sum(1)>.7)]-J[ix['foot_'+d]]; v=v@R.T; fr=np.array([np.sin(yaw),0,np.cos(yaw)]); hy=J[ix['foot_'+d]][1]; b=R@pb; s.pe[d]=dict(yaw=yaw,fr=fr,h=hy,calcanhar=fr*((v@fr).min()+.012)+np.array([0,-hy,0]),bola=b.copy(),ponta=fr*(v@fr).max()+np.array([0,-hy,0]),k=k,v=v)
        s.pit=(lambda q:q)
    def tornozelo(s,d,f):
        """f: fase deste pé, 0 = encosta o calcanhar. devolve tornozelo no mundo (zero = encosto), inclinação do pé e dos dedos"""
        j=s.j;q=s.pe[d];ap=j['apoio'];R=lambda a:RY(q['yaw'])@RX(a)@RY(-q['yaw'])
        def apoio(g):
            c=j.get('corre'); a=suave([0,.10,.28 if not c else .30,.45,.72,1.] ,[j['bate'],0,0,j.get('p45',7 if not c else 10),j.get('p72',31 if not c else 34),j['sai']],g)*G
            z=np.zeros(3); base=np.array([0,q['h'],0])
            if a<=0: P=base+q['calcanhar']-R(a)@q['calcanhar']
            else: P=base+q['bola']-R(a)@q['bola']
            return P,a
        if f<=ap: P,a=apoio(f/ap); return P,a,(0. if a>0 else a)
        u=(f-ap)/(1-ap); P0,a0=apoio(1.); P1,a1=apoio(0.); e=1e-3; v0=(P0-apoio(1-e)[0])/(e*ap)*(1-ap); P1=P1+np.array([0,0,s.L]); m1=np.array([0,-.10 if not j.get('corre') else -.25,.05*s.L]); m0=v0*(1.0 if not j.get('corre') else 1.)
        P=herm(P0,P1,m0,m1,u); a=suave([0,.12,.45,.80,1.],[j['sai'],j['sai']*1.06,j.get('b45',12 if not j.get('corre') else 38),j['bate']*1.05,j['bate']],u)*G; P[1]+=j['alto']*(np.sin(np.pi*u**.75)**2)
        w_=u/.34; ded=a*(0 if w_<=0 else 1 if w_>=1 else w_*w_*(3-2*w_)) if a>0 else a
        # livra o chão
        V=q['v']@R(a).T; bb=R(a)@q['bola']; V2=(q['v']-q['bola'])@R(ded).T+bb; fz=(q['v']@q['fr'])>(q['bola']@q['fr']); mn=P[1]+np.where(fz,V2[:,1],V[:,1]).min(); fo=.012*np.sin(np.pi*u)**.6; P[1]+=max(0,fo-mn) if .03<u<.97 else 0
        return P,a,ded
    def quadro(s,i,dy=0.):
        C,j=s.C,s.j; ix=C.ix; f=i/s.N; n=len(C.nomes); Gs=np.repeat(np.eye(3)[None],n,0); c=j.get('corre'); ap=j['apoio']; z0=.5*s.L*0
        # fase: pé direito encosta em 0, esquerdo em .5. quadril: avança do lado da perna da frente
        rot=j['gira']*co(f-.0); meio=ap/2; cai=j['cai']*co(f-meio*.85)     # + = direita apoiada, mais alta
        Gp=eul(rot,j['tomba']+.8*co(2*f),-cai); py=-j['peito_y']*co(f-j['atraso']); Gc=eul(py,j['peito_x']+1.2*co(2*f-.1),j['peito_r']*co(f-meio*.85-j['atraso'])); cb=j['cabeca']; Gh=eul(.12*py,cb[1]-.6*co(2*f-.15),.25*j['peito_r']*co(f-meio))
        Gs[0]=Gp
        for k,t in enumerate((.12,.32,.55,.80,1.)): Gs[ix[f'spine_0{k+1}']]=mist(Gp,Gc,t)
        Gs[ix['neck_01']]=mist(Gc,Gh,.35);Gs[ix['neck_02']]=mist(Gc,Gh,.65);Gs[ix['head']]=Gh
        yb=s.y0+j['sobe']*(-co(2*(f-meio))*-1 if not c else -co(2*(f-meio)))+dy; P0=np.array([-j['lado']*co(f-meio),yb,0.]); P0[2]=s.C.J[0][2]*0+.012*sen(2*(f-.05))*(1 if not c else -.4)
        for d in 'lr':
            k=1 if d=='l' else -1; fr=f+(0 if d=='r' else .5); a=co(fr)*-1; o=j['ombro']; Gs[ix['clavicle_'+d]]=Gc@RZ(k*(o[0]+.8*co(2*f))*G)@RY(-k*(o[1]+3.0*-a)*G*1.)
        O=C.fk(Gs,P0); inf={}
        for d in 'lr':
            fr=(f+(0 if d=='r' else .5))%1; q=s.pe[d]; A,a,ded=s.tornozelo(d,fr); z=A[2]-s.L*fr+s.zc; x=q['k']*j['larg']/2+A[0]-0; T=np.array([x,A[1],z]); r=C.perna(Gs,O,d,T,q['yaw'],0); pb=C.J[ix['ball_'+d]]-C.J[ix['foot_'+d]]; y_=np.arctan2(pb[0],pb[2]); Gs[ix['foot_'+d]]=RY(q['yaw'])@RX(a)@RY(-y_); Gs[ix['ball_'+d]]=RY(q['yaw'])@RX(ded)@RY(-y_); D=np.linalg.norm(T-O[ix['thigh_'+d]])/sum(C.L); inf[d]=(D,r[1],fr)
        for d in 'lr':
            k=1 if d=='l' else -1; fr=f+(0 if d=='r' else .5); am=j['braco']*(j['asym'] if d=='r' else 1); an=(j['braco_x']-am*co(fr-j['atraso']))*G; cot=(j['cot'][0]+j['cot'][1]*(.5-.5*co(fr-j['atraso']-.06)))*G     # + = braço à frente
            Gb=Gc@RY(-k*j['ombro'][1]*G); ab=j['afasta']*G; du=Gb@(RX(-an)@np.array([k*np.sin(ab),-np.cos(ab),0])); hx=un(Gb@RY(-k*(12 if c else 5)*G)@np.array([-1.,0,0])); hx=un(hx-du*(hx@du)); df=eixo(hx,cot)@du; S=O[ix['upperarm_'+d]]; u_,f_=C.bra; E=S+du*u_; H=E+df*f_
            m=ESP if d=='l' else np.eye(3); med=un(Gb@np.array([-k,0,0.])); pal=un(med*.86+Gb@np.array([0,0,-.50 if not c else -.12])+(Gb@np.array([0,-.35,0]) if c else 0)); quebra=(4+5*co(fr-j['atraso']-.14))*G; fd=un(df+pal*np.tan(quebra)*(.6 if not c else .3)); pal=un(pal-fd*(pal@fd)); R0=base(m@fd,m@pal); Rh=m@R0@C.B@m; tw=C.braco(Gs,O,d,H,Rh,E,s.ded[d]); inf['b'+d]=tw
        O=C.fk(Gs,P0); return Gs,O,inf
    def pronto(s):
        C=s.C; s.ded={d:dedos_de(C,(MAO_CORRE if s.j.get('corre') else MAO_SOLTA)[C.q],d) for d in 'lr'}; s.y0=C.J[0][1]; s.zc=0.
        # onde o pé encosta à frente do quadril: apoio centrado
        j=s.j; s.zc=s.L*s.j['apoio']*(.50 if not s.j.get('corre') else .46)-s.pe['r']['bola'][2]*.55+j.get('dz',0)
        lim=.9995 if not s.j.get('corre') else .985
        lo,hi=-.25,.05
        for _ in range(16):
            m=(lo+hi)/2; ok=True
            for i in range(0,s.N,2):
                _,_,q=s.quadro(i,m)
                for d in 'lr':
                    if q[d][0]>(lim if q[d][2]<s.j['apoio']*.97 else .9995): ok=False
            lo,hi=(m,hi) if ok else (lo,m)
        s.y0+=lo; return s
def confere(P):
    C=P.C; ix=C.ix; r=dict(); W={d:C.W[:,[ix['foot_'+d],ix['ball_'+d]]].sum(1)>.9 for d in 'lr'}; ant={}; esc=0; fundo=0; jo={'l':[], 'r':[]}; Q=[]; tw=[]
    for i in range(P.N+1):
        G_,O,q=P.quadro(i); V=C.pele(G_,O); V[:,2]+=P.L*i/P.N; Q.append(V)
        for d in 'lr':
            p=V[W[d]]; fundo=min(fundo,p[:,1].min()); jo[d].append(q[d][1]); tw.append(abs(q['b'+d]))
            fr=q[d][2]; ap=P.j['apoio']; g=fr/ap; sel=(C.V[W[d]][:,2]>C.J[ix['ball_'+d]][2]+.005)&(C.V[W[d]][:,1]<.012) if g>.12 else None
            if d in ant and .12<g<.97 and (fr-1/P.N)/ap>.12: esc=max(esc,np.linalg.norm((p-ant[d])[sel],axis=1).max())
            ant[d]=p
    A=[P.quadro(i) for i in range(P.N)]; w=np.array([[a[0][k].ravel() for k in range(len(C.nomes))] for a in A]); mx=0
    ang=np.array([[giro(A[i][0][k].T@A[(i+1)%P.N][0][k]) for k in range(len(C.nomes))] for i in range(P.N)]); dd=np.abs(np.roll(ang,-1,0)-ang); tr=dd.max(); qual=C.nomes[dd.max(0).argmax()]+f'@{dd.max(1).argmax()}'; gm=ang.max()
    return dict(velocidade=round(P.L/P.N*FPS,2),passos_min=round(120*FPS/P.N),pe_desliza_mm_por_quadro=round(esc*1000,2),entra_no_chao_mm=round(-fundo*1000,1),joelho=(round(min(jo['r'])),round(max(jo['r']))),apoio_joelho=round(max(j for j,k in zip(jo['r'],range(P.N)) if k/P.N<P.j['apoio']*.45)),giro_antebraco=round(max(tw)),tranco_graus=(round(float(tr),2),qual),altura_quadril=round(P.y0,3))
if __name__=='__main__':
    from roupa import *; from ver_poses import *
    if len(sys.argv)<4:
        for q in sys.argv[1].split(','):
            C=Corpo(q)
            for m in sys.argv[2].split(','): print(q,m,confere(Passo(C,JEITO[q,m]).pronto()),flush=True)
        sys.exit()
    for q in sys.argv[1].split(','):
        C=Corpo(q); R=Roupa(C)
        for m in sys.argv[2].split(','):
            P=Passo(C,JEITO[q,m]).pronto(); print(q,m,confere(P),flush=True); fs=[]
            for vista,ry in(('lado',-np.pi/2),('frente',0),('costas',np.pi)):
                ps=[]
                for k in range(6):
                    G_,O,_=P.quadro(P.N*k/6); ps.append((R.veste(G_,O),ry,(k-2.5)*.95,0))
                f=f'/tmp/an_{q}_{m}_{vista}'; figura(C,R,ps,f+'.npz',dict(centro=[0,.88,0],camera=[0,1.1,9.5],lente=100,largo=5)); x=subprocess.run(['python3','foto_corpo.py',f+'.npz',f+'.jpg','1640','520',sys.argv[3] if len(sys.argv)>3 else '10'],capture_output=True,text=True); fs.append(f+'.jpg')
                if 'Error' in x.stderr: print(x.stderr[-700:])
            subprocess.run(['montage',*fs,'-tile','1x','-geometry','+3+3','-background','#111','-quality','88',f'/tmp/an_{q}_{m}.jpg'])
