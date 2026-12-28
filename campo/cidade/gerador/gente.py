"""Quem passa por hora, por ocupação e idade. Grava ../dados/gente-por-hora.json. Só dois totais são contagem; o resto é estimativa nossa, montada em volta deles."""
import json
OC=dict(escritorio='empregado de escritório, banco e consultoria',comercio='loja, balcão, cozinha e salão de restaurante',servico='limpeza, portaria, segurança, obra e manutenção',saude='hospital, clínica e laboratório',entrega='entregador de moto e bicicleta',rua='ambulante, artesão, artista e panfleteiro',estudante='escola, cursinho e faculdade',aposentado='aposentado',passeio='turista e quem veio a museu, parque, cinema ou bar',outros='autônomo, quem procura emprego, quem cuida de casa, quem está resolvendo a vida')
K=list(OC); F=['0-15','16-30','31-50','51-65','66+']
ID=dict(escritorio=[0,38,48,13,1],comercio=[0,47,39,13,1],servico=[0,24,48,26,2],saude=[0,31,50,17,2],entrega=[0,60,37,3,0],rua=[0,28,43,24,5],estudante=[14,78,7,1,0],aposentado=[0,0,1,32,67],passeio=[9,41,33,12,5],outros=[1,31,42,21,5])
# hora: índice do fluxo (1 = pico do meio-dia de dia útil) e pesos na ordem de K
def cur(p): # p: {hora:(indice,[pesos])}; horas entre as âncoras saem por interpolação
    h=sorted(p); r={}
    for x in range(24):
        a=max([q for q in h if q<=x],default=h[-1]-24); b=min([q for q in h if q>x],default=h[0]+24); A=p[a%24]; B=p[b%24]; t=(x-a)/(b-a); r[x]=(A[0]+(B[0]-A[0])*t,[m+(n-m)*t for m,n in zip(A[1],B[1])])
    return r
#            esc com ser sau ent rua est apo pas out
P=dict(util=cur({0:(.09,[5,24,18,5,9,5,10,0,18,6]),3:(.02,[2,14,34,8,12,6,4,0,12,8]),5:(.08,[8,22,42,10,3,2,4,1,1,7]),7:(.55,[34,19,16,8,2,1,13,2,1,4]),8:(.85,[46,14,9,7,2,1,14,2,1,4]),10:(.55,[28,14,10,7,6,3,9,7,8,8]),12:(1.,[42,13,7,6,7,3,9,3,5,5]),13:(.95,[42,13,7,6,7,3,9,3,5,5]),15:(.6,[25,15,9,7,7,4,11,6,9,7]),18:(1.,[40,14,8,6,4,3,13,2,6,4]),20:(.55,[17,16,8,4,9,5,17,2,17,5]),22:(.3,[8,24,9,5,8,5,17,1,18,5])}),
 sabado=cur({0:(.16,[2,18,10,3,6,6,14,0,37,4]),4:(.03,[1,20,30,8,8,5,5,0,17,6]),7:(.15,[5,30,28,11,4,3,4,6,4,5]),10:(.4,[4,23,11,6,5,6,10,8,21,6]),13:(.65,[4,19,8,4,7,7,11,6,29,5]),17:(.75,[3,17,7,3,6,8,13,4,35,4]),21:(.5,[2,18,7,3,7,7,15,1,36,4])}),
 domingo=cur({0:(.14,[2,18,10,3,6,6,14,0,37,4]),4:(.03,[1,18,32,8,8,5,5,0,17,6]),8:(.2,[1,18,19,7,3,7,5,9,27,4]),11:(.8,[1,10,5,2,4,9,11,8,46,4]),15:(1.,[1,9,5,2,4,10,13,6,46,4]),18:(.7,[1,12,6,3,6,9,14,3,42,4]),21:(.3,[1,20,9,4,8,7,13,2,32,4])}))
def arr(w): s=sum(w); v=[round(x/s,3) for x in w]; v[v.index(max(v))]=round(v[v.index(max(v))]+1-sum(v),3); return v
def bloco(c,pico,troca=None):
    o=[]
    for h in range(24):
        i,w=c[h]; w=arr(w)
        if troca: i,w=troca(h,i,w)
        idd=arr([sum(w[k]*ID[K[k]][f]/sum(ID[K[k]]) for k in range(10)) for f in range(5)]); o.append(dict(h=h,indice=round(i,2),por_hora=int(round(pico*i,-1)),ocupacao=w,idade=idd))
    return o
def augusta(dia):
    def t(h,i,w):
        noite=h>=19 or h<5; q=dict(zip(K,w)); 
        if noite: q['passeio']*=1.9 if dia!='util' else 1.7; q['estudante']*=1.2; q['comercio']*=1.25; q['escritorio']*=.7; i=min(1.3,i*(2.6 if dia!='util' else 1.7))
        else: q['escritorio']*=.75; q['comercio']*=1.5; i*=.8 if dia!='domingo' else .5
        return i,arr([q[k] for k in K])
    return t
