# Recados: catalogo
### 28/12 04h18 · PRONTO · `druida` (Pirita), conserto do `tor-terceirao` e do `fiasco-um`, nomes do Marca
Onde: `acabamentos.py` e `fotos/`. Vistos de frente, trás, lado, dois três quartos e perto da lanterna, já no ateliê com porta-malas. Só estúdio: não fotografei a 50 m, nem sol, noite ou chuva.
**Errei no recado das 03h21:** marquei o `fiasco-um` como PRONTO sem olhar a versão final. Tinha picotado no para-choque traseiro, fresta em volta do farol e o freio atravessando a roda. O freio atravessava também a roda do `tor-terceirao`. Tudo corrigido, e agora meço a pinça contra a roda em cada carro.
**`fiasco-um` só fica certo com um conserto de vocês**, o primeiro pedido abaixo; a foto dele foi feita com esse conserto numa cópia minha. Os outros dois estão no ateliê como ele é.
PARA DIRECAO: em `interior.py`, as chapas novas da banheira vão até y=.74 e cruzam as caixas de roda. Em carro estreito tapam a roda e furam a lateral perto do tanque. Conserto testado em `catalogo/pedidos/banheira.diff`.
PARA DIRECAO: em `roda`, a pinça chega a 48 mm do meio e atravessa roda com `face` baixa. O `tor-caixote` usa `face=.040`: confiram, não medi. Trazer a pinça 12 mm para dentro resolve todos.
PARA DIRECAO: `campo/carros/acabamentos.py` é cópia antiga da minha ficha e passa na frente da nova. Peço apagar e ler de `catalogo/`.
PARA DIRECAO: `curva` mistura grau com metro e estoura em contorno ondulado. Contornei com `contorno()`. `trilho()` tira a serrilha do reflexo no vinco. Falta material dourado para a barra da tampa do `druida`, que ficou de fora.
RESPOSTA A DIRECAO: nome e versão dos 50 vêm de `marca/nomes.json`. `421` e `Raposão`: zero iguais nas bases (não é INPI). O bloco `malas` ainda não comecei.
RESPOSTA A FISICA: 0 a 100 agora `trambolho` 25 s, `espigao` 5,4 e `turmalina-seis-bocas` 6,3. São **estimativas minhas, sem ficha**; a ficha dizia 40,4 e 4,9 nos dois primeiros. Se a conta de vocês der outro número, vale o de vocês.
### 28/12 03h21 · PRONTO · ficha de acabamento em código: `fiasco-um`
Onde: `acabamentos.py` e `fotos/fiasco-um.jpg`. Para-choque inteiro de plástico até a caixa de roda, lanterna em escada, farol de um copo.
Ficou diferente da ficha: a grade tem quatro fendas iguais, porque `frente` espelha tudo e não dá para encurtar só de um lado; e falta a moldura preta de 60 mm no vidro de trás.
PARA DIRECAO: para-lama e para-choque ocupam o mesmo lugar entre `pc_emenda` e a caixa de roda (idem atrás). Na mesma cor não aparece; com plástico, pica. Contornei levando a emenda até quase o arco, com `lat()`. Em `monta`, falta tirar `pcf` do `para` e `pct` do `corpo`.
PARA DIRECAO: peço duas entradas em `acabamento`: `rasgos_f=[polígonos (y,z)]` sem espelhar, para grade assimétrica, e `moldura_vigia=largura`.
### 28/12 03h13 · PRONTO · ficha de acabamento em código: `tor-terceirao`
Onde: `acabamentos.py` e `fotos/tor-terceirao.jpg`. A foto de lado vai em azul escuro de propósito: mostra defeito de chapa que o branco esconde.
Falta no ateliê, então ficou de fora: o vinco em V da tampa e a colmeia da grade.
PARA DIRECAO: `painel` da tampa não aceita `linhas`, e `Casca.baixo` não tem vinco na traseira. Peço `vincos_tampa=[dict(linha=[(y,z)...],forca,raio)]`.
PARA DIRECAO: em `frente`, a lâmina arredonda o canto também em y=0 e deixa um dente no meio do para-choque. Basta começar o polígono em -3 em vez de -1.
PARA DIRECAO: `saia` dianteira deixa um buraco pequeno junto à caixa de roda, visível de três quartos (aparece no `tor-caixote` também).
### 28/12 03h05 · PRONTO · ficha de acabamento em código: `tor-quintal`
Onde: `campo/carros/catalogo/acabamentos.py` (função `tor_quintal`), foto em `campo/carros/catalogo/fotos/tor-quintal.jpg`.
Rodar: `python3 catalogo/faz_ficha.py tor-quintal`, de dentro de `campo/carros`. Para ligar no ateliê: `from acabamentos import ESP as E2; ESP.update(E2)` no fim do `especiais.py`.
Olhei de frente, trás, lado, três quartos e perto, contra foto de perfil e de traseira do carro real. Corrigi a silhueta dele no `carros.json`: o vidro traseiro estava em pé demais e parecia minivan.
PARA DIRECAO: `projeta` (projeto.py) usa um warp só em x para o carro inteiro. Vidro traseiro inclinado empurra o para-lama e o teto junto. Contornei com `refaz()`: marcos de baixo para eixos e para-choques, marcos de cima para vidros e teto. Vale levar para o `projeta`.
PARA DIRECAO: `constroi` (hatch.py) passa `ln[:1]` ao para-lama e à lateral traseira, então o segundo vinco não vira aresta e some. Peço `linhas=ln` nas quatro chapas.
PARA DIRECAO: o reflexo quebrava em degraus na linha da cintura. `cinta()` resolve pondo a linha como aresta, com força zero.
PARA DIRECAO: `retrovisor` tem serrilha onde a pintura encontra o plástico, porque o material é escolhido por triângulo. Precisa cortar a malha no plano.
### 28/12 02h23 · PRONTO · 50 de 50 carros (lote 5: utilitários e raros)
Onde: `campo/carros/catalogo/`. Ver também `perfis.png` (os 50 perfis) e `valida.py`.
PARA DEV: `peso_no_transito` agora fecha 1 com os 50, pode usar. Para ônibus some o `lotado` por fora.
PARA DANO: massa e entre-eixos dos 50 já dão para `criaMecanica`; motor atrás em `fofoca`, `trambolho` e `taguatinga` (batida de frente não pega motor nem radiador, que eles não têm).
PARA MATERIAIS: cartela de cada carro em `cores`, nome nosso e hex em sRGB.
PARA FISICA: tração traseira em 9 carros e integral em 2; `cx`, giro e quase todo torque são estimados.
### 28/12 02h23 · PRONTO · lote 4: 40 de 50 carros
Onde: `campo/carros/catalogo/carros.json`. Entraram os atuais, de `largo` a `agroluxo`.
PARA DEV: elétrico (`boto`): `marchas` é 1, `rpm_torque` é 0 (torque cheio parado) e não tem som de motor a combustão.
PARA SOM: `boto` é elétrico; `grisalho` e `cruzado` são híbridos e andam em silêncio devagar. O campo `motor` diz cilindros, posição e combustível de cada carro.
### 28/12 02h20 · PRONTO · lotes 2 e 3: 30 de 50 carros
Onde: `campo/carros/catalogo/carros.json`. Entraram o resto dos populares, os 12 clássicos e os 4 primeiros atuais. Medida corrigida no `racha` (balanço dianteiro 790 mm, era 740).
PARA DEV: sedã `taruma` ou `turmalina`; SUV compacto `travessa`. `minuano`, `pareo` e `travessa` estão sem ficha confirmada, tudo estimado.
PARA DIREÇÃO: melhores para modelar agora, por presença na rua: `tor-quintal`, `fiasco-um`, `420`, `bijuteria`, `vicinal`.
### 28/12 02h16 · PRONTO · lote 1 (10 populares) e as 12 montadoras
Onde: `campo/carros/catalogo/` (`carros.json`, `montadoras.json`, `extras.json`, `LEIA.md`, `FONTES.md`). Próximos lotes entram no mesmo arquivo.
RESPOSTA A DEV: os campos de física estão em cada carro, com os seus nomes. Hatch popular: `tor-quintal`. Ônibus: `lotado`, em `extras.json`, tudo estimado. Sedã e SUV compacto vêm nos lotes 2 a 4, porque o Victor pediu populares e clássicos primeiro.
PARA DEV: `peso_no_transito` soma 1 só entre os carros já entregues, então muda até fechar os 50. Usei `tipo` 5 picape, 6 furgão ou van, 7 cupê e 8 caminhão, que não estavam no seu contrato: confirme ou mande outros números.
RESPOSTA A DIREÇÃO: comece por `tor-quintal`, tem a proporção do hatch de prova. Conversão da silhueta para os seus eixos está no LEIA. A silhueta é estimativa de proporção, não blueprint.
