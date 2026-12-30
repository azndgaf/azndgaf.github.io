"""Gera dia/*.csv: uma linha por minuto (1440), e dia/postes.csv. Passa pelos pontos do horas.json e confere que nada salta."""
import sys,os,json,csv,math,numpy as np; from scipy.interpolate import PchipInterpolator as PC
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,AQ+'/../..']; from sol import sol; H={l['id']:l for l in json.load(open(AQ+'/../../horas.json'))['luzes']}
rampa=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def curva(p,log=True): x,y=zip(*sorted(p)); f=PC(x,np.log(y) if log else y); return lambda a:float(np.exp(f(np.clip(a,x[0],x[-1]))) if log else f(np.clip(a,x[0],x[-1])))
clar=['amanhecer','manha','meio_dia','sol_depois_da_chuva','hora_azul','inverno']; P=lambda k,g:(H[k]['sol']['altura'],g(H[k])); meio=lambda l:sum(l['ev100'])/2
SOL=curva([(-1.2,.5),(-.3,120)]+[P(k,lambda l:l['sol']['lux']) for k in clar if k!='hora_azul']); SOLK=curva([(-1.2,1900)]+[P(k,lambda l:l['sol']['kelvin']) for k in clar if k!='hora_azul'],False)
CEU=curva([(-12,.35),(-8,1.6),(-90,.35)]+[P(k,lambda l:l['ceu']['lux']) for k in clar]); CEUK=curva([(-90,4500),(-12,4500),(-8,9000)]+[P(k,lambda l:l['ceu']['kelvin']) for k in clar],False)
EV=curva([(-90,5.05),(-12,5.05)]+[P(k,meio) for k in clar],False)
fat=lambda k:(H[k]['ceu']['lux']/CEU(H[k]['sol']['altura']),meio(H[k])-EV(H[k]['sol']['altura']),H[k]['ceu']['kelvin']); NUB,TEM=fat('nublado'),fat('temporal')
def dia(nome,mes,d,ceus,tapa,nivel,chuva,molh,nev):
    """ceus: [(minuto em que comeca a trocar, duracao, tipo, giro)]; tapa: sol encoberto 0-1; nivel: 0 limpo, 1 nublado, 2 temporal"""
    L=[]
    for m in range(1440):
        az,al=sol(mes,d,m/60); n=nivel(m); t=tapa(m); f=lambda i:(1-min(n,1))*(1 if i==0 else 0)+(1-abs(n-1) if 0<n<2 else (1 if n==1 else 0))*NUB[i]+max(0,n-1)*TEM[i]
        # de tarde a rua inteira esta na sombra dos predios: o olho abre (sombra)
        dia_=rampa(-9,2,al); kc=1+(f(0)-1)*dia_; de=f(1)*dia_; sl=SOL(al)*(1-t) if al>-1.2 else 0; cl=CEU(al)*kc; sombra=.95*rampa(690,750,m)*(1-rampa(1000,1064,m))*(1-min(1,n)) if mes==12 else 0; ev=max(5.05,EV(al)+de-sombra); K=CEUK(al)*(1-min(n,1)*dia_)+min(n,1)*dia_*(NUB[2] if n<=1 else NUB[2]+(TEM[2]-NUB[2])*(n-1))
        if nome=='inverno-garoa' and al<0 and m>720: g_=rampa(1170,1260,m); cl=max(cl,.35+.25*g_); K-=300*g_
        a=b=ceus[0][2]; mix=0; ga=gb=ceus[0][3]
        for i,(c0,du,tp,g) in enumerate(ceus):
            if m>=c0:
                if i==0 or m>=c0+du: a=b=tp; ga=gb=g; mix=0
                else: b,gb=tp,g; mix=rampa(c0,c0+du,m)
        gira=m*.05                                                             # 3 graus por hora do jogo: o vento
        passo=2.0+4.0*(rampa(-7,-5,al)*(1-rampa(-1.5,1.,al)) if m>720 else rampa(-5,-3,al)*(1-rampa(4,7,al)))
        L.append(dict(_n=n,_t=t,minuto=m,hora=f'{m//60:02d}:{m%60:02d}',sol_azimute=round(az,2),sol_altura=round(al,2),yaw=round((az-135+180)%360-180,2),pitch=round(-al,2),sol_lux=round(sl,1),sol_kelvin=round(SOLK(al)) if al>-1.2 else 0,ceu_lux=round(cl,2),ceu_kelvin=round(K),ev100=round(ev,3),ceu_a=a,ceu_b=b,mistura=round(mix,3),giro_a=round((ga+gira)%360,2),giro_b=round((gb+gira)%360,2),cidade=round(1.2*(1-rampa(-7,1,al)),3),chuva_mm_h=round(chuva(m),2),molhado=round(molh(m),3),nevoa=round(nev(m),4),segundos_por_minuto=round(passo,2)))
    return L
