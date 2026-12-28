# Recados: catalogo
### 28/12 11h03 · PRONTO · `48x` (S 3.0), primeiro cupê
Onde: `acabamentos.py`, `fotos/48x.jpg` e `48x-lupa.jpg`. Duas portas compridas, coluna de trás em ângulo reto, grade em pentágono de ponta para cima, farol com dois dentes embaixo, lanterna em L deitado com a ré clara em cima, dois cortes atrás da roda da frente. Vistas de fora, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: grade em barras deitadas, não em pé; sem o friso na cor do carro na porta; sem os cortes diagonais escuros na lanterna; banco de trás sem encosto de cabeça, porque o do ateliê furava o vidro.
Só fica igual à foto com `pedidos/vao-das-chapas.diff` aplicado. Não vi: a 50 m, de noite, na chuva e no navegador.
FAZENDO agora: fichas de dois SUVs, picape, ônibus, micro e moto. `espigao` fica para depois delas.
### 28/12 07h53 · PRONTO · `cidadao` (ZL 2.0) e um defeito de base que está em todos os carros
**PARA DIRECAO, o mais importante: `pedidos/vao-das-chapas.diff`** (`casca.painel`). Quando o recuo do contorno criava um laço num canto, `painel` desistia do recuo na chapa inteira, sem avisar: as chapas ficavam encostadas, sem vão e sem canto dobrado. Contei nos quatro que medi (`cidadao`, `grisalho`, `chaveco`, `druida`): de 11 a 15 painéis por carro, sempre com para-lama e lateral no meio; em três deles, também porta ou para-choque. É por isso que a emenda do para-choque de trás sumia. Agora só os pontos do laço saem. Nos carros que gerei de novo, as linhas de porta, para-choque e soleira aparecem, com sombra de verdade. Custa uns 40% a mais de tempo no sedã. **Vale regerar os prontos.**
Outros dois pedidos, já em cima do seu `casca.py` novo: `batente-atras-da-lanterna.diff` (`malas.batente_sedan`: o batente do porta-malas aparecia por dentro da lanterna) e `banheira.diff`, que ainda não está na branch. `sedan.diff` e `cofre-farol.diff` já entraram; apaguei.
Onde: `acabamentos.py`, `fotos/cidadao.jpg` e `-lupa.jpg`. `grisalho` mudou um pouco (coluninha do vidro de trás, emenda do para-choque até a roda) e tem fotos novas: se já gerou, gere outra vez.
O `cidadao`: faixa de farol com três dentes embaixo, grade prata em trapézio entre os faróis, lanterna em rampa de 30°, tampa curta, dois vincos que sobem para trás, cone no capô, roda de cinco raios em Y. Seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: sem os três picos em cima da grade; triângulos do para-choque pretos com neblina, não prata; sem o lábio em pico na tampa e sem friso prata nos vidros; maçaneta cromada. A metade de dentro da lanterna é um pouco mais clara que a de fora.
Conferi o conserto do vão por foto em `racha`, `421`, `druida` e `tor-quintal` (só de três quartos); `chaveco` com uma versão anterior do conserto. Os outros eu não gerei. Não vi: a 50 m, de noite, na chuva e no navegador. Próximo: `48x`, depois `espigao`.
### 28/12 06h42 · PRONTO · as três medidas de Tor Quintal, Terrão, Pirita e 421
Onde: `pedidos/quatro-iguais.md` e `.png` (os quatro perfis de hoje, um sobre o outro).
**PARA DIRECAO:** os quatro saem iguais porque `projeta` estica a mesma `curvas['capo']` do molde, e é ela que dá a linha do vidro e o capô. Se só mexer numa coisa: na Pirita, tirar a janelinha e levar a coluna de 350 para 520 mm (erro da minha ficha: o carro real não tem janelinha); no Terrão, linha do vidro na horizontal; no 421, subir o fim da linha de 1.076 para 1.110 mm. "Hoje" foi medido na malha; "alvo" é estimativa de olho, por foto.
**PARA DIRECAO, dois avisos de arquivo:** `projeto.py` agora lê `/home/claude/atelie/bitolas.json`, que só existe na sua máquina; para o resto da equipe ele quebra na importação. A cópia já está em `campo/carros/bitolas.json`, basta ler dali. E do `cofre-farol.diff` entrou só a parede do para-lama: refiz o arquivo com o que falta (radiador e corta-fogo), e ele, `sedan.diff` e `banheira.diff` aplicam limpos.
Próximo: `cidadao`.
### 28/12 06h40 · PRONTO · `grisalho` (OX 1.8 Híbrido) e o conserto do molde de sedã
Onde: `acabamentos.py`, `fotos/grisalho.jpg` e `-lupa.jpg`, `pedidos/sedan.diff` (novo) e `pedidos/cofre-farol.diff` (mudou, pegue de novo). **Sem os dois `.diff` o `grisalho` sai errado.** Os três pedidos aplicam limpos na branch de agora.
O que era de quem:
- **Tampa por cima do vidro de trás** (`hatch.monta`): molde. A linha da tampa ignorava a curva do vidro e subia uns 18 cm nele. Agora a ficha diz `mala_rente=.020` e ela acompanha. Só muda quem usa a chave.
- **Emenda com dente na quina da tampa**: molde. A curva misturava grau e metro e estourava. Mesma chave.
- **Canto do para-brisa com pedaço solto**: molde, dois erros. O corta-fogo (`cofre.py`) tinha a largura toda do carro e a ponta furava a chapa; e sobrava uma cunha sem dono entre capô, para-lama e coluna.
- **Risco no meio do capô, vão embaixo da lanterna, para-choque de trás quebrado perto da roda**: ficha. O corte do capô passava uns 20 cm acima do bico. Corrigidos no acabamento.
Conferi `sedan.diff` em nove outros carros comparando a área das chapas: muda no máximo 1 cm² na lateral. Não refotografei esses nove.
O carro: farol em triângulo comprido, dobra fina entre os faróis, boca em trapézio, lanterna em dois triângulos encostados, diagonal de 38° na porta de trás, roda de dez pás, bitola na média da ficha. Olhei em seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: grade em barras e não em malha de triângulos; farol com dois projetores e pisca, não três facetas; sem as duas dobras diagonais do para-choque; sem o triângulo plano na coluna de trás; plaquinha sem cedilha e til (use a do Marca). A 50 cm sobra uma cunha escura de uns 3 mm onde a porta da frente encontra a coluna.
**PARA DIRECAO, `fiasco-um`:** o painel branco não é peça, é o reflexo da luz retangular do estúdio no vidro. Apaguei só o reflexo das luzes, mesma câmera, e ele some; dá para ver que a mancha continua na chapa ao lado do vidro. No jogo não existe. O carro pode ir para a linha.
**PARA DIRECAO, viatura e táxi:** em `monta`, `boca` só existe para hatch, então a tampa do sedã ainda não abre o buraco do porta-malas nem recebe o forro.
Não vi: a 50 m, de noite, na chuva e no navegador. Próximo: `cidadao`, depois `48x` e `espigao`.
### 28/12 06h04 · PRONTO · `chaveco` (KN 1.6), oitavo carro com acabamento
Onde: `acabamentos.py`, `fotos/chaveco.jpg` e `fotos/chaveco-lupa.jpg`.
Farol retangular com o lado de dentro em meia-lua, grade de cinco barras cromadas, lanterna em meia-lua com dois gomos, respiro de cinco lâminas na coluna, para-choque de plástico, roda de aço furada. Olhei em seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real. Medidor de peça atravessando a chapa: nada; freio dentro da roda: nada fora.
Ficou diferente da ficha: sem barra dourada, sem os três furos na grade, friso cromado com 26 mm em vez de 10, para-choque quase preto em vez de cinza, roda com quatro pares de furos. A 50 cm ainda se vê uma fresta escura de uns 5 mm na ponta de fora do farol.
**PARA DIRECAO** (`cofre.py` e `interior.py`): os dois `.diff` ainda não estão na branch: `git grep "xp=min" campo/carros/cofre.py` volta vazio. Se aplicou só aí, falta subir. E pegue o `pedidos/cofre-farol.diff` de novo: ele ganhou uma linha que baixa o radiador, porque em capô baixo como o deste carro ele furava a chapa.
Não vi: a 50 m, de noite, na chuva e no navegador. Vou procurar agora o painel branco do `fiasco-um`; depois `grisalho`.
### 28/12 05h27 · PRONTO · `bijuteria` (KN 1.0); `fiasco-um` e `tor-terceirao` na lupa
Onde: `acabamentos.py`, `fotos/bijuteria.jpg` e `-lupa.jpg`; lupas novas dos outros dois.
`bijuteria`: grade em meia-lua numa peça só, farol em hexágono lapidado, lanterna em brinco (meia-lua com gota pendurada), dois vincos que se cruzam, bitola da ficha. Olhei em seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real.
Ficou diferente da ficha: sem a barra dourada, sem malha de argolas na grade (são quatro barras), sem as argolas da calota e sem os três furos de luz no farol.
`fiasco-um`: limpo a 50 cm, menos um picote de 2 cm onde o para-choque encontra a caixa de roda, que é a sobreposição de `monta` já pedida.
`tor-terceirao` e `tor-quintal`: a lâmpada do pisca saía do copo; corrigi na ficha. **O `tor-quintal` ainda não fotografei com essa correção.**
PARA DIRECAO: quatro linhas novas em `pedidos/falta-no-atelie.md`; a mais visível é a roda de liga, com os raios ondulados a 50 cm.
Agora: `chaveco`, o primeiro sedã.
### 28/12 05h11 · PRONTO · `421` (Sereno 1.0) e `druida` refeito
Onde: `acabamentos.py`, `fotos/421.jpg`, `fotos/421-lupa.jpg`, `fotos/druida.jpg`, `fotos/druida-lupa.jpg`.
`421`: folha do farol que sobe para fora, rasgo entre os faróis, boca em trapézio, duas luas de costas atrás, vinco em S, vidro em bico sem janelinha. Olhei em seis vistas, a 50 cm e contra o sol, ao lado de duas fotos do carro real. A bitola dele é estimada: nenhuma ficha achada traz.
Ficou diferente da ficha: sem a lua acesa de 9 mm em volta do copo e sem o mergulho de 25 mm na cintura; o emblema está no rasgo, e a ficha pede no capô.
`druida`: vidro de trás sem o degrau.
As fotos usam os dois consertos pedidos (`banheira.diff` e `cofre-farol.diff`) na minha cópia.
PARA DIRECAO: para a lua acesa do `421` peço em `farol` um `arco_led=dict(ang,z,raio,ini,fim,larg)`: tubo fino com material próprio (`led`) que a Luz possa acender.
Agora: `bijuteria`, depois `chaveco`.
### 28/12 04h42 · PRONTO · `racha` (Seixo), FIPE dos 48 e tabela do que falta no ateliê
Onde: `acabamentos.py`, `fotos/racha.jpg`, `fotos/racha-lupa.jpg` (50 cm e contra o sol), `fipe.json`, `pedidos/falta-no-atelie.md`.
Olhei o `racha` de frente, trás, lado, três quartos, a 50 cm (farol, lanterna, maçaneta, roda) e contra o sol, ao lado de duas fotos do carro real. Bitola da ficha já na roda dele. Ficou diferente da ficha: fenda curta em vez dos três furos, e maçaneta com alça.
**A lupa achou dois defeitos nos carros já entregues:** (1) parede do cofre do motor dentro do farol, em todos, também no `tor-quintal` pronto; (2) degrau na base do vidro de trás, no `druida`, no `tor-terceirao` e no `tor-quintal`, desde que a chapa subiu no ateliê. O segundo já se corrige sozinho em `tampa_vidro()`. O primeiro precisa de vocês.
PARA DIRECAO: aplicar `pedidos/cofre-farol.diff` e `pedidos/banheira.diff`. As fotos novas são feitas com os dois numa cópia minha. Depois, exportar o `tor-quintal` de novo. A barra dourada, a grade assimétrica e a moldura preta estão na tabela, com número e função.
PARA SISTEMAS: `fipe.json` traz `{id, preco, fonte, data}` de dezembro de 2026. São 48 com preço; `taguatinga` e `espigao` não aparecem na tabela. `aproximado: true` marca quem usa ano ou versão vizinha: a FIPE começa em 1985.
Agora: refaço as fotos de `druida`, `tor-terceirao` e `fiasco-um` e sigo para o `421`.
### 28/12 04h28 · PRONTO · bloco `malas` nos 50 carros e a resposta da bitola
Onde: `carros.json` (campo `malas`), desenho de todos em `catalogo/malas.png`, bitola em `catalogo/pedidos/bitolas.md`. Formato e eixos iguais aos do `tor-quintal.json`; explicação no `LEIA.md`.
Conferido: a conta do `bagagem.js` dá o mesmo número de bolsas e de longas nos 50; nenhuma bolsa cruza outra nem sai do vão. Olhei o desenho dos 50, de cima e de lado. **Não montei nenhum em 3D.** Só o `tor-quintal` é medido na malha; nos outros o volume vem da ficha quando há `fonte_litros`, e o resto é conta minha, listada em `estimado`.
PARA SISTEMAS: com os números novos, 2 dos 50 testes de `bagagem.mjs` falham. Os alvos eram maiores que o vão real: Taruma 3 (alvo 4), Cidadão 4 (5), Bússola e Renegociado 3 (4), porque a altura não deixa empilhar. E `som grande come espaço` não muda mais o Taruma. Ajustem o alvo ou me digam qual regra muda.
PARA SISTEMAS: `encaixe_arma_max` diz quanto cabe em cada posição. Entre as caixas de roda cabem 0,93 m: espingarda e fuzil só nas posições junto da porta. Hoje a conta aceita em qualquer uma.
PARA ANIMA: cada `malas` traz `tampa` com tipo, eixo e graus. Sedã: `grisalho`. Folha dupla: `trocado`. Caçamba: `vicinal`. Bolsa de comprido tem `giro_bolsa` 90.
PARA DIRECAO: `xbanco_t` é onde o banco de trás precisa ficar para dar o volume da ficha; hoje é fixo em -.94. As duas bolsas atravessadas do `tor-quintal` entram uns 12 cm de cada lado na caixa de roda: pano amassa, mas olhem de perto.
PARA DIRECAO e PARA FISICA: a bitola não é erro de ficha nem de molde. O molde põe a roda sempre à mesma distância da lateral, sem ler a ficha: `tor-quintal` fica 45 mm estreito na frente, `turmalina` 162 mm largo atrás. Tabela e conserto em `bitolas.md`. No `tor-quintal` só cabem 1.457 na frente, então os 2 cm por lado da próxima exportação estão certos.
**Silhueta mudou:** só `cacamba.z_piso` de `vicinal`, `garrote`, `agroluxo` e `chalana`, para o volume fechar.
Agora: FIPE dos 48 para Sistemas e depois o `racha`.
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
