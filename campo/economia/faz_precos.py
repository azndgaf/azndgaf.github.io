import json,sys
P='https://www.procon.sp.gov.br/wp-content/uploads/'
F={'cb':(P+'2026/10/CB-setembro-2026-com-comparativo-anual.pdf','2026-09-30','oficial'),
'die':('https://inflacaodosalimentos.com.br/preco-dos-alimentos/','2026-11-30','secundaria'),
'pad':('https://saborcidade.com/noticias/pingado-padaria-sobe-15-por-cento-procon-sp-pao-frances-24-reais-2026','2026-10-16','secundaria'),
'pad25':(P+'2025/10/Relatorio-Produtos-Padaria-NP-2025.pdf','2025-09-26','oficial'),
'rem':(P+'2026/06/Relatmedicamentos2026NP.pdf','2026-05-20','oficial'),
'pf':('https://abcagora.com.br/2026/12/09/preco-prato-feito-sobe-sao-paulo-procon/','2026-10-31','secundaria'),
'quilo':(P+'2026/07/Pesquisa-Restaurantes-div-julho26.pdf','2026-06-30','oficial'),
'exe':(P+'2026/03/Relatorio_restaurantes_mar_2026.pdf','2026-02-28','oficial'),
'lan':('https://midiapaulistana.com.br/cardapio-mcdonalds-com-precos/','2026-12-10','secundaria'),
'carna':('https://tvtnews.com.br/carnaval-2026-sao-paulo-divulga-precos-de-bebidas/','2026-01-28','secundaria'),
'cerv':('https://indice.custoporprato.com.br/categorias/cerveja/SP','2026-09-26','secundaria'),
'anp':('https://precodabomba.com.br/sp/sao-paulo/','2026-12-19','secundaria'),
'bus':('https://otimizapro.com/tarifas-sp-2026','2026-10-19','secundaria'),
'int':('https://mobilidadesampa.com.br/2026/01/valores-tarifas-sao-paulo/','2026-01-06','secundaria'),
'taxi':('https://prefeitura.sp.gov.br/w/corrida-de-t%C3%A1xi-na-cidade-de-s%C3%A3o-paulo-ter%C3%A1-novos-valores-a-partir-do-dia-11-de-agosto','2025-08-11','oficial'),
'za':('https://www.cnnbrasil.com.br/nacional/sudeste/sp/valor-da-zona-azul-e-reajustado-em-sao-paulo-confira-novo-valor/','2026-01-20','secundaria'),
'patio':('https://quantocustaservicos.com.br/servico-guincho-sao-paulo-preco/','2026-07-31','secundaria'),
'multa':('https://doutormultas.com.br/tabela-multas-atualizada/','2026-12-28','secundaria'),
'alu':('https://forbes.com.br/forbes-money/forbes-real-estate/2026/12/preco-aluguel-sao-paulo-fipezap-novembro/','2026-11-30','secundaria'),
'm2':('https://www.zimoveis.com.br/blog/mercado/valor-metro-quadrado-por-bairro-sp/','2026-11-30','secundaria'),
'com':('https://gazetamercantil.com/alugueis-comerciais-novembro-2026-fipezap','2026-11-30','secundaria'),
'uno':('https://www.tabelafipebrasil.com/carros/FIAT/modelo/UNO-MILLE/2005','2026-12-01','secundaria'),
'gol':('https://www.webmotors.com.br/tabela-fipe/carros/volkswagen/gol/2010/10-mi-8v-flex-4p-manual-gv','2026-12-01','secundaria'),
'ri':('https://www.riachuelo.com.br/masculino','2026-12-28','uma_loja'),
'ri2':('https://www.riachuelo.com.br/campanha/r/lp/masculino/novidades/basicos','2026-12-28','uma_loja'),
're':('https://www.lojasrenner.com.br/ashua/c/jeans/-/https:/www.lojasrenner.com.br/p204','2026-12-28','uma_loja'),
'ri3':('https://www.riachuelo.com.br/outlet/masculino','2026-12-28','uma_loja')}
L=[]
def a(id,nome,loja,preco,base,f,faixa=None,un='unidade',conf=None,obs=None):
    u,d,c=F[f]; x=dict(id=id,nome=nome,marca=None,loja_tipo=loja if isinstance(loja,list) else [loja],unidade=un,preco=preco,faixa=faixa,base=base,fonte=u,data=d,confianca=conf or c)
    if faixa is None: x['faixa']=[round(preco*.88,2),round(preco*1.15,2)]; x['faixa_estimada']=True
    if obs: x['obs']=obs
    L.append(x)
