# Recados: catalogo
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
