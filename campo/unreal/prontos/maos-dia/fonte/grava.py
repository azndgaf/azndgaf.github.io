"""grava.py quem: junta os clipes num JSON para a Unreal e relê para provar. Tudo no referencial da peça, já em cm e eixos da Unreal (x, z, y do glTF)."""
from tempo import *
U=lambda v:np.asarray(v)[...,[0,2,1]]
def grava(q,ns):
    M=carrega(q); J=dict(quem=q,mao='direita',quadros_por_segundo=FPS,unidades='cm, graus; eixos da Unreal, no espaço local da malha importada (pivô dela); tempos em segundos',
      como_ler='mao_p = osso hand_r. mao_dedos, mao_palma e mao_polegar = três direções unidas à mão: do punho ao nó do médio, para fora da palma, para o lado do polegar. ossos[nome] = 6 números por quadro: para onde o osso aponta e para onde olha a polpa, cada um em (dedos, palma, polegar). cotovelo = alvo do pole vector.',
      ossos_ordem=[o for o in M.nomes if o not in('hand','lowerarm')],pegas={}); erro=0
    ix=M.ix; nomes=J['ossos_ordem']; d0={}; n0={}
    for o in nomes:
        i=ix[o]; fil=[k for k in range(len(M.pai)) if M.pai[k]==i]; b=un((M.J[fil[0]] if fil else M.tip[o.split('_')[0]])-M.J[i]); e=M.e[i]; e=un(e-b*(e@b)); d0[o]=b; n0[o]=np.cross(e,b)
    for n in ns:
        f=np.load(f'f_{n}_{q}.npz'); Z,T=f['Z'],f['T']; s=spec(n,q); C,ml=camp(n); c=ctx(M,C,{},Z[0],s['R0'],s['ombro']); P=PECA[n]; ch=dict(mao_p=[],mao_dedos=[],mao_palma=[],mao_polegar=[],cotovelo=[]); os_={o:[] for o in nomes}
        for x in Z:
            R,O,_,El,_=[np.asarray(v) for v in cinem(M,jn.asarray(x),c['R0'],c['ombro'],c['bra'])]; Rh=R[0]; ch['mao_p'].append(U(O[0])*100); ch['mao_dedos'].append(U(Rh[:,0])); ch['mao_palma'].append(U(Rh[:,1])); ch['mao_polegar'].append(U(Rh[:,2])); ch['cotovelo'].append(U(El)*100)
            for o in nomes: L=Rh.T@R[ix[o]]; os_[o].append(np.r_[L@d0[o],L@n0[o]])
        i=int(round(T[3]*FPS)); Pq,R,O,pu,_,_=posa(M,Z[i],c); d=dist(*ml,Pq); tq={}
        for r in M.rn:
            if d[M.R[r]].min()<.0004: k=M.R[r][d[M.R[r]].argmin()]; tq[r]=dict(ponto=(U(Pq[k])*100).round(2).tolist(),amassa_mm=round(float(max(0,-d[k])*1000),1))
        J['pegas'][n]=dict(arquivo=P['gltf'],malha=P['nos'][0],tempos=dict(encosta=round(float(T[1]),3),aperta=round(float(T[2]),3),firme=round(float(T[3]),3),solta=round(float(T[4]),3),fim=round(float(T[5]),3)),quadros=len(Z),ombro=(U(np.asarray(s['ombro'])+Z[i][30:])*100).round(1).tolist(),punho_graus=pu.round(1).tolist(),toca=tq,canais={k:np.round(np.array(v),3).ravel().tolist() for k,v in ch.items()},ossos={o:np.round(np.array(v),4).ravel().tolist() for o,v in os_.items()})
        # relê: só com o JSON e o comprimento dos ossos, volta à mesma mão?
        G=J['pegas'][n]; iU=lambda v:np.asarray(v)[[0,2,1]]
        for k in range(0,len(Z),3):
            g=lambda a,m=3:np.array(G['canais'][a][m*k:m*k+m]); Rh=np.stack([iU(g('mao_dedos')),iU(g('mao_palma')),iU(g('mao_polegar'))],1); H=iU(g('mao_p'))/100; Rr=np.asarray(cinem(M,jn.asarray(Z[k]),c['R0'],c['ombro'],c['bra'])[1]); Ps={0:(H,Rh)}
            for o in M.nomes[1:-1]:
                a=ix[o]; p=M.pai[a]; Pp,Rp=Ps[p]; v=np.array(G['ossos'][o][6*k:6*k+6]); A=np.stack([un(v[:3]),un(v[3:]-un(v[:3])*(un(v[:3])@v[3:]))],1); A=np.c_[A,np.cross(A[:,0],A[:,1])]; B=np.stack([d0[o],n0[o],np.cross(d0[o],n0[o])],1); Ps[a]=(Pp+Rp@(M.J[a]-M.J[p]),Rh@(A@B.T)); erro=max(erro,np.linalg.norm(Ps[a][0]-Rr[a]))
    json.dump(J,open(f'maos-dia-{q}.json','w'),ensure_ascii=False,separators=(',',':')); print(q,'relido: junta erra no máximo',round(erro*1000,3),'mm;',round(os.path.getsize(f'maos-dia-{q}.json')/1e6,2),'MB')
if __name__=='__main__':
    for q in('ele','ela'): grava(q,['porta_da_loja','geladeira','tomate','limao','garrafa'])
