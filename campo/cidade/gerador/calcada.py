"""Inventário das coisas pequenas da calçada. Grava ../dados/calcada-inventario.json. base: medido (contei na foto livre) | regra (lei ou manual) | estimado (chute nosso, à mostra)."""
import json
F={
 'cet48':dict(t='CET, Boletim Técnico 48, Nova Paulista',u='https://www.cetsp.com.br/media/115063/btcetsp48.pdf'),
 'dec59671':dict(t='Decreto municipal 59.671/2020, calçadas',u='https://saopaulo.sp.leg.br/iah/fulltext/decretos/D59671.pdf'),
 'dec22709':dict(t='Decreto municipal 22.709/1986, bancas',u='https://www.normasbrasil.com.br/norma/decreto-22709-1986-sao-paulo_344165.html'),
 'arvore':dict(t='Manual Técnico de Arborização Urbana, Prefeitura de São Paulo (2ª ed.)',u='https://www.mobilize.org.br/midias/pesquisas/manual-tecnico-de-arborizacao-urbana.pdf'),
 'labmob':dict(t='Avaliação de impacto da Paulista Aberta, LabMob/UFRJ e ITDP, 2019',u='https://www.mobilize.org.br/midias/pesquisas/maioria-aprova-paulista-aberta-segundo-estudo.pdf'),
 'amb2017':dict(t='Notícia de 12/01/2017 sobre a retirada de cerca de cem ambulantes da Paulista',u='https://www.tnh1.com.br/noticia/nid/doria-tira-100-camelos-da-avenida-paulista-em-dez-dias/'),
 'tolegal':dict(t='Prefeitura: venda porta a porta, vias restritas',u='https://prefeitura.sp.gov.br/w/noticia/prefeitura-autoriza-comercio-ambulante-porta-a-porta-pela-primeira-vez-em-sao-paulo'),
 'jardim':dict(t='Prefeitura, projeto Jardim MASP, 03/06/2026',u='https://prefeitura.sp.gov.br/documents/d/licenciamento/jardim-masp-pdf')}
def foto(a,b,l,d): return dict(t=a,autor=b,licenca=l,data=d,u='https://commons.wikimedia.org/wiki/File:'+a.replace(' ','_'))
F.update(f_par=foto('Calçada em Direçao ao MASP - Av Paulista - Sao Paulo - panoramio.jpg','Paulo Humberto','CC BY-SA 3.0','2009-10-24'),f_par2=foto('Calçada da Av Paulista - Sao Paulo SP - panoramio.jpg','Paulo Humberto','CC BY-SA 3.0','2009-10-24'),
 f_2026=foto('Trianon-Masp metro station (Linha 2-Verde), SP, 2026-01-20 (13).jpg','Jcornelius','CC BY-SA 4.0','2026-01-20'),f_2025=foto('Avenida Paulista 2025 02.jpg','ProtoplasmaKid','CC BY-SA 4.0','2025-11-29'),
 f_banca=foto('Banca avenida paulista são paulo.JPG','Vitor Leite','CC BY-SA 3.0','2013-11-01'),f_esq=foto('Rua Augusta esq Luis Coelho.jpg','FrancisW','CC BY-SA 3.0','2009-11-26'),
 f_aug=foto('Rua Augusta, Sao Paulo city.jpg','Wilfredo Rodríguez (Wilfredor)','CC0','2017-05-14'),f_poste=foto('Poste na Rua Augusta.jpg','Liquidlovesz','CC BY-SA 4.0','2018-05-04'))
