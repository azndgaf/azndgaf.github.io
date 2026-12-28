import json,sys
P='https://www.procon.sp.gov.br/wp-content/uploads/'
F={'cb':(P+'2026/10/CB-setembro-2026-com-comparativo-anual.pdf','2026-09-30','oficial'),
'die':('https://inflacaodosalimentos.com.br/preco-dos-alimentos/','2026-11-30','secundaria'),
'pad_':('https://saborcidade.com/noticias/pingado-padaria-sobe-15-por-cento-procon-sp-pao-frances-24-reais-2026','2026-10-16','secundaria'),
'pad26':(P+'2026/10/Relatorio-Padaria-2026-NP.pdf','2026-09-23','oficial'),
'coxa':('https://www.hojeemdia.com.br/minas/vai-viajar-nas-ferias-cafezinho-no-aeroporto-de-confins-custa-300-a-mais-que-na-rodoviaria-de-bh-1.1145350','2026-12-21','secundaria'),
'refri':('https://legislacao.fazenda.sp.gov.br/Paginas/Portaria-SRE-27-de-2026.aspx','2026-07-01','oficial'),
'namo':('https://goias.gov.br/procon/wp-content/uploads/sites/19/2026/06/Relatorio-Pesquisa-de-Precos-Dia-dos-Namorados-2026-1.pdf','2026-05-28','oficial'),
'pais':(P+'2026/07/Relatorio-Dia-dos-Pais-2026-NP.pdf','2026-07-21','oficial'),
'idc':('https://canaltech.com.br/smartphone/preco-medio-dos-celulares-subiu-88-em-um-ano-no-brasil-aponta-idc/','2025-03-31','secundaria'),
'maes':('https://www.correiodamanha.com.br/economia/2026/05/282481-dia-das-maes-pesquisa-aponta-variacao-de-precos-de-ate-67-em-presentes.html','2026-04-30','secundaria'),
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
PL=['padaria','lanchonete']; E='média das médias das cinco regiões da capital, 50 padarias'
for i,n,l,p,b,fx,un in [('pao_frances_kg','Pão francês','padaria',24.69,'pão francês',[23.91,26.23],'kg'),('pao_integral_kg','Pão francês integral','padaria',32.82,'pão francês integral',[27.70,38.77],'kg'),('pingado','Pingado',PL,11.08,'café com leite no copo',[9.46,12.83],'unidade'),('cafe_coado','Café coado',PL,6.98,'café coado na xícara',[5.93,7.71],'unidade'),('pao_de_queijo','Pão de queijo',PL,10.32,'pão de queijo, unidade grande',[9.21,11.08],'unidade'),('pao_na_chapa','Pão na chapa',PL,7.48,'pão francês na chapa com manteiga',[6.65,8.39],'unidade'),('chapa_e_cafe','Pão na chapa com café',PL,14.20,'pão na chapa e café coado na xícara',[12.61,15.55],'unidade'),('pao_italiano_kg','Pão italiano','padaria',39.17,'pão italiano',[29.93,46.31],'kg'),('misto_quente','Misto quente',PL,22.97,'misto quente',[21.05,25.22],'unidade'),('misto_e_cafe','Misto quente com café',PL,28.85,'misto quente e café coado na xícara',[26.98,31.34],'unidade'),('bauru','Bauru',PL,25.46,'bauru',[22.97,27.24],'unidade'),('cafe_expresso','Café expresso',PL,8.78,'expresso pequeno',[7.99,9.33],'unidade'),('cappuccino','Cappuccino','padaria',10.83,'cappuccino pequeno',[10.47,11.51],'unidade'),('suco_laranja','Suco de laranja',PL,16.40,'suco de laranja no copo',[14.80,17.52],'unidade'),('sonho_kg','Sonho','padaria',73.44,'sonho pequeno, por quilo',[68.62,80.82],'kg'),('brioche_kg','Pão de brioche','padaria',51.96,'brioche, por quilo',[40.44,61.56],'kg')]: a(i,n,l,p,b+' de padaria, '+E,'pad26',fx,un)
a('brioche','Pão de brioche','padaria',5.20,'100 g de brioche a 51,96 o quilo','pad26',[4.04,6.16],conf='calculado')
a('coxinha','Coxinha',PL,10.99,'meio entre a média da rodoviária de Belo Horizonte, 7,00, e a do aeroporto, 14,98','coxa',[7.00,14.98],conf='calculado',obs='FORA DE SÃO PAULO: não achei pesquisa de coxinha na capital')
a('refrigerante_lata','Refrigerante, lata',['mercadinho','lanchonete'],4.92,'Coca-Cola 350 ml, preço final em São Paulo','refri',un='lata',obs='tabela da Fazenda paulista para o ICMS, com base em pesquisa de preço; na lanchonete costuma ser mais caro'); a('refrigerante_2l','Refrigerante, 2 litros','mercadinho',12.38,'Coca-Cola PET 2 litros, preço final em São Paulo','refri',un='garrafa',obs='marca de bairro sai de 3,67 a 5,45 na mesma tabela')
a('perfume_popular','Perfume popular, 100 ml','cosmetico',90.17,'Vodka Wild, média de seis sites, Procon-SP','pais',[78.90,109.99],'frasco'); a('perfume_importado','Perfume importado, 125 ml','cosmetico',278.95,'perfume masculino importado de 125 ml, média de seis sites, Procon-SP','pais',[179.90,377.00],'frasco')
a('creme_corpo','Creme para o corpo, 250 g',['cosmetico','farmacia'],131.90,'creme Lily 250 g, meio entre o menor e o maior preço, Procon-RJ','maes',[118.90,144.90],'pote','calculado',obs='preço de loja virtual que atende o Rio'); a('kit_cabelo','Kit para cabelo',['cosmetico','farmacia'],86.81,'trio Lola Rapunzel, meio entre o menor e o maior preço, Procon-RJ','maes',[64.99,108.63],'kit','calculado',obs='preço de loja virtual que atende o Rio')
a('tenis_casual','Tênis casual',['calcado','roupa'],349.00,'Adidas Grand Court 2.0, meio entre o menor e o maior preço, Procon Goiás','namo',[299.00,399.00],'par','calculado',obs='pesquisa em Goiânia, em redes nacionais'); a('tenis_corrida','Tênis de corrida','calcado',919.38,'Adidas Adizero Drive RC, preço médio, Procon Goiás','namo',[899.00,999.00],'par',obs='pesquisa em Goiânia, em redes nacionais')
a('camisa_time','Camisa de time',['calcado','roupa'],289.99,'camisa do Corinthians 25/26, meio entre o menor e o maior preço, Procon Goiás','namo',[179.99,399.99],conf='calculado',obs='pesquisa em Goiânia, em redes nacionais')
a('celular_entrada','Celular simples, 128 GB','eletro',1069.00,'meio das faixas de Galaxy A07 e Moto G06, Procon Goiás','namo',[632.70,1499.90],conf='calculado',obs='pesquisa em Goiânia; o menor preço é de loja virtual'); a('celular_medio','Celular','eletro',2557.00,'preço médio de celular vendido no Brasil, IDC, 1º trimestre de 2025','idc',obs='número de março de 2025: o mais novo que achei para o Brasil')
a('relogio_inteligente','Relógio inteligente','eletro',397.76,'Redmi Watch 5 Active, média de seis sites, Procon-SP','pais',[298.99,444.43]); a('furadeira','Furadeira e parafusadeira','eletro',161.83,'WAP BPF-12K3, média de seis sites, Procon-SP','pais',[125.00,181.18]); a('barbeador','Barbeador elétrico','eletro',113.36,'Mondial BE-02, média de seis sites, Procon-SP','pais',[105.90,131.90])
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
# carros: FIPE de dez/2026, levantada pelo Catálogo em campo/carros/catalogo/fipe.json. A faixa é estimada; o jogo mexe nela pelo estado do carro
import os; AQUI=os.path.dirname(os.path.abspath(__file__)); CAT=os.path.join(AQUI,'..','carros','catalogo'); NOMES={c['id']:c for c in json.load(open(os.path.join(CAT,'carros.json')))}
for q in json.load(open(os.path.join(CAT,'fipe.json'))):
    if not q.get('preco'): continue
    c=NOMES[q['id']]; F['fipe']=('https://github.com/fipex-labs/dataset','2026-12-01','secundaria'); a('carro:'+q['id'],c['nome']+' '+str(c.get('ano') or q['ano_modelo']),'carro',float(q['preco']),'FIPE '+q['codigo_fipe']+', '+q['modelo_fipe']+' '+str(q['ano_modelo']),'fipe',conf='calculado' if q.get('aproximado') else None,obs='ano ou versão vizinha na tabela' if q.get('aproximado') else None)
assert len({x['id'] for x in L})==len(L)
for x in L: assert x['faixa'][0]<=x['preco']<=x['faixa'][1],x['id']
R={'piso_paulista_mes':dict(valor=1874.36,base='piso regional de São Paulo, desde 1/6/2026',fonte='https://www.barbieriadvogados.com/salario-minimo-regional-2026/',data='2026-06-01'),
'entregador_hora':dict(valor=19.5,faixa=[17,22],bruto=31.33,base='líquido por hora, Cebrap para a Amobitec, 2023 e 2024; a PNAD do IBGE dá menos, R$ 11,40',fonte='https://amobitec.org/cresce-35-o-numero-de-motoristas-e-18-os-entregadores-que-trabalham-com-apps-no-brasil-revela-cebrap/',data='2024-04-30'),
'motorista_hora':dict(valor=23,faixa=[19,27],bruto=47,base='líquido por hora, Cebrap para a Amobitec, 2023 e 2024',fonte='https://amobitec.org/cresce-35-o-numero-de-motoristas-e-18-os-entregadores-que-trabalham-com-apps-no-brasil-revela-cebrap/',data='2024-04-30')}
json.dump({'sobre':'Preços em reais, São Paulo. `base` cita produto real só como medida e NUNCA aparece no jogo. `marca` fica nula até o Marca preencher.','confianca':{'oficial':'documento de quem mediu','secundaria':'página que republica o número oficial ou de mercado','tabelado':'preço fixo por lei ou tarifa, igual em toda parte','duas_lojas':'média de duas lojas; falta a terceira','uma_loja':'só uma loja; provisório','calculado':'conta feita sobre um preço com fonte'},'faixa_estimada':'true quando a fonte só dá a média: a faixa é -12% a +15%, estimativa','itens':L,'renda':R},open((sys.argv[1] if len(sys.argv)>1 else __file__.replace('faz_precos.py','precos.json')),'w'),ensure_ascii=False,indent=1)
import collections; print(len(L),collections.Counter(x['confianca'] for x in L),sum(1 for x in L if x.get('faixa_estimada')))
