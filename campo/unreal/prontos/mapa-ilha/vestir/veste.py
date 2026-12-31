# Caixa do mapa -> prédio de verdade, com as peças do Construtor. Uso: from veste import vestir; vestir(lote) devolve uma lista de
# (peca, x, y, z, giro, sx, sz, papel). x leste, y norte, z alto, em metros; giro em radianos = para onde a frente da peça olha (mesma conta do mapa).
# sx estica na largura (0,8 a 1,2), sz na altura. papel: 'parede' leva a cor do prédio; 'muro' a cor do muro; 'solta' não leva cor.
import math,random
FAM=['laje','lote5','geminado','conjunto','tres','guarita','antigo','centro','brise','sobrado_loja','galpao','muro_rico','casa_moderna','torre_varanda','vidro','praia']
RUA=dict(geminado=2.5,conjunto=4,tres=1.6,guarita=5,muro_rico=5,casa_moderna=8,torre_varanda=9,vidro=5,praia=3)   # onde fica o alinhamento da rua, na frente da caixa
CORES=dict(
 laje=['#95634a','#73878f','#b1a78a','#848b72','#9d8580','#8f8f8a','#a87d5a'],lote5=['#c2b59a','#a3a89f','#bd9f8a','#8f9f9a','#b6a27c','#a9786a'],geminado=['#b3a47f','#9ba49e','#a5806f','#bdb7a9','#b49a72','#7f9089'],
 conjunto=['#c4b48e','#b7aa9a','#a9b0a4','#c0a58c'],tres=['#c9b48c','#b88f78','#a9ada0','#cfc4aa'],guarita=['#d8d4c8','#8a5545','#6a6864','#cfc4ae'],antigo=['#8fa49c','#d9d2bf','#3c5a50','#b9ab92','#a7917a'],
 centro=['#b8ab92','#a59a86','#c3b9a3','#8f8677'],brise=['#b5b0a4','#9f9a8e','#c4beb0'],sobrado_loja=['#b6a27c','#a9786a','#7f9089','#c2b59a','#a59a86'],galpao=['#a8987c','#8f8a80','#a5806f'],muro_rico=['#a29e95','#cbc6b9'],
 casa_moderna=['#d3cfc4','#b9b4a8'],torre_varanda=['#dcdad2','#cfc8ba'],vidro=['#8b8f92','#7a7c7e'],praia=['#d9d4c6','#c9d0cf','#d2c3ad'])