def it(tipo,q,base,fonte,d,motivo,**k): return dict(tipo=tipo,por_10m=q,base=base,fonte=fonte,da_guia_m=d,motivo=motivo,**k)
paul=lambda lado:[
 it('tampa_ret',3.2,'medido',['f_par','f_par2'],[1.2,8.6],'caixa de telefonia, dados e energia: na Paulista os cabos vão por baixo, e cada empresa tem a sua',tam=[.70,.45],faixa_medida=[2.5,4.5],nota='ferro com relevo; umas com borda de concreto claro. Costumam vir em fila de 2 ou 3, na mesma linha'),
 it('tampa_redonda',1.8,'medido',['f_par','f_par2'],[.8,7.5],'poço de visita de esgoto, água de chuva e telefonia',tam=[.80,.80],faixa_medida=[1.2,2.5]),
 it('corte',1.3,'medido',['f_par','f_par2'],[2.0,8.0],'o concreto foi serrado e refeito para mexer na rede; a lei manda refazer sem remendo, e por isso o corte é um retângulo limpo, com junta escura',tam=[1.65,1.5],faixa_medida=[1.2,1.5],regra='dec59671 art. 16',nota='o tom de dentro é quase igual ao de fora: o que aparece é a junta'),
 it('junta',2.5,'estimado',['f_par2'],[0,10.2],'junta do concreto moldado no local, para ele não trincar sozinho',nota='linha transversal fina, a cada 4 m; vira risco escuro de sujeira'),
 it('piso_tatil',1,'medido',['f_par','f_par2','f_2026'],[5.6,6.0],'guia quem não enxerga pela faixa livre',unidade='faixa contínua',tam=[10,.40],nota='claro sobre concreto cinza médio; é o desenho mais forte do chão. Alerta (bolinha) onde muda de direção'),
 it('poste',.31,'estimado',[],[.7,.7],'iluminação; sem fio aéreo',ja_existe=True),
 it('totem_semaforo',0,'medido',['cet48','f_par'],[.8,1.4],'a reforma juntou semáforo, placa de rua e placa de trânsito num totem preto só: foram 51 na avenida',por_travessia=2,tam=[.45,.25,4.0]),
 it('lixeira',.22,'regra',['dec59671'],[.5,.8],'gente que come andando; mais perto de ponto e de esquina',ja_existe=True,regra='pequeno porte: a 5 m da esquina e a 50 cm da guia'),
 it('banca',.05,'regra',['dec22709','dec59671','cet48','f_banca'],[.5,5.5],'concessão antiga; hoje vende mais bala, capinha e água do que jornal',ja_existe=True,tam=[6,5],regra='até 6 x 5 m, cinza ou aço escovado, a 15 m da esquina e a 200 m de outra; não pode na frente de ponto, banco, escola ou hospital'),
 it('ponto',.05,'estimado',[],[1.0,2.5],'corredor de ônibus',ja_existe=True),
 it('bicicleta',.25,'estimado',[],[.5,1.2],'presa em poste, grade ou paraciclo por quem trabalha perto; de aplicativo, parada de qualquer jeito',onde='junto de poste, placa ou grade'),
 it('camelo',.18,'medido',['amb2017'],[1.2,4.4],'fluxo de gente e metrô na porta; em dia útil é irregular, então monta leve e desmonta rápido',por_dia=dict(util=.18,sabado=.5,domingo=.34),aglomera=dict(perto_de='vão e metrô',por_10m=1.5,base='medido',fonte='f_2025',nota='uns 6 guarda-sóis em uns 40 m, sábado, meio-dia'),regra='tolegal: na Paulista a venda de rua é restrita',nota='util = cem ambulantes em 5 km de calçada; domingo = 169 contados na avenida inteira (labmob, tabela difícil de ler)'),
 it('cabo',0,'medido',['f_par','f_par2','f_2025'],None,'rede enterrada: nenhuma das fotos mostra fio cruzando a calçada',nota='só some: não ponha fiação aérea na Paulista'),
 it('raiz',.15 if lado=='par' else .3,'regra',['arvore'],[.6,2.2],'árvore grande em canteiro pequeno levanta a borda',onde='só em volta de árvore já plantada, até 1,6 m do tronco',regra='canteiro de 60 cm no mínimo; o manual pede 2 a 3 m² de terra'),
 it('chiclete',130,'medido',['f_par','f_par2'],[.4,9.8],'pisado, gruda a poeira e fica preto; ninguém raspa',por_m2=[1.0,1.7],tam=[.025,.045],nota='contei 14 em 13 m² e uns 30 em 17 m². Sobre a faixa tátil clara aparecem 4 vezes mais. Mais perto de ponto, metrô e banca',desenho='textura, nunca geometria'),
 it('papel_miudo',25,'medido',['f_par'],[.3,9.8],'bituca, canhoto de cartão, papel de bala',por_m2=[.2,.4],tam=[.02,.05],nota='6 pontos claros em 18 m²; junta na guia, na grade da tampa e no pé da parede',desenho='textura'),
 it('papel',.5,'estimado',[],[.1,9.8],'copo, folheto, sacola: a varrição passa todo dia, então é pouco',por_hora='dobra das 17h às 22h e no domingo'),
 it('adesivo',3,'estimado',['f_par'],None,'totem e orelhão levam adesivo e caneta; limpam mais do que na Augusta',onde='por totem, poste ou orelhão')]