T=lambda p:[p,p]
# padaria
a('pao_frances_kg','Pão francês','padaria',24.69,'pão francês, média de 50 padarias da capital','pad',[23.91,26.23],'kg')
a('pingado','Pingado',['padaria','lanchonete'],11.11,'café com leite no copo, padaria','pad')
a('cafe_coado','Café coado',['padaria','lanchonete'],6.98,'café coado na xícara, padaria','pad')
a('pao_de_queijo','Pão de queijo',['padaria','lanchonete'],10.32,'pão de queijo, unidade grande','pad')
a('pao_na_chapa','Pão na chapa',['padaria','lanchonete'],7.48,'pão francês na chapa com manteiga','pad',[6.65,8.39])
a('chapa_e_cafe','Pão na chapa com café',['padaria','lanchonete'],14.20,'combinado pão na chapa e café coado','pad')
a('pao_italiano_kg','Pão italiano','padaria',39.17,'pão italiano, padaria','pad',[29.93,46.31],'kg')
V='pesquisa de 2025: trocar quando a de 2026 abrir'
a('misto_quente','Misto quente',['padaria','lanchonete'],21.71,'misto quente de padaria','pad25',[20.30,23.80],obs=V)
a('bauru','Bauru',['padaria','lanchonete'],23.73,'bauru de padaria','pad25',[22.02,26.00],obs=V)
a('cafe_expresso','Café expresso',['padaria','lanchonete'],8.31,'expresso pequeno de padaria','pad25',[7.89,8.56],obs=V)
a('cappuccino','Cappuccino','padaria',9.96,'cappuccino pequeno de padaria','pad25',[9.20,10.76],obs=V)
a('suco_laranja','Suco de laranja',['padaria','lanchonete'],15.35,'suco de laranja no copo, padaria','pad25',[14.27,16.10],obs=V)
a('sonho_kg','Sonho','padaria',66.18,'sonho pequeno, por quilo','pad25',[57.90,80.11],'kg',obs=V)
a('brioche','Pão de brioche','padaria',16.04,'brioche de padaria','pad25',[12.40,18.43],obs=V)
# mercadinho
for i,n,p,un,b in [('arroz_5kg','Arroz, 5 kg',21.27,'pacote','arroz tipo 1'),('feijao_kg','Feijão carioca, 1 kg',8.38,'pacote','feijão carioquinha'),('acucar_5kg','Açúcar, 5 kg',17.67,'pacote','açúcar refinado'),('cafe_po_500','Café em pó, 500 g',23.88,'pacote','café em pó'),('farinha_trigo_kg','Farinha de trigo, 1 kg',4.20,'pacote','farinha de trigo'),('batata_kg','Batata',7.77,'kg','batata'),('cebola_kg','Cebola',7.77,'kg','cebola'),('alho_kg','Alho',31.12,'kg','alho'),('ovos_duzia','Ovos brancos, dúzia',10.20,'caixa','ovos brancos'),('margarina_250','Margarina, 250 g',3.95,'pote','margarina'),('extrato_tomate','Extrato de tomate, 340 g',4.96,'lata','extrato de tomate'),('oleo_900','Óleo de soja, 900 ml',7.71,'garrafa','óleo de soja'),('leite_po_400','Leite em pó, 400 g',17.90,'lata','leite em pó integral'),('leite_litro','Leite, 1 litro',5.76,'caixa','leite UHT'),('pao_de_forma','Pão de forma, 500 g',6.84,'pacote','pão de forma'),('macarrao_500','Macarrão, 500 g',3.31,'pacote','macarrão com ovos'),('biscoito_maisena','Biscoito maisena, 200 g',3.61,'pacote','biscoito maisena'),('biscoito_recheado','Biscoito recheado, 130 g',2.86,'pacote','biscoito recheado'),('biscoito_sal','Biscoito água e sal, 200 g',2.95,'pacote','biscoito água e sal'),('carne_primeira_kg','Carne de primeira',50.71,'kg','carne de primeira'),('carne_segunda_kg','Carne de segunda',33.86,'kg','carne de segunda sem osso'),('frango_kg','Frango inteiro',11.21,'kg','frango resfriado'),('salsicha_kg','Salsicha',13.15,'kg','salsicha avulsa'),('linguica_kg','Linguiça fresca',23.37,'kg','linguiça fresca'),('mucarela_kg','Muçarela fatiada',56.29,'kg','muçarela fatiada'),('presunto_kg','Presunto fatiado',32.51,'kg','presunto fatiado'),('sabao_po_kg','Sabão em pó, 1 kg',11.35,'caixa','sabão em pó'),('sabao_barra','Sabão em barra',3.11,'unidade','sabão em barra'),('agua_sanitaria','Água sanitária, 1 litro',3.83,'garrafa','água sanitária'),('amaciante_2l','Amaciante, 2 litros',8.66,'garrafa','amaciante'),('detergente','Detergente, 500 ml',2.39,'garrafa','detergente líquido'),('multiuso','Limpador multiuso, 500 ml',4.25,'garrafa','limpador multiuso')]:
    a(i,n,'mercadinho',p,b+', média da cesta Procon-SP e DIEESE','cb',un=un)