zero=lambda m:0.; pts=lambda p:(lambda f,a,b:lambda m:float(f(min(b,max(a,m)))))(PC(*zip(*p)),p[0][0],p[-1][0])
NS=pts([(0,.006),(337,.010),(576,.003),(672,.002),(1000,.003),(1152,.007),(1320,.006),(1439,.006)])
D={
'verao-limpo':dia('verao-limpo',12,29,[(0,0,'noite',0),(280,25,'fogo',150),(400,40,'limpo',30),(540,40,'algodao',0),(1020,45,'fogo',60),(1170,30,'noite',0)],zero,zero,zero,pts([(0,.2),(300,.25),(337,.25),(460,0),(1439,0)]),NS),
'verao-temporal':dia('verao-temporal',12,29,[(0,0,'noite',0),(280,25,'fogo',150),(400,40,'limpo',30),(540,40,'algodao',0),(885,12,'nublado',0),(983,4,'chumbo',281),(1055,8,'fogo',60),(1170,30,'noite',0)],
   lambda m:rampa(886,896,m)*(1-rampa(1056,1066,m)),lambda m:rampa(885,897,m)*(1-rampa(1052,1066,m))+rampa(981,988,m)*(1-rampa(1036,1052,m)),lambda m:40*rampa(986,990,m)*(1-rampa(1030,1046,m)),pts([(0,0),(986,0),(988,.35),(990,1),(1046,1),(1068,.85),(1152,.35),(1320,0),(1439,0)]),pts([(0,.006),(337,.010),(576,.003),(672,.002),(900,.005),(980,.006),(990,.020),(1040,.020),(1068,.006),(1152,.007),(1320,.006),(1439,.006)])),
'inverno-garoa':dia('inverno-garoa',6,21,[(0,0,'noite',0),(375,25,'fogo',200),(470,40,'limpo',200),(960,40,'fogo',60),(1075,25,'noite',90)],zero,zero,lambda m:rampa(1200,1205,m),pts([(0,.3),(400,.3),(534,.10),(620,0),(1200,0),(1215,.45),(1240,.75),(1439,.75)]),pts([(0,.012),(420,.014),(534,.008),(700,.004),(1000,.005),(1195,.010),(1225,.045),(1439,.045)]))}
# postes: cada um tem o seu sensor. Acende quando a luz do ceu cai de 'acende'; apaga quando sobe de 'apaga' (folga, para nao piscar com nuvem)
Z=json.load(open(AQ+'/../../../../exporta/obra/luzes.json'))['postes']; rg=np.random.default_rng(2912); PS=[]
for i,p in enumerate(Z):
    a=1350+650*rg.random()**1.6; tarde=round(float(rg.uniform(2,8)),1) if rg.random()<.12 else round(float(rg.uniform(0,.9)),2); so=i%6==0
    PS.append(dict(poste=i,x=round(p[0],2),y=round(p[1],2),z=round(p[2],2),lampada='sodio' if so else 'LED',acende_lux=round(a),apaga_lux=round(a*1.55),atraso_min=tarde,rampa_s=1.5,aquece_s=90 if so else 0))
def acesos(L):
    on=[True]*len(PS); q=[0.]*len(PS); O=[]
    for r in L:
        for i,p in enumerate(PS):
            quer=r['ceu_lux']<(p['apaga_lux'] if on[i] else p['acende_lux'])
            if quer!=on[i]: q[i]+=1; 
            else: q[i]=0
            if q[i]>p['atraso_min']: on[i]=quer; q[i]=0
        O.append(sum(on)/len(on))
    return O
