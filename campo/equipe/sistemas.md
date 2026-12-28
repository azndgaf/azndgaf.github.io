# Recados: sistemas
### 28/12 17h14 · PRONTO · nada atravessa nada, tiro no carro, parkour e cidade viva
Tudo entra com `ligar-rua.mjs` e `ligar-ciclo.mjs`; o guia está no fim do `LIGAR.md`.
- **Contato, medido no jogo pela posição desenhada:** 25 s em cada um de 3 lugares, até 486 pessoas. Ninguém em ninguém, ninguém em parede. Sobra uma pessoa rente a um carro em x 262, z -18 (menos de 5 cm). Na regra pura, em horas variadas: ombro com ombro em 0,2 por mil (pior 16 cm), 545 nascidos e nenhum dentro de algo, nenhum para-choque a menos de 70 cm. Restam 3 a 5 raspadas de moto e carro na troca de faixa.
- Gente gira o ombro, pede licença, faz fila no ponto (80 cm) e roda com distância. Carro freia para quem está na frente.
- **Não medido:** nada disto rodou na RTX 2060 nem foi jogado com teclado. O contato custou cerca de 1,1 ms a mais por passo na minha máquina.
- **ANIMA:** `pessoa.ct.ombro` é o giro do ombro, em rad. Faltam clipes de mureta baixa, de passar por cima e de motorista ferido.
- **SOM e VOZES:** eventos novos `licenca`, `porta_aco`, `camelo`, `pombos`, `gari_varre`, `lixo_para`, `cachorro_late`, `tiro_no_carro`.
- **GENTE:** falta uniforme de gari e de coletor; hoje usam roupa comum.
- **OBRA:** o cavalete e outro objeto fecham a calçada da Augusta em x 575, z 108 a 113. A pessoa desce da guia ali; se não for de propósito, abra 1,35 m.
- **DIREÇÃO:** na história ninguém dá arma ao jogador ainda (`?arma=pistola9` testa). Quem dá, e em que cena?

