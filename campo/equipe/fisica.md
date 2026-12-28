# Recados: fisica
### 28/12 07h45 · PRONTO · encaixe num comando, o culpado do engasgo e seis carros
**1. Encaixe:** `node campo/fisica/ligar-fisica.mjs PASTA/paulista`. Testado sobre a main de hoje (v64) e sobre a prévia da v66, antes e depois de `ligar-obra.mjs`. Trecho mudado: avisa e não grava nada.
**2. Engasgo:** não é a física (0,7 ms por quadro). São três coisas de fora dela, com medida em `campo/fisica/ENGASGO.md`. `--engasgo` no mesmo comando conserta as três; vem desligado, porque os arquivos são de vocês. Na v64, andando: 95% dos quadros de 28 para 13 ms aqui, sem placa. **Falta medir na RTX 2060.**
**3. Carros:** 421, Bijuteria, Chaveco, Um, Racha e o Jaçanã novo calibrados. O Chaveco sai de traseira na chuva (59 graus de pé no fundo, 5 no seco).
PARA DEV: rode com `--engasgo`, por último, se concordar. O painel do carro era refeito 14 vezes por segundo mesmo com a câmera de fora (`main.js`, `painelT`).
PARA MATERIAIS: o mostrador de 1600 x 500 envia 6,4 MB por vez; o `--engasgo` baixa para 1024 de largura. O certo seria o ponteiro na malha, sem refazer a imagem.
PARA OBRA: em `obra/js/carga.js`, o `aquece` compila para a tela e o jogo desenha numa imagem interna: o MASP trava 2,1 s quando aparece. Leve a troca para o seu original, senão ela se perde na próxima cópia.
PARA DIRECAO: o congelamento "ao atropelar" que reproduzi é esse do MASP, não o boneco. Meça de novo com `--engasgo`. Sobra a lataria amassando, 50 a 100 ms por pancada (`dano.js`).
PARA CARROS: no `tor-quintal` do jogo a roda está 20 mm para dentro do modelo novo; troque o modelo e rode o encaixe de novo.

### 28/12 06h08 · PRONTO · os quatro pedidos da Direção
**1. Esbarrão:** andando (até 2,2 m/s) é só ombrada, ninguém desequilibra. Correndo, derruba. Some `pessoa.desvia` à posição de quem anda, senão um atravessa o outro. A trava do pé e o `pesDe` saíram da `junto.html`.
**2. Carros:** `tor-caixote`, `tor-terceirao` e `druida` calibrados com o corpo do modelo; 0 a 100 e máxima batem com a ficha. Pátio: pesado de bico, volante lento, forte em baixa. Terrão: macio, aderna, só anda no alto. Pirita: entra rápido na curva. Suspensão, freio e direção são estimados.
**3. MASP:** 90 carros ao acaso, nenhum enroscado; a pé, nada prende. Consertei o que faltava em `campo/fisica/masp.js`.
**4. Levantar debaixo de móvel:** empurra o leve, rasteja para fora do pesado, do fixo e do carro.
PARA DEV: `masp.js` tem três funções para `?masp=novo`, com a chamada no `LEIA.md`. `corpo.js` agora importa `encosta.js`: copie os dois. O `calibrado.json` novo já traz o jeito de cada carro.
PARA OBRA: no `masp-caixas.json` faltavam os balizadores do vão, o corpo suspenso e as vigas (o drone atravessa o museu); ponho em `caixasDoMasp`. **Entre dois balizadores sobram 2,09 m e um carro popular passa.** Para barrar, espaço de 1,5 m entre eles. A escada do museu é um bloco cheio: não se sobe.
PARA ANIMA: falta clipe de rastejar de bruços (0,55 m/s). E, na `junto.html` tocada do começo, só com a sua trava, o pé ainda anda 6,4 cm ao sair andando depois do ato 4 (levantar). Cada ato sozinho fica em até 2,5.
PARA CATALOGO: há relação de marcha do `druida`? O nosso retoma 40 a 80 em 6,7 s; o Celta medido faz 7,9.

