"""O que muda no trecho do MASP por dia e hora. Grava ../dados/masp-por-hora.json (eixos de campo/obra/dados/masp.json)."""
import json
M=json.load(open('../../obra/dados/masp.json')); MI=json.load(open('../dados/miudeza-masp.json'))
D=['segunda','terca','quarta','quinta','sexta','sabado','domingo']
F=dict(
 ruas=dict(t='Prefeitura, Subprefeitura Sé: Programa Ruas Abertas, calendário 2026',u='https://prefeitura.sp.gov.br/web/se/w/noticias/134936',diz='Paulista sem carro aos domingos e feriados, das 9h às 16h; pode ser suspenso por portaria'),
 masp=dict(t='MASP, bilheteria oficial',u='https://www.bilheteria.masp.org.br/en/tickets/masp-exposicoes',diz='segunda fechado; terça 10h a 20h, grátis; quarta a domingo 10h a 18h; sexta 10h a 21h, grátis das 18h; ingresso com hora marcada'),
 feira=[dict(t='Antena 1, 10/04/2025',u='https://www.antena1.com.br/noticias/vao-livre-do-masp-recebe-primeira-mostra-desde-a-concessao',diz='vão concedido ao museu por 20 anos; feira foi para a Rua Ministro Rocha Azevedo'),dict(t='WePick, 2025',u='https://www.wepick.com.br/etc/novo-masp-anexo-do-museu-abre-neste-fim-de-semana/',diz='feira foi para o Parque Mário Covas'),dict(t='Sergio Longo, 2026',u='https://sergiolongo.com.br/a-feira-de-antiguidades-do-masp-mudou-de-endereco-saiba-onde-ela-esta-agora/',diz='feira está na Rua Pamplona, esquina com a Paulista')],
 vao=dict(t='Ana Cassiano, MASP',u='https://www.anacassiano.com/masp-avenida-paulista/',diz='o museu pôs mesa, cadeira, espreguiçadeira, wi-fi e luz no vão; entrada livre'),
 bici=[dict(t='Ciclocidade, contagem de 15/09/2015, 6h a 20h',u='https://www.ciclocidade.org.br/noticias/relatorio-de-contagem-de-ciclistas-av-paulista-2015-setembro',diz='2.112 no dia; 328 das 8h às 10h; 579 das 18h às 20h'),dict(t='Contagem da Ciclocidade de 27/11/2019',u='https://biodieselbrasil.com.br/numero-de-ciclistas-cresce-na-av-paulista-e-cento-de-sp/',diz='média de 228 por hora')],
 labmob=dict(t='LabMob/UFRJ e ITDP, 2019',u='https://www.mobilize.org.br/midias/pesquisas/maioria-aprova-paulista-aberta-segundo-estudo.pdf',diz='domingo: 950 pessoas e 70 ciclistas a cada 5 minutos; 43 atividades culturais numa tarde, 2.380 espectadores; 169 ambulantes na avenida (tabela difícil de ler)'),
 arte=dict(t='Portaria 026/SUB-SÉ/2025, projeto-piloto de maio de 2025',u='https://legislacao.prefeitura.sp.gov.br/portaria-subprefeitura-da-se-sub-se-26-de-8-de-maio-de-2025/consolidado',diz='som amplificado permitido do nº 1313 até a Rua Plínio Figueiredo; dali ao 1919, só acústico; 10 m entre sons; 5 m de ponto e metrô; até 1/3 da calçada, com 1,20 m livre'),
 parque=dict(t='Prefeitura, 135 anos da Paulista',u='https://prefeitura.sp.gov.br/w/avenida-paulista-completa-135-anos-como-um-dos-grandes-s%C3%ADmbolos-da-capital-e-epicentro-da-vida-cultural-paulistana',diz='Parque Trianon aberto todo dia, das 6h às 18h'))
