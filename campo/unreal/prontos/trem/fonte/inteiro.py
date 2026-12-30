"""Monta o carro inteiro com blocos repetidos: python3 inteiro.py -> ../trem-carro.gltf + trem-carro.json
Porta (4 vezes) e vão de bancos (3 vezes) usam a mesma malha, um sim um não virados de costas; cada vão tem outros cartazes."""
from pronto import *
import fora,arte as A
from forma import Obra
HIST=('bolo','guarda_chuva','jornal','garrafa','chao_miudo','rabiscos')
def recorta(d,a,b):
    """corta os triângulos nos planos x=a e x=b, com normal e UV interpoladas"""
    P,N,U,M=d['P'].reshape(-1,3,3),d['N'].reshape(-1,3,3),d['UV'].reshape(-1,3,2),d['M']; Z=np.concatenate([P,N,U],-1).astype(np.float64)
    for q,s in ((a,1),(b,-1)):
        k=(Z[...,0]-q)*s; dentro=(k>=-1e-6).sum(1); fica=Z[dentro==3]; mf=M[dentro==3]; o=[]; mo=[]
        for t,kk,m in zip(Z[(dentro>0)&(dentro<3)],k[(dentro>0)&(dentro<3)],M[(dentro>0)&(dentro<3)]):
            pol=[]
            for i in range(3):
                j=(i+1)%3
                if kk[i]>=-1e-6: pol.append(t[i])
                if (kk[i]>=-1e-6)!=(kk[j]>=-1e-6): pol.append(t[i]+(t[j]-t[i])*(kk[i]/(kk[i]-kk[j])))
            for i in range(1,len(pol)-1): o.append(np.array([pol[0],pol[i],pol[i+1]])); mo.append(m)
        Z=np.concatenate([fica,np.array(o).reshape(-1,3,8)]); M=np.concatenate([mf,np.array(mo,dtype=M.dtype)]) if mo else mf
    e=np.linalg.norm(np.cross(Z[:,1,:3]-Z[:,0,:3],Z[:,2,:3]-Z[:,0,:3]),axis=1)>1e-10; Z,M=Z[e],M[e]; Z=Z.reshape(-1,8); return dict(P=Z[:,:3],N=Z[:,3:6],UV=Z[:,6:],M=M) if len(Z) else None
def junta_obra(o,npy):
    R=np.load(f'{SAI}trem_{npy}.npy',allow_pickle=True).item() if isinstance(npy,str) else npy
    for no,ps in o.junta().items():
        if no not in R: f=lambda k:np.concatenate([p[k][p['F']].reshape(-1,p[k].shape[1]) for p in ps]); assert all(p['mat'].startswith('M_') for p in ps),no; R[no]=dict(P=f('V'),N=f('N'),UV=f('uv'),M=np.concatenate([np.full(len(p['F']),p['mat']) for p in ps]))
    return R
def troca_cartaz(d,k):
    """outros anúncios nas mesmas molduras"""
    n=['ad_tabuada','ad_acai','ad_curso','ad_farmacia','ad_igreja']; c=[A.casa(x) for x in n]; U=d['UV'].reshape(-1,3,2).copy(); m=U.mean(1); 
    for i,(u0,v0,u1,v1,_) in enumerate(c): q=(d['M']=='M_arte')&(m[:,0]>u0)&(m[:,0]<u1)&(m[:,1]>v0)&(m[:,1]<v1); a=c[(i+k)%5]; U[q]=d['UV'].reshape(-1,3,2)[q]+[a[0]-u0,a[1]-v0]
    return dict(d,UV=U.reshape(-1,2))
if __name__=='__main__':
    o=carro.faz(); I={}; [I.update(np.load(f'{SAI}trem_{c}.npy',allow_pickle=True).item()) for c in RES]; I=junta_obra(o,I); piv=dict(o.piv); m=Obra(); fora.modulo(m); I.update(junta_obra(m,'fora')); MA={}; LG={}; PV={}
    def poe(nome,d,pv,lugares):
        if d is not None: MA[nome]=d; PV[nome]=pv; LG[nome]=lugares
    for no,d in I.items():
        base=re.sub(r'_-?\d+$','',no) if no.split('_')[0] in('alca','janela','bandeira','luz','anteparo') else re.sub(r'_3_','_',no); sf=no[len(base):] if base!=no and '_3_' not in no else ''
        if no in HIST: poe(no,recorta(d,1.87,6.97),piv.get(no),[('',0,0)]); continue
        poe('p:'+no,recorta(d,1.87,3.23),piv.get(no),[('_p%d'%(i+1),dx,g) for i,(dx,g) in enumerate(((-10.2,0),(0,1),(0,0),(10.2,1)))])
        b=recorta(d,3.23,6.97)
        if b is None: continue
        lv=[('_b%d'%(i+1),dx,g) for i,(dx,g) in enumerate(((-10.2,0),(5.1*0+0.,1),(0,0)))]; lv=[('_b1',-10.2,0),('_b2',5.1,1),('_b3',0,0)]
        if no.startswith('cartazes'): [poe(f'b{i}:'+no,troca_cartaz(b,k),None,[l]) for i,(l,k) in enumerate(zip(lv,(2,3,0)))]
        else: poe('b:'+no,b,piv.get(no),lv)
    q=Obra(); fora.ponta(q); [poe('t:'+k,d,q.piv.get(k),[('_n',0,0),('_s',0,1)]) for k,d in junta_obra(q,'ponta').items()]; carro.LIM[:]=[1.,7.]
    q=Obra(); fora.embaixo(q); fora.adesivos_fora(q); q2=Obra(); fora.truque(q2); q.piv.update(q2.piv); D_=junta_obra(q,'baixo'); D_.update(junta_obra(q2,'truque')); [poe('e:'+k,d,q.piv.get(k),[('',0,0)] if k in('chassi','ar_teto','adesivos_fora','viga_engate') else [('_s',-7.,0),('_n',7.,0)]) for k,d in D_.items()]
    pecas=[]; inst={}
    for k,L in LG.items():
        inst[k]=[]
        for sf,dx,g in L:
            nm=k.split(':')[-1]+sf; inst[k].append((nm,dx,g)); p=PV[k]
            if p: s=-1 if g else 1; c=p['pivo']; e=p['eixo']; pecas.append(dict(no=nm,pivo=[round(float(v),4)+0. for v in (s*c[0]+dx,c[2],-s*c[1])],eixo=[round(float(v),4)+0. for v in (e[0]*s,e[2],-e[1]*s)],de=p['de'],ate=p['ate'],unidade=p['unidade']))
    mt=mats(); nt=AS.gltf(MA,{k:p for k,p in PV.items() if p},mt,DEST+'trem-carro.gltf',inst=inst); [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith('T_trem_')]; print(nt)
    json.dump(dict(arquivo='trem-carro.gltf',sistema='metros; +X norte (sentido Osasco), +Y cima, +Z direita de quem vai para o norte; zero no piso, no meio do carro; boleto do trilho em y=-1.335; graus pela mão direita em volta do eixo',engate_a_engate=21.24,comprimento_caixa=20.46,portas_x=carro.PORTAS,truques_x=[-7.,7.],triangulos_desenhados=nt[0],triangulos_no_arquivo=nt[1],pecas=pecas),open(DEST+'trem-carro.json','w'),ensure_ascii=False,indent=1)