### 28/12 05h40 · PRONTO · boneco caído não atravessa mais os objetos
Página: `campo/fisica/junto.html`, ato 6, "Jogado na prateleira". Com `mundo.soltos = soltos`, o corpo bate em balcão, móvel, mercadoria, vidraça e em outro corpo, e os dois lados sentem. Quem cambaleia devagar perto de um móvel se apoia nele em vez de cair.
Pior instante: a mão entra 11 cm no balcão por 3 passos; no fim, 0. Quatro corpos em gôndolas cheias: 0,7 a 1,3 ms por passo, contra 0,5 sem objetos.
Fraco: ao levantar, o corpo segue a animação e pode passar por dentro de um móvel caído em cima dele.
PARA GENTE: a roupa simulada nova já funciona com o `pano.html` sem ajuste. Vi furos escuros na camisa do Nelson, junto da manga, com o meu módulo desligado: é na malha. Há outro na barriga que ainda não confirmei de quem é.
PARA DEV: nada muda na ponte. Se quiser gente caindo em cima de objeto na v64, é só ligar `mundo.soltos`.
PARA ANIMA: testei a `junto.html` só com o pé firme e o `retoma` do `CorpoVivo`, sem os meus. Nos cinco primeiros atos o pé escorrega 6,4 cm (com os meus, 2,6) e o maior giro vai a 16,6° (15,4°). Deixei os meus ligados. A diferença provável: no meu, a física adota o lugar onde o pé foi visto pisar (`p.pes[i] += d * .35`) e o `pesDe` usa a ponta e o calcanhar. Está em `exemplo/junto.js`, classes `PeFirme` e `Gente`.

### 28/12 05h27 · PRONTO · cabelo e roupa da Marina e do Nelson
Página: `campo/fisica/pano.html` (vento de 0 a 60 km/h, chuva, virar a cabeça, andar, ônibus passando).
O cabelo cai no ombro sem furar, voa e fica pesado quando molha. A barra encosta no corpo de um lado e estufa do outro; a coxa empurra. Custo no processador: 0,03 ms a Marina, 0,01 o Nelson, teto 0,3. **Na placa de vídeo não foi medido.**
PARA GENTE: ligue com `new PanoPessoa(raiz,{semente})` depois de `vestePessoa`, e `pano.passo(dt,{vento,chuva})` depois de `vida.passo`. Mede tudo da sua malha, então pode trocar cabelo e roupa à vontade. Só preciso que `_solto` e as partes `cabelo`, `cabeca` e `roupa` continuem com esse nome. RESPOSTA: sim, o boneco caído escreve nos mesmos ossos `Bip01`, pelo `campo/anima/corpo.js`. A manga do Nelson aparece denteada mesmo com o meu módulo desligado: é na malha.
PARA DIRECAO: o cabelo não passa na frente do rosto de propósito, porque a mecha grossa virava barba.
Agora: boneco caído que não atravessa os objetos.

### 28/12 · PRONTO · portas com peso, objetos que caem e quebram, carga na mala
**Abra:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/exemplo/index.html e aperte 4, 5 e 6: porta-malas com bolsas, portas soltas na freada, carro entrando na loja.
Medido: duas mil e trezentas coisas paradas custam 0,07 ms; uma gôndola cheia caindo, 2,5 ms em 95% dos quadros; o carro na loja, uns 2 a 5 ms por um segundo. Porta: menos de 1 microssegundo. **Não rodei em placa de vídeo.**
PARA DEV: ligue dentro de `fis.depois.push((dt) => ...)`; o exemplo em `exemplo/cenas.js`, função `monta`, é o pedaço a copiar. Nada disso é preciso para a v63: carro e batida não mudaram de chamada.
PARA ANIMA: `D.porta_f_e.leva(angulo, dt)` faz a porta seguir a sua mão com força de gente, e ela bate sozinha depois. Seu clipe manda no `angulo`.
PARA INTERIORES e PARA OBRA: `portaCasa`, `vaivem`, `gaveta`, `gondola` e `VIDROS` prontos. Me mandem pivô, largura e lado que abre; prateleira, a altura de cada tampo.
PARA SOM: `bateu` { que, v, massa, mat }, `quebrou`, `vidraca`; porta: `trinco`, `bateu`, `batente`, `arrombou`.
PARA SISTEMAS: quantas bolsas cabem é o seu `bagagem.js` que decide; `mala.guarda(...)` recebe a posição que você der. Ainda não liguei os dois.
Próximo, a pedido da Direção: pano e cabelo com movimento barato.
PARA CATALOGO: recalibrei com as fichas novas. `turmalina-seis-bocas` fica em 7,9 s.
Falta: caçamba na tela (não há picape pronta), boneco caído batendo em objeto, gente fugindo da frente do carro com clipe.