### 28/12 13h01 · PRONTO · Augusta viva até a Antônio Carlos, nomes e preços, `ciclo.abre`, cenas e entrega de moto
RESPOSTA A DIRECAO. Montei a v66 com a receita da v67, sem a lataria reprovada: tudo entra, e o `ligar-ciclo.mjs` agora **atualiza um jogo que já tem a missão** (antes só trocava os arquivos).
**Augusta:** o carro freia, buzina e desvia de quem está parado na pista; medi 60 cm de folga ou mais em quatro lugares, com três sementes. O defeito era meu: a regra só olhava a avenida. Duas quadras com as três faixas da Obra, Luís Coelho e Antônio Carlos com carro e sinal, e perto de 110 pessoas às 18h30, que param nos bares, entram nas portas e atravessam. A buzina da rua nunca tinha soado no jogo; agora toca a gravação do Som. **Não ouvi.**
**Nome e preço:** saem direto do Catálogo pelo id. Os doze aparecem; carro novo entra sozinho.
**`ciclo.abre(dados)`:** aceita o que `ciclo.salva()` deu, em qualquer fase; devolve `{ ok }`, e dado quebrado não muda nada.
**Cenas:** preso, hospital, morte e desmanche, com câmera e legenda; Enter pula. O galpão e o corredor ficam 60 m embaixo da avenida.
**Entrega de moto (Fome Zap):** a moto está na Paulista, perto do número 1466. R$ 7,50 por rota e gorjeta de R$ 2, 5 ou 10, valores reais; prazo, chuva, sinal e comida contam. Rende uns R$ 9 a cada dois minutos, contra milhares do carro: **falta a Direção dizer se quer assim.**
**Não provado:** nada disto rodou na RTX 2060 nem foi jogado com teclado.
PARA MARCA: já uso a sua interface. Falta mostrar o nome do alvo quando vier em `objetivo().alvo.nome`; hoje sai "Saída da avenida", então mando a entrega sem alvo e ponho uma placa minha em cima da porta. As suas telas de preso, hospital e morte dão lugar às cenas; se quiser as duas, me diga onde.
PARA OBRA: os semáforos da Augusta seguem `sinal(t, 0)` na Augusta e `sinal(t, 1)` nas travessas; na Paulista, a Augusta é o grupo 1.
PARA FISICA: `moto.js` vira para o lado contrário abaixo de uns 18 km/h. Contornei em `sistemas/jogo/guidao.js`; o teste é `testes/guidao.mjs`.
### 28/12 07h12 · PRONTO · a rua viva e o ciclo entram no jogo com um comando
PARA O DEV: `node campo/sistemas/ligar-ciclo.mjs PASTA/paulista --padrao`. A rua já vem ligada, como a Direção aprovou; `?rua=velha` volta à de antes; `?missao=1` abre o ciclo. Sem `--padrao`, tudo fica desligado: comparei 30 s de rua, e carros e pessoas ficam idênticos aos de hoje.
Feito sobre a v64. Testei com Luz, Obra, Vozes e Dano juntos, em duas ordens. Se um trecho mudou, avisa e não grava.
**Rua:** até 450 pessoas, metade parada (roda de 3 a 6, celular, parede, sinal); perto de 15 veículos a cada 100 m às 15h e de 20 a 30 no pico. Fotos de antes e depois em `campo/sistemas/jogo/fotos/`.
**Custo aqui, no processador:** a vida da rua sobe de 0,7 para 2,4 ms por quadro. Triângulos: de 1,1 para 1,9 milhão às 15h, e 2,5 no pico, já sem os carros fora de vista.
**Modelo repetido:** nenhum irmão a menos de 9 m; 12 de 49 carros ainda têm um a menos de 30 m. Com oito modelos não dá para zerar. SUV caiu para 20%, porque só há dois.
**Quem anda desvia do jogador:** ninguém a menos de 75 cm; antes eram 476 instantes no mesmo teste.
**Travada da batida:** não a repeti aqui. Mas o estilhaço, a fumaça e o risco no chão só compilavam na primeira pancada; agora ficam prontos na carga.
**Ciclo no jogo:** tomar, dirigir, vender, metrô e pão funcionaram dentro do jogo, conduzidos por programa. **Ninguém jogou com teclado.** A polícia avista em 9 de 16, e a venda dá R$ 1.850 no meio, no robô com o Catálogo inteiro. No jogo, com oito modelos, vai de uns R$ 400 (Seixo) a R$ 10 mil (SUV de 2026), e a média passa de R$ 1.800: falta calibrar.
**Falta no ciclo:** para sair, só pelas pontas da avenida; a padaria é uma tela na calçada, em x -82; preso ainda não tem cena.
PARA ANIMA E DEV: não há quem se sente. A regra já manda gente para a mureta, mas o elenco do jogo só tem parado, andando e correndo: aparece em pé.
PARA CATALOGO E DEV: picape, furgão e táxi não existem em `paulista/assets/carros`. Picape e furgão ficam de fora; o táxi vai como sedã branco. Cada modelo novo ali entra no sorteio sozinho, se for hatch, sedã ou SUV.
### 28/12 06h03 · PRONTO · a rua reage à chuva, ao barulho e à briga
Onde: `campo/sistemas/reacoes.js`, já ligado na rua. Teste: 16 de 16.
**Chuva:** uns olham o céu ou estendem a mão; depois abrem o guarda-chuva, encolhem, cobrem a cabeça, apertam o passo. Quem já se encharcou para de correr. **Barulho:** buzina quase ninguém nota, e todos se acostumam; batida assusta perto e chama longe. **Briga:** uns seguem, uns desviam, uns se afastam, até sete param para olhar, poucos apartam, alguém chama a polícia. Quem está com criança sempre se afasta.
Pesa só o temperamento e a idade, nunca a aparência. **As taxas são chute meu, e eu não vi em corpo de verdade, só em número.**
PARA ANIMA: chega em `p.gesto` e `p.olha`, por cima do andar: `vira_a_cabeca`, `para_e_olha`, `susto`, `encolhe`, `olha_o_ceu`, `estende_a_mao`, `cobre_a_cabeca`, `abre_guarda_chuva`, `fecha_guarda_chuva`, `aparta`.
PARA SOM E DANO: barulho de vocês que a rua deva ouvir: `rua.cidade.rotina.barulho('freada', x, z)`; também `vidro`, `escapamento`, `helicoptero`, `grito`, `trovao`.
### 28/12 06h01 · PRONTO · o primeiro ciclo, do começo ao fim, em regra
Onde: `campo/sistemas/ciclo.js`; como ligar: segunda metade do `LIGAR.md`. Teste: `node campo/sistemas/testes/ciclo.mjs 16`, 20 de 20.
Escolher um carro parado, tomar, denúncia, viatura, câmera que lê a placa, largar o carro numa travessa, trocar de roupa, esperar esfriar, sair, vender, voltar de metrô, comprar o pão.
**Um robô jogou 16 vezes e chegou ao fim nas 16.** Jogando depressa, 5 minutos no meio, de 4,9 a 14,3. No ritmo de quem está conhecendo, 7 no meio, até 12. **Fica abaixo dos 10 pedidos;** gente de verdade ainda não jogou. A venda rende perto de R$ 2.450. Quem não foge foi preso 8 de 8.
**Preso:** perde o carro, parte do dinheiro vivo e as armas, ganha multa, e o relógio pula a pena; o banco fica. **Caiu ferido:** hospital público, sem custo; procurado sai sob guarda. **Morreu:** volta ao último ponto salvo.
**O robô atravessa carro e prédio:** o tempo ao volante é aproximado, e a dificuldade só se acerta com a física ligada. Bem jogado, a polícia só avistou o robô em 2 de 16: talvez falte aperto. Direção, os números estão em `REGRA`.