def vestir(L):
    x,y,z,desce,giro,W,fundo,alt,fam,sem=L; f=FAM[int(fam)]; r=random.Random(int(sem)*7919+int(abs(x)*10)*31+int(abs(y)*10)); n=(math.cos(giro),math.sin(giro)); u=(-n[1],n[0]); F=(x+n[0]*fundo/2,y+n[1]*fundo/2); O=[]
    def p(peca,a,h,sx=1.,sz=1.,fora=0.,papel='parede',vira=0.): O.append((peca,F[0]+u[0]*a+n[0]*fora,F[1]+u[1]*a+n[1]*fora,z+h,giro+vira,sx,sz,papel))
    def fila(pecas,mod,h,A=None,B=None,sz=1.,fora=0.,papel='parede'):    # pecas: função i,quantas -> nome
        A=-W/2 if A is None else A; B=W/2 if B is None else B; q=max(1,round((B-A)/mod)); s=(B-A)/(q*mod); [p(pecas(i,q),A+i*mod*s,h,s,sz,fora,papel) for i in range(q)]
    def simetrico(op): k=r.randrange(1000); return lambda i,q:op[(min(i,q-1-i)+k)%len(op)]
    def caixa(H,lado='lateral_cega',jan=False,fu='lateral_cega'):    # lados, fundo e teto; H = altura da parede
        for s_ in(-1,1):
            a0=(F[0]+u[0]*W/2,F[1]+u[1]*W/2) if s_>0 else (F[0]-u[0]*W/2-n[0]*fundo,F[1]-u[1]*W/2-n[1]*fundo); O.append((lado,a0[0],a0[1],z,giro+math.pi/2*s_,fundo/2.7,H/2.8,'parede'))
            if jan:
                for k in range(int(H/2.8)):
                    c=fundo*.45; e=F if 0 else None; b=(F[0]+u[0]*W/2*s_-n[0]*(c if s_>0 else c+2.7),F[1]+u[1]*W/2*s_-n[1]*(c if s_>0 else c+2.7)); O.append(('lateral_janelinha',b[0]+u[0]*.02*s_,b[1]+u[1]*.02*s_,z+k*2.8,giro+math.pi/2*s_,1.,1.,'parede'))
        O.append((fu,F[0]+u[0]*W/2-n[0]*fundo,F[1]+u[1]*W/2-n[1]*fundo,z,giro+math.pi,W/2.7,H/2.8,'parede'))
        O.append(('laje_topo',F[0]-u[0]*W/2,F[1]-u[1]*W/2,z+H+.01,giro,W/2.7,fundo/2.7,'teto'))
    if desce>.7: p('embasamento',-W/2,0,W/.9,1.)
    A=max(1,round(alt/2.8))
    if f in('laje','lote5'):
        A=max(1,int((alt-.1)/2.8)); t=r.choice(['heliopolis_terreo','periferia_comercio','heliopolis_terreo']) if f=='laje' else 'noventa_garagem' if W>5 else 'periferia_comercio'; fila(lambda i,q:t,5.4 if t=='noventa_garagem' else 4.5,0); op=['heliopolis_andar','heliopolis_andar','periferia_sacada'] if f=='laje' else ['casa_janelas','casa_balaustre','periferia_sacada']
        for k in range(1,A): e=r.choice(op); fila(lambda i,q:e,4.5,2.8*k)
        H=2.8*A; caixa(H,jan=A>1); 
        if f=='laje' and r.random()<.6: fila(lambda i,q:'heliopolis_cobertura',4.5,H)
        elif f=='lote5' and fundo>6: fila(lambda i,q:'casa_laje',4.5,H)
    elif f=='geminado':
        if r.random()<.72: fila(lambda i,q:'ipiranga_sobrado',5.4,0); caixa(5.6); fila(lambda i,q:'ipiranga_mureta',5.4,0,fora=2.5,papel='muro')
        else: fila(lambda i,q:'noventa_garagem',5.4,0); fila(lambda i,q:'noventa_andar',5.4,2.8); caixa(5.6)
    elif f=='conjunto':
        A=max(3,min(5,round((alt-1)/2.8)))
        q=max(1,round(W/13.5)); s=W/(q*13.5)
        for b in range(q):
            for k in range(A):
                for o,w in(('conjunto_andar',0),('conjunto_escada',5.4),('conjunto_andar',8.1)): p(o,-W/2+(b*13.5+w)*s,2.8*k,s)
        fila(lambda i,q:'conjunto_topo',2.7,2.8*A); caixa(2.8*A,jan=True); fila(lambda i,q:'gradil_ferro',2.7,0,fora=4,papel='solta')
    elif f=='tres':
        A=3; q=max(3,round(W/2.7)); m=q//2; fila(lambda i,q:'tres_entrada' if i==m else 'tres_janela',2.7,0); [fila(lambda i,q:'tres_escada' if i==m else 'tres_janela',2.7,2.8*k) for k in(1,2)]; fila(lambda i,q:'predio_topo',2.7,8.4); caixa(8.4,jan=True)
    elif f in('guarita','antigo'):
        novo=f=='guarita'; t=2.8 if novo else 3.4; A=max(2,round((alt-1.1-t)/2.8)); m=max(1,round(W/2.7))//2
        if novo: fila(lambda i,q:'predio_pilotis',2.7,0); sac=r.choice(['predio_sacada_vidro','predio_sacada_vidro','predio_sacada_grade'])
        else:
            fila(lambda i,q:'centro_loja',2.7,0,B=-2.3); p('hall_antigo',-2.3,0); fila(lambda i,q:'centro_loja',2.7,0,A=2.3); sac=r.choice(['predio_sacada_parede','predio_quarto','predio_sacada_parede'])
        g=simetrico([sac,'predio_quarto',sac,'predio_servico'] if novo else [sac,'predio_quarto','predio_servico']); [fila(g,2.7,t+2.8*k) for k in range(A)]; H=t+2.8*A; fila(lambda i,q:'predio_topo',2.7,H); caixa(H,jan=True)
        if novo and W>13: p('portao_garagem',-W/2,0,fora=5,papel='muro'); fila(lambda i,q:'gradil_vidro' if sem%2 else 'gradil_ferro',2.7,0,A=-W/2+5.4,B=W/2-4.5,fora=5,papel='solta'); p('guarita',W/2-4.1,0,fora=5,papel='muro')
    elif f in('centro','brise'):
        A=max(1,round((alt-1.1-3.4)/2.8)); e='centro_andar' if f=='centro' else 'centro_brise'; fila(lambda i,q:'centro_loja',2.7,0); [fila(lambda i,q:e,2.7,3.4+2.8*k) for k in range(A)]; H=3.4+2.8*A; fila(lambda i,q:'centro_topo' if f=='centro' else 'predio_topo',2.7,H); caixa(H,jan=A<9)
    elif f=='sobrado_loja':
        A=max(1,int((alt-.9-3.4)/2.8+.6)); fila(lambda i,q:'centro_loja',2.7,0); e=r.choice(['casa_janelas','periferia_sacada','casa_balaustre','casa_janelas']); [fila(lambda i,q:e,4.5,3.4+2.8*k) for k in range(A)]; H=3.4+2.8*A; fila(lambda i,q:'predio_topo',2.7,H); caixa(H,jan=True)
    elif f=='galpao': fila(lambda i,q:'bras_galpao',5.4,0); [p('bras_empena',-W/2+i*10.8*(W/(max(1,round(W/10.8))*10.8)),5.6,W/(max(1,round(W/10.8))*10.8)) for i in range(max(1,round(W/10.8)))]; caixa(5.6)
    elif f=='muro_rico':
        s=max(.8,min(1.2,W*.7/11.7)); p('jardins_casa',-5.85*s,0,s); p('jardins_portao',-3.15,0,fora=5,papel='muro'); fila(lambda i,q:'jardins_muro',5.4,0,B=-3.15,fora=5,papel='muro'); fila(lambda i,q:'jardins_muro',5.4,0,A=3.15,fora=5,papel='muro')
    elif f=='casa_moderna':
        s=max(.8,min(1.25,W*.7/15)); p('morumbi_casa',-7.5*s,0,s); p('morumbi_entrada',-3.67,0,fora=8,papel='muro'); fila(lambda i,q:'morumbi_muro',5.4,0,B=-3.67,fora=8,papel='muro'); fila(lambda i,q:'morumbi_muro',5.4,0,A=3.67,fora=8,papel='muro')
    elif f=='torre_varanda':
        tipo=int(sem)%3; A=max(3,round((alt-1.1)/2.8))
        if tipo==2:   # neoclássico
            A=round((alt-4.2-2.9)/2.8); fila(lambda i,q:'neo_terreo',2.7,0); [fila(lambda i,q:'neo_andar',2.7,4.2+2.8*k) for k in range(A)]; H=4.2+2.8*A; fila(lambda i,q:'neo_topo',2.7,H); caixa(H+2.6,jan=True)
        else:
            v,l=(('torre_varanda','torre_miolo') if tipo else ('morumbi_torre','predio_quarto')); q=max(1,round(W/10.8)); s=W/(q*10.8)
            for k in range(A):
                for b in range(q): [p(o,-W/2+(b*10.8+w)*s,2.8*k,s) for o,w in((l,0),(v,2.7),(l,8.1))]
            fila(lambda i,q:'predio_topo',2.7,2.8*A); caixa(2.8*A,jan=True)
        if W>14: p('morumbi_entrada',-3.67,0,fora=9,papel='muro'); g='gradil_vidro' if tipo else 'gradil_ferro'; fila(lambda i,q:g,2.7,0,B=-3.67,fora=9,papel='solta'); fila(lambda i,q:g,2.7,0,A=3.67,fora=9,papel='solta')
    elif f=='vidro':
        A=max(3,round((alt-5.6-3.4)/2.8)); e='paulista_vidro' if sem%5<3 else 'paulista_aleta'; H=5.6+2.8*A; fila(lambda i,q:'paulista_saguao',5.4,0); [fila(lambda i,q:e,2.7,5.6+2.8*k) for k in range(A)]; fila(lambda i,q:'paulista_coroa',2.7,H)
        for s_ in(-1,1):   # torre de vidro tem vidro dos lados também
            q=max(1,round(fundo/2.7)); s=fundo/(q*2.7); a0=(F[0]+u[0]*W/2,F[1]+u[1]*W/2) if s_>0 else (F[0]-u[0]*W/2-n[0]*fundo,F[1]-u[1]*W/2-n[1]*fundo); d=(-n[0]*s_,-n[1]*s_)
            [O.append((e if k<A else 'paulista_coroa',a0[0]+d[0]*i*2.7*s,a0[1]+d[1]*i*2.7*s,z+5.6+2.8*k,giro+math.pi/2*s_,s,1.,'parede')) for k in range(A+1) for i in range(q)]; O.append(('lateral_cega',a0[0],a0[1],z,giro+math.pi/2*s_,fundo/2.7,2.,'parede'))
        O.append(('lateral_cega',F[0]+u[0]*W/2-n[0]*fundo,F[1]+u[1]*W/2-n[1]*fundo,z,giro+math.pi,W/2.7,(H+3.4)/2.8,'parede')); O.append(('laje_topo',F[0]-u[0]*W/2,F[1]-u[1]*W/2,z+H+3.4,giro,W/2.7,fundo/2.7,'teto')); fila(lambda i,q:'paulista_canteiro',5.4,0,A=-W/2,B=-W/2+5.4,fora=4.5,papel='solta')
    elif f=='praia': A=max(2,round((alt-1.1)/2.8)-1); fila(lambda i,q:'praia_pilotis',5.4,0); [fila(lambda i,q:'praia_andar',5.4,2.8*k) for k in range(1,A+1)]; H=2.8*(A+1); fila(lambda i,q:'praia_topo',5.4,H); caixa(H,jan=True)
    c=CORES[f]; return O,c[int(sem)%len(c)]
if __name__=='__main__':
    import json,gzip,collections,sys
    J=json.load(gzip.open(sys.argv[1])); c=collections.Counter(); q=[]
    for l in J['lotes'][::20]: o,_=vestir(l); q.append(len(o)); c.update(a[0] for a in o)
    q.sort(); print('peças por prédio: meio',q[len(q)//2],'maior',q[-1],'média',sum(q)//len(q)); print(c.most_common(8))