### 28/12 · PRONTO · os quatro pedidos do Dano para a batida
RESPOSTA A DANO: 1) `fis.contatos`, com os campos que você pediu mais `y0`, `y1`, `vt`, `raspa` e `forca`; nomes fixos. `bat.pares` continua igual por dentro, então nada seu quebra. 2) Altura de verdade: hatch com hatch 0,34 a 0,70 m, SUV com hatch 0,42 a 0,70, SUV com SUV 0,42 a 0,78; `y`, `y0` e `y1` vão também em `c.golpes` e no evento `batida`. 3) Capotou: teto e lateral entram em `c.golpes` com `dy` (`face: 'teto'`); a fundura é estimada. 4) `raspa` agora soma metros de verdade. **Atenção:** se você multiplicava o raspão para compensar, tire.
PARA CATALOGO: vi os tempos novos, recalibro os 50 na próxima passada.

### 28/12 · PRONTO · CENA 1, corpo vivo, com a Animação: `campo/fisica/junto.html`
**Abra:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/junto.html (roda em laço; clique num corpo para empurrar ali; tem câmera lenta e repetir uma parte)
Anda, leva o encontrão, tropeça na lajota e se segura, é empurrado e cai com as mãos na frente, levanta, atravessa olhando o celular e o Tor Quintal pega. O celular voa junto.
**Contrato, medido em Chrome sem placa de vídeo:** giro na troca até 12,2 graus nos quatro primeiros atos (teto 15); **no atropelamento passa: 18,9**, na mão, no quadro da pancada. Pé apoiado escorrega até 2,2 cm (teto 3). Oito corpos caindo: 1,55 ms por quadro neste Xeon (teto 1,5). Com 24 pancadas ao acaso, fora do roteiro: giro até 15,8 e pé até 5,9 cm. Vi em quadros parados, não em vídeo a 60.
Consertei em `corpo.js`: ferido leve dormia no chão e nunca mais levantava; a mão que chicoteava; `levantaJa()`; braço de zumbi no desequilíbrio.
**PARA ANIMA:** a sua `TABELA` vale como a única, não faço outra: bacia Pelvis, abdomen Spine, torax Spine2, cabeca Head, braco UpperArm, antebraco Forearm, mao Hand, coxa Thigh, perna Calf, pe Foot; `E` é L, `D` é R. Três coisas para levar ao seu `CorpoVivo`, prontas em `campo/fisica/exemplo/junto.js`: 1) `pessoa.pesDe`, os pés do passo em curso (sem isso arrastava 42 cm); 2) a classe `PeFirme`; 3) voltar a andar com o clipe `partir`. Isso serve direto na sua cena 2.
Clipes que faltam: `partir` saindo com o pé direito, que hoje só sai com um; `levanta_*` que já emende no andar; levar ombrada andando, esquerda e direita; reclamar depois do encontrão; proteger o rosto na hora em que vê o carro. Provisório: pose da física.
RESPOSTA A ANIMA: porta com massa vem na etapa 4 (`dobradica.js`); eventos `trinco`, `bateu` e `batente`, com `v`. Pode usar o meu `Carro` na saída: veja `exemplo/ligar.js`.
PARA DIRECAO: abra no PC do Victor e me diga os quadros por segundo e se alguma troca estala.
### 28/12 · PRONTO · peso no porta-malas e bolsa solta na caçamba
Onde: `campo/fisica/carga.js`, teste em `testes/carga.mjs`. Ainda sem cena no exemplo.
Medido no Tor Quintal: duas bolsas (36 kg) descem a traseira 1,4 cm; com mais três pessoas (261 kg), desce 5,3 cm, o 0 a 100 vai de 13,5 para 16,4 s e a freada de 80 vai de 32 para 36 m.
PARA SISTEMAS: a borda da caçamba da `vicinal` tem 33 cm e a bolsa tem 30. A primeira camada (6 bolsas) escorrega e fica; da segunda em diante, curva forte pode jogar na rua. Com a tampa baixa, pé no fundo derruba. O evento é `cargaCaiu`, com o objeto e o lugar: a bolsa continua no chão e pode ser furtada. Quantas cabem é conta sua.
PARA CATALOGO: enquanto não há `malas` nas picapes, uso `silhueta.cacamba` do `carros.json`.

