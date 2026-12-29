"""Mede rosto de frente e diz se passa. Só proporção geral de gente: não compara com pessoa nenhuma.
  python3 mede-rosto.py alvos.json            confere os alvos da ficha e o parentesco entre os seis
  python3 mede-rosto.py pontos.json           mesma conta com pontos marcados numa captura de tela
pontos.json: {"ELE-1": {"olho_d":[[x,y],[x,y]], "olho_e":[[x,y],[x,y]], "pupilas":[[x,y],[x,y]], "rosto":[[x,y],[x,y]],
  "mandibula":[[x,y],[x,y]], "pescoco":[[x,y],[x,y]], "nariz_larg":[[x,y],[x,y]], "boca":[[x,y],[x,y]],
  "sobrancelha":[x,y], "base_nariz":[x,y], "queixo":[x,y]}}      em pixel da captura
Como marcar: olho = canto de dentro e canto de fora; rosto = maçã a maçã, sem orelha; mandíbula = quina a quina;
base_nariz = onde o nariz encontra o lábio; sobrancelha = meio dela na altura; pescoço = o mais estreito.
Captura: rosto parado, sem expressão, de frente, lente longa (85 mm ou mais), luz lisa."""
import json,sys,itertools,math
CONTAS={'vão ÷ olho':(1.00,1.08),'pupilas ÷ rosto':(.45,.47),'sobr-nariz ÷ nariz-queixo':(.95,1.06),'pescoço ÷ rosto':(.72,.78)}
OSSO={'mandíbula ÷ rosto':.030,'altura ÷ rosto':.030,'nariz ÷ rosto':.018,'boca ÷ rosto':.020,'nariz-queixo ÷ altura':.010}      # diferença que se vê
def em_mm(p):
    if 'olho' in p: return p
    d=lambda q:math.dist(*q);dentro=lambda a,b:min(((i,j) for i in a for j in b),key=lambda q:math.dist(*q));y=lambda k:p[k][1];return dict(olho=(d(p['olho_d'])+d(p['olho_e']))/2,vao=math.dist(*dentro(p['olho_d'],p['olho_e'])),pupilas=d(p['pupilas']),rosto=d(p['rosto']),mandibula=d(p['mandibula']),pescoco=d(p['pescoco']),nariz_larg=d(p['nariz_larg']),boca=d(p['boca']),sobr_nariz=y('base_nariz')-y('sobrancelha'),nariz_queixo=y('queixo')-y('base_nariz'))
def contas(m):
    alt=m['sobr_nariz']+m['nariz_queixo'];r=m['rosto'];return {'vão ÷ olho':m['vao']/m['olho'],'pupilas ÷ rosto':m['pupilas']/r,'sobr-nariz ÷ nariz-queixo':m['sobr_nariz']/m['nariz_queixo'],'pescoço ÷ rosto':m['pescoco']/r},{'mandíbula ÷ rosto':m['mandibula']/r,'altura ÷ rosto':alt/r,'nariz ÷ rosto':m['nariz_larg']/r,'boca ÷ rosto':m['boca']/r,'nariz-queixo ÷ altura':m['nariz_queixo']/alt}
def confere(R):
    ok=True;O={}
    for n,p in R.items():
        c,O[n]=contas(em_mm(p));t=[]
        for k,(a,b) in CONTAS.items(): f=a<=round(c[k],2)<=b;ok&=f;t.append(f'{k} {c[k]:.2f}{"" if f else " FORA"}')
        print(n,'|',' | '.join(t))
    for a,b in itertools.combinations(R,2):      # parente: menos de três traços de osso diferentes
        dif=[k for k,l in OSSO.items() if abs(O[a][k]-O[b][k])>=l]
        if len(dif)<3: ok=False;print('PARECEM PARENTES:',a,b,'só diferem em',dif or 'nada')
    print('PASSA' if ok else 'NAO PASSA');return ok
if __name__=='__main__': sys.exit(0 if confere(json.load(open(sys.argv[1]))) else 1)