MUS=dict(terca=(10,20),quarta=(10,18),quinta=(10,18),sexta=(10,21),sabado=(10,18),domingo=(10,18))
util=['segunda','terca','quarta','quinta','sexta']
# loja: (dia útil, sábado, domingo); hora de fechar maior que 24 = madrugada. Estimado.
P={'banco':((10,16),None,None),'escritorio':((8,19),None,None),'cafe':((7,20),(8,19),(9,18)),'lanchonete':((6,23),(7,23),(8,20)),'padaria':((6,22),(6,22),(7,21)),'restaurante':((11.5,23),(12,24),(12,17)),'livraria':((9,21),(10,21),(11,19)),'papelaria':((9,18.5),(9,14),None),'roupa':((9.5,20),(10,20),(11,18)),'farmacia':((7,24),(7,24),(8,22)),'otica':((9,19),(9,15),None),'mercado':((7,23),(7,23),(8,21)),'bar':((17,26),(15,28),(14,23)),'boteco':((8,25),(9,26),(11,22)),'tatuagem':((12,20),(11,20),None),'barbearia':((9,20),(9,19),None),'salao':((9,20),(9,19),None),'brecho':((11,19),(11,19),None),'discos':((10,19),(10,19),None),'chaveiro':((8,18),(8,13),None),'instrumentos':((9,18.5),(9,14),None),'galeria':((8,22),(9,22),(12,20)),'banca':((6,21),(7,20),(8,18)),'hotel':((0,24),(0,24),(0,24)),'estacionamento':((6,23),(7,23),(8,20))}
def ab(iv,h): return bool(iv) and (iv[0]<=h<iv[1] or iv[0]<=h+24<iv[1])
def faixa(tab,h):   # interpola entre âncoras
    k=sorted(tab); a=max([x for x in k if x<=h],default=k[0]); b=min([x for x in k if x>h],default=k[-1]); return tab[a] if a==b else tab[a]+(tab[b]-tab[a])*(h-a)/(b-a)
# ciclista por hora num ponto: curva de 2015 levada à média de 2019 (x1,51); fora de 6h a 20h é estimado
BU={0:25,5:30,6:110,8:248,9:248,11:165,13:180,16:190,18:437,19:437,21:200,23:60}; BS={0:40,5:20,7:120,10:220,13:200,17:220,20:150,23:60}; BD={0:30,5:20,7:150,9:600,11:900,14:950,16:700,18:350,21:150,23:50}
CU={6:0,9:2,11:5,13:6,16:5,18:7,20:6,22:2,23:0}; CS={7:0,10:5,13:14,17:18,20:12,22:5,24:0}; CD={7:0,9:4,11:11,15:13,16:12,18:7,20:3,22:0}
FT={9:10,10:45,11:30,13:20,15:22,18:18,19:5}; FX={17:25,18:45,19:25,20:5}; FN={10:6,12:3,15:8,17:2}; FF={10:15,12:12,15:22,16.9:6}
linha={}
for d in D:
    o=[]
    for h in range(24):
        dom=d=='domingo'; ta=dom and 9<=h<16; ix=0 if d in util else 1 if d=='sabado' else 2; m=MUS.get(d); mus=bool(m) and m[0]<=h<m[1]; ent=mus and h<m[1]-1
        fila=0 if not (ent or (d=='terca' and h==9)) else faixa(FT,h) if d=='terca' else faixa(FX,h) if d=='sexta' and h>=17 else faixa(FF,h) if d in('sabado','domingo') else faixa(FN,h)
        cam=faixa(CU if d in util else CS if d=='sabado' else CD,h) if h>=6 else 0; art=(3 if 11<=h<16 else 1) if dom and 10<=h<18 else 1 if d=='sabado' and 15<=h<21 else 1 if d in('quinta','sexta') and 17<=h<21 else 0
        o.append(dict(h=h,carros=not ta,onibus=not ta,museu=mus,museu_entrada=ent,fila_museu=int(round(fila)),parque=6<=h<18,camelo=int(round(cam)),artista=art,ciclistas_por_hora=int(round(faixa(BD if dom else BS if d=='sabado' else BU,h),-1)),portas_abertas=[k for k,v in P.items() if ab(v[ix],h)]))
    linha[d]=o
# barreira do domingo: atravessa a boca das travessas que chegam à avenida
bar=[]
for r in M['ruas'][1:]:
    x=r['eixo'][0][0]; w=r['meia'][0][0]
    for z in ([15.2] if r.get('fecha') else [-15.2,15.2]): bar.append(dict(rua=r['nome'],x=[x-w,x+w],z=z,pecas='cavalete e cone; agente de trânsito na esquina'))