def unreal(D):
    """converte para o que o motor pede: sol FORA do ar (a Sky Atmosphere desconta o ar sozinha), fator de cor do ceu e as cores da nuvem, tudo na mesma escala do ceu_lux"""
    import compoe as CP, atmosfera as AR; A={}; sm=CP.sm
    el=np.arcsin((np.arange(14)+.5)/14); az=(np.arange(36)+.5)/36*2*np.pi; d=np.stack([np.cos(el)[:,None]*np.cos(az),np.cos(el)[:,None]*np.sin(az),np.repeat(np.sin(el)[:,None],36,1)],-1); E=lambda c:float(((c@[.2126,.7152,.0722])*d[...,2]).mean()*2*np.pi)
    def casca(t):
        if t not in A: import cv2; f=AQ+'/../texturas/T_ceu_'+t; q=lambda n:cv2.cvtColor(cv2.resize(cv2.imread(f+n,-1),(256,64),interpolation=cv2.INTER_AREA),cv2.COLOR_BGRA2RGBA)/255.; a,b=q('_lados.png'),q('_resto.png'); A[t]=np.concatenate([a**2*1.4,b[...,:3]**2*1.4,b[...,3:]],-1)
        return A[t]
    for L in D.values():
        for r in L:
            al,ph=r['sol_altura'],(r['sol_azimute']-315)%360; al_=max(al,-12); e=0; S=B=G=U=0
            for t,g,w in((r['ceu_a'],r['giro_a'],1-r['mistura']),(r['ceu_b'],r['giro_b'],r['mistura'])):
                if w>0: e+=w*E(CP.pinta(casca(t),d,t,ph,al_,g,r['cidade'])); s_,b_,g_=CP.cores(t,ph,al_,r['cidade']); S=S+w*s_; B=B+w*b_; G=G+w*g_; U=U+w*CP.fundo_medio(t,ph,al_,r['cidade'])
            k=r['ceu_lux']/e; T=float(AR.sol(al,.8)@[.2126,.7152,.0722]) if al>-1 else 0
            # perto do horizonte a passagem e em rampa (log), senao o numero cai de 128000 para 5000 num minuto; tapado, sobra um resto de sol
            T25=float(AR.sol(2.5,.8)@[.2126,.7152,.0722]); alvo=(SOL(max(al,2.5))/(T if al>2.5 else T25)); p=min(1,max(0,(al+4)/6.5)); fora=128000.**(1-p)*min(128000.,alvo)**p
            n=r.pop('_n'); t=r.pop('_t'); piso=2500**(1-max(0,n-1))*150**max(0,n-1); fora=math.exp(math.log(fora)*(1-t)+math.log(min(fora,piso))*t); r['sol_lux']=round(fora*T,1)
            gv=1+.6*rampa(5,13.4,al)*(1-min(1,n)); k=k*gv; r['ceu_lux']=round(r['ceu_lux']*gv,2); h=CP.hazul(al_); f=h*k*128000./fora
            r.update(sol_fora_lux=round(fora),ceu_fator_r=round(f[0],4),ceu_fator_g=round(f[1],4),ceu_fator_b=round(f[2],4),**{f'nuvem_sol_{c}':float('%.5g'%(S[i]*k)) for i,c in enumerate('rgb')},**{f'nuvem_ceu_{c}':float('%.5g'%(B[i]*k)) for i,c in enumerate('rgb')},**{f'nuvem_baixo_{c}':float('%.5g'%(G[i]*k)) for i,c in enumerate('rgb')},**{f'fundo_{c}':float('%.5g'%(U[i]*k)) for i,c in enumerate('rgb')},cidade_nits=float('%.4g'%(r['cidade']*k)),sky_light=1.0)
if __name__=='__main__':
    unreal(D)
    os.makedirs(AQ+'/../dia',exist_ok=True)
    for n,L in D.items():
        for r,o in zip(L,acesos(L)): r['postes']=round(o,3); r['letreiros']=round(1-rampa(15000,19500,r['ceu_lux']+r['sol_lux']*.25),2)
        w=csv.DictWriter(open(AQ+f'/../dia/{n}.csv','w',newline=''),L[0].keys()); w.writeheader(); w.writerows(L)
        mx=lambda k,ini=0:max((abs(b[k]-a[k]),b['hora']) for a,b in zip(L,L[1:])); s=sum(r['segundos_por_minuto'] for r in L)
        print(n,'| maior passo de EV por minuto',tuple(mx('ev100')),'| nevoa',mx('nevoa'),'| dia inteiro',round(s/60,1),'min reais | postes acendem',next(r['hora'] for r in L if r['minuto']>600 and r['postes']>0),'a',next(r['hora'] for r in L if r['minuto']>1100 and r['postes']>=1),'| apagam',next(r['hora'] for r in L if r['postes']<1),'a',next(r['hora'] for r in L if r['postes']==0))
    w=csv.DictWriter(open(AQ+'/../dia/postes.csv','w',newline=''),PS[0].keys()); w.writeheader(); w.writerows(PS); print(len(PS),'postes')
    for k,l in H.items():
        n='inverno-garoa' if l['data']=='21/06' else 'verao-temporal' if k in('nublado','temporal','sol_depois_da_chuva') else 'verao-limpo'; h,m=l['hora'].split('h'); r=D[n][int(h)*60+int(m)]
        print(f"{k:20} sol {r['sol_lux']:>8} ({l['sol']['lux']})  ceu {r['ceu_lux']:>8} ({l['ceu']['lux']})  ev {r['ev100']:>6} {l['ev100']}  molhado {r['molhado']} ({l['molhado']})  chuva {r['chuva_mm_h']} ({l['chuva_mm_h']})  postes {r['postes']} ({l['postes']}) letreiro {r['letreiros']} ({l['letreiros']}) nevoa {r['nevoa']} ({l['nevoa_densidade']})")