aug=[
 it('tampa_ret',2,'medido',['f_aug'],[.3,2.2],'registro de água e caixa de telefonia de cada prédio',tam=[.45,.45],nota='uma delas com moldura pintada de amarelo e vermelho: é registro de incêndio do prédio'),
 it('tampa_redonda',.4,'estimado',[],[.6,1.8],'poço de visita; na Augusta a maioria fica na pista',tam=[.60,.60]),
 it('corte',.8,'estimado',[],[.2,2.4],'conserto de cano: tiram os blocos e fecham com cimento',tam=[.9,.7],regra='dec59671 art. 16 proíbe remendo; na prática ele está lá'),
 it('guia_quebrada',.6,'medido',['f_aug','f_esq'],[0,0],'roda de caminhão e ônibus sobe na guia',tam=[.4,.12],nota='quina gasta e remendo de cimento escuro'),
 it('poste',.4,'medido',['f_esq'],[.3,.5],'iluminação em poste de aço fino e braço curvo',ja_existe=True),
 it('placa',.4,'medido',['f_aug','f_esq'],[.3,.5],'proibido estacionar, velocidade, nome de rua',ja_existe=True),
 it('lixeira',.13,'regra',['dec59671'],[.5,.7],'poucas: o lixo de bar vai no saco, na guia, à noite',ja_existe=True),
 it('saco_de_lixo',.5,'estimado',[],[.2,.7],'loja e prédio põem o lixo na guia para o caminhão',por_hora='só das 19h à meia-noite',onde='em frente a restaurante, bar e portaria, de 1 a 4 sacos juntos'),
 it('bicicleta',.5,'medido',['f_aug'],[.3,.6],'sem paraciclo, prende na placa',onde='junto de poste ou placa',nota='uma em 10 m, numa foto só: usei a metade'),
 it('camelo',.1,'estimado',[],[.4,1.4],'calçada estreita não dá barraca: é caixa de isopor, pano ou bandeja',por_dia=dict(util=.1,sabado=.25,domingo=.1),por_hora='mais das 18h às 2h, perto da esquina com a Paulista'),
 it('cabo',4,'medido',['f_esq'],None,'rede de telefonia e ramal de prédio',unidade='fios que se veem de uma vez, não por 10 m',faixa_medida=[2,6],nota='A FOTO DA LUÍS COELHO MOSTRA POUCOS FIOS FINOS, e não o embaraço grosso. É de 2009: vale conferir de olho'),
 it('raiz',.5,'regra',['arvore'],[.3,1.6],'calçada de 2,5 m para árvore de porte médio: o bloco solta e sobe',onde='só em volta de árvore já plantada, até 1,2 m do tronco'),
 it('chiclete',60,'estimado',['f_par2'],[.2,2.5],'fila de bar, ponto e porta de loja',por_m2=[2,3],tam=[.025,.045],desenho='textura'),
 it('papel_miudo',18,'estimado',[],[0,2.5],'bituca na frente de bar, papel junto na sarjeta',tam=[.02,.05],desenho='textura'),
 it('papel',1,'estimado',[],[-.3,2.5],'folheto de festa, copo, guardanapo de pastel',por_hora='triplica das 22h às 5h'),
 it('adesivo',9,'medido',['f_esq','f_poste'],None,'a noite da Augusta se anuncia no poste: lambe-lambe por cima de lambe-lambe',onde='por poste ou placa, de 0,8 a 2,6 m de altura',faixa_medida=[5,14])]
J=dict(formato='calcada-1',sobre='Coisas pequenas da calçada, por 10 m de um lado da rua. Posições prontas em miudeza-masp.json e miudeza-quadra1.json.',
 como_medi='Fotos de licença livre, só olhadas: nenhuma entra no jogo. Pus o chão da foto em planta (câmera a 1,60 m) e contei. Erro de uns 30%. São duas fotos de 2009, perto de esquina: no meio da quadra deve ter menos tampa, por isso o valor de uso fica no meio da faixa medida.',
 piso=dict(paulista=dict(tipo='concreto moldado no local, cinza médio, liso, sem placa',fonte=['f_par','f_par2','f_2026'],
  alvo=dict(piso_dividido_pela_faixa_tatil=[.45,.57],albedo_do_piso=[.22,.31],cor_srgb=['#828282','#989898'],saturacao_max=.08,variacao=.12,faixa_tatil=dict(cor='cinza muito claro, quase branco; nunca amarelo',albedo=[.45,.55],larg=.40),junta='serrada, fina, a cada uns 4 m; não é placa de 1 m'),
  como_ler_o_alvo='renderize ao sol, passe para luz linear, divida o piso pela faixa: a razão não depende da exposição. variacao = (p90 - p10) / mediana num pedaço limpo de sol. O albedo supõe faixa de concreto branco entre 0,45 e 0,55.',
  corrige='eu tinha escrito grafite, que sugere quase preto. Pela medida é cinza médio; parece escuro porque a faixa ao lado é clara',nota='é assim desde a reforma de 2008. Mosaico português preto e branco é a Paulista de antes: não usar'),augusta=dict(tipo='bloco de concreto retangular cinza-escuro, uns 20 x 10 cm',fonte=['f_aug'],nota='foto de duas quadras abaixo; a esquina da Luís Coelho tem piso miúdo cinza e tátil amarelo')),
 regras=dict(faixa_de_servico_min_m=.7,faixa_livre_min_m=1.2,faixa_livre_min_parte=.5,esquina_livre_m=5,banca_esquina_m=15,recuo_da_guia_m=.5,altura_livre_m=2.1,grelha_vao_max_m=.015,arvore_a_arvore_m=[5,8,12],arvore_a_poste_m=[3,4,5],arvore_a_tampa_m=[2,2,3],fonte=['dec59671','arvore']),
 trechos={'paulista-par':dict(nome='lado do MASP, nº 1480 a 1640',itens=paul('par')),'paulista-impar':dict(nome='lado do Trianon',nota='medido do lado par e repetido aqui',itens=paul('impar')),'augusta':dict(nome='primeira quadra, os dois lados',itens=aug)},fontes=F)
json.dump(J,open('../dados/calcada-inventario.json','w'),ensure_ascii=False,indent=1)