for i,n,p,un in [('papel_higienico','Papel higiênico, 4 rolos',7.17,'pacote'),('creme_dental','Creme dental, 90 g',5.40,'tubo'),('sabonete','Sabonete, 90 g',2.06,'unidade'),('desodorante','Desodorante spray, 90 ml',11.33,'frasco'),('absorvente','Absorvente, 10 unidades',5.86,'pacote')]:
    a(i,n,['mercadinho','farmacia'],p,n.lower()+', média da cesta Procon-SP e DIEESE','cb',un=un)
a('tomate_kg','Tomate','mercadinho',19.27,'tomate, cesta DIEESE em São Paulo','die',un='kg'); a('banana_duzia','Banana, dúzia','mercadinho',12.17,'banana, cesta DIEESE em São Paulo','die',un='dúzia')
a('manteiga_200','Manteiga, 200 g','mercadinho',13.92,'manteiga a R$ 69,60 o quilo, cesta DIEESE em São Paulo','die',un='pote',conf='calculado',obs='0,2 kg vezes o preço do quilo')
a('cerveja_lata','Cerveja, lata 350 ml','mercadinho',6.43,'mediana de R$ 18,36 por litro em 194 supermercados','cerv',[4.99,8.74],'lata','calculado','0,35 litro vezes o preço do litro; faixa é a metade central dos produtos')
# farmácia: nome genérico, sem dose nem promessa
for i,n,p,fx,b in [('analgesico_gen','Analgésico genérico, caixa',5.80,[2.35,9.14],'dipirona genérica'),('analgesico_ref','Analgésico de marca, caixa',16.82,[12.03,17.64],'Novalgina'),('antitermico_gen','Antitérmico genérico, caixa',8.23,[2.12,13.12],'paracetamol genérico'),('antitermico_ref','Antitérmico de marca, caixa',43.52,[32.18,49.01],'Tylenol'),('antigases_gen','Antigases genérico, caixa',6.83,[1.79,16.32],'simeticona genérica'),('antigases_ref','Antigases de marca, caixa',32.83,[22.91,35.51],'Luftal')]:
    a(i,n,'farmacia',p,b+', 10 farmácias da capital','rem',fx,'caixa')