cam=[c for c in MI['coisas'] if c['tipo']=='camelo']; ordem=sorted(range(len(cam)),key=lambda i:(-len(cam[i]['dias']),i))
J=dict(formato='horario-1',de='campo/obra/dados/masp.json',sobre='O que muda no trecho do MASP por dia da semana e hora. Feriado = domingo. Leia `linha[dia][hora]`; o resto explica e dá os lugares.',
 AVISO_feira=dict(existe_hoje=False,resumo='A feira de antiguidades NÃO está mais no vão do MASP. Saiu quando a Prefeitura passou o vão ao museu, no fim de 2024. As fontes discordam do endereço novo (Rua Ministro Rocha Azevedo, Parque Mário Covas, Rua Pamplona), todos fora do nosso trecho.',antes='domingo, das 10h às 17h, desde 1979',no_jogo='vão sem feira, para ser São Paulo de hoje. Se o Victor quiser a feira por saudade, é escolha de jogo e não retrato.',fontes=F['feira']),
 vao_hoje=dict(tem=['mesa','cadeira','espreguiçadeira','luz','às vezes instalação de arte ou show do museu'],por_hora='estimado: mesa e cadeira das 10h ao fechar do museu; à noite recolhe e fica a luz e o segurança',segunda='museu fechado: vão com pouca gente sentada',fonte=F['vao']),
 linha=linha,
 domingo=dict(fecha=9,abre=16,antes='das 8h às 9h os cavaletes entram e o último ônibus passa',depois='das 16h às 16h30 a pista esvazia do meio para fora; o camelô vai para a calçada; fica copo, folheto e coco',asfalto='bicicleta, patins, skate, criança, cachorro, roda de música; quem corre vai pela beirada',ponto_de_onibus='vazio; quem espera foi avisado do desvio',barreiras=bar,barreiras_base='estimado: a Prefeitura só diz que a CET sinaliza',lixo='triplica o papel das 13h às 19h; varrição passa depois das 16h'),
 camelos=dict(posicoes=[dict(x=cam[i]['x'],z=cam[i]['z'],giro=cam[i]['giro'],vende=cam[i]['vende']) for i in ordem],como='ligue os N primeiros, com N = linha[dia][hora].camelo',nota='no domingo aberto, puxe metade para o asfalto, a 2 m da guia',base='domingo: 169 na avenida inteira dão uns 12 no trecho; dia útil e curva: estimado'),
 artistas=dict(posicoes=[dict(x=-20,z=10.5,som='amplificado',plateia=55),dict(x=22,z=-10.5,som='amplificado',plateia=55),dict(x=62,z=10.0,som='só acústico',plateia=25)],fora_do_domingo=dict(x=-30,z=20.5,som='só acústico',plateia=12),como='ligue os N primeiros; fora do domingo use `fora_do_domingo`',regra=F['arte']['diz'],base='43 atividades numa tarde em 2,7 km dão 3 no trecho; 2.380 espectadores dão 55 por roda (LabMob)'),
 fila_museu=dict(linha=[[-38,22.6],[-8,22.6]],por_metro=1.6,base='tamanho estimado; dia e hora grátis são do museu. O ingresso é com hora marcada, então a fila anda em ondas de meia em meia hora',lugar='escolha nossa: encostada no lado do museu, fora da faixa livre'),
 ciclista=dict(rota=[dict(quando='avenida com carro',z=0,nota='ciclovia do canteiro, dois sentidos'),dict(quando='domingo aberto',z=[-12,12],nota='ciclovia e asfalto')],tipo=dict(comum=.87,servico_ou_entrega=.06,aluguel=.06,eletrica=.01),tipo_nota='de 2015 (Ciclocidade); hoje há mais entregador e elétrica: suba os dois a gosto',base='dia útil: curva de 2015 na média de 2019; domingo: 70 a cada 5 minutos; sábado: estimado',nota='hora de pico: uma bicicleta a cada 8 segundos'),
 portas=dict(horario={k:dict(util=v[0],sabado=v[1],domingo=v[2]) for k,v in P.items()},base='estimado, menos museu e parque',fechada='porta de enrolar arriada no térreo de rua; em torre, vidro apagado e grade de correr. No domingo a maior parte das torres está fechada: 1 segurança atrás do vidro',nota='hora acima de 24 é madrugada do dia seguinte'),
 fontes=F,estimado='Camelô em dia útil e sábado, tamanho da fila, artista fora do domingo, portas, barreiras e tudo que não cita fonte.')
for d in D:
    for x in linha[d]:
        assert x['camelo']<=len(cam) and x['artista']<=3
        if d=='segunda': assert not x['museu']
json.dump(J,open('../dados/masp-por-hora.json','w'),ensure_ascii=False,separators=(',',':'))
for d in ('segunda','terca','sexta','sabado','domingo'):
    for h in (8,12,15,18,20): x=linha[d][h]; print(d[:3],h,{k:x[k] for k in x if k not in('h','portas_abertas')},len(x['portas_abertas']))
print(len(cam),bar)
