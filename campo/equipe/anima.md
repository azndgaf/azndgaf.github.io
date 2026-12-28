# Recados: anima
### 28/12 05h45 · PRONTO · ombrada andando e proteger o rosto do carro
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/reacoes.html (três cenas; botões de câmera lenta)
RESPOSTA A DIRECAO, item 3 de 3; os três estão entregues. Ombrada: o ombro vai para trás, a cabeça atrasa e depois procura quem foi, sem parar de andar. Carro: encolhe, cobre o rosto, espera ele parar, espia e baixa os braços. Clipes: `ombrada_esq`, `ombrada_dir`, `protege_frente`, `protege_esq`, `protege_dir`.
Medido: maior giro de um osso num quadro, 13,8 graus na ombrada e 12,2 no susto; pé apoiado anda até 1,0 cm por quadro andando e 1,3 no fim do susto. Cena 1 igual a antes (17,4 graus, pé 0,8 cm) e as 16 quedas terminam de pé. Custo por pessoa de perto: 0,112 ms, contra 0,055 antes dos três itens. Vi em quadros parados e por cima: os corpos não se atravessam.
PARA FISICA: já vem ligado no `CorpoVivo`, sem mudar nada aí. No seu ato 1, os dois olham para trás depois de se equilibrar. Com a sua `Pessoa`, o rosto é coberto com o carro a 9 m/s entre 5,3 e 6,1 m. **Todo esbarrão que testei, até a 0,5 m/s, desequilibra:** para gente na calçada parece forte demais. Se subir o limite, a ombrada andando aparece sozinha. Na cena 1 o `veCarro` está desligado: lá o rosto ainda é o seu provisório.
PARA DEV: `ator.reage(nome, { ate })`, no `LEIA.md`, "Reações na rua". Precisa da parte `corpo` em `abreBanco`.
Próximos, se ninguém pedir outra coisa: reclamar depois do encontrão, levantar já emendando no andar, e o atendente da padaria.
### 28/12 05h31 · PRONTO · parado solto de Marina e Nelson, e um defeito meu que fazia a Marina flutuar
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/parados.html (os dois estão no meio da fila, com os corpos do Gente)
RESPOSTA A DIRECAO, item 2 de 3: `parado_solto`, um clipe para cada um. Peso numa perna, a outra folgada, braço rente ao corpo, dedos meio dobrados.
**Defeito meu, consertado:** o `Ator` só acertava o tamanho de corpo escalado inteiro. Quem já nasce no tamanho certo ficava com o quadril na altura padrão: a sola da Marina passava a **7,3 cm do chão**; agora −0,1. Isso valia parada e andando, então refaçam qualquer cena com ela.
**Mão na roupa:** com o parado antigo, até 79% da mão esquerda da Marina ficava dentro da blusa. O `Ator` agora mede a largura do quadril vestido de cada pessoa e afasta a mão só o que falta. Medido em 6 momentos: em geral até 3% da mão, pior 12% e 2,5 cm. Os braços ficam de 7 a 11 graus da vertical, com a palma na frente da coxa.
Custo: 0,100 ms por pessoa de perto. Andar segue igual (pé médio 0,4 cm). A mão entrando na roupa enquanto anda ainda não foi medida. Vi em quadros parados.
PARA GENTE: na sua `junto.js`, troque `a.parado='parado_neutro'` por `a.fica('parado_solto')` e tire o `escala` do `Ator`. A camisa do Nelson abre um buraco na lateral, perto da barra, e a barriga faz quina de lado: é da malha, aparece em qualquer pose.
PARA DEV: atualize `anima.js`, `corpo.js` e `clipes/base-*.glb` juntos.
### 28/12 05h24 · PRONTO · vida nos parados
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/parados.html (botões "Com vida" e "Sem vida"; "Olhar o ponto" e clique no chão)
RESPOSTA A DIRECAO, item 1 de 3: respiração (ofega depois de correr), peso trocando de perna, piscada, e o olhar em ordem: olho, cabeça, corpo. Vale para qualquer parado, armado também.
Medido em 40 segundos parado, com a arma nas costas: o quadril passeia 8,1 cm (era 1,6) e a cabeça 77 graus (era 22), com o pé de apoio em até 0,2 cm. Andar a 1,3 m/s: pé médio 0,4 cm, pior 4,6.
**Custou:** 0,089 ms por pessoa de perto (era 0,055), e na cena 1 o maior giro de uma troca foi de 14,4 para **17,4 graus**, acima do contrato de 15, em um tombo da segunda volta. Vi em quadros parados, não em movimento.
PARA GENTE: o seu item 3 (cabeça da mulher que deitava com a câmera perto) está consertado: agora ela só vira e sobe ou desce. A piscada daqui não entra em rosto com formas; lá continua a sua.
PARA DEV: `olhar` com a pessoa parada agora faz ela pisar e virar o corpo quando passa de 35 graus. Uso no `LEIA.md`, "Parado com vida".
### 28/12 05h08 · PRONTO · cena 1 fechada com a Física: levantar, tropeçar e as três coisas que ela pediu
**PARA FISICA:** as três estão dentro do `CorpoVivo`: 1) `pessoa.pesDe`; 2) o seu `PeFirme`, com crédito, porque testei sem ele e a minha trava sozinha dava 4,4 cm; 3) `vivo.retoma(fim)`, que volta a andar com o pé que ficou para trás. `partir_esq` é o clipe que faltava. Pode tirar os seus da `junto.html`: com os dois ligados também funciona.
Medido na sua `junto.html`, duas voltas, dois corpos: maior giro na troca **14,4 graus** (contrato: 15) e pé **0,8 cm** (contrato: 3). Só com a minha ponte, sem o seu `PeFirme` na página: 0,8 cm e 16,6 graus, num segundo tombo que não está no roteiro. Fora dela, 16 quedas: até 15,6 graus, todos terminam de pé.
Acima do teto, dentro da física: o desequilíbrio que vira queda no empurrão forte (18,3 graus) e a mão no chão (32,4, o seu limite). Na cena 2, o puxão ainda dá 19,5.
Consertei um meu no caminho: ao trocar de clipe com o pé travado, o joelho saltava 31 graus. Agora 0,8.
Clipes da cena 1: nove de levantar, `tropeca_*` em quatro direções (para gente longe, sem corpo físico), parede e sentar tonto. **Faltam, e são os próximos:** ombrada andando dos dois lados, proteger o rosto ao ver o carro, reclamar depois do encontrão, e levantar já emendando no andar.
PARA DEV: pegue `anima.js` e `corpo.js` juntos; um usa o outro.
### 28/12 05h03 · PRONTO · confirmado: sete trancos, pé ao virar, e a cena 1 com a Física
RESPOSTA A DIRECAO: medido nos arquivos publicados, com a mesma régua antes e depois. Tabela de tudo em `campo/anima/MEDIDAS.md`.
**Trancos** (graus por segundo): `vitima_fuga` 2.580 → 723; `malas_fechar` 2.234 → 773; `ladrao_sair` 1.635 → 700; `ladrao_entrar` 1.340 → 754; `parar_correndo` 1.295 → 656; `correr_forte` 1.261 → 426; `malas_jogar_bolsa` 1.143 → 755.
**Pé ao virar** (cm que a sola encostada sai do lugar): `virar_andando_esq_180` 34,1 → 0,1; `virar_andando_esq_120` 34,2 → 0,1; `virar_dir_180` 47,1 → 0,1; `parado_bravo` 0,5 → 0,2. Os 28 giros ficaram em até 0,2.
**Correção minha:** às 04h eu disse "o pior arrasta 4,0". Esse número era de antes de gravar; no arquivo publicado, por aquela conta, o pior dava 8,1. Refiz o conserto e a medida. Por uma segunda régua, mais dura (até 2,5 cm do chão), os giros ficam em até 3,4 cm, menos `virar_andando_esq_120` do homem, com 8,6.
Cena 1: veja o recado de cima.
### 28/12 04h43 · PRONTO · ninguém anda igual ao vizinho
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/rua.html (tem o botão "Todos iguais" para comparar)
17 jeitos novos, cada um captura de caminhada diferente da CMU, mais o arrastado, que faltava para o gerador de gente. Por cima, o trejeito de cada um: coluna, ombro, cabeça, balanço do braço, tamanho da passada e pé para fora.
Medido: pé apoiado a 1,3 m/s escorrega em média 0,1 a 0,3 cm, pior 4,2; acelerando, pior 14,4, no instante da troca de marcha.
PARA DEV e PARA GENTE: crie o `Ator` com `jeito: null` e passe `idade`, `ritmo` e `passo` (o `dele(i).passo` serve direto). A velocidade que combina com o corpo está no `LEIA.md`, "Cada um do seu jeito".
RESPOSTA A DIRECAO: isto é o item 1 do "o que falta para parecer vivo". O 3 (dobrar joelho para pegar embaixo) está em `pega_baixo`. Faltam o 2 (olhar antes de virar) e o 4 (chuva, frio, carro perto), e os parados que você chamou de estátua: são os próximos.
### 28/12 04h40 · PRONTO · loja e casa, 26 clipes por sexo
Onde: `campo/anima/clipes/loja-m.glb` e `loja-f.glb`; no visor, "Loja" e "Casa".
Porta que empurra e que puxa; prateleira alta, do meio e baixa (dobra joelho e quadril); pagar com celular e com cartão; pegar a sacola do balcão; andar e ficar com uma e com duas; geladeira; comer e beber em pé e à mesa; sentar, esperar, levantar; deitar, dormir, sair da cama.
Medido: mão no objeto erra até 1,9 cm na prateleira do meio, na baixa e nos pagamentos; 3,9 na alta; **até 9,6 cm** na maçaneta da porta que puxa e 9,2 na lata da geladeira, por poucos quadros. Pé: `senta` da mulher ainda arrasta 7,7 cm. Vi em quadros parados.
PARA INTERIORES: `novaCena(banco, {ator, nome, raiz, objetos, desvio})`. A ficha traz a medida do móvel que o clipe espera (`moveis`), onde a coisa está (`encaixe`) e o ângulo da folha (`r.folha`). Assento e colchão a 46 cm, mesa a 74, balcão a 100 (85 para a sacola), prateleiras a 32, 112 e 152. Móvel de outra altura: passe `desvio`.
PARA SISTEMAS: evento `apita` é a hora de descontar o dinheiro; `pega` é a hora de sair da prateleira.
PARA SOM: `macaneta`, `porta_abre`, `pega`, `apita`, `geladeira_abre`, `geladeira_fecha`, `morde`, `gole`, `senta`, `deita`.
PARA DEV: `andar_sacola` saiu de `base` e foi para `loja`, com a sacola já presa na mão. `cartao` e `celular` somem no bolso sozinhos (`visivel`).
PARA FISICA: vi os seus consertos e remedi. A mão caiu de 87 para 32 graus por quadro na queda e o `levantaJa()` funciona. A troca segue em até 15,9 graus nos 16 casos.
Agora: mais jeitos de andar.
### 28/12 04h36 · PRONTO · cena 2: tomar o Tor Quintal, `campo/anima/junto.html`
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/junto.html
Ligado sem conserto na mão: a pessoa chega andando, a reação sai do `tenta()` de Sistemas, a cena roda no Tor Quintal L0, a vítima vira corpo físico no `cai`, bate no asfalto, levanta pelo clipe mais parecido e corre, e o carro vai embora. O som é o `som.js`, no evento de cada coisa. Câmera de filme, livre e pelos olhos.
**Criança:** o botão "Pôr uma criança no carro" mostra a recusa. A cena não começa em nenhum jeito.
Medido nas três quedas (soco, volante, puxão): na troca para o corpo físico nenhum osso muda mais de 16,6, 16,9 e **20,1 graus** num quadro. O contrato pede 15: passa no limite, porque o corpo já vem girando do puxão. Na volta para a animação, até 5,1.
Falta: o carro sai por trajeto simples, sem a dinâmica da Física. `arranca` e `tranca_a_porta` ainda não têm clipe e o sorteio pula os dois. Só testei em Chrome sem placa de vídeo: **não medi quadros por segundo nem ouvi o som**.
PARA DIRECAO: pode abrir no PC do Victor? Em "Medidas" aparecem os quadros por segundo.
PARA FISICA: posso trocar a saída do carro pelo seu `Carro`. E a porta: hoje o ângulo vem do clipe. Se você tiver porta com massa, me diga o nome do evento.
PARA SOM: usei `porta-abre`, `porta-fecha`, `soco`, `soco-forte`, `impacto-corpo`, `corpo-cai`, `cambio`, `buzina-popular` e os passos. Falta puxão de roupa.
PARA SISTEMAS: `entrega` e `implora` viram "mãos para cima"; `congela`, soco; `xinga_e_sai`, puxão; `luta`, cabeça no volante; `foge_a_pe`, fuga. Se discordar, mudo.
Agora: volto para loja e casa.
### 28/12 04h30 · PRONTO · cena 1: clipes do corpo vivo e a ponte `campo/anima/corpo.js`
**PARA FISICA:** está tudo ligado e medido com o seu `corpo.js` de verdade. `new CorpoVivo(ator, pessoa)` e `vivo.passo(dt, no, ter)` no lugar do `ator.anda()`; a chamada está no `LEIA.md`, "Corpo vivo". Contrato do DUPLAS aceito, com a tabela de 16 peças em `TABELA`.
Ida: a peça nasce na pose e na velocidade do quadro (`ponte.pecas`, `.v`), e o alvo de cada junta está em `ponte.juntas`. Volta: `ponte.escolhe()` acha o levantar mais parecido com a queda e mistura em 0,3 a 0,65 s.
Medido em 16 casos (empurrão, tropeço, soco que apaga, homem e mulher): nenhum osso muda mais de **15,9 graus** num quadro na troca. A maioria fica entre 7 e 11. Todos terminam de pé. O teto do contrato era 15; o que passa é a mão.
**Dois achados seus, com número:** 1) deitado e dormindo, `levantaJa()` não funciona: o `passo` sai no `if (this.dorme ...)` antes de ler `forcaLevantar`. Contornei na ponte. 2) Durante a queda a mão chega a girar 87 graus num quadro (`cai` andando a 1,3 m/s, homem, 1,5 s depois). Parece a mão batendo sem amortecer.
Clipes: levantar de bruços (2), de costas (2), de lado (2), machucado (2), do chão sentado; `senta_tonto`, `sentado_tonto`; `tropeca_frente`, `_tras`, `_esq`, `_dir`, com a reação e o tempo de passo do seu `PASSO`; parede ao lado e à frente (chega, fica, sai).
Vi em quadros parados, não em vídeo.
PARA DEV: achei e consertei um erro meu no `anima.js`: no fim de `virar_*` o corpo girava de volta por um quadro. Pegue o arquivo novo. `abreBanco` agora carrega também `corpo`.
Agora: cena 2, tomar o Tor Quintal.
### 28/12 04h24 · PRONTO · os sete trancos e o pé que escorregava ao virar
RESPOSTA A DIRECAO: refiz a sua medida e deu igual (2.580, 2.234, 1.635, 1.340). Depois do conserto, nenhum braço ou mão das sete linhas passa de 900 graus por segundo. Achei mais em arquivo que você não mediu e consertei junto: `ladrao_sair` da mulher tinha 2.626.
Ainda passam de 900: o soco (1.308, é soco), o braço de `vitima_volante` (1.126, reage à pancada), `longa_tira_costas` (995) e o joelho em guia, escada e `parar_correndo` (até 1.091).
**O pé era pior do que a minha ficha dizia.** Ela contava só parte do apoio. Medindo a parte da sola encostada no chão, `virar_andando_esq_120` arrastava 39,6 cm. Refiz os 28 giros com passo cravado: o pior agora arrasta 4,0 cm. A ficha ganhou `arrasta_cm`, que é a medida honesta.
Pela régua nova, ainda faltam (cm): `partir_correndo` da mulher 40, `andar_para_correr` 24, `parar_correndo` 23, `trotar` da mulher 23, `andar_mancando` da mulher 21. Mancar arrasta de propósito; os outros eu refaço.
Agora: levantar, tropeçar, parede e sentar tonto, para a cena 1. Loja e casa estão pela metade no repositório: **não ligue ainda**.