# lanchonete e restaurante
a('prato_feito','Prato feito',['lanchonete','restaurante'],40.55,'prato feito, média de 194 casas da capital','pf',[34.90,43.28],'prato',obs='máximo é a média do Centro; mínimo estimado')
a('por_quilo','Comida por quilo','restaurante',89.34,'self-service por quilo, 143 casas','quilo',un='kg')
a('buffet_livre','Bufê à vontade','restaurante',59.87,'self-service a preço fixo, 67 casas','quilo',un='pessoa')
a('executivo_frango','Executivo de frango',['lanchonete','restaurante'],42.98,'prato executivo de frango, 130 casas','exe',un='prato')
a('lanche_carne','Hambúrguer duplo','lanchonete',33.90,'Big Mac','lan',[22.90,35.90]); a('combo_lanche','Combo de hambúrguer, batata e bebida','lanchonete',38.90,'McOferta Big Mac','lan',[35.00,44.00])
a('agua_500','Água, 500 ml',['ambulante','lanchonete','mercadinho'],5.00,'preço sugerido a ambulante no Carnaval de São Paulo','carna',[3.50,9.50],'garrafa',obs='máximo é o preço cobrado no autódromo em nov/2026'); a('cerveja_rua','Cerveja de ambulante','ambulante',7.00,'preço sugerido a ambulante no Carnaval de São Paulo','carna',[7.00,10.00],'lata')
# roupa
O='uma loja só: faltam duas para fechar a média pedida'
a('camiseta','Camiseta de algodão','roupa',64.95,'média de Riachuelo 69,99 e Renner 59,90','ri2',[29.90,99.99],conf='duas_lojas',obs='falta uma loja para fechar a média pedida. Renner: https://www.lojasrenner.com.br/b?Ntt=camiseta+masculina')
a('kit_4_camisetas','Kit com 4 camisetas','roupa',119.99,'kit masculino Riachuelo','ri',[119.99,169.87],'kit',obs=O); a('calca_jeans','Calça jeans reta','roupa',159.99,'calça Pool Riachuelo','ri',[99.00,199.99],obs=O); a('moletom','Moletom canguru','roupa',169.90,'moletom Renner','re',[149.90,199.90],obs=O); a('camisa_social','Camisa social','roupa',139.99,'camisa social Riachuelo, preço cheio','ri3',[65.99,159.99],obs=O)
# posto, transporte, rua
a('gasolina_l','Gasolina comum','posto',6.38,'média de 210 postos da capital, ANP','anp',[5.49,8.97],'litro'); a('etanol_l','Etanol','posto',4.29,'média da capital, ANP','anp',[3.74,5.99],'litro'); a('diesel_l','Diesel S10','posto',7.13,'média da capital, ANP','anp',[6.29,9.19],'litro')
a('onibus','Passagem de ônibus','transporte',5.30,'tarifa municipal','bus',T(5.30),'viagem',conf='tabelado'); a('metro','Passagem de metrô','transporte',5.40,'tarifa do metrô e trem','bus',T(5.40),'viagem',conf='tabelado'); a('integracao','Ônibus com metrô','transporte',9.38,'integração','int',T(9.38),'viagem',conf='tabelado')
a('taxi_bandeirada','Táxi, bandeirada','transporte',6.55,'tarifa do táxi comum','taxi',T(6.55),'corrida',conf='tabelado',obs='ainda em vigor, conferida em nov/2026'); a('taxi_km','Táxi, quilômetro','transporte',4.80,'tarifa do táxi comum','taxi',T(4.80),'km',conf='tabelado',obs='bandeira 2 soma 30% à noite, domingo e feriado'); a('taxi_hora','Táxi, hora parada','transporte',55.50,'tarifa do táxi comum','taxi',T(55.50),'hora',conf='tabelado')
a('zona_azul','Zona Azul','rua',6.95,'cartão de 1 hora','za',T(6.95),'hora',conf='tabelado')
a('guincho_remocao','Remoção ao pátio','patio',422.62,'Detran-SP, infração administrativa','patio',T(422.62),conf='tabelado'); a('patio_liberacao','Liberação do pátio','patio',20.82,'Detran-SP','patio',T(20.82),conf='tabelado'); a('patio_dia','Diária do pátio','patio',40.72,'Detran-SP','patio',T(40.72),'dia',conf='tabelado')
for i,n,p in [('multa_leve','Multa leve',88.38),('multa_media','Multa média',130.16),('multa_grave','Multa grave',195.23),('multa_gravissima','Multa gravíssima',293.47)]: a(i,n,'multa',p,'Código de Trânsito, art. 258','multa',T(p),conf='tabelado')
# casa e carro
a('aluguel_m2','Aluguel, metro quadrado','imovel',66.54,'média da capital, FipeZap','alu',[45.00,100.50],'m² ao mês',obs='máximo é a média de Pinheiros; mínimo estimado'); a('aluguel_ponto_m2','Aluguel de ponto comercial, metro quadrado','imovel',63.69,'salas comerciais na capital, FipeZap','com',un='m² ao mês')
a('kitnet_mes','Kitnet de 25 m², aluguel','imovel',1663.50,'25 m² vezes a média da capital','alu',[1125.00,2512.50],'mês','calculado'); a('apto_paulista','Apartamento de 45 m² junto da Paulista','imovel',584865.00,'45 m² a R$ 12.997, média da Bela Vista, FipeZap','m2',[553050.00,650000.00],conf='calculado')
a('carro:fiasco-um','Fiasco Um 2005','carro',16765.00,'FIPE Uno Mille 1.0 4p 2005','uno',[14344.00,16765.00]); a('carro:tor-quintal','Tor Quintal 2010','carro',26203.00,'FIPE Gol 1.0 G.V 4p 2010','gol',[22151.00,30134.00])
assert len({x['id'] for x in L})==len(L)
for x in L: assert x['faixa'][0]<=x['preco']<=x['faixa'][1],x['id']
R={'piso_paulista_mes':dict(valor=1874.36,base='piso regional de São Paulo, desde 1/6/2026',fonte='https://www.barbieriadvogados.com/salario-minimo-regional-2026/',data='2026-06-01'),
'entregador_hora':dict(valor=19.5,faixa=[17,22],bruto=31.33,base='líquido por hora, Cebrap para a Amobitec, 2023 e 2024; a PNAD do IBGE dá menos, R$ 11,40',fonte='https://amobitec.org/cresce-35-o-numero-de-motoristas-e-18-os-entregadores-que-trabalham-com-apps-no-brasil-revela-cebrap/',data='2024-04-30'),
'motorista_hora':dict(valor=23,faixa=[19,27],bruto=47,base='líquido por hora, Cebrap para a Amobitec, 2023 e 2024',fonte='https://amobitec.org/cresce-35-o-numero-de-motoristas-e-18-os-entregadores-que-trabalham-com-apps-no-brasil-revela-cebrap/',data='2024-04-30')}
json.dump({'sobre':'Preços em reais, São Paulo. `base` cita produto real só como medida e NUNCA aparece no jogo. `marca` fica nula até o Marca preencher.','confianca':{'oficial':'documento de quem mediu','secundaria':'página que republica o número oficial ou de mercado','tabelado':'preço fixo por lei ou tarifa, igual em toda parte','duas_lojas':'média de duas lojas; falta a terceira','uma_loja':'só uma loja; provisório','calculado':'conta feita sobre um preço com fonte'},'faixa_estimada':'true quando a fonte só dá a média: a faixa é -12% a +15%, estimativa','itens':L,'renda':R},open((sys.argv[1] if len(sys.argv)>1 else __file__.replace('faz_precos.py','precos.json')),'w'),ensure_ascii=False,indent=1)
import collections; print(len(L),collections.Counter(x['confianca'] for x in L),sum(1 for x in L if x.get('faixa_estimada')))