J=dict(formato='gente-1',sobre='Quem passa a pé por hora, em proporção, só por ocupação e idade. `por_hora` é gente de verdade cruzando um ponto da calçada, nos dois sentidos.',
 ocupacoes=K,ocupacoes_nome=OC,idades=F,idade_por_ocupacao={k:arr(v) for k,v in ID.items()},
 como_ler='ocupacao[i] vale para ocupacoes[i]; idade[i] para idades[i]; cada lista soma 1. Para sortear uma pessoa: escolha a ocupação pela hora e depois a idade por idade_por_ocupacao.',
 lugares={'paulista-par':dict(nome='calçada do MASP',util=bloco(P['util'],3200),sabado=bloco(P['sabado'],3200),domingo=bloco(P['domingo'],2850)),
  'paulista-impar':dict(nome='calçada do Trianon',igual_a='paulista-par',vezes=.9),
  'paulista-pista':dict(nome='asfalto da Paulista aberta, domingo das 9h às 16h',domingo=[b for b in bloco(P['domingo'],5700) if 9<=b['h']<16]),
  'augusta-quadra1':dict(nome='primeira quadra da Augusta, por lado',util=bloco(P['util'],1100,augusta('util')),sabado=bloco(P['sabado'],1100,augusta('sabado')),domingo=bloco(P['domingo'],1100,augusta('domingo')))},
 no_jogo=dict(gente_na_tela_por_100m='por_hora / 4300 x 100 (andando a 1,2 m/s)',conta_real='meio-dia de dia útil dá 74 pessoas por 100 m de calçada, de cada lado',decisao_do_victor='campo/vida-na-rua.md: pico de 450 no trecho de 600 m. Use `indice` x 450 e deixe por_hora só como referência',criancas='o gerador de pessoas hoje só cria adulto: passe a fatia 0-15 para 16-30, ou deixe de fora'),
 fontes=[dict(o_que='3.200 pessoas atravessando a Rua Prof. Otávio Mendes, ao lado do MASP, das 12h às 13h (CET, 2020)',usei='pico da calçada do MASP em dia útil',base='medido',u='https://prefeitura.sp.gov.br/documents/d/licenciamento/jardim-masp-pdf'),
  dict(o_que='3.600 pedestres por hora na faixa em frente ao Conjunto Nacional, das 12h30 às 13h30 (CET)',usei='confere a ordem de grandeza',base='medido',u='https://www.cetsp.com.br/media/115063/btcetsp48.pdf'),
  dict(o_que='950 pessoas e 70 ciclistas a cada 5 minutos no domingo, em quatro travessias observadas (LabMob, 2018)',usei='11.400 por hora na largura toda da avenida: metade no asfalto, um quarto em cada calçada. CORRIGIDO em 28/12: antes eu tinha dividido pelas quatro travessias, mas aí daria menos ciclista no domingo (210 por hora) do que em dia útil (228), o que não faz sentido. A divisão entre asfalto e calçada é estimativa',base='medido, leitura incerta',u='https://www.mobilize.org.br/midias/pesquisas/maioria-aprova-paulista-aberta-segundo-estudo.pdf'),
  dict(o_que='viagens a pé na cidade: idade média 32 anos; 31 a 50 anos são 28,6% e mais de 65 são 3,6% (Origem-Destino 2023)',usei='só para comparar: na cidade entra criança indo à escola, que na Paulista quase não há',base='medido, cidade inteira',u='https://repositorio.unesp.br/bitstreams/1c9c59ad-d419-49a3-93b8-052d76857190/download')],
 estimado='Tudo o que não está em `fontes`: a curva das outras horas, a divisão por ocupação, a idade por ocupação e a Augusta inteira. Não achei pesquisa aberta com a ocupação de quem anda na Paulista.',
 respeito='Só ocupação e idade. Cor, origem, religião, gênero, orientação e renda não entram, e nenhuma fatia vira suspeito. Quem mora na rua existe ali e não é ocupação: se entrar no jogo, é decisão da Direção, com nome e história, nunca como enfeite de calçada.')
for l in J['lugares'].values():
    for d in ('util','sabado','domingo'):
        for b in l.get(d,[]): assert abs(sum(b['ocupacao'])-1)<1e-6 and abs(sum(b['idade'])-1)<1e-6 and min(b['ocupacao'])>=0
json.dump(J,open('../dados/gente-por-hora.json','w'),ensure_ascii=False,separators=(',',':'))
for l,d in (('paulista-par','util'),('paulista-par','domingo'),('augusta-quadra1','sabado')):
    print(l,d)
    for h in (3,8,12,15,18,22):
        b=J['lugares'][l][d][h]; print(h,b['por_hora'],{k:round(v*100) for k,v in zip(K,b['ocupacao']) if v>.045},[round(v*100) for v in b['idade']])