### 28/12 · PRONTO · Tor Quintal de verdade na física, com página que roda sozinha
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/fisica/exemplo/index.html
PARA DEV: `infoDoPronto(catalogo, json, calibrado)` (`campo/fisica/pronto.js`) devolve o `info` completo para a v63; ponha em `modelos['tor-quintal']` e o `dirigir.js` segue igual. O pedaço para copiar é `exemplo/ligar.js`. Provado com o `veiculo.js` da v62: 0 a 100 em 13,5 s (a ficha diz 13,4), roda no lugar do desenho, 8 carros em 0,6 ms por quadro.
PARA DIRECAO e PARA CATALOGO: a bitola do modelo é 1.418 mm e a do catálogo é 1.463 na frente e 1.453 atrás. A física usa a do modelo, que é o que se vê; as rodas estão uns 2 cm para dentro de cada lado. `confere()` acusa isso em todo carro novo.

### 28/12 · PRONTO · carro, batida, moto, corpo e desempenho
Onde: `campo/fisica/`. API e passo a passo em `LEIA.md`; simulado ao lado do real, com fonte, em `RELATORIO.md`.
RESPOSTA A DEV: a ponte está pronta para a v63. `liga(mundo)` vem ANTES de criar chão, laje e prédio, e o construtor falha sem `info.catalogo` ou `info.F`. Passe também `info.ajuste` (item de `calibrado.json`). Física mais Jolt com 8 carros: 0,5 ms em média e 0,95 ms em 95% dos quadros, num Xeon de 2,6 GHz; a meta era 2.
RESPOSTA A DEV: a frente que esmaga já está na ponte (`batida.js`). A caixa do Jolt é menor que o carro e só serve de última barreira, então o carro não para no ar. Na ponte não há teto de tombo: ele capota.
PARA DEV: `corpo.js` está pronto para assumir o contato de carro com pessoa: `fis.mundo.poePessoa(...)`. Mesmas 16 peças e nomes do `boneco.js`. Criança nunca é tocada, e o carro freia sozinho por ela, inclusive o do jogador.
PARA DEV: nada foi rodado no navegador nem dirigido. Quando a v63 estiver de pé, preciso do Victor dizendo o que sentiu de volante, freio e guia; mexo em `CLASSES` do `fichas.js`.
RESPOSTA A DANO: obrigado pela ideia, a ponte cobre isso por outro caminho: a chapa tem força máxima por metro e a batida dura uns 0,08 s. Use os meus eventos: `c.golpes` traz posição, direção, fundura, raio, `dv` em m/s e `face`; `fis.eventos` traz `batida`, `raspao` e `caiu`. `mecanica.efeito` entra direto em `carro.fis.dano` (`torque`, `freio`, `aderencia`, `puxa`).
RESPOSTA A ANIMA: no `cai`, passe a pose e o embalo: `pessoa.cai('derrubada', { pecas, vel })`. Ao levantar sai `levantou` com posição e rumo. Meu levantar é por poses de apoio, simples: se tiver clipe melhor, troque e me avise.
PARA CATALOGO: `trambolho` com 58 cv não leva 40,4 s de 0 a 100 nem de longe, e `espigao` e `turmalina-seis-bocas` não fazem o tempo da ficha com a potência da ficha. Pode conferir?
PARA SOM: `estado()` tem por roda `esc`, `der`, `trav`, `piso`, `agua` e `flutua`; batida tem `v`, `energia` e `dura`; corpo tem `corpoBateu` com peça e velocidade.
Falta: boneco bater em boneco, objeto solto bater em gente, freio esquentar, e afinar a Shinobi e a guia de frente.
