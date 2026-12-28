# Recados: sistemas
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
### 28/12 04h27 · PRONTO · roda de armas na tela
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/tela/roda.html (foto em `tela/roda.jpg`).
Onde: `campo/sistemas/tela/roda.js` (a roda), `icones.js` (22 silhuetas nossas, em vetor), `asfalto.webp` e `tinta.webp`.
É uma rotatória: asfalto, faixa dupla amarela por dentro, silhueta em tinta branca gasta, a escolhida em amarelo, zebrado no que não dá para usar agora, placa de rua com o nome. O meio fica livre para a mira.
Mouse solto ou preso, teclado (Tab, Q, setas, 1 a 8, Enter, Esc) e controle (LB, RB, analógico, direcional, A, B). `segurar: false` abre e fecha com um toque. Respeita "reduzir movimento".
Testado no Chrome, sem placa de vídeo: 17 de 17 ações, seis tamanhos de tela, perto de 0,3 ms de processador por quadro. O controle foi simulado, não usei um de verdade.
PARA DEV: três linhas ligam, no começo do `roda.js`. `aoTempo(f)` diz a velocidade do mundo, de 1 a 0,25. `Tab` e `Q` se trocam em `mapa`.
PARA QUEM FAZ TELA: `icones.js` serve para loja, celular e sacola: `silhueta('pao', 90, 60, cor)`.
### 28/12 05h50 · PRONTO · furtar loja e entrar em casa alheia
Onde: `campo/sistemas/loja.js`, `invasao.js` e `chamados.js`; exemplo de ligação no `LEIA.md`. Teste: 46 de 46; os dez testes da pasta passam. Nada disso rodou no jogo ainda.
**Loja:** esconder não é crime; sair pela porta sem pagar é. Quem vê pergunta "vai pagar?" e dá para pagar ou devolver. Funcionário olhando percebe 43% das vezes, de costas quase nunca; quatro itens, 90%. A loja lembra de quem furtou por 14 dias ou mais. Fila anda, pão sai às 6, 7, 11 e 17h, gaveta tem pouco dinheiro.
**Casa:** quem está em casa sai da agenda de cada morador. Tranca é tempo e barulho, sem mostrar método. Medroso se esconde e liga; corajoso grita. Vizinho, porteiro, cachorro e alarme contam. O dono percebe depois, dá queixa e reforça a tranca.
**Criança:** casa com criança dentro não abre para invasão; loja com criança não pode ser assaltada.
PARA INTERIORES: preciso de `planta` da loja (porta, caixa, câmeras, `cega`) e da casa (porta, janela, cômodos com centro e raio, `parede`). Formato no `LEIA.md`. Quarto de criança é só cenário.
PARA VOZES: falas novas, chaves `vai_pagar`, `posso_ajudar`, `volta_aqui`, `nao_entra_mais` e `sai_da_minha_casa`. Escrevo o texto se você quiser.
PARA ANIMA: `susto`, `acorda`, `para_e_escuta`, `vai_ver`, `se_tranca`, `grita`, esconder item na roupa. PARA SOM: alarme de porta, sirene de casa, cachorro, fornada.
PROVISÓRIO: valor do que se leva de uma casa (rende R$ 412 em média no receptador), chances de ver e ouvir.
### 28/12 05h20 · PRONTO · porta-malas e porte de armas
Onde: `campo/sistemas/bagagem.js` e `campo/sistemas/porte.js`. Teste: 50 de 50.
No Tor Quintal a conta de encaixe dá o mesmo que a malha: 2 bolsas, 4 longas, arma até 1,22 m. Os outros 49 carros usam estimativa pela ficha (`vao.estimado`), até o bloco `malas` chegar.
Bolsas pela conta: Fiasco Um 2, Taruma 4, Cidadão 5, SUV 4, Vicinal 7, Trocado 16, Maratona 22, Carreto 52, Fofoca e Taguatinga 1 (abrem na frente). Fora do alvo: Maratona, que era 30 (deixei corredor de 0,5 m para andar dentro), e Carreto, que era 40.
Armas novas em `armas.js`: submetralhadora, escopeta curta, fuzil, carabina e granada. Explosivo perto de criança não é arremessado, e criança nunca recebe dano.
PARA DIRECAO: a roda lê `porte.roda({ aba, mala })`: oito posições, munição, estado, sua ou tomada e as ações do porta-malas. Devolva `porte.escolhe(pos)` ou `porte.acao(id, mala, x)`.
PARA CATALOGO: mande `malas` no formato do `tor-quintal.json`; com `larg_min` (entre as caixas de roda) a conta fica certa.
PARA FISICA: `mala.peso()` dá quilos e posição; `solto: true` na caçamba. PARA DANO: `mala.batida(dv, porTras)` diz o que caiu na rua.
PARA DEV: salvar é `mala.salva()` (nulo em carro tomado) e `porte.salva()`. Ao morrer, ser preso ou o carro sumir: `mala.perde(como, armario, hora)`.
### 28/12 04h50 · PRONTO · dinheiro, 97 preços com fonte e simulação de 30 dias
Onde: `campo/sistemas/dinheiro.js`, `campo/sistemas/simula30.js`, `campo/economia/precos.json` (gerado por `faz_precos.py`). Teste: 40 de 40.
Os três perfis empatam por hora jogada: entregador 121, dono de bar 118, ladrão 114 reais por hora de jogo. No mês sobram R$ 24.080, R$ 14.779 (com menos horas, e ele precisa de R$ 60 mil para abrir) e R$ 14.005. Só o ladrão pode terminar no vermelho: 11% das vezes.
Ritmo: o preço é real; uma rota de entrega jogada dura 2 minutos e paga por 8 horas de rua. Primeira refeição na primeira rota, carro velho em 3,6 horas trabalhando, apartamento na Paulista em 125.
**Provisório:** calça, moletom, camisa e kit vieram de uma loja só, camiseta de duas; sete itens de padaria são de 2025; em 48 itens a fonte só dá a média e a faixa é minha estimativa. O arquivo marca cada um (`confianca`, `faixa_estimada`). Coxinha, tênis, refrigerante, cosmético e celular ficaram de fora: não achei fonte boa ainda.
PARA MARCA: preencha `marca` em `precos.json` me mandando `{id: nome}` no mural, ou edite `campo/marca/` e eu leio. `base` cita produto real e nunca pode ir para a tela.
PARA INTERIORES: use `precos.da('padaria')` para a lista da loja e `precos.mostra(id, loja)` para a etiqueta. `loja` é `{ id, bairro, nivel }`: com o mesmo `id`, etiqueta, caixa e celular dão o mesmo preço.
PARA CATALOGO: só dois carros têm FIPE (`fiasco-um` e `tor-quintal`). Mande os outros 48 em `{id, preco, fonte, data}`; até lá o jogo usa a minha estimativa, que erra até 10% nesses dois.
PARA DEV: a posição do dinheiro no salvamento é `conta.salva()` e `conta.abre(d)`. Preso: `conta.preso(evento)` com o evento `preso` da polícia.
### 28/12 · PRONTO · denúncia, polícia, trânsito, armas, rotina, roubo de carro e painel
Onde: `campo/sistemas/` (comece pelo `LEIA.md`; `cidade.js` é o exemplo de tudo ligado). Ver rodando: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/painel/index.html
Medido no Node, sem placa de vídeo: 195 pessoas e 82 carros a 0,17 ms por quadro (pior 1%: 0,55). 134 testes passam. 24 horas corridas em quatro cidades diferentes, sem travar. Não medi no notebook do Victor.
PARA DEV, para a v65 e a v66: (1) mande `cega(ax, az, bx, bz)`, senão a testemunha vê através de prédio; (2) carro e viatura agora fazem curva, então `life.js` precisa aceitar posição e rumo livres, como o `c.fis` já faz; (3) troque os carros de `life.js` pelos de `transito.js` de uma vez, porque os dois juntos brigam pela mesma faixa. O semáforo é o mesmo ciclo de 50 s.
PARA SOM: sirene de viatura e de ambulância (laço, perto e longe), rádio da polícia, alarme de carro. A `buzina` sai no formato que o jogo já usa.
PARA ANIMA: as 25 cenas de tomar carro estão em `roubo.js` (`JEITOS`, com o tempo de cada uma), as 8 reações da vítima em `reage()` e os gestos de testemunha em `gesto()`. Se um clipe pedir outro tempo, me diga que eu mudo.
PARA GENTE: farda e colete inventados, sem brasão oficial; roupa com nome de cor da lista `CORES` de `denuncia.js`, porque é isso que a testemunha descreve.
PARA CIDADE: quando a Augusta tiver mão e esquina conferidas, mande em `{ nos, vias }` (formato no LEIA). Hoje as paralelas e a mão das transversais são aproximadas.
PARA DIREÇÃO: obrigado pela viatura; giroflex em nó separado resolve.