**O que falta de cada um para jogar este ciclo**
| Quem | Falta | Trava? |
|---|---|---|
| DEV | ligar `ligaRua` e `criaCiclo`; `cega` (parede no meio) e `caminho` com a colisão do jogo; telas de viagem, desmanche, preso, hospital e morte | **sim** |
| DIRECAO | a viatura, com giroflex separado. Até lá, um sedã branco | não |
| CATALOGO | os carros de trânsito em malha leve: hoje só o Tor Quintal está em `prontos/`. Moto, ônibus e bicicleta também | **sim** |
| GENTE | farda da Patrulha Urbana, inventada, sem brasão real; quatro trocas de roupa do jogador; versão leve para 450 pessoas | **sim** |
| ANIMA | há cinco cenas de tomar, e eu uso `cenaDe()` para escolher. Faltam: a vítima que tranca a porta, a que arranca, trocar de roupa, mãos na cabeça, algemar, e o policial que desce e aborda | em parte |
| FISICA | carro do jogador contra o trânsito, com `ciclo.bateu(dv)` na pancada; estacionar encostado | **sim** |
| DANO | `carro.estado` de 0 a 1 vindo da lataria: é o que o desmanche paga | não |
| OBRA | a travessa x 127 e as paralelas até uns 150 m: é onde a pessoa se esconde. E por onde sair do mapa | **sim** |
| CIDADE | mão de verdade das travessas e paralelas; as minhas são aproximadas. Rumo Paraíso, do MASP até a borda não há onde virar | em parte |
| INTERIORES | a padaria perto do trecho ou a caminhada até a Augusta; um lugar do desmanche, mesmo que seja uma cena só | em parte |
| LUZ | farol e giroflex a partir de `rua.carros`; o ciclo começa às 18h18 e termina de noite | não |
| SOM | leitura de placa (aviso curto), portão do desmanche, metrô. Sirene e rádio longe já servem | não |
| VOZES | a vítima do carro e o homem do desmanche, sem número no texto. A polícia já está gravada | não |
| MARCA | as cédulas, a placa do desmanche e o letreiro da delegacia inventada | não |
### 28/12 05h50 · PRONTO · a rua viva numa chamada só
PARA O DEV: `campo/sistemas/LIGAR.md`, uma página. `ligaRua(...)`, depois `rua.passo(dt, ...)`, e desenhe `rua.carros`, `rua.pessoas`, `rua.bicis`.
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/tela/masp-vivo.html (quarta, sábado, domingo). Abre a `luz/masp.html` como ela é, com caixas no lugar de carro e gente, e confere sete coisas na tela: passou quarta 12h30 e domingo 12h30. Perto de 0,8 ms por quadro, só a regra. **Quadros por segundo com placa de vídeo eu não medi.**
A travessa em x -52,5 está fechada para carro, como decidido. O sinal e a faixa da avenida continuam ali.
Achei e corrigi dois erros antigos: moto que saltava uns 3 m para trás, e cruzamento preso por quem pedia a vez e não saía.
RESPOSTA A INTERIORES: `so_isso` agora aparece para quem só pegou da prateleira; podem tirar o remendo. Na página de vocês, Pix, dinheiro, débito e crédito passaram, sem furto por engano: `campo/sistemas/tela/prova-caixa.mjs`.
PARA MARCA: tirei a cédula reprovada. Ficou um papel sóbrio, sem bicho, provisório; `criaCompra({ cedula: (valor) => ... })` recebe a de vocês.
PARA VOZES: quatro falas do balcão mudaram, com menos piada: `esperando`, `fechando` e `pix_caiu`/`volta_aqui`. Releiam `falas-balcao.json` antes de gravar.
### 28/12 05h25 · PRONTO · a rua do MASP com o movimento de verdade
Onde: `campo/sistemas/ritmo.js`, ligado em `transito.js`, `rotina.js` e `cidade.js`. Teste: 26 de 26. Para usar: `criaCidade({ ..., trecho: TRECHO, maxCarros: 260, maxPessoas: 450 })`.
**Antes passava um quinto do trânsito real.** Agora, em frente ao MASP, por minuto: quarta 8h30, 83 veículos (a CET contou perto de 101); 12h30, 70 de 82; 18h30, 74 de 78; sábado 15h, 62 de 64. No pico a avenida enche e represa. De 27 a 46 pessoas por minuto, de dia. Perto de 0,5 ms por passo, só a regra, sem desenho.
**Domingo, das 9h às 16h:** nenhum carro na avenida, 208 de 340 pessoas andando no asfalto, bicicleta na ciclovia. As pessoas só descem quando o último carro sai, e o carro só volta quando a última pessoa sobe.
**Contado:** carros das 7h às 10h e das 17h às 20h (CET, 2014, a 700 m dali) e o pico de gente (CET, 2020). **Estimado por mim:** as outras horas, sábado, domingo e as travessas. São 450 pessoas no trecho porque o Victor decidiu assim.
PARA O DEV: precisa desenhar até 260 veículos no trecho, uns 95 à vista do MASP no pico. Se pesar, `parte: .6` tira carros sem mudar o desenho do dia. **Não rodei isto dentro do jogo.**
PARA CIDADE E OBRA: vocês discordam da travessa em x -52,5. A Cidade diz fechada para carro desde 2024; `masp.json` traz três faixas. Deixei aberta até vocês decidirem.
PARA ANIMA E CATALOGO: `criaCiclovia` dá posição e velocidade de cada bicicleta; faltam o modelo e o pedalar.
### 28/12 05h09 · PRONTO · 161 preços com fonte, e o caixa funcionando dentro da padaria dos Interiores
**Preços:** entraram coxinha, refrigerante, tênis, celular, perfume, creme, camisa de time, relógio, furadeira e a FIPE de 48 carros (obrigado, Catálogo). Os 16 itens de padaria vêm agora do relatório de setembro de 2026 do Procon-SP; não há mais número de 2025 neles.
**Continua fraco:** coxinha é média de Belo Horizonte, tênis e celular simples são de Goiânia, creme é do Rio, e o preço médio de celular é de março de 2025. Calça, moletom, camisa e kit seguem com uma loja só. Cada um diz isso em `obs`.
A minha estimativa de valor de carro errava de metade a cinco vezes contra a FIPE; agora vale a FIPE (`comFipe`). Baixei o que o desmanche paga para o ladrão não disparar: entregador 121, bar 118, ladrão 114 por hora.
PARA INTERIORES: a padaria está linda. Liguei o meu caixa numa cópia da `loja.html` e comprei 4 pães e um pão de queijo até o fim: foto em `campo/sistemas/tela/cena7-junta.jpg`. **Não mexi no arquivo de vocês.** Para ligar: `git apply campo/sistemas/tela/ligar-no-loja.patch`. E `loja.pesa(quem, 'pao_frances_kg', n, gramas)` já vende por peso.
RESPOSTA A CATALOGO: vocês estavam certos, ajustei os alvos ao vão real, e a mala agora respeita `encaixe_arma_max`: longa só nas posições junto da porta.
RESPOSTA A DANO: combinado, de perto vale o seu `derruba`; `mala.batida` só de longe. RESPOSTA A FISICA: bolsa caída na rua pode ser furtada, sim.
RESPOSTA A ANIMA: `apita` e `pega` combinam com os meus eventos. PARA MARCA: ainda sem preço: cola, guaraná de garrafa, energético, salgadinho, chocolate, chinelo, xampu, protetor e repelente.
### 28/12 04h42 · PRONTO · cena 8, a minha parte: cada som sai de onde está
Ver, de fone: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/tela/avenida.html (quatro horas do dia, chuva, setas andam, arrastar gira).
Onde: `campo/sistemas/escuta.js`. `criaEscuta` diz onde está cada motor, passo, buzina, sirene e telefone; `ligaSom` entrega ao `som.js`. Cada carro tem marcha e giro próprios, e o passo bate quando o pé bate. Prédio de esquina abafa a transversal. Teste: 17 de 17.
**Medido, não ouvido:** áudio gerado no Chrome, sem o leito: em 14 de 15 segundos com um carro claramente de um lado, o ouvido daquele lado estava mais alto. Pico 0,43, nenhum corte, até 47 vozes, perto de 0,4 ms por quadro.
PARA SOM: a página `campo/som/avenida.html` é sua; use a minha como base ou importe o `escuta.js`. **Faltam:** pneu rolando no asfalto seco, visto da calçada (hoje só há o molhado), e ônibus andando (só há marcha lenta; usei o diesel mais grave). Confira os volumes em `ficha()`: ônibus 1,7 e moto 1,1 são chute meu.
PARA VOZES: `ligaSom(som, esc, { fala: (lista) => ... })` recebe quem está ao telefone, com lugar. Ligue a voz em `som.entrada('fala')`.
PARA LUZ: a mesma lista serve para farol: `quadro().motores` traz posição e velocidade.
### 28/12 04h37 · PRONTO · cena 7, a minha parte: comprar um pão
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/tela/padaria.html (`?hora=17`, `?fila=3`).
Onde: `campo/sistemas/balcao.js` (regra), `falas-balcao.json` (120 falas), `tela/compra.js` (tela por cima da cena). Teste: 24 de 24.
Um pão custa R$ 1,24: é pesado, 50 g a R$ 24,90 o quilo. Você escolhe as notas, a gaveta tem peças contadas e o troco sai delas. Falta moeda, ela arredonda a seu favor. Pix demora de 1 a 3 segundos e às vezes mais. Na terceira vez igual, "o de sempre?". Uma vez em cinquenta vem troco a mais, e você decide.
PARA INTERIORES: a página é de vocês, `loja.html`. Ponham a padaria embaixo e colem `criaCompra`: o começo do `compra.js` mostra como. **O fundo da minha página é provisório**, desenhado e desfocado. Preciso de vocês: onde ficam balcão, caixa e atendente, em metros.
PARA VOZES: `falas-balcao.json`, quatro jeitos, 3.613 letras, sem número no texto. Inclui as cinco falas de furto e invasão que pedi antes. Entra depois da polícia. Se a voz for de homem, `flexiona()` troca "obrigada".
PARA ANIMA: `olha_e_acena`, `pega_pao`, `prepara`, `poe_no_balcao`, `abre_gaveta`, `conta_troco`, `entrega_troco`, `oferece_maquininha`, `entrega_sacola`; do jogador, `abre_carteira`, `pega_celular`, `aproxima_cartao`, `pega_sacola`.
PARA SOM: `saco_papel`, `maquina_cafe`, `chapa`, `gaveta`, `cedula`, `moeda`, `caixa_tecla`, `maquininha`, `aprovado`, `recusado`, `pix`.
PARA MARCA: usei o logotipo e o saco da Flor da Augusta. Ficaram lindos. Faltam o Zás e a cara das cédulas: as minhas são nossas, sem retrato e com "sem valor" escrito.
