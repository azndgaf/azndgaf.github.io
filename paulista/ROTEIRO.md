# Roteiro do projeto Paulista

Endereço publicado: https://azndgaf.github.io/paulista/

Lista viva de tudo o que foi pedido, alinhada ao [PROMPT-MESTRE.md](PROMPT-MESTRE.md).
Estados: **feito**, **em parte** ou **em andamento**, **não feito**. Anotar, registrar ou pôr na fila não é fazer: só conta o que está no jogo. Regra: uma etapa pequena por publicação,
conferida antes de seguir, com o aviso do que olhar. Quem confere é o Claude no Chrome, no
computador do Victor (Ryzen 5 5600X, RTX 2060 6 GB, ultrawide 34").

Limite que vale para todas as etapas: o ambiente em que o código é escrito não tem placa de
vídeo. Ali dá para ver as imagens e achar erros, mas **não dá para medir fps de verdade**.
O fps de cada etapa é o do benchmark (tecla B) rodado no computador do Victor, e entra na
seção 8.

---

## O QUE FALTA (revisão geral de 27/12/2026, recado CW 3; ordem do recado DC, confirmada no DD)

**Como ler.** São 124 pedidos na tabela da seção 1 (0a a 0d e 1 a 120; os três últimos chegaram depois da contagem abaixo). Depois desta revisão: **71 não feitos**, 33 em parte ou em andamento, 17 feitos ou regras de trabalho em vigor. "Anotado", "registrado" e "na fila" deixaram de ser estado: tudo o que não está no jogo aparece como **não feito**. A lista de defeitos, no fim deste arquivo, tem 61 linhas; as abertas estão citadas aqui pelo número (d. N).

**Regra das versões (DC):** toda versão publicada traz uma coisa que se VÊ E JOGA na avenida. Estudo, inventário, laboratório e gravação de voz seguem por baixo e não contam como versão.

**ONDE PAREI (27/12/2026, depois da v44, que é só a correção da trava da v43; o dano de veículos do DI passa a ser a v45):** o marco jogável do recado DC está publicado e roda: v40 dirigir, v41 colisão de carros e pessoas que fogem e caem, v42 pessoas pensando (tecla I), v43 boneco físico nos atropelados (entrega mínima: 15 peças com tônus, sem músculos de verdade). Próximos, nesta ordem: (a) VOZ DO JOGADOR, que tem prazo (crédito até 4/1): `data/falas_jogador.json` está ESCRITO (188 falas, 4.910 letras). A voz mudou para a Lax Whisper (recado DL): falta o Victor confirmar de ouvido a fala de teste na `vozes.html`; confirmado, gravar com `modo=jogador_falas` no workflow `paulista-vozes` do `potinho-estudio` (o programa já lê a voz do arquivo; apagar antes o `paulista-vozes/jogador/manifesto.json` antigo, que é da voz do MarcusAlemao), escrever e gravar as 60 falas de pensamento, e ligar tudo na tecla E; (b) v44: dano de veículos, etapa 1 (recado DI, `campo/dano-veiculos.md`: peças que abrem, penduram e caem) com o som por carro (DJ, `campo/som.md`); (c) por baixo: músculos e ficar em pé no laboratório (CZ 1 e 2); rodas alinhadas e mais 10 modelos (DF). Nada ficou pela metade no código: o que está em `main` é o que foi testado.

### Ordem em que vou atacar, e o que depende do quê

| Ordem | Versão | O quê | Depende de |
|---|---|---|---|
| 1 | v40 (publicada) | DIRIGIR: F entra e sai, W S A D, freio de mão, câmera atrás e no banco, carro com motor, câmbio e suspensão do Jolt | nada |
| 2 | v41 (publicada) | COLISÃO DE CARROS: o atingido é empurrado, o motorista freia e reage, amassado simples, gente na frente desvia e cai | v40 |
| 3 | v42 (publicada) | PESSOAS PENSANDO: intenção por pessoa, comportamentos que se veem (chuva, ambulante, ponto de ônibus, banco, conhecido, fuga, olhar a batida) e tecla que mostra o pensamento | nada; usa `vestuario.json` e `comercios_paulista.json` |
| 4 | v43 (publicada, entrega mínima) | BONECO FÍSICO NA AVENIDA (DA b): esbarrão forte, atropelamento com tônus, levantar; até 8 ao mesmo tempo; endereço de teste com carro vindo | músculos e ficar em pé no laboratório (CZ 1 e 2), feitos por baixo durante a v41 e a v42 |
| em paralelo | sem versão | VOZ DO JOGADOR: escolha do Victor, depois escrever e gravar tudo até 3/1/2027 (prazo do crédito: 4/1) | escolha da voz |
| 5 | v44 em diante | DANO DE VEÍCULOS em cinco etapas (DI; a etapa 1, peças que abrem, penduram e caem, é a v44) com o SOM por carro (DJ) | v43; modelos separados em peças no Blender |
| 6 | depois | o resto, na ordem em que os recados chegaram: CR (nome da rua, minimapa, placas, pixação), CT (rodas novas, capacete e piloto, pintura, asfalto com poça), CU (nome, capa, menu, salvar), CV (diálogo em três etapas, telefone, celular, denúncia), CW (armas, comerciante), CX (relevo), CY (primeira pessoa com corpo, mouse, rádio), CZ (resto dos músculos), DB (Audius), e os anteriores da fila | cada um diz abaixo |

### Física
- 91 (CD), 113 (CZ), 114 (DA): boneco ativo. FEITO só o esqueleto de 15 peças no laboratório (v39). FALTA: músculos, ficar em pé, andar híbrido, limites anatômicos, cápsulas e pé em duas peças, torção na pele, pilha estável, custo e thread separada; depois na avenida (v43); depois soco, proteção, antecipação e lesão. Abertos: d. 47, d. 61.
- 24, 44 (AE): um motor só para tudo. O carro do jogador já está no Jolt (v40); o laboratório antigo de carros ainda usa o Rapier e sai quando V1 a V6 passarem para o Jolt.
- 93 (CF): veículos V1 a V6 com página de teste e fotos. A v40 entrega parte de V1 e V2 dentro do jogo (suspensão por roda, pneu com atrito, câmbio); faltam os testes de cada etapa, V3 a V6 e moto, ônibus e micro-ônibus.
- 45 (AF): deformação da lataria, dano por componente, combustível, fogo. Depende da colisão (v41).
- 46 (AG): massa real por modelo e `data/materiais.json` com fonte. As fichas da v40 são ESTIMADAS e estão marcadas assim em `js/veiculo.js`.
- 47 (AH): objetos soltos, pegar e arremessar, destruir mobiliário, conserto da cidade, guincho. Depende da v41.
- 58 (AU): golpes com preparação, contato e recuperação; machucado comum. Depende do boneco (v43).
- 16, 80 (BS): colisão em tudo e colisão exata. Hoje: caixas de prédio, banca, poste e tronco; pessoas por círculo. Abertos: d. 39, d. 54.
- 111 (CX 3): física com a inclinação da rua. Depende do relevo.
- 107 (CT 5): asfalto com relevo e poça só onde afunda; aderência no molhado.

### Veículos e dirigir
- 8, 56 (AR, AS), 116 (DC 1): DIRIGIR. FEITO na v40 para carro de passeio. FALTA: ônibus, micro-ônibus e moto; animação de entrar; tomar o carro de alguém com as 20 variações; porta; motorista que sai; retrovisor.
- 107 (CT 1 a 4): rodas refeitas do zero, giro conferido em página de teste, capacete e roupa do piloto, pintura com verniz. Parado no meio pela mudança de ordem; o Blender em Python instala aqui (conferido). Abertos: d. 11, d. 57.
- 21, 112 (CY 2): controles padrão, mouse e tabela única de teclas.
- 34 (U), 49 (AJ), 72 (BI, BJ): frota de 30, 50 e 150 modelos com chance real pela Senatran. Hoje são 10. Aberto: d. 53.
- 37 (X), 64, 67 (BA, BD), 95 (CH 2): veículos de serviço e viaturas no trânsito; candidatos do Sketchfab ainda não conferidos.
- 60 (AW): gestos do motorista, passageiros, gente no ônibus. Aberto: d. 46.
- 61 (AX): reflexo de tela, gotas no vidro, limpador de para-brisa.
- 73 (BK): conserto automático de modelos em Blender nos Actions.
- 75, 76 (BM, BN, BO): marcas e nomes fictícios nos carros, com emblema nosso.
- 36 (W): bicicletas, tecla para qualquer veículo, ficha física por veículo.
- 69 (BF): velocímetro (FEITO o simples na v40), painel funcional em primeira pessoa.
- 86 (BZ 3): conversão nas esquinas. d. 49: ônibus articulado. d. 4, d. 10: Voyage sem vidro, lataria ondulada.
- 112 (CY 3), 115 (DB): rádio, Minhas músicas, estações livres, Audius.

### Pessoas e cérebro
- 94 (CG), 100 (CM), 102 (CO), 103 (CP), 116 (DC 3): cérebro, ficha, vontades, agenda, lugares com função, personalidade. Primeira versão visível na v42.
- 91 (CD parte 2), 43 (AD): vida entre as pessoas: sentar, encontros, grupos, cenas curtas, artistas e comida de rua, origem e destino.
- 12, 23: pele, roupa e andar de perto. Abertos: d. 5, d. 15, d. 16, d. 23.
- 40 (AA), 51 (AL), 52 (AM), 96 (CI): 13 tipos por combinação, mais de 200 pessoas distintas, arquétipos e Censo, 100 rostos novos. Hoje: 79 convertidos, 69 na avenida. Abertos: d. 3, d. 28, d. 60.
- 95 (CH 1), 104 (CQ 3): uniforme só onde faz sentido e ligação com `vestuario.json`.
- 36 (W), 38 (Y): 1% ao celular e 1% digitando; pessoas em situação de rua, com dignidade.
- 22: movimento por dia e hora (FEITO o número de pessoas por hora) e `eventos.json`.
- 112 (CY 1): primeira pessoa com corpo inteiro.
- d. 48: ambulantes com mercadoria de verdade e gesto.

### Vozes e diálogo
- 109 (CV 1): voz do jogador. FEITO: 10 candidatas na `vozes.html`. FALTA: a escolha do Victor, 180 falas do jogador escritas e gravadas.
- 109 (CV 2, 3): diálogo em três etapas (240 respostas em voz de homem e de mulher), 40 monólogos ao telefone, atendentes do 190, 192 e 193, comerciante.
- 90 (CC): conversas fala por fala, estoque de 40 conversas e 30 telefonemas, boca, regra do ambulante, sem repetição. FEITO: silêncio como padrão e resposta da tecla E. Aberto: d. 51.
- 92 (CE): 3.000 frases curtas, uma voz cada.
- 113 (CZ 9): boca sincronizada, gestos de fala, uma voz fixa por pessoa. Aberto: d. 55.
- 101 (CN), 102 (CO): página `fala-ao-vivo.html` para medir fala gerada na hora.
- 35 (V), 42 (AC), 53 (AO), 68 (BE): reações de quem é agredido (30) e 80 falas de reação; voz combinando com o personagem.

### Polícia e crime
- 89 (CB 4 a 6), 69 (BF): PM armada com escudo original, procurado em 6 estrelas, frequências reais em `data/eventos_rua.json` com fonte.
- 95 (CH 2): Bombeiros e SAMU fiéis a São Paulo.
- 55 (AQ), 57 (AT): percepção por visão e luz, testemunhas, acuidade visual, medidores.
- 109 (CV 4, 5): celular do jogador (corrida, 190, 192, 193, mapa) e denúncia em sete passos.
- 110 (CW 1, 2): armas e comerciante.
- 38, 39, 53, 54 (Y, Z, AN, AP): roubos, discussão, briga, reação no assalto. Só as taxas estão gravadas.

### Interiores
- 0d, 16: cinco interiores em que dê para entrar, com porta e colisão.
- d. 9, d. 25, d. 58: interior de loja por categoria (café, sorveteria, farmácia, banco), usando `comercios_paulista.json`.
- 110 (CW 2): predinho do comerciante, com escada e sala detalhada.

### Metrô
- 6, 29: estações e trem funcional entre Consolação, Trianon-MASP e Brigadeiro.

### Mapa e cidade
- 15, 97 (CJ), 95 (CH 3): avenida inteira e cidade inteira em anéis; estudo M0 a M3 com números; regra de distância de visão.
- 98 (CK): banco de dados da cidade em repositório à parte, `BANCO.md`, `mapa.html`.
- 111 (CX): relevo pelo modelo de terreno da Prefeitura.
- 7, 28: gerador de trecho, blocos, manifestos, três anéis.
- 79 (BR, BT), 83 (BW): corpo dos prédios por lote. Em parte. Abertos: d. 20, d. 21, d. 35, d. 38, d. 45.
- 18, 105 (CR 3, 4): letreiros variados, placas da CET, pixação com grupos inventados.

### Interface
- 108 (CU): nome Cr1me Hed1ondo: São Paulo, capa, menu, salvar e carregar.
- 105 (CR 1, 2), 69 (BF): nome da rua na tela, minimapa que gira.
- 50 (AK): PROMPT-MESTRE atualizado da seção T em diante.
- 74 (BL): teste automático nos Actions (hoje rodo o mesmo roteiro aqui antes de publicar).

### Visual
- 17, 30, 33 (T): texturas com densidade mínima, KTX2, catálogo de ids.
- 31, 32, 63 (AZ): volumétricos, modo foto com traçado de caminhos, luz única para pessoas, carros e objetos. Abertos: d. 5, d. 12, d. 52.
- 2, 26, 27: recursos livres e referências ainda não usados.
- d. 29, d. 30, d. 59: troncos pesados, envio do desenho alto, CPU acima de 8 ms no teste do Victor.

---

## 1. Pedidos, na ordem em que chegaram

| # | Pedido | Estado |
|---|---|---|
| 0a | Cena navegável da Paulista (MASP, FIESP, Trianon), noite de chuva, a pé e de drone | feito (v1 a v3) |
| 0b | Teleportes 1 a 5, contador de fps fora do canto inferior direito, colisão do drone com árvores | feito (v3) |
| 0c | Plantas dos prédios do OpenStreetMap com crédito na tela | feito (v3) |
| 0d | Pelo menos 5 interiores em que dê para entrar | **não feito**: pendente (fase 7) |
| 1 | Projeto em `paulista/` no azndgaf.github.io, sem mexer no que já existe | feito |
| 2 | Recursos profissionais com licença livre e arquivo de créditos | em andamento (seção 5) |
| 3 | Modo Ao vivo com hora e tempo reais, fonte e hora na tela; Noite de chuva selecionável | feito; conferido com o serviço real em 27/12/2026 |
| 4 | Marcas fictícias originais, sem imitar marca real e sem repetir no quarteirão | feito (56 marcas); conferência de perto pendente |
| 5 | Cada negócio na posição real; bancas, metrô e pontos de ônibus como mobiliário | feito (seção 6) |
| 6 | Metrô fiel e trem funcional entre Consolação, Trianon-MASP e Brigadeiro | **não feito**: pendente (fase 9) |
| 7 | Documentação e base pronta para crescer | em andamento (ARQUITETURA.md feito; gerador de trecho e chunks na fase 11) |
| 8 | Dirigir os carros | **não feito**: pendente (fase 8) |
| 9 | ROTEIRO.md com todos os pedidos e publicação em etapas pequenas | feito, permanente |
| 10 | Art bible e orçamento técnico registrados | feito (PROMPT-MESTRE.md, seções 10 e 11) |
| 11 | Direção para pessoas e para veículos; fontes de carros; decisão de liberar as réplicas | **não feito**: registrado (PROMPT-MESTRE.md, seções 4 e 5) |
| 12 | Hiper-realismo de perto como requisito; pipeline de pessoas com Blender headless | **não feito**: registrado (regra 8 e seção 4 do PROMPT-MESTRE); execução na fase 3 |
| 13 | PROMPT-MESTRE.md como documento único, e ROTEIRO.md alinhado a ele | feito |
| 14 | Ferramentas de teste sem mouse | feito (fase 1), conferido |
| 15 | Mapa do nº 620 ao 2100, com as âncoras conferidas | **não feito**: registrado (PROMPT-MESTRE, seção 3); fase 9 |
| 16 | Colisão em tudo | **não feito**: registrado (seção 7); completa na fase 7, e o que nascer antes já nasce com colisor |
| 17 | Texturas: densidade mínima, itens obrigatórios por superfície, KTX2 | **não feito**: registrado (seção 12); fase 2 |
| 18 | Letreiros com alturas, formatos e técnicas variados | **não feito**: registrado (seção 4); fase 5 |
| 19 | Orçamento por quadro: 300 draw calls, 2 mi de triângulos, 12 ms de GPU, 2 MP | **não feito**: registrado (seção 13); teto de 2 MP feito |
| 20 | Critério de aceite de cada etapa | regra de trabalho em vigor (não é item do jogo); registrado (seção 14) |
| 21 | Controles padrão | **não feito**: registrado (seção 8); entram com as ações do jogador |
| 22 | Ao vivo com movimento por dia e hora, eventos.json e trânsito medido se houver fonte gratuita | **não feito**: registrado (seção 10); fase 10; pesquisa de fontes na seção 10 deste roteiro |
| 23 | Pessoas: prioridade em pele, roupa, andar e figurino; fontes (Ara 3D Gen primeiro) | **não feito**: registrado (seção 5); fase 3 |
| 24 | Física de verdade: veículos e ragdoll ativo, um motor só, protótipos isolados | **não feito**: registrado (seção 7); fases 3b e 8 |
| 25 | Regra: usar o que existe pronto e hiper-realista com licença livre | regra de trabalho em vigor (não é item do jogo); registrado (regra 9) |
| 26 | Levantamento ampliado de assets prontos | **não feito**: registrado (seção 16) |
| 27 | Referências da Prefeitura e da imprensa (calçada, mobiliário, parques, ônibus, sinalização) | **não feito**: registrado (seção 4) |
| 28 | Caminho de expansão: grade da cidade, chunks, manifestos, três anéis, chunk de teste | **não feito**: registrado (seção 15 e ARQUITETURA.md); fase 11 |
| 29 | Metrô funcional detalhado (substitui o resumo do pedido 6) | **não feito**: registrado (seção 8); fase 9 |
| 30 | Nada só com cor; 4K onde der; contadores no painel | **não feito**: registrado (seção 12); contadores feitos; fase 2 em diante |
| 31 | Volumétricos de verdade | **não feito**: registrado (seção 12); fase 2 |
| 32 | Ray tracing e luz interagindo com tudo: modo foto com path tracing, GI em tempo real, decisão sobre WebGPU com medição | **não feito**: registrado (seção 12); fase 2 |
| 33 | T: catálogo de ids de textura (Poly Haven e ambientCG), referências de cor da rua, luz por faixa do dia, raios de sol, modo foto com path tracing logo depois das texturas | **não feito**: anotado; alimenta (b), (c), (f) e a fase 2 |
| 34 | U: frota de 50 modelos com probabilidade real (frota.json pela base da Senatran), auditoria dos GLB, ficha técnica por modelo | **não feito**: anotado; item (e) |
| 35 | V: vozes posicionais geradas com Kokoro ou Piper, banco de falas originais, comportamentos | **não feito**: anotado; fase 3, depois de modelos e caminhada |
| 36 | W: 1% ao celular e 1% digitando (taxas em JSON), bicicletas esparsas, tecla E para qualquer veículo, ficha física por veículo | **não feito**: anotado |
| 37 | X: veículos de serviço com taxas definidas (polícia 2%, ambulância 2%, funerário 0,5%, três vans de entrega 2% cada) e marcas fictícias | **não feito**: anotado; item (e) |
| 38 | Y: vozes pelo ElevenLabs via workflow, primeiras falas, pessoas em situação de rua com dignidade, roubos como evento raro | workflow `paulista-vozes` e `data/falas.json` (31 falas, meta 150) feitos, **não testados** (falta a chave); taxas em `data/eventos_rua.json` e `data/comportamento.json`; o resto na fase 10 |
| 39 | Z: roubo 70% a pé, 20% de moto, 10% de carro; meta de 25 variações por tipo | **não feito**: taxas gravadas em `data/eventos_rua.json`; fase 10 |
| 40 | AA: 13 tipos de pedestre montados por combinação, mistura por dia e hora em JSON, ações além de andar, crianças sempre com adulto e fora de roubo | **não feito**: anotado; fase 3, depois dos modelos com esqueleto |
| 41 | AB: usar a chave do ElevenLabs que já existe no repositório do escritório | feito: workflow `paulista-vozes.yml` em `potinho-estudio`, só escreve em `paulista-vozes/`; chave conferida (plano creator) |
| 42 | AC: só vozes nativas do Brasil, diálogos completos com vários falantes, 40 conversas + 110 falas, aprovação de ouvido antes do lote | amostras publicadas em `paulista/vozes.html` (658 créditos); faltam as 40 conversas e a aprovação do Victor |
| 43 | AD: artistas de rua, comida de rua, pedestre com origem e destino, metrô e ônibus de verdade, conversas audíveis | **não feito**: anotado; fase de mundo vivo |
| 44 | AE: física com peso em pessoas, objetos, veículos e jogador (ragdoll ativo, Rapier ou Jolt a 60 Hz) | **não feito**: anotado; depois de texturas, pessoas e carros; os GLB de origem dos carros guardam as peças separadas para essa fase |
| 45 | AF: deformação da lataria, dano mecânico por componente, combustível, fogo | **não feito**: anotado; mesma ficha por modelo em `frota.json` |
| 46 | AG: massa real por modelo e `data/materiais.json` com propriedades de engenharia e fonte de cada número | **não feito**: anotado; nenhum número entra sem fonte |
| 47 | AH: objetos soltos, pegar e arremessar, destruição do mobiliário, conserto da cidade, guincho | **não feito**: anotado; depois da física |
| 48 | AI: física, dano e materiais valem para modelos reais; portar os scripts do Sketchfab para um workflow nosso (falta o segredo `SKETCHFAB_TOKEN`); critério de proporção com 3% de tolerância | **não feito**: anotado; o token é o que destrava a qualidade dos carros (ver publicação (e)) |
| 49 | AJ (chegou sem o começo): workflow da Senatran para `data/frota.json` e relatório `data/FROTA.md` com os 100 primeiros da capital, peso por idade marcado como estimado | **não feito**: anotado; preciso do começo do recado (endereço do portal de dados) |
| 50 | AK: auditoria do roteiro (anotado não é planejado), linhas vencidas, seção T em diante no PROMPT-MESTRE, padrão mínimo dos carros, LOD e instância das pessoas | **não feito**: os três primeiros ficam para logo depois de (f), num commit só; padrão dos carros: ver publicação (e) |
| 51 | AL: mais de 200 pessoas distintas (115 do Rocketbox + geração paramétrica), `pessoas.html` com a grade | **não feito**: anotado; meta da fase 3 |
| 52 | AM: 20 arquétipos + pessoa sorteada pela composição do Censo do IBGE (citar a tabela), voz e sotaque por pessoa | **não feito**: anotado; meta da fase 3 |
| 53 | AN e AO: discussão rara e briga mais rara que o roubo, 25 variações de briga; voz sempre combinando com o personagem (`vozes.json`) | **não feito**: taxas provisórias gravadas em `data/eventos_rua.json`; fase de mundo vivo |
| 54 | AP: 1% de chance de reação dentro de um assalto | **não feito**: gravado em `data/eventos_rua.json` |
| 55 | AQ: percepção por campo de visão e luz, polícia que persegue, testemunhas, medidores na tela, roda de ações | **não feito**: anotado; `data/percepcao.json` com valores estimados quando a fase começar |
| 56 | AR e AS: F entra em veículo, E interage, drone em Z, câmeras com V, 20 variações de tomada de carro e 5 de moto | **não feito**: anotado; fase de dirigir (a troca de teclas entra junto, para não mudar o controle duas vezes) |
| 57 | AT: sem linha tracejada; testemunha só corre até policial que ela mesma vê; acuidade visual individual e óculos que caem (fonte de prevalência a citar ou marcar como estimado) | **não feito**: anotado; entra em `data/percepcao.json` com a fase da polícia |
| 58 | AU: golpes com preparação, contato e recuperação; machucado comum no ponto do golpe, só na pele à mostra, evoluindo com o tempo; nada de ferimento grave; crianças fora | **não feito**: anotado; fase de física (substitui o "sem sangue" de AE, AN e AQ por "sangue pouco") |
| 59 | AV: teste de (e): moto e ônibus ainda em blocos, orçamento estourado (2,45 mi de triângulos, CPU dobrou), pouco trânsito, closes a 0,5 m, parâmetro de modo que não funcionou | trânsito de 24 para 30 carros; `?carro=` leva a 0,5 m de um carro parado; `?modo=aovivo` e `?hora=14` agora valem; resto na próxima |
| 60 | AW: todo veículo em movimento com motorista visível (mãos no volante, gestos ocasionais), passageiros, piloto de moto, gente no ônibus | defeito aberto de (e): hoje os carros andam vazios; entra junto com os próximos modelos |
| 61 | AX: pintura em camadas, idade e sujeira por carro, carro na chuva, para-brisa com física, limpador (L ao volante) | primeira parte publicada: flocos, micro riscos, poeira, verniz queimado, ferrugem, lataria que escurece e gotas na chuva, cores pela frota; faltam SSR, gotas no vidro, limpador, para-brisa em primeira pessoa, spray e secagem |
| 62 | AY: 9 vozes aprovadas pelo Victor (sai a Buzunga); gerar o lote; nova mulher nordestina, idoso, idosa e criança; `vozes.json`; 5 conversas na página | lote gerado: 12 conversas + 31 falas curtas = 74 arquivos Opus, 7.358 caracteres; amostras de 2 idosos e 2 idosas na página; não achei mulher nordestina nem voz de criança nativa na biblioteca |
| 63 | AZ: revisão de luz: de dia não há sombra do sol; pessoas e carros não recebem a luz do cenário; modo foto com path tracing logo depois das sombras | prioridade trocada: sombras em cascata do sol (2.4) passam à frente; depois luz única para pessoas, carros e objetos; depois modo foto |
| 64 | BA: candidatos reais de ônibus, motos, vans, polícia, ambulância, guincho e bicicleta no Sketchfab | **não feito**: lista guardada em `data/candidatos_sketchfab.json`; nada baixado nem conferido: falta `SKETCHFAB_TOKEN`; começar por ônibus e moto |
| 65 | BB: fila de trabalho sem esperar teste: sombras do sol; LOD e instância das pessoas; luz única; motoristas; para-brisa e vidro; mais modelos da biblioteca; modo foto; copas; conversas e áudio posicional; documentação num commit | item 1 publicado (ver abaixo) |
| 66 | BC: a Buzunga fica (10 vozes aprovadas); o texto copiado da página precisa trazer todas as seções | `vozes.json` com as 10; o botão de copiar agora lista cada seção, com o que ficou sem marca |
| 67 | BD: mais candidatos do Sketchfab; rodas que giram e esterçam; página `fisica.html` com carro, três pedestres de ragdoll ativo, lixeira, cone e poste | candidatos somados ao JSON; fila nova: 1 sombras, 2 LOD das pessoas, 3 rodas, 4 `fisica.html`, 5 luz única, 6 motoristas |
| 68 | BE: 30 reações de quem é agredido e 80 falas de reação; mais 20 vozes para escolher; os 115 avatares do Rocketbox e `pessoas.html` junto com o LOD das pessoas | 20 amostras novas na página; reações e falas anotadas para o item das conversas; avatares entram no item 2 da fila |
| 69 | BF: nível de procurado em 5 graus apoiado na percepção, minimapa pelo OpenStreetMap, velocímetro em terceira pessoa, painel funcional em primeira pessoa | **não feito**: anotado; fases de ações do jogador e de dirigir |
| 70 | BG: o segredo `SKETCHFAB_TOKEN` existe; testar, depois baixar e auditar ônibus e motos primeiro | em andamento (ver publicações) |
| 71 | BH: número de versão na tela, aviso de página antiga, tabela de publicações com números, `NOVIDADES.md` | feito na v16 |
| 72 | BI e BJ: metas de carros reais em três degraus, 30, 50 e 150; catálogo único em `frota.json` com chance por modelo; 15 a 20 modelos carregados por vez; linha de montagem automática com relatório de aprovados e reprovados; página `carros.html` | **não feito**: anotado; hoje são 5; levas de 5 a 8 depois de ônibus e motos |
| 73 | BK: conserto automático de modelos em Blender sem interface no workflow, com quatro imagens por modelo e tabela antes e depois | **não feito**: anotado como etapa da linha de montagem; hoje o conserto é feito pelo programa `tools/carros/proc.mjs` (sem Blender) |
| 74 | BL: regra permanente de qualidade: teste automático a cada publicação, lista de defeitos, defeito grave na frente, o que procurar, e dizer o que foi testado | lista de defeitos aberta abaixo; teste automático no Actions ainda não existe (hoje rodo o mesmo roteiro aqui antes de publicar) |
| 75 | BM: marcas e nomes fictícios de paródia para fabricantes e modelos, com emblema original em SVG; `data/marcas_carros.json`; o Victor aprova a lista antes | **não feito**: fase futura, depois do resto; nome só entra depois de conferir que não é marca ou modelo que já existe |
| 76 | BN e BO: nomes fictícios aprovados (Myownnight 420, Kaassouffle, Doppelgänger Tor e Fuchs, Vau Balada, Fiasco Um, Kazan Cidadão, Bússola, Spektra, Origami Coroa, Altaluz e Coroa Cruz) | **não feito**: guardados em `data/marcas_carros.json`, com três nomes a conferir (Fuchs, 420, Coroa); fase futura |
| 77 | BP: escolha de vozes do Victor (9 das dez, 4 idosos, 19 das 20 novas, 36 reservas); gravar tudo em `vozes.json` sem repetição, com sexo, idade, sotaque e timbre; dizer se sobra voz masculina; custo das falas restantes | `vozes.json` refeito: 65 vozes distintas (64 em uso, a Scheila pendente), 45 mulheres e 19 homens; faltam umas 10 a 15 vozes masculinas; custo estimado do que falta escrever e gravar: cerca de 22.700 caracteres, com 84.787 de crédito |
| 78 | BQ: teste da v17 (285 draw calls, 2,77 mi de triângulos, CPU 15,4 ms); defeitos novos: moto sem piloto, roda do ônibus colorida, roda do micro torta, ônibus sem vidro, motorista, letreiro e linha, FIESP em caixa com telão aceso de dia, `yaw` em graus | medição é anterior à v18; telão e roda do ônibus corrigidos na v19; o resto na lista de defeitos |
| 79 | BR e BT: levantamento da avenida real, quadra por quadra; `data/quadras.json` com um registro por lote; cinco tipos de placa (faixa, telão, letreiro no topo, andar inteiro, painel liso com marca no canto); loja de departamento em dois andares; arcada; casarão do Burgão 1891 | **não feito**: próximo item da fila (prioridade 1 do recado BS) |
| 80 | BS: interação conversar ou insultar (30 respostas cada), esbarrão e colisão exata; ordem de prioridade: térreos reais, piloto e motorista, rodas, orçamento, interação | rodas na v19; orçamento na v18; térreos em seguida |
| 81 | BU: queda de desempenho da v18 e v19 (36 fps, 359 draw calls, 2,61 mi); cinco correções pedidas para os pedestres e o reflexo; mudança de faixa; toldo e placa tortos no nº 1499; interior das lojas; barra de carga; equilíbrio de mulheres e homens | v20: causa achada e corrigida, itens 1, 3, 4 e 5 e barra de carga; item 2 (uma chamada por avatar), mudança de faixa, nº 1499, interiores e equilíbrio ficam abertos |
| 82 | BV: teste da v20 (dia 103 a 106 fps, noite 74 fps, 149 chamadas, 1,2 mi); sobrou: envio do desenho alto (13,4 ms à noite), resolução interna presa em 69%, primeira carga de 33 s, calçada quase vazia (subir pessoas conforme a hora e mostrar o número no painel), micro-ônibus colado no meio-fio | v22: pessoas por hora, número no painel, resolução, ônibus, tempos por parte e um custo de processador achado e tirado; a carga de 33 s segue sem causa confirmada |
| 83 | BW: conferência da v21 contra a avenida real; falta o corpo dos prédios por lote (forma, andares, material, janela, recuo e o que há nele), casarão, segundo andar e marquise grossa da loja de departamento, arcos arredondados da arcada, torre anexa, palmeiras-imperiais, totens, estação de bicicletas e ambulantes. Publicar em partes: corpos do lado par, casarão, o resto | v23: corpos do lado par (8 lotes) e palmeiras; casarão e o resto abertos |
| 84 | BX: teste da v22 (dentro do orçamento); pessoas não aparecem; resolução automática pelo tempo de GPU e aviso de limite externo de 30 quadros; laje atravessando o telão; carga dos avatares sem congelar | v23: tudo feito; a causa das pessoas sumidas era o retrato de longe montado fora do lugar com proporção de pontos diferente de 1 |
| 85 | BY: na v22, tela preta com a imagem encolhida num canto depois de uns 40 s e figuras planas invisíveis (janela 1171×741, dpr 1,8); guardar e restaurar o estado do renderizador em volta do assar; tecla que mostra o atlas de retratos | v23 corrige os dois (a causa era a mesma do defeito 40); v24 traz a tecla R e a restauração completa; reproduzido e conferido no teste com a janela e o dpr pedidos |
| 86 | BZ: v23 aprovada no PC do Victor (tela preta não voltou, pessoas de longe aparecem, lado par conferido). Daqui em diante seguir a fila sozinho, uma versão por item, com o teste de janela 1171×741 e dpr 1,8 antes de cada publicação e os números em NOVIDADES.md. Fila: (1) casarão, loja de departamento, arcada, torre anexa, corpos do lado ímpar; (2) piloto e motoristas; (3) mudança de faixa e conversão; (4) tecla E e esbarrão em fisica.html; (5) calçada viva; (6) interior das lojas; (7) ônibus completos e articulado; (8) mais carros e carros.html; (9) vozes na rua; (10) luz de vitrine e poste nas pessoas | item 1 na v25, item 2 na v26, item 3 em parte na v27 (mudança de faixa; conversão nas esquinas aberta), item 4 no laboratório `fisica.html` na v28 (falta levar para a avenida), item 5 na v29, item 6 na v30, item 7 em parte na v31 (letreiro e vidro; articulado travado), item 9 na v32, item 10 na v33, item 8 em parte na v34 (10 modelos e `carros.html`; a meta de 30 segue aberta) |
| 87 | CA: item 1 aprovado no PC do Victor (casarão, loja de departamento, arcada com 14 pessoas na frente, torre anexa). Retoques sem pressa: casarão com pórtico mais visível, janelas com moldura e jardim com palmeiras e canteiros; torre anexa cinza-escura com térreo envidraçado, iluminado e com a entrada do museu; marquise da loja de departamento com 1 m; lojas iluminadas no fundo da arcada. Seguir para o item 2 | retoques abertos (defeito 45); item 2 publicado na v26 |
| 88 | Continuação sozinha da fila BZ: tecla E na avenida e esbarrão simples (resto do item 4) | v35: tecla E com escolha conversar ou insultar, a pessoa para e vira para o jogador ou aperta o passo; o jogador não atravessa mais ninguém; as pessoas desviam umas das outras e contornam entrada do metrô, banca de jornal, árvore e frente de prédio. Sem empurrão físico: depende do boneco articulado (CD) |
| 89 | CB (Victor acordou, 27/12 11:32): (1) sem balão de fala, a fala é para ouvir e no máximo vira legenda de filme embaixo, com o tipo de quem fala antes do texto e tecla para ligar e desligar; (2) Buzunga e Scheila fora do `vozes.json` e do gerador; (3) criança não fala por enquanto, sem procurar voz infantil; (4) polícia armada fiel à PM de São Paulo (viatura, pintura, giroflex, farda, colete, coldre, rádio, abordagem), com o nome da corporação e as cores, mas escudo original no lugar do brasão e dos distintivos oficiais; (5) procurado em 6 estrelas (1 a 3 PM, 3 com ROCAM, 4 Polícia Civil, 5 Polícia Federal, 6 Exército com bloqueio nas pontas), subindo pelo que as forças e as testemunhas veem e descendo quando o jogador some da vista; ninguém atira com pedestre ou criança na linha, sem poça de sangue nem ferimento grave, jogador rendido é preso; juntar ao recado BF; (6) frequência real dos eventos em `data/eventos_rua.json`, por minuto de jogo no trecho inteiro: furto ou roubo 0,08% (65% furto discreto, tipo novo; 35% roubo: 70% a pé, 20% de moto, 10% de carro), alvo ser o jogador 0,01%, discussão 0,05% e briga 0,01% (as duas marcadas como estimativa), reação da vítima em 1% dos roubos, multiplicador único `raridade`, fontes gravadas no arquivo. Teste da v34 no PC dele (janela 1600×750, imagem interna 2101×985, noite de chuva no nº 1499): GPU 12,1 ms, CPU 9,2 ms (8,1 de envio), 185 chamadas, 1,44 mi de triângulos, 250 pessoas. Aprovados: piloto, motorista, interior das lojas, letreiros, luz da vitrine. Defeitos: (a) GRAVE travada de 45 s ao entrar, (b) roupa do piloto, (c) interiores iguais por categoria, (d) laboratório com cápsulas | (1) a (3) feitos na v35; (4) a (6) e os defeitos na fila (defeitos 55 a 58) |
| 90 | CC (11:42): o Victor ouviu as vozes da v32 e REPROVOU. Regras novas: silêncio é o padrão (só fala dupla ou grupo de verdade, pessoa ao telefone, e resposta ao que aconteceu com ela); conversa fala por fala, cada uma num arquivo, saindo de quem fala, com olhar e gesto; telefone só com o gesto do celular na orelha; boca mexendo no ritmo do som, e quem fala a menos de 15 m tem esqueleto; nada repete enquanto houver inédita, nunca a mesma em menos de 20 min, histórico guardado entre visitas, e silêncio se o estoque acabar; estoque de 40 conversas e 30 telefonemas de 6 a 12 falas; a mesma pessoa com a mesma voz a visita inteira; pregão do ambulante só a menos de 3 m, olhando para ele, com 40 s de intervalo e 6 pregões por ambulante; legenda só da conversa mais próxima | v35: as vozes soltas da rua foram DESLIGADAS (silêncio), ficam só a resposta da tecla E e o esbarrão, sem repetição e com histórico guardado; o resto na fila (defeito 51) |
| 91 | CD (11:44): física de colisão no nível do Euphoria do GTA IV, com boneco articulado ATIVO (15 peças com a massa da tabela de Winter, conferir na fonte; músculos nas juntas seguindo a animação; equilíbrio pelo ponto de captura com passos de recuperação; reação por região; queda com proteção; veículo contra pessoa; colisão exata a 120 passos por segundo; no máximo uns 6 bonecos ativos), em etapas no `fisica.html` com os avatares de verdade, metas de teste na tecla T. Parte 2, vida entre as pessoas: sentados em bancos de verdade (2 a 3%), encontros com cumprimento, grupos de 2 a 4, casal de mão dada, adulto com criança, cenas curtas (informação, foto, fila, fumante, cadarço, esperar o sinal), convivência | **não feito**: na fila |
| 92 | CE (11:44): milhares de frases curtas no ElevenLabs. A assinatura dele foi cancelada e o crédito vale só até 4/1/2027, sem renovar e sem gasto novo. Passos: consultar crédito e validade; achar o modelo mais barato por letra com boa qualidade em português e fazer 5 amostras na `vozes.html`; escrever antes o banco de 3.000 frases de 2 a 8 palavras em `data/frases_curtas.json`, por situação e tipo de pessoa, sem repetição nem quase repetição; cada frase em UMA voz só, pelas 63 aprovadas; ordem de gasto: conversas e telefonemas do CC, depois tecla E e esbarrão, depois o resto, guardando 5% de reserva; arquivos de 10 a 15 KB carregados só quando tocam; Kokoro só com aprovação de ouvido | crédito conferido na v35 (ver seção de vozes abaixo); o resto na fila |
| 93 | CF (11:46): a FÍSICA passa a ser a prioridade número um depois da travada dos 45 s. Veículos em etapas no `fisica.html` com os modelos do jogo: V1 suspensão visível por roda, V2 pneu com aderência por carga e escorregamento, V3 lataria que amassa vértice a vértice pela energia da batida, V4 peças que soltam, vidro, farol, roda torta, radiador, pneu, V5 carro contra carro e contra o mundo com casco convexo e massa real, V6 trânsito inteiro com suspensão simplificada; metas de teste; vídeo curto ou sequência de fotos de cada teste na página; dizer se o motor de física atual aguenta | **não feito**: na fila; resposta sobre o motor no relatório da v35 |
| 94 | CG (11:48): cérebro do pedestre, um sistema só com a parte 2 do CD: ficha de cada pessoa por semente (tipo, idade, voz, origem, destino, motivo, o que carrega, seis traços de 0 a 1 que não dependem de cor de pele nem de origem), vontades que disputam a decisão a cada 1 ou 2 s, reação ao clima (guarda-chuva, abrigo de verdade, cobrir a cabeça, seguir molhado; calor e frio), relações entre pessoas, memória curta do que o jogador fez, variedade visível por pessoa, tecla de depuração com a ficha e a decisão; teste da chuva em 30 s com os três grupos | **não feito**: na fila, depois da física e das vozes |
| 95 | CH (11:50): (1) roupa que faça sentido: nada de biquíni, sunga, roupa de praia, roupa íntima ou fantasia; lista do que pode andar na avenida, avatar por avatar; uniforme só onde faz sentido e em proporção pequena; roupa acompanha tempo, dia e hora; categoria de uso na `pessoas.html`. Entra já. (2) emergência fiel a São Paulo: Polícia Militar, Corpo de Bombeiros e SAMU com modelo de veículo, pintura, faixas, prefixo, giroflex, farda e equipamento reais, nome do serviço, 190, 193 e 192 e cores; brasão, distintivo e logotipo oficiais não são copiados (desenho original de formato parecido; textura refeita em modelo que venha com brasão). Candidatos para auditar: PM Trailblazer (CC BY, 890 mil polígonos), Policial Militar de racs, ambulâncias de toxicsquall e xpavlova, caminhões de bombeiro de holedonutdriveout e Chenzoss, Guarani de aldolammel e Urutu de sainoloc; sem modelo pronto para SAMU, bombeiros de SP, ROCAM, Polícia Civil e Federal: pintar e equipar um veículo base já auditado. (3) mapa: Paulista inteira (1 ao 2424, 2,8 km), Augusta, Consolação e Brigadeiro Luís Antônio, e a cidade inteira no nível básico em escala exata; primeiro o ESTUDO com números (M0 ruas reais com curva e ladeira, relevo de fonte aberta, projeção única, carga por pedaços; M1 a M3; peso em arquivos, limites do GitHub Pages, tempo nos Actions, o que fica jogável primeiro) | (1) feito na v36; (2) entra com o procurado em 6 estrelas; (3) estudo em texto, sem parar a física |
| 96 | CI (11:54): mais uns 100 rostos novos. Caminhos gratuitos: terminar de converter os que faltam da biblioteca atual (começando por mulheres); gerar por parâmetros com MakeHuman ou MPFB no Blender sem tela dentro dos Actions (conferir a licença dos modelos exportados e dos recursos de pele, cabelo e roupa); variar os existentes como complemento. Regras: nada de rosto escaneado de pessoa real nem dado de uso não comercial, nenhum rosto parecido de propósito com gente conhecida, mistura parecida com a população de São Paulo, rosto não decide tipo, roupa nem personalidade. Antes dos 100, 10 de teste na `pessoas.html`, com foto de perto ao lado de um avatar atual, para o Victor aprovar | **não feito**: na fila, junto com o cérebro do pedestre; os 10 de teste podem sair num intervalo |
| 97 | CJ (11:55 a 11:58): (1) cidade INTEIRA confirmada, perfeita, crescendo em anéis a partir da Paulista: nível básico por dados abertos e acabamento fino quadra a quadra; o estudo M0 deixa de ser "se" e passa a ser "como", com números de peso, hospedagem gratuita e tempo de geração por anel. (2) distância de visão real: sem corte fixo nem prédio sumindo de repente; o que limita é o que está na frente e o ar; visibilidade e qualidade do ar ao vivo da mesma fonte do clima (conferir os campos) viram densidade e cor da névoa; longe, prédios viram volume simples e depois silhueta; do alto dá para ver até o horizonte e os morros. (3) levantamento da Paulista do museu até perto da Consolação, por metros e não por número | (3) guardado inteiro em `levantamentos/CJ_paulista_museu_ate_consolacao.md`; (1) e (2) entram no estudo do mapa, em texto, sem parar a física |
| 98 | CK (12:00): BANCO DE DADOS da cidade, com TODAS as ruas, montado nos Actions, num repositório à parte, documentado em `BANCO.md` (fonte, data, licença, campos). Tamanho real informado (prefeitura, Infocidade e GeoSampa 2026): 19.712 km de ruas, 65.280 logradouros (50.637 oficiais), 4.286 praças e largos, 28.075 edifícios com mais de 20 m (LiDAR de 2017). Fontes a conferir: GeoSampa (logradouros, quadras e lotes, edificações com altura, árvores, praças, semáforos, ônibus, ciclovias, metrô e trem, hidrografia, limites, relevo do LiDAR em LAZ), OpenStreetMap (ODbL), Overture Maps, Senatran e SPTrans. Estrutura: UTM 23 Sul em SIRGAS 2000, origem em frente ao museu, blocos de 250 m em arquivo binário compacto (ruas, calçadas, quadras, prédios, árvores, relevo, mobiliário), índice de nomes de rua para busca e teleporte, camada separada de acabamento com os levantamentos lote a lote. Geração em anéis: 1 km em volta da Paulista, centro expandido, resto por subprefeitura. Devolver antes de gerar tudo: tamanho por km² e total, hospedagem gratuita, tempo de geração e a página `mapa.html`. Gravar os 51 lotes já levantados (recados BR, BT e CJ) em `data/levantamento_paulista.json` | **não feito**: na fila, em paralelo, sem tirar a física do primeiro lugar; nenhuma imagem do Google é guardada |
| 99 | CL (12:04): mudança de método. Quem levanta a cidade no mapa e no Street View é o Claude no Chrome, que passa a GRAVAR no ramo `campo` do mesmo repositório (pasta `campo`: `LEIA.md`, `PENDENTE.md`, `paulista.json` com 60 lotes de -640 a +790 m, cruzamentos e calibração da numeração) e só avisa onde consultar. Ler com `git fetch origin campo:refs/remotes/origin/campo` e `git show origin/campo:campo/paulista.json`; sem merge, só copiar o que usar para `paulista/data` | lido na v36 e copiado para `data/levantamento_paulista.json` (60 lotes). Pedido de ponto conferido de perto: escrever aqui no roteiro |
| 100 | CM (12:08), aprofunda CD, CF e CG: cérebro para cada pessoa, a mesma ficha a pé, no carro, na moto, no ônibus, na loja e sentada; lugares com função (o que oferecem, horário, lotação, fila); agenda do dia de cada um; motorista com cérebro (campo de visão, tempo de reação próprio, seta ou não, amarelo, faixa de pedestre, busca de vaga, erros) dirigindo o carro com a física do CF; BATIDA NÃO É SORTEADA: nasce do erro com a física, calibrada para ser rara, com referência no relatório anual de sinistros da CET (anotar a fonte); depois da batida os envolvidos param, saem, discutem, e se for grave chegam PM e SAMU; fala escolhida pela situação, com etiquetas no banco de frases, e silêncio se nada couber; avaliar, sem pôr no jogo, se um modelo de linguagem pequeno no navegador com voz gratuita é viável numa placa de 6 GB; acaso natural por semente; cérebro completo só perto do jogador. A tecla de depuração mostra também a agenda e o próximo passo | **não feito**: na fila, junto do CG; o motorista com cérebro entra com a etapa V6 do CF |
| 101 | CN (12:12): fala gerada na hora, de graça. O item 6 do CM vira uma PÁGINA DE TESTE `fala-ao-vivo.html`, separada do jogo, para medir no PC do Victor antes de qualquer coisa entrar na avenida. Achados do Claude no Chrome, a conferir nas fontes: WebLLM roda modelo de linguagem no navegador pela placa de vídeo (modelo de 1 bilhão de parâmetros em 4 bits: uns 700 MB de download e 900 MB de memória de vídeo); o modelo embutido do Chrome não serve por enquanto; a voz Kokoro roda no navegador, tem português do Brasil e licença livre (80 a 300 MB), com poucas vozes e qualidade abaixo do ElevenLabs. A página monta o pedido pela ficha e pela situação, pede UMA fala de até 15 palavras, mostra a legenda, toca a voz e mede tempo até a primeira palavra, tempo total, memória de vídeo e queda do quadro numa cena 3D de teste, com dois ou três tamanhos de modelo. Cuidados: gerar com antecedência, só para a conversa mais perto, guardar o que já saiu, filtro de ofensa e de coisa sem sentido, opcional e desligado por padrão. De qualquer jeito: as frases do CE escritas por mim, e o que não couber no crédito gravado com a Kokoro nos Actions se o Victor aprovar de ouvido | **não feito**: na fila, junto com as vozes; não muda a ordem |
| 102 | CO (12:13), complemento do CN: seres únicos que pensam sozinhos. Cérebro em DUAS CAMADAS: a rápida, para todos, a cada 1 ou 2 s, sem modelo de linguagem (vontades, traços, agenda e regras do CG e do CM), que nunca depende da outra; e a lenta, só para 2 ou 3 pessoas perto do jogador, com o modelo de linguagem local, que recebe a ficha, as memórias e o que a pessoa vê e sente, e devolve em formato fixo o que pensa (uma frase, na tecla de depuração), o que decide fazer (de uma lista de ações que o jogo sabe executar) e, se for falar, o que diz. Memória de cada um em diário curto com importância e data, resumido de vez em quando em conclusões que entram na ficha, guardado no navegador; identidade estável pela semente da cidade; conversa entre duas pessoas com cérebro em até seis trocas; limites de sempre no pedido e no filtro da saída. A página `fala-ao-vivo.html` mostra, para 20 situações de teste e por tamanho de modelo, quantas decisões saíram válidas e quantas falas usáveis, além dos tempos e da memória de vídeo; se o pequeno não prestar e o médio não couber na placa de 6 GB, dizer com os números. Estudar o trabalho de agentes generativos de Stanford | **não feito**: na fila, como experiência na página de teste, junto com as vozes; só vai para a avenida depois de medido |
| 103 | CP (12:15): TODO MUNDO com personalidade própria, pela camada rápida, a pé ou dirigindo; o modelo local do CO é só reforço para quem está perto. A ficha ganha, além dos seis traços do CG: temperamento (calmo, explosivo, tímido, expansivo, desconfiado, brincalhão), jeito de falar, hábitos, gostos, medos e implicâncias, como dirige e uma linha de história; tudo pela semente da pessoa, com combinações que façam sentido, sem depender de cor de pele nem de origem e sem repetir a combinação na mesma visita. A personalidade tem que APARECER: passo e postura, reação a esbarrão e insulto, espera na fila e no sinal, escolhas com fome e chuva, fala e tom, direção e comportamento depois de batida. Tabelas de reação por temperamento; frases do CE com etiqueta de temperamento e de jeito de falar; tecla de depuração com a ficha inteira. Teste: esbarrar em dez pessoas ao acaso e conferir que as reações diferem e combinam com a ficha | **não feito**: na fila, junto do cérebro (CG, CM) |
| 104 | CQ (12:46): (1) a máquina de teste dos últimos recados é o NOTEBOOK do Victor (placa integrada Intel Arc, memória de vídeo dividida, 16 GB, tela 1440×900 com escala 1,8), não a RTX 2060, que está desligada: a travada de 45 s e os 4,5 fps saíram dela. Pedidos: a) painel G e diagnóstico mostrarem o nome da placa; b) placa integrada entra em Média com resolução limitada e meta de 30 fps, dedicada entra em Ultra com meta de 12 ms; c) retratos fatiados ou feitos uma vez e guardados; d) `fala-ao-vivo.html` medir nas duas situações. (2) ramo `campo`: `comercios-paulista.json` com 470 pontos do OpenStreetMap (ODbL) na avenida inteira, de x -1760 a +1024, com categoria para decidir fachada, letreiro e interior do térreo e mobiliário de calçada; cruzamentos corrigidos (Brigadeiro Luís Antônio -1120, Alameda Campinas -520, Augusta +575, Haddock Lobo +700, Bela Cintra +820, Consolação +950; a avenida começa em -1760) e numeração calibrada por ponto de ônibus. (3) `vestuario.json`: guarda-roupa do paulistano em cinco faixas de temperatura, regras de chuva, 13 perfis com peso por dia, regras fixas e mudança por hora (porcentagens estimadas por ele); ligar à ficha de cada pessoa (CP) e ao clima ao vivo; dizer quantas combinações os 69 avatares montam e que peça falta | (1) a, b e c feitos na v37; d com as vozes. (2) e (3) copiados para `data/comercios_paulista.json` e `data/vestuario.json`; o uso entra com os interiores por categoria e com o cérebro do pedestre |
| 105 | CR (12:49), especificação em `campo/sinalizacao-e-pixo.md`: (1) nome da rua na tela, canto inferior direito, na fonte Pixo Reto SP de Bruno Corrente (conferir a licença nos metadados do arquivo antes de usar; copiar licença e crédito para CREDITOS.md; se não confirmar, não usar e avisar), com troca confirmada por 1,5 s ou 8 m e "Rua A x Rua B" em esquina; (2) minimapa giratório circular no canto inferior esquerdo, com norte na borda, ruas do grafo, quadras, parque, metrô e ônibus, raio de 150 m a pé e 300 m dirigindo, canvas 2D a 15 quadros por segundo; conferir que nada se sobrepõe em 1280×720; (3) placas de rua no padrão da CET (chapa 80×40 cm na Paulista, faixa azul com o nome em branco, parte branca com tipo e nome completo, numeração da quadra, CEP só se existir no dado aberto, QR com o nome da rua; coluna de 4,10 m), começando pelos cruzamentos da Paulista; sem brasão nem logotipo; (4) pixação no estilo pixo reto com 30 a 40 GRUPOS E NOMES INVENTADOS (nada de assinatura de pixador ou grupo real), mais em transversais, portas de aço, paredes cegas, topos e tapumes, com tremor, escorrido, camadas antigas e tinta de limpeza. Dizer o parâmetro de endereço para conferir cada item | **não feito**: na fila, depois da travada; (1) e (2) podem entrar entre etapas de física |
| 106 | CS (12:53), direitos e licenças: o Victor não quer pagar direito autoral a ninguém nem que copiem o que é nosso. (1) `paulista/LICENCAS.md` com TODO material de terceiros do repositório (arquivo ou pasta, autor, origem, licença exata, se foi modificado, obrigação: nenhuma, crédito ou compartilhar igual); (2) destacar o que é compartilha-igual (CC BY-SA, GPL e parecidas) e o que deriva do OpenStreetMap (ODbL), dizendo quantos e quais; (3) regra daqui para a frente: para o que formos remodelar e tratar como nosso, só CC0 ou licença que peça apenas crédito (CC BY, MIT, OFL em fonte sem alterar); compartilha-igual só sem alternativa e marcado; nada de não comercial nem de licença pouco clara; (4) `paulista/AVISO.md` e uma linha nos créditos da tela: conteúdo original (código, textos, falas, marcas fictícias, personagens, mapas e arte própria) de azndgaf, 2026, todos os direitos reservados; material de terceiros segue LICENCAS.md e CREDITOS.md; não pôr licença aberta na raiz para o nosso conteúdo; (5) não remover nada do jogo por causa disso sem avisar antes | feito na v38: `LICENCAS.md` e `AVISO.md`. Achados: 0 itens CC BY-SA ou GPL; 5 arquivos derivados do OpenStreetMap (ODbL): `js/osm.js`, pontos de `js/shared.js`, `data/comercios_paulista.json`, parte de `data/quadras.json` e o `comercios-paulista.json` do ramo `campo`. PENDÊNCIAS PARA DECIDIR: (a) a pasta `assets/veiculos/bruto/` (13 MB, 9 modelos como vieram, com pintura e emblema de empresa real, publicados no site e sem uso pelo jogo): sugiro tirar do site, mas não mexi; (b) de onde vieram as coordenadas de `data/levantamento_paulista.json` (mapa aberto ou Google); (c) a API gratuita do Open-Meteo é só para uso não comercial; (d) regra das vozes da biblioteca compartilhada do ElevenLabs |
| 107 | CT (13:16): o Victor testou a v38 no notebook e REPROVOU RODAS E CAPACETE; especificação com medidas em `campo/fisica-rodas-agua.md`. Vistos: capacete é uma bola vermelha maior que a cabeça, sem viseira; piloto de roupa branca comprida, pés soltos; roda é um disco cinza com cinco furos, sem profundidade, pneu sem perfil, sem disco nem pinça; raios da moto em textura plana; pintura branca fosca como giz, sem verniz nem reflexo, facetas no para-lama; `?carro=hb20&parte=roda` põe a câmera dentro do capô. Pedidos: (1) rodas do zero por roteiro de Blender, nas medidas do pneu de cada modelo, com pneu, aro, disco e pinça que não giram, parafusos, três níveis de detalhe, origem no centro do cubo, sem escala negativa; (2) giro certo (velocidade do contato dividida pelo raio; topo da roda para a frente nos dois lados; esterço e depois giro; aro borrado acima de umas 4 voltas por segundo), com página de teste com marca no pneu e contador de voltas esperado e medido, e conserto da câmera de `parte=roda`; (3) capacete encaixado na cabeça (avaliar cinco candidatos de só crédito no Sketchfab ou fazer do zero: fechado, aberto com viseira, articulado), preso por junta que faz a cinta, com chance de sair na queda; piloto de jaqueta, calça e tênis ou bota, mãos e pés por cinemática inversa; (4) pintura com verniz, reflexo do céu e dos prédios, normais suavizadas, material próprio para vidro, cromado, plástico e borracha; (5) asfalto com relevo e poça só onde afunda (mapa de altura, escoamento, três estados, secagem, roda na poça); (6) física no Jolt em camadas (boneco ativo, equilíbrio, reações, inercialização, levantar, cinemática inversa, lesão; veículos com suspensão por frequência natural, curva do pneu, freio com ABS, transferência de peso, moto que inclina), dizendo o que cabe em cada versão e o que não dá para medir aqui. **ORDEM: rodas e capacete ANTES da física, do nome da rua e do minimapa** | **não feito**: na fila: é a próxima versão (v40). A avaliação do Jolt pedida no item 6 já está feita (bloco "MOTOR DE FÍSICA" abaixo) e a etapa 1 saiu na v39, que estava pela metade quando o recado chegou |
| 108 | CU (13:16): NOME, CAPA E MENU. O jogo passa a se chamar **Cr1me Hed1ondo: São Paulo** (marca em duas linhas, CR1ME e HED1ONDO, com os dois 1 na mesma coluna em amarelo e um 0 pequeno em contorno acima; embaixo, SÃO PAULO 011); a pasta e o endereço continuam `paulista/`. Identidade: asfalto molhado à noite, branco de cal, amarelo de faixa (#F5B800), painéis em formato de placa de rua (faixa azul #1464A5); letras Big Shoulders Display, Barlow Condensed e Barlow. Telas: capa, menu principal (Continuar, Novo jogo, Carregar, Salvar, Personagem, Opções, Créditos), Personagem com prévia 3D, Carregar e Salvar com seis espaços, Opções, Créditos. Movimento só com transform e opacity nos tempos da tabela; som de transição sintetizado, grave e baixo; salvar e carregar de verdade em IndexedDB (seis espaços e um automático, exportar e importar); dizer o que dá para trocar no personagem com os avatares atuais; medir o custo do menu no notebook. Especificação em `campo/menu/LEIA.md` e protótipo em `campo/menu/index.html` | **não feito**: na fila, depois de rodas e capacete; é interface e não disputa com a física |
| 109 | CV (13:23): VOZ DO JOGADOR, DIÁLOGO EM TRÊS ETAPAS, CELULAR E DENÚNCIA (`campo/interacao-celular-armas.md`). (1) voz principal do nosso personagem: 10 candidatas (5 e 5) das vozes profissionais do Brasil MENOS usadas da biblioteca do ElevenLabs, a mesma fala em cada uma, na `vozes.html` com o número de usos; melhor modelo, Opus de 96 kbit/s; fala do jogador sem posição no espaço, resposta 250 a 400 ms depois posicionada na pessoa; boca dos dois; legenda Você / Homem / Mulher. (2) diálogo em até três etapas com os atos C, I, A, S, D, humor de -2 a +2 por pessoa, desfechos, falas curtas (jogador até 8 palavras, resposta até 12), opções por 4 s nas teclas 1, 2, 3. (3) 40 monólogos de gente ao telefone. (4) celular do jogador (corrida por aplicativo, 190, 192, 193, mapa). (5) denúncia em sete passos. (6) orçamento de letras | (1) **feito em 27/12, fora das versões**: 10 candidatas gravadas e publicadas em `vozes.html` (1.660 letras, 730 créditos; restam 81.104); falta o Victor escolher. (6) conferido: cabe (ver bloco CRÉDITO abaixo). (2) a (5) **não feito**; os textos e a gravação furam a fila por causa do prazo de 4/1/2027 |
| 110 | CW (13:28): ARMAS (mãos, objeto improvisado, revólver 38, pistola 9 mm, espingarda depois; nomes genéricos; candidatos do Sketchfab a conferir; recuo, munição, recarga, barulho que gera pânico e 190; ferimento comum, pouco sangue, criança nunca é alvo), COMERCIANTE num predinho INVENTADO na Rua Augusta (escada, sala muito detalhada, camisa de time inventado ou polo da marca fictícia Lagosta; não vende se insultado, com polícia perto ou com três estrelas) e REVISÃO GERAL: seção O QUE FALTA no topo e trocar anotado/registrado por não feito | (3) **feito** nesta revisão (seção O QUE FALTA e estados corrigidos). (1) e (2) **não feito**: depois do marco jogável |
| 111 | CX (13:27): RELEVO REAL. Primeira estimativa em `campo/relevo-paulista.json` (Open-Meteo, modelo de superfície de 90 m, erra 10 a 15 m em ponto isolado). Relevo final pelo modelo de terreno a laser da Prefeitura (GeoSampa, MDT); altitude e inclinação por trecho em cada rua; calçada acompanha; prédio assenta no ponto alto; física usa a inclinação; distância de visão pelo relevo; primeiro teste na esquina da Augusta com 300 m de ladeira para cada lado e medidor de inclinação | **não feito**: entra com a expansão do mapa, depois do marco |
| 112 | CY (13:30): PRIMEIRA PESSOA COM CORPO (câmera nos olhos do próprio boneco, só a cabeça some; mãos por cinemática inversa), MOUSE (direito mira, esquerdo soca ou atira, roda troca arma ou estação) com tabela única de teclas, e RÁDIO (Spotify e YouTube Music não podem; entra Minhas músicas por pasta local, estações de música livre com emissoras inventadas, som dentro e fora do carro, aplicativo de música no celular) (`campo/primeira-pessoa-controles-radio.md`) | **não feito**: depois do marco. Já mudou na v40, para não trocar duas vezes: F entra e sai do carro, Z é o drone, V é a câmera do carro, K são as legendas |
| 113 | CZ (13:34): os pontos fracos da v39, um conserto por item (`campo/fisica-musculos.md`): músculos com mola e torque por junta, tônus; ficar em pé (tornozelo, quadril, passo de recuperação, ponto de captura); andar híbrido; limites anatômicos; cápsulas ou casco convexo e pé em duas peças (17); torção distribuída na pele; pilha até 5 graus de excesso; custo (8 completos até 25 m, 5 peças até 60 m, thread separada); tecla E com boca sincronizada (Rhubarb), gestos e voz fixa; régua de aceite por etapa. Primeira entrega: 76 kg fica em pé 60 s, aguenta 1,5 m/s com um passo, cai protegendo a cabeça a 4 m/s | **não feito**: por baixo, no laboratório, até o item 4 do marco |
| 114 | DA (13:34): boneco articulado NOS BONECOS DO JOGO: (a) músculos e ficar em pé no laboratório; (b) logo em seguida na avenida: esbarrão forte cambaleia e pode cair, atropelado vira boneco físico com tônus, rola, para e levanta ou fica no chão; o jogador também; limite de 8; endereço de teste com um carro vindo e uma pessoa na frente; (c) depois soco, reações, lesão | **não feito**: (b) é o item 4 do marco, previsto para a v43 |
| 115 | DB (13:37): rádio com LOGIN: Audius (API gratuita, Log in with Audius por OAuth com PKCE). Antes de programar, ler a documentação e os termos e confirmar por escrito aqui se jogo de navegador pode tocar as faixas, o que exigem e os limites; se puder, estação Audius no rádio e no celular; passo a passo de onde o Victor cria a chave pública; medir se o áudio passa pelo filtro de som abafado | **não feito**: estudo depois do marco; nada de programar antes de confirmar as regras |
| 116 | DC (13:37), MUDANÇA DE ORDEM: toda versão publicada traz uma coisa que o Victor VÊ E JOGA na avenida; estudo, inventário e laboratório seguem por baixo, sem contar como versão. MARCO JOGÁVEL: (1) dirigir; (2) colisão de carros; (3) pessoas pensando, com tecla que mostra a intenção em cima da cabeça; (4) boneco físico no jogo. Em paralelo, as candidatas de voz | (1) **feito na v40**; (2) v41, (3) v42, (4) v43 **não feito** |
| 117 | DD (13:40): nada foi cancelado. Terminado o marco, seguir sozinho por todos os outros recados na ordem em que chegaram (CR, CT, CU, CV, CW, CX, CY, CZ, DB e os anteriores), mantendo a regra de que cada versão traz algo que se vê e se joga; no topo do NOVIDADES, o endereço de teste e as teclas | em vigor; o topo do `NOVIDADES.md` traz o endereço e as teclas desde a v40 |
| 118 | DE (14:14): teste da v40 no notebook do Victor (Intel Arc, Média a 80%): funciona, 44 a 47 quadros por segundo dirigindo. A conferir: 4 s de W deram só 3 km/h (ré foi a 25 km/h em 3 s). Defeitos: (1) `?teste=dirigir` não entrava direto e a tela inicial dizia F alterna a pé e drone; (2) na chuva o asfalto inteiro vira espelho e o carro parece afundado; (3) a pé atravessou a vitrine e entrou numa loja (6 quadros por segundo nesse instante, uma vez) | (1) **feito na v41**. Arrancada: no teste com quadros de 1/45 s, 4 s de W dão 36,8 km/h e 21 m; não reproduzi os 3 km/h, o mais provável é o carro ter encostado num carro do trânsito, que na v40 era parede (na v41 ele é empurrado). (2) **não feito**: é o item das poças do CT. (3) **não feito**: defeito 63 |
| 119 | DF (14:18): (1) rodas do Voyage tortas (inclinadas uns 15 graus, dianteira fora do eixo, entram no asfalto) e `parte=roda` continua com a câmera dentro do capô: alinhar as rodas de TODOS os modelos ao eixo do veículo e passar o teste de giro em cada um; (2) VARIEDADE: 14 candidatos de só crédito do Sketchfab para auditar e chegar a 20 modelos (Palio 1997, Ka 2011, Ka, Corsa Sedan x2, Celta, Kwid, Strada, Kombi x2, Fusca, Sandero, Palio ELX 2006, Polo 2016) | **não feito**: é a próxima coisa de carro, logo depois do marco (defeito 64); a lista está aqui para a auditoria |
| 120 | DG (14:26): (1) carro do trânsito andando de ré; incluir no teste automático; (2) elenco com a cara do Brasil: categoria traje tradicional ou religioso com peso raro (partida: 1 em 300), sem zerar e sem ligar a papel negativo; esses avatares fora do sorteio comum de piloto, motorista, ambulante e comerciante; dizer quantos caíram na categoria e quantos sobram | (1) **feito na v41**: a causa era o modelo do SUV Hyundai Creta, que veio com a frente virada para trás no arquivo (andava mostrando a traseira); virado no carregamento; teste novo: nenhum carro com deslocamento contra a própria frente. (2) **feito na v41** para o sorteio da rua e para motorista e piloto: 5 avatares na categoria (2 mulheres, 3 homens), 34 na rua comum (14 mulheres, 20 homens). A regra olha só a roupa, como nas outras categorias. Limite: o raro vale na média das visitas; numa visita em que um deles é sorteado ele ainda veste 1 em cada 16 pessoas. Ambulante: **não feito** |
| 121 | DH (14:51): (1) teste da v41 no notebook: entra direto, carro a 44 km/h, pessoa atingida caiu de bruços no asfalto sem atravessar o chão; amassado sem conferência de perto (o Victor vai olhar jogando). (2) MUDANÇA DE REGRA para a vez das armas: o Victor escolhe o nível de violência nas opções (sem sangue, leve, moderado, realista, exagerado), com aviso para maiores de 18; o limite antigo de pouco sangue sai; todo adulto, veículo e objeto pode ser alvo; a ÚNICA exceção continua sendo criança (não recebe dano, reage e sai da área de perigo); mutilação fica para decisão futura. Técnica na seção 9 de `campo/interacao-celular-armas.md` | (1) anotado como conferência parcial da v41. (2) **não feito**: regra registrada para quando as armas entrarem (pedido 110); substitui o limite do recado AU; a regra das crianças não muda |
| 122 | DI (14:53): o Victor jogou a v41 e quer a colisão MUITO melhor: cada parte do carro solta e independente (capô, portas, para-choques, retrovisores, rodas, vidros), presa por dobradiça, trinco ou presilha com limite próprio; lataria deformada pela energia do impacto com mapa de rigidez (frente e traseira moles, célula rígida); dano que muda o carro (roda torta, radiador, motor, pneu); cinco etapas visíveis, com testes com número (`campo/dano-veiculos.md`). Ordem: logo depois da v43, na frente do resto; a etapa 1 (peças que abrem, penduram e caem) é a v44. Seção 10 de `campo/interacao-celular-armas.md`: cenário um pouco destrutível e marca de bala por material, para a vez das armas | **não feito**: v44 em diante, logo depois da v43. Depende de separar os modelos em peças (os GLB de origem guardam as peças; precisa do Blender em Python, que instala aqui) |
| 123 | DJ (14:56): som de motor realista e único por carro, buzina única por carro, nenhuma repetição; motor sintetizado por modelo com semente por carro, pneu, batida em camadas, página `som.html` (`campo/som.md`). Entra junto com o dano de veículo do DI | **não feito**: junto com a v44 em diante. Hoje: um som de motor só (o do carro do jogador), uma buzina e um estalo de batida, sintetizados |
| 124 | DK (15:23): VOZ DO PERSONAGEM ESCOLHIDA: MarcusAlemao - Warm, Casual (id `5IjRROLPhTcQfWNFH7GD`, paulistano; já aprovada no `vozes.json`, não é uma das 10 candidatas). O personagem principal é homem com essa voz; tirar o MarcusAlemao do elenco dos pedestres e regravar em outra voz aprovada as falas de pedestre que estavam nele; 180 falas do jogador escritas e gravadas primeiro, antes de 4/1 | escolha gravada em `data/voz_jogador.json`. **não feito** ainda: escrever `data/falas_jogador.json` e gravar (prometido para 28/12/2026); tirar a voz do elenco e regravar as falas de pedestre que eram dela (29/12) |
| 125 | DL (15:32), CORREÇÃO DO DK: a voz do personagem passa a ser a Lax Whisper, da biblioteca do ElevenLabs, em tudo (falas e pensamentos); o MarcusAlemao volta ao elenco e nada dele precisa ser regravado. (1) achar a Lax Whisper pela busca, acrescentar à conta e pôr UMA fala de teste na `vozes.html` com nome e id para confirmar de ouvido antes das 180 falas; (2) PENSAMENTOS falados na mesma voz, com reverb leve (cauda curta, 15% de efeito, mais abafado), sem posição, legenda em itálico; umas 60 falas curtas de pensamento por situação | (1) **feito em 27/12, fora das versões**: a busca achou UMA voz com esse nome (id `EeTjZnu1OfgjhGKT6ywY`, homem, adulto, português do Brasil, 119 milhões de letras no ano, 62.814 adições: é popular, não rara); fala de teste na primeira seção da `vozes.html`. NÃO acrescentei à conta: funciona direto pelo código, e a conta é de onde o escritório sorteia narrador (regra do recado AB). FRANQUEZA: as 188 falas já tinham sido gravadas na voz do MarcusAlemao (2.156 créditos) quando a correção chegou; ficaram em `paulista-vozes/jogador/` no `potinho-estudio`, sem uso. Restam 78.948 créditos antes da fala de teste. (2) e a gravação na Lax Whisper: **não feito**, esperando o Victor confirmar de ouvido |
| 126 | DM (15:45), URGENTE: o jogo TRAVA na v43 depois de atropelar pedestres (laço morto; erro `null function` dentro do `Jolt.Step`). Hipótese do Claude no Chrome: a tabela de colisão do boneco (`mundo.filtro`) não tem referência própria e é apagada quando o primeiro boneco é removido. Pedidos: `AddRef()` nos dois mundos; teste que derruba um, espera remover, derruba outro, e 9 seguidos; `try/catch` em volta do passo da física; publicar como v44 de correção | **feito na v44**. A hipótese estava CERTA e foi reproduzida fora do jogo (`tools/testes/fisica/filtro.mjs`): sem a referência, o segundo boneco quebra com o mesmo erro e a contagem de referências vira lixo logo depois do primeiro sair; com ela, 12 bonecos seguidos passam (contagem 17 com o boneco, 1 sem). Defeito 69 |

**MOTOR DE FÍSICA: decisão de 27/12/2026 (pergunta do recado CF), com teste nos dois pacotes (`tools/testes/fisica/`).** O **Rapier 0.19.3**, em JavaScript, só aceita motor e limite em junta de um eixo (revoluta e prismática); a junta esférica (ombro, quadril, coluna, pescoço) e a genérica não têm motor nem limite (lido do próprio pacote: `rapier1.mjs`). O **Jolt** (`jolt-physics` 1.1.2, licença MIT, 2,0 MB de WebAssembly mais 1,0 MB de JavaScript) tem a junta de balanço e torção com limite anatômico e motor, o boneco que segue a pose da animação por motores e o veículo com rodas. Teste do ombro no Jolt (`jolt1.mjs`, braço de 2,13 kg, 120 passos por segundo, mola de 6 Hz, no máximo 60 N·m): pedido de 60 graus, chegou a 51,5 em 125 ms e assentou em 53,3 (cede um pouco à gravidade); com um tranco de 15 N·s desviou 25,5 graus e voltou para 53,3; com o motor desligado o braço solta e balança dentro do limite. Custo: 1,7 ms por passo com 300 corpos na máquina de teste (um boneco tem 15). **Decisão: o laboratório passa para o Jolt**, para pessoas e veículos; o Rapier sai do `fisica.html` quando a etapa 1 estiver de pé. Sem custo. Frações de massa conferidas (documentação do Visual3D, que cita Dempster e Winter): cabeça 0,081; tronco 0,497 (bacia 0,142 mais tórax e abdômen 0,355); braço 0,028; antebraço 0,016; mão 0,006; coxa 0,100; perna 0,0465; pé 0,0145; a soma dá 1,000. A divisão de tórax (0,216) e abdômen (0,139) é a que eu lembro da tabela de Winter e ainda não conferi na fonte.

**CRÉDITO DO ELEVENLABS, atualização de 27/12/2026 às 16:45 UTC (recado CV 6):** restam **81.104** créditos depois das 10 candidatas à voz do jogador (1.660 letras custaram 730 créditos: **0,44 crédito por letra** no modelo `eleven_v4`, em Opus de 96 kbit/s direto do serviço). O orçamento do recado CV soma 44.000 letras (jogador 6.300, respostas 19.200, monólogos 14.000, atendentes 2.700, comerciante 1.800), perto de 19.400 créditos; com as 38.000 letras de frases curtas do CE, 82.000 letras, perto de 36.100 créditos. Guardando 5% de reserva (4.055), ficam 77.049 utilizáveis: **cabe, e sobram cerca de 41.000 créditos** (umas 93.000 letras). Cuidado: voz de biblioteca pode ter taxa própria; as 10 candidatas têm taxa 1. Calendário pretendido: falas do jogador no dia seguinte à escolha do Victor (até 29/12 se ele escolher até 28/12); respostas até 30/12; monólogos até 31/12; atendentes e comerciante até 1/1; frases curtas até 2/1; 3/1 fica para regravar o que sair ruim; nada para o dia 4/1.

**CRÉDITO DO ELEVENLABS (recado CE, passo 1), lido pela API em 27/12/2026 às 15:15 UTC:** plano `creator`, situação `active`, limite do período 123.649, usados 41.815, **restam 81.834**; o crédito vira (e, com a assinatura cancelada, acaba) em **04/01/2027 às 19:40 UTC**. Medido na rodada da v35: 128 arquivos com 6.496 letras gastaram 2.539 de crédito (84.751 antes, 82.212 depois), ou seja, **0,39 de crédito por letra** no modelo `eleven_v4`; por essa medida, o que resta grava perto de 209 mil letras. É uma medição só: conferir na documentação e repetir na próxima rodada antes de planejar o lote grande. Entre a rodada e a leitura sumiram mais 378 de crédito que não são do jogo (a conta é a mesma do escritório). Reserva pedida de 5%: 4.092.

**ORDEM ANTERIOR, SUBSTITUÍDA em 27/12 pela seção O QUE FALTA, no topo (recados DC e DD). Texto antigo (recados CB a CU):** 1) RODAS E CAPACETE (CT: rodas do zero, giro certo com página de teste, capacete e roupa do piloto, pintura com verniz; asfalto com relevo e poça em seguida); 2) nome, capa e menu (CU) e os itens pequenos do CR (nome da rua na tela, minimapa), que são interface e podem ir entre etapas; 3) física, alternando pessoas (CD: etapa 1 feita na v39; faltam músculos, equilíbrio, reação, queda com proteção, veículo contra pessoa, colisão exata, custo) e veículos (CF: V1 a V6); 4) vozes (CC, CE, CN); 5) vida entre as pessoas e cérebro do pedestre (CD parte 2, CG, CM, CO, CP), com os rostos novos (CI); 6) o resto: procurado em 6 estrelas e emergência fiel a São Paulo (CB, CH 2), furto discreto e frequências, interiores por categoria, gestos dos motoristas, conversão nas esquinas, retoques do recado CA, placas de rua e pixação (CR 3 e 4). Em paralelo: estudo do mapa (CH 3, CJ) e banco de dados da cidade (CK).

---

## 2. Fases

### Fase 1. Correções da publicação e ferramentas de teste: **feita, aguardando conferência**

| Item do teste de 27/12 | O que foi feito |
|---|---|
| 28 °C de madrugada: campo e fuso | Campo (`temperature_2m`, em °C) e fuso (America/Sao_Paulo) estão certos: o "dado das 02:45" bate com a hora local. Outra fonte consultada na mesma hora dava 24,7 °C, então o modelo do Open-Meteo parece uns 3 °C quente nessa noite. É valor de modelo de previsão para a região, não leitura de estação na avenida; a tela agora diz isso. |
| Tela preta por segundos ao trocar para Ao vivo | **Não consegui reproduzir** no renderizador sem placa de vídeo (o brilho da tela ficou estável durante toda a transição). Reforcei três coisas: a parte de dia do céu só é calculada de dia, o filtro de pixel inválido usa `isnan`/`isinf`, e há aviso de transição na tela. Precisa de novo teste; se repetir, o painel de depuração (G) diz se a aba estava sem foco. |
| Preset mudou sozinho de Ultra para Média e Baixa | A qualidade automática agora só age com a aba visível e em foco (aba em segundo plano tem o fps cortado pelo navegador, o que explicaria a queda) e **sempre avisa na tela**. Clicar num preset trava; botão Auto/Travado; tecla T. Também sobe de volta uma vez se o fps sobrar. |
| Clique em Noite de chuva não trocou o modo e a câmera virou | O mouse só gira a câmera com o ponteiro travado. Se o Esc do teste não soltou o ponteiro, o clique foi para a cena. Agora: tecla M solta o ponteiro, aviso na tela quando ele é solto, `?mouse=livre` nunca trava (arrastar para olhar), e os modos têm atalho de teclado (N, L, C). |
| Trianon quase todo preto na noite seca | Os 14 postes dos caminhos passaram a iluminar chão, troncos e folhas; a noite sem nuvens ficou um pouco menos escura. |
| Fps sem confiança por causa da aba | Benchmark (B) com aviso se a aba perder o foco; linha de status mostra "aba sem foco". |
| Carros e motos são blocos | fase 4 |
| Letreiros não conferidos de perto | setas giram a câmera; `?x=&z=&yaw=` leva a qualquer ponto. **Conferidos em 27/12** (Malha Fina, Banco Garoa, Alô Paulista Telecom, Banco Capivara, Hot Dog Prensadão, Boteco Saldo Zero): originais, legíveis, nenhum lembra marca real. Ainda denuncia: todos na mesma altura e no mesmo formato (fase 5), vitrines quase vazias (fase 7), pedestres rígidos (fase 3), lixeira e postes pretos chapados (etapa 2.9) |
| Braço erguido sem guarda-chuva quando não chove | corrigido: sem chuva o braço desce |

Ferramentas de teste (detalhe em ARQUITETURA.md):
- [x] Setas giram a câmera; WASD anda
- [x] Atalhos: N noite, L ao vivo, C próximo clima de teste, O/P hora -1/+1, T travar/destravar qualidade, 7/8/9 Baixa/Média/Ultra, G depuração, B benchmark, H esconder painéis, U gravar o endereço da vista, M soltar o mouse
- [x] Parâmetros no endereço: `ir`, `x`, `y`, `z`, `yaw`, `pitch`, `drone`, `modo`, `hora`, `q`, `res`, `auto`, `entrar`, `hud`, `debug`, `bench`, `mouse=livre`
- [x] Benchmark: 5 pontos por preset, resolução travada em 100%, fps médio, pior 1% e tempo de GPU por quadro
- [x] Painel de depuração: draw calls, triângulos, tempo de quadro, tempo de GPU, resolução, posição
- [x] Qualidade automática com aviso e trava

### Fase 2. Luz e materiais: **em andamento**

Teste da fase 1 que orientou esta fase (27/12, benchmark com a aba em foco, janela 1171×741,
dpr 1,8, imagem de 2108×1334 a 100%): ver a seção 8. Conclusões do teste e o que foi feito:

| Conclusão do teste | Etapa 2.0 (publicada, a medir) |
|---|---|
| 100% eram 2,8 megapixels, mais que 1080p | A imagem interna agora tem teto de 2,07 MP no Ultra (1,45 na Média, 0,95 na Baixa) em qualquer densidade de monitor; acima disso o navegador amplia, com filtro de nitidez. "100%" passou a significar isso. |
| Em Baixa a GPU marcava 13 ms e o fps ficava em 31 a 38 | Ainda **sem explicação**. O painel agora mostra o tempo de CPU por quadro (lógica + envio do desenho) e a mediana do intervalo entre quadros, e o diagnóstico (Shift+B) desliga uma parte por vez. No renderizador sem placa de vídeo a CPU gasta 2 a 6 ms por quadro, o que não explica 30 ms; a suspeita é algo fora do que o timer mede (apresentação do quadro ou composição dos painéis com desfoque por cima da cena). Só a medição no PC do Victor decide. |
| Olhar para o Trianon derruba para 20 fps a 60% | Folhagem refeita: luz por vértice em vez de por pixel, recorte por alpha test, pré-passe de profundidade, nível distante com 14 cartões em vez de 65, copas escondidas no fundo da mata não desenhadas, troncos e miolo com material simples, luz dos postes do parque num mapa pronto. No renderizador sem placa de vídeo o quadro dessa vista caiu de 2600 para 1680 ms (-35%); o ganho real precisa do benchmark. Isso é um paliativo: árvore de verdade com LOD e impostor entra na fase 5. |
| Parque largo demais ou deslocado? | Não: é a convenção dos eixos. O x dos dados do OpenStreetMap é o inverso do x da cena. O parque vai de -118 a 45 nos dados e de -45 a 118 na cena; em `?x=92` (altura do nº 1670, lado ímpar) é parque mesmo, e o café, a chocolateria e a ótica ficam em x = -60 a -105 (nº 1518 a 1473). Para não confundir mais: `?num=1499` leva direto a um número, e o rótulo mostra a altura do número e o lado. |

Etapas:
- [x] 2.0 Desempenho: teto de resolução com nitidez, folhagem barata, CPU no painel, diagnóstico por partes. **Aguardando benchmark e diagnóstico.**
- [x] 2.1 Postes em LED branco frio e céu noturno escuro (só cores)
- [x] (a) MSAA trocado por SMAA; reflexo e bloom em meia resolução. Medido antes (Ultra, 2101×985): 20,4 ms de GPU no MASP, dos quais cerca de 12 eram MSAA. A medir depois.
- [x] (b) Chão com textura fotográfica (asfalto, calçada de concreto com filete de latão, pedra do vão com desenhos curvos, chão da mata, meio-fio) e céus HDRI nos reflexos. Contador: 58 de 60 sem textura fotográfica.
- [x] (c) Fachadas com fotos: concreto, reboco, pastilha e granito nas paredes, vidro fotografado na pele de vidro, chapa ondulada nas portas de aço, janelas distantes vindas de foto noturna; MASP refeito como caixa de vidro com montantes escuros, lajes de concreto e vermelho só nos pilares e vigas; postes, lixeiras, grades, bancas e pilares com foto de metal, concreto e pedra.
- [ ] 2.2 (restante) decalques, pictogramas da ciclovia, KTX2. Atenção à referência da Prefeitura: a calçada é placa grande de concreto moldado com filete de latão, então a textura de blocos baixada (`tex/calcada`) **não serve** para a calçada; usar concreto liso com juntas de latão. Asfalto com remendos, trincas, trilhas, óleo, bueiros em decal e faixas gastas; ciclovia desbotada com linha amarela, bordas brancas e pictogramas.
- [ ] 2.3 HDRI nos reflexos (noite) e no céu (dia)
- [ ] 2.4 Sombras em cascata no modo dia; sombra de contato e oclusão de ambiente em tela
- [ ] 2.5 Letreiros e vitrines que iluminam a calçada e a rua
- [ ] 2.6 Volumétricos: neblina que recebe a luz de cada fonte, névoa baixa, vapor, fumaça, raios de luz, nuvens com volume; custo em ms no painel
- [ ] 2.7 Reflexo em tela (SSR) nas poças e fachadas; iluminação global em tempo real (SSGI no caminho WebGL 2 com `realism-effects`, ou SSGINode/VXGINode no WebGPU)
- [ ] 2.7a Página de teste **WebGPU × WebGL 2** com a mesma cena reduzida, para o benchmark no PC do Victor decidir a migração (não migrar antes dos números)
- [ ] 2.7b Modo foto com path tracing (`three-gpu-pathtracer`), disponível em todos os presets
- [ ] 2.8 Anti-aliasing (SMAA ou TAA), LUT de cor, profundidade de campo sutil
- [ ] 2.9 Regra "nada só com cor": zerar a contagem de materiais sem textura fotográfica, começando por postes e lixeiras, prédios de fundo e copas (carros e pedestres nas fases 3 e 4). Hoje: 60 de 60.
- [ ] KTX2 e versões por distância carregadas sob demanda
- [x] Aberração cromática quase nula; ACES com exposição por modo

### Fase 3. Pessoas: em andamento
- [x] (d) Bonecos de blocos trocados por 8 avatares do Rocketbox com esqueleto, textura (rosto em 2048 px) e caminhada sem deslizar o pé; espera no ponto de ônibus. Faltam: guarda-chuva na chuva, mais variedade, LOD, pipeline do LOD próximo.
- [ ] Testar o Ara 3D Gen (`npx ara3d export --random 1-50 --formats glb`): licença, qualidade de perto, peso; se não servir, Blender headless com MPFB2 ou Vitruvian Project
- [ ] Rocketbox convertido para LOD médio e distante
- [ ] Caminhadas variadas (CMU Motion Capture, animações do gerador), pés sem deslizar, mistura suave
- [ ] Figurino, guarda-chuvas, acessórios, cachorro na guia (lacuna: cachorro realista com animação ainda sem fonte)
- [ ] Entrega: closes de rosto e trecho de caminhada de pelo menos seis pessoas

### Fase 3b. Ragdoll ativo: pendente
- [ ] Escolher o motor (Jolt ou Rapier), um só para tudo
- [ ] Protótipo isolado: um personagem sendo empurrado, com endereço para teste
- [ ] Integrar só nos personagens perto do jogador

### Fase 4. Veículos: pendente
- [ ] (e) Próxima publicação: GLB do `pedrosoandre/carros` sem emblemas no lugar dos blocos. Não começou. Trabalho previsto: auditoria de licença e de malha por modelo, agrupar cada modelo por material para desenhar com instância (senão os draw calls passam do orçamento), rodas separadas.
- [ ] (f) Árvores com textura fotográfica e modelo pronto (postes, lixeiras, grades, bancas e pilares já entraram em (c)).
- Contador de materiais sem textura fotográfica: 58 de 60 depois de (b); 48 de 60 depois de (c); 48 de 74 depois de (d) (os 14 materiais novos dos avatares têm textura). Restam: veículos, árvores, letreiros e painéis gerados por código, vidros, luzes.
- [ ] Conferir licença modelo por modelo em `pedrosoandre/carros` (só CC BY) e retirar emblemas e nomes
- [ ] Tela de créditos dentro do jogo
- [ ] Frota, táxis brancos, viaturas com identificação fictícia, motos (lacuna: moto realista ainda sem fonte)
- [ ] Ônibus de 12 a 13,2 m, 15 m e articulado de 21 m, em pintura fictícia cinza (área central), sem logotipo oficial
- [ ] Placas genéricas no formato Mercosul
- [ ] Materiais, luzes, rodas, limpador; efeitos de chuva (spray, leque de água, rastro que seca, gotas no para-brisa)

### Fase 5. Vegetação, mobiliário, pichação e set dressing: pendente
- [ ] Árvores prontas: modelos escaneados do Poly Haven reduzidos com LODs, EZ-Tree para variar espécies, impostor ao longe, vento
- [ ] Objetos de rua prontos (Poly Haven, Urban Street Kit do grab3d, mint.gg), avaliados de perto
- [ ] Canteiros com grade de contenção, lixeiras e porta-bitucas, floreiras e vasos grandes, ambulantes com guarda-sol amarelo, gradis do canteiro central
- [ ] Sinalização no padrão brasileiro, semáforos com contador, placas azuis de rua
- [ ] Letreiros variados: caixa luminosa, letra-caixa, neon, lona, adesivo na vitrine, totem, em alturas diferentes
- [ ] Pixo e grafite originais; decalques de chão
- Já existe em versão simples: bancas, entradas do metrô, pontos de ônibus, canteiros, bicicletários, placas, totens, base comunitária, posto de informações, estátua.

### Fase 6. Fidelidade dos hero assets: pendente
- [ ] MASP: caixa de vidro com montantes escuros e laje de concreto aparente; vermelho só nos quatro pilares e nas duas vigas; desenhos curvos claros no piso do vão (hoje a fachada está em painéis creme, o que está errado)
- [ ] Canteiro central: ciclovia vermelha com linha amarela e bordas brancas, gradis, postes altos de vários braços
- [ ] FIESP; casarões com jardim e grade; nº 1811 como casarão baixo, colorido e recuado
- [ ] Prédios: pele de vidro verde ou azulada, concreto em faixas, pedra bege, torres de antena treliçadas; prédios de fundo que hoje viram blocos na neblina
- [ ] Trianon com árvores centenárias e esculturas; Parque Mário Covas com cerca de 5 mil m²

### Fase 7. Interiores, portas e colisão completa, pelo menos 5 prédios: pendente
- [ ] Vitrines com interior montado e visível da calçada (hoje são salas quase vazias)
- [ ] Portas com colisor móvel e gatilho de carregamento
- [ ] Cápsula do jogador (0,35 m × 1,75 m, degrau de 0,30 m, pulo de 1 m, agachado 1,10 m); BVH do estático, grade dos móveis, camadas
- [ ] Aceite: percorrer o trecho a pé, de carro e de drone sem atravessar nada, sem ficar preso e sem cair do mapa

### Fase 8. Dirigir, com física de veículos: pendente
- [ ] Protótipo isolado: um carro num pátio molhado, com endereço para teste
- [ ] Integração: entrar e sair, primeira e terceira pessoa, trânsito que reage, som

### Fase 9. Metrô e extensão do mapa: pendente
- [ ] Gerador de trecho pelo OpenStreetMap em workflow, do nº 620 ao 2100; divergências com o Google Maps anotadas aqui
- [ ] Estações Trianon-MASP, Brigadeiro e Consolação; trem em escala real com dados de fonte oficial citados; embarque, viagem, freio de emergência, túnel a pé; operação nos dois sentidos (referências na seção 7)

### Fase 10. Mundo vivo, movimento e eventos ao vivo, atividades: pendente
- [ ] Perfis de movimento por dia da semana e hora, modulados por clima e feriados; nível de movimento na tela, com "medido" ou "estimado"
- [ ] `eventos.json` com cada data confirmada em fonte oficial
- [ ] Trânsito medido, se o Victor criar a conta gratuita (seção 10 deste roteiro)
- [ ] Trânsito com IA, rotinas de pedestres, atividades, dinheiro e progresso
- Em aberto, por decisão do Victor: tom da polícia, perseguição e nível de procurado.

### Fase 11. Expansão: pendente
- [x] ARQUITETURA.md, com a grade da cidade descrita
- [ ] Chunk de teste da Alameda Santos, só com volumes, para validar grade e streaming
- [ ] Chunks de 250 m com três anéis de carregamento; manifesto por bairro
- [ ] Ordem: avenida inteira; paralelas e transversais; Jardins e Bela Vista; Paraíso e Higienópolis; Centro, Liberdade, Ibirapuera e Pinheiros

---

## 3. Franqueza sobre os limites

- O alvo é hiper-realismo de perto (regra 8 do PROMPT-MESTRE). Quando algo não chegar lá, o relatório da etapa diz o que foi tentado e traz a medição.
- Medições que existem hoje: as da seção 8. Não há ainda medição do custo de SSR, GTAO, TAA, sombras em cascata ou névoa volumétrica; cada um entra sozinho, com benchmark antes e depois.
- O modo de dia é hoje o mais fraco: sem sombras projetadas, a cena parece maquete. Muda na etapa 2.4.

---

## 4. O que cada publicação precisa trazer

O que entrou, o que conferir (com endereço de teste pronto), o fps do benchmark anterior
para comparar, o que ficou de fora e, nas fases de pessoas e veículos, closes.

---

## 5. Recursos com licença livre: o que dá para usar e de onde

O ambiente em que eu trabalho só alcança o GitHub e os registros de pacotes (npm, PyPI).
Poly Haven e ambientCG eu **não** alcanço direto; por isso existe o workflow
`.github/workflows/paulista-assets.yml`, que roda no próprio GitHub (grátis em repositório
público), baixa os arquivos de `paulista/assets/lista.json`, já em tamanho de web, e grava
em `paulista/assets/` com um manifesto de origem e licença.

| Fonte | O que tem | Licença (conferida onde) | Uso previsto | Estado |
|---|---|---|---|---|
| Poly Haven | HDRIs, texturas PBR fotografadas, modelos | CC0 (página de licença do site; API gratuita com identificação do app) | fases 2 e 5 | **primeiro lote baixado** pelo workflow em 27/12/2026: 3 céus HDRI (noite urbana, dia nublado, dia de sol) e 5 materiais (asfalto, calçada, concreto, paralelepípedo, casca de árvore), 15 MB no total; ainda não aplicados na cena |
| ambientCG | materiais PBR | CC0 | complemento da fase 2 | pendente |
| MPFB2/MakeHuman; Vitruvian Project (WithinAmnesia/Vitruvian-Project) | base humana, pele em 4K e 8K, cabelo, roupas | CC0 segundo o Victor; conferir peça por peça | fase 3, LOD próximo, via Blender headless no GitHub Actions | pendente |
| microsoft/Microsoft-Rocketbox | 115 avatares com esqueleto comum e centenas de animações (andar, parado, celular, sacola), em FBX; textura de 2048 px em TGA | MIT, Copyright (c) 2020 Microsoft (LICENSE.md lido no repositório) | fase 3, LOD médio e distante, e animações | alcanço daqui; conversão FBX → GLB pendente |
| @pmndrs/assets (npm) | HDRIs do Poly Haven em baixa resolução | CC0-1.0 (campo de licença do pacote) | reserva para a fase 2 | conferido, não usado ainda |
| pmndrs/market-assets | modelos, texturas e HDRIs reduzidos | conferir arquivo por arquivo | fases 2 e 5 | pendente |
| KhronosGroup/glTF-Sample-Assets | modelos glTF de alta qualidade | por modelo, no metadata.json (CC0 e CC BY) | objetos pontuais | pendente |
| ToxSam/open-source-3D-assets, ToxSam/cc0-models-Polygonal-Mind | cerca de mil GLB estilizados | CC0 (conferir) | objetos de rua onde o estilo não destoar | pendente |
| madjin/awesome-cc0 | índice de acervos (The Base Mesh) | por acervo | base de modelagem | pendente |
| Quaternius, Universal Animation Library | animações em glTF | CC0 (conferir) | animações extras | pendente |
| pedrosoandre/carros | 530 GLB de carros vendidos no Brasil, com metadados e créditos | CC BY por modelo (um em CC BY-SA); conferir um por um | fase 4, nas condições do PROMPT-MESTRE, seção 5 | pendente |
| mvb78/3dcity-assets | ônibus, carros, trens leves | CC BY 4.0 (conferir) | LOD distante, base do ônibus e do trem | pendente |
| mintdotgg/free-3d-models | catálogo com carros gerados por ferramenta | CC0 (conferir); avaliar malha | reserva | pendente |
| Kenney Car Kit, Quaternius LowPoly Cars | carros estilizados | CC0 | só LOD muito distante | reserva |
| Mixamo | personagens e animações | **não usar**: redistribuir os arquivos brutos em repositório público não é permitido | | descartado |

Nada dessa tabela está no repositório ainda, a não ser o que o workflow baixar. CREDITOS.md
lista só o que de fato está em uso.

---

## 6. Posições reais: o que entrou e o que não coube

Regra usada: x = número do imóvel menos 1578 no sistema da cena (ver ARQUITETURA.md);
pares no lado do MASP, ímpares no lado do Trianon e da FIESP. O tipo de negócio e a posição
são os reais; o letreiro é sempre de marca fictícia. Museu, parque, metrô, pontos de ônibus
e órgãos públicos mantêm o nome real.

- Entraram 22 pontos de comércio e serviço, 9 bancas, 7 entradas do metrô, 3 pontos de ônibus, a base comunitária, o posto de informações turísticas e a estátua do Anhanguera.
- Endereços conferidos aplicados: 1811 (lanchonete de hambúrguer grande, um letreiro só), 1754 (farmácia), 1682 (fórum, como portaria), 1510 (Edifício Pietro Maria Bardi, que mudou de lugar para o número certo), 1499 (bar e café), 1496 (banco), 1483 (hamburgueria), 1313 (FIESP).
- **Fora do trecho atual** (a cena vai de 340 m para cada lado do MASP): 1941 (galeria), 1230 (shopping), 1227 (farmácia), Shopping Market Paulista, Centauro e as bancas e entradas de metrô além de 340 m. Entram quando o trecho crescer.
- Dois pontos de ônibus foram deslocados de 2 a 6 m para não cair em cima de um poste.
- O restaurante do 1510 e o café do museu (1578) ainda não têm vitrine própria: os dois prédios são modelos à parte, sem o térreo de loja.
- O OpenStreetMap não é completo nem garantidamente atual; correções do Street View entram aqui.

---

## 7. Metrô: referências de que vou precisar (fase 9)

Para modelar a estação Trianon-MASP com fidelidade, antes de começar:
1. Fotos de cada entrada na calçada (as quatro bocas): escada, corrimão, totem, cobertura se houver, e para que lado a escada desce.
2. Fotos do mezanino: bilheteria, linha de bloqueios (catracas), piso, teto, pilares, comunicação visual.
3. Fotos da plataforma: se é central ou lateral, revestimento das paredes, faixa amarela, bancos, placas, altura do teto.
4. Medidas, mesmo aproximadas: profundidade (quantos lances de escada ou degraus), comprimento da plataforma (um trem de seis carros tem cerca de 130 m), largura da plataforma.
5. Planta ou esquema da estação, se existir público (mapa de acessos do Metrô).
6. Fotos do trem da Linha 2-Verde por fora e por dentro (portas, bancos, cores), para um trem genérico parecido.
7. Posição das estações Consolação e Brigadeiro em relação ao MASP (número do imóvel das entradas), para o traçado do túnel.

---

## 8. Desempenho medido

Só entram aqui números medidos no computador do Victor.

| Versão | Como | Ultra, janela pequena | Ultra, tela cheia |
|---|---|---|---|
| v2 | à mão | | 52 a 58 fps, resolução 60 a 77% |
| v3 | à mão | 81 fps a 100% | 51 a 70 fps, resolução 64 a 77% (de frente para o MASP 51; vão 70 a 64%; FIESP 67 a 69%) |
| marcas + Ao vivo | à mão, janela 1568×735, **aba possivelmente em segundo plano** | | 42 fps a 68% já em Média; 57 a 65 fps em Baixa (não confiável) |
| fase 1 | benchmark (B), aba em foco, janela 1171×741, dpr 1,8, imagem 2108×1334 | | Ultra 29 a 31 fps, GPU 25 a 32 ms, mínimo de 9 fps no Trianon; Média 30 a 33 fps, GPU 21 a 27 ms; Baixa 31 a 38 fps, GPU 12 a 14 ms |
| fase 1 | à mão, Ultra travado, resolução automática, em frente ao MASP | | 58 fps a 68%; quadro 17,2 ms; pior 1% 33,3 ms; GPU 15,3 ms; 144 draw calls; 1,06 mi de triângulos |
| fase 1 | à mão, olhando para o Trianon (`?x=92&z=-15&yaw=0`) | | 20 fps a 60% |
| etapa 2.0 | benchmark, dpr 1,8, monitor de 120 Hz, formato fps / GPU ms | | Ultra 1808×1144: MASP 30 / 21,6; vão 32 / 20,2; FIESP 37 / 19,1; Trianon 39 / 22,8; aérea 50 / 18,3. Média 1513×957: 56 a 68 fps, 12,7 a 16,1 ms. Baixa: 78 a 93 fps, 8,2 a 10,1 ms |
| etapa 2.0 | diagnóstico no Ultra, 2101×985 | | MASP 20,4 ms: MSAA cerca de 12, reflexo 4, bloom 3; folhagem deixou de pesar. Trianon olhando a mata: 54,7 fps a 77% (antes 20 a 60%) |
| (a)+(b)+(c) | benchmark, janela 1600×750, formato GPU ms / CPU ms (fps não vale: aba limitada a 30 pelo navegador) | | Ultra 2101×985: MASP 11,3 / 4,2; vão 10,6 / 5,7; FIESP 13,9 / 4,5; Trianon 18,2 / 4,9; aérea 14,0 / 5,6. Média 1758×824: 11,0 a 13,1 ms. Baixa 1423×667: 7,8 a 8,9 ms. Média igual ou mais cara que o Ultra no MASP e no vão: sem explicação ainda |
| (d) pessoas | benchmark | a medir | a medir |

Orçamento por quadro no Ultra: 300 draw calls, 2 milhões de triângulos, 12 ms de GPU, 2 MP.
Situação medida na fase 1: 144 draw calls e 1,06 mi de triângulos (dentro); GPU 25 a 32 ms a
2,8 MP (fora). A etapa 2.0 reduz os pixels em 26% no mesmo monitor e alivia a folhagem; falta medir.

Comparação feita sem placa de vídeo entre a v3 e a versão atual, só como indício: o custo por
quadro mudou entre -8% e +8% nos seis pontos testados. Não há sinal de regressão grande, mas
só o benchmark no computador do Victor decide.

---

## 9. Publicações

| Data | O que entrou | O que conferir |
|---|---|---|
| 27/12/2026 | v3 levada para `paulista/` | abre em azndgaf.github.io/paulista/ |
| 27/12/2026 | marcas fictícias nas posições reais, mobiliário real, modo Ao vivo, correções da v3 | conferido em parte (ver fase 1) |
| 27/12/2026 | ROTEIRO, ARQUITETURA, CREDITOS e workflow de assets (primeiro lote do Poly Haven) | arquivos no repositório |
| 27/12/2026 | fase 1: ferramentas de teste e correções | benchmark; troca para Ao vivo; clique nos modos com `?mouse=livre`; Trianon na noite seca |
| 27/12/2026 | PROMPT-MESTRE.md e roteiro realinhado | leitura |
| 27/12/2026 | etapa 2.1: postes em LED branco frio e céu noturno escuro | comparar com a referência real: cor da luz e do céu |
| 27/12/2026 | etapa 2.0: desempenho (teto de 1080p, folhagem, CPU no painel, diagnóstico) | benchmark (B) e diagnóstico (Shift+B) no Ultra; nitidez da imagem ampliada; árvores de perto |
| 27/12/2026 | PROMPT-MESTRE ampliado (itens A a R), ARQUITETURA com a grade da cidade, contadores de textura no painel | leitura; painel (G) mostra memória de textura e materiais sem textura fotográfica |
| 27/12/2026 | **v8** (a): SMAA no lugar do MSAA, reflexo e bloom em meia resolução | benchmark |
| 27/12/2026 | **v9** (b): chão com texturas fotografadas e céus HDRI nos reflexos | asfalto, calçada e pedra do vão de perto |
| 27/12/2026 | **v10** (c): fachadas fotografadas e MASP como caixa de vidro | fachadas a 0,5 m; MASP |
| 27/12/2026 | **v11** (d): avatares do Rocketbox no lugar dos bonecos | rostos, caminhada, benchmark |
| 27/12/2026 | **v12** (e): cinco carros reais sem emblema | silhueta, lanternas, emblemas removidos |
| 27/12/2026 | **v13** (f) parte 1: casca nos troncos; `?carro=`; modo e hora tolerantes | tronco de perto; closes de carro |
| 27/12/2026 | **v14**: pintura em camadas, idade e sujeira por carro, gotas na lataria | `?carro=voyage&estado=limpo`, `sujo`, `velho` |
| 27/12/2026 | **v15**: sombras do sol em duas cascatas, sombra de carro e de pessoa | mesma calçada às 9h, 12h e 17h; GPU e CPU |
| 27/12/2026 | **v16**: número da versão na tela e aviso de página antiga; `NOVIDADES.md` | canto da tela inicial e rodapé |
| 27/12/2026 | **v17**: ônibus urbano, micro-ônibus e moto reais (Sketchfab, CC BY) | os três de perto, de dia e de noite; cor por área; contagem de triângulos |
| 27/12/2026 | **v18**: LOD das pessoas (figura plana além de 34 m), 79 avatares convertidos com 16 por visita, `pessoas.html`, correção do rótulo da versão sobre o botão Entrar | contagem de triângulos e draw calls em x -20, z 7; `pessoas.html`; entrar com a janela pequena |
| 27/12/2026 | **v19**: rodas girando (carros, ônibus, moto), mergulho na freada, telão da FIESP apagado de dia, roda do ônibus cinza, três texturas de pessoa que faltavam | seguir um carro de lado; `?carro=uno&parte=roda`; FIESP ao meio-dia |

| 27/12/2026 | **v20**: correção do desempenho (retratos dos pedestres no jogo real, 8 esqueletos no máximo e só no campo de visão, reflexo sem esqueleto e com carro leve, reflexo do Ultra de 45% para 38% da largura), barra de carga, pessoas depois do cenário | Shift+B e B no ponto x -20 z 7, noite e dia; comparar com a v17 (61 fps, GPU 13,9, CPU 15,4, 285 chamadas) e com a v19 (36 fps, 359 chamadas, 2,61 mi); ler na barra os tempos de carga |
| 27/12/2026 | **v21**: térreos reais por lote (`data/quadras.json`, `js/quadras.js`), loja de departamento com marquise, arcada, marquise marrom, telão de LED, letreiro no topo, pórtico; toldos abaixo do letreiro e fim das placas de bandeira | `?num=1711` (loja de departamento), `?num=1479` (arcada), `?num=1415` (telão), `?num=1499` (toldo e placa), `?num=1260` par (pórtico, sem loja); conferir que as torres do lado par não têm mais lojinhas |
| 27/12/2026 | **v22**: pessoas conforme a hora (`data/pessoas_hora.json`, valores estimados), contagem no painel, tempos de processador por parte, linha "imagem em 30%" no Shift+B, resolução automática que sobe mesmo sem foco e não desce durante a carga, ônibus 32 cm para dentro da faixa, cena sem recálculo de posição a cada passada | `?modo=vivo&hora=15&x=-150&z=-19` (calçada), `?hora=3` (madrugada), `?hora=12`; painel G: linhas "por partes" e "pessoas na rua"; Shift+B e comparar "tudo ligado" com "imagem em 30%" |
| 27/12/2026 | **v23**: retratos de longe corrigidos (não dependem mais da proporção de pontos da tela) e montados um por vez; corpo dos prédios por lote no lado par com cor e material pedidos ao shader; palmeiras-imperiais; resolução automática pelo tempo de GPU; aviso de limite externo no rodapé; telão acima da marquise; endereços dos módulos carimbados com a versão | `?modo=sol&hora=15&x=-150&z=-16` e contar pessoas ao longe; painel G linha "pessoas na rua"; lado par em x -300, -196, -120, +110, +163, +234, +290 |
| 27/12/2026 | **v24**: tecla R (atlas de retratos na tela, com contagem de células vazias), restauração completa do estado do renderizador em volta da montagem dos retratos, teste `tools/testes/tela.mjs` com a janela e o dpr do PC do Victor | o endereço do recado BY (entrar=1, q=ultra, modo=sol, hora=15, x=-150, z=-16, yaw=90, hud=0), esperar 60 s: a imagem deve ocupar a tela toda e a calçada ao longe ter gente; tecla R: 64 células, 0 vazias |
| 27/12/2026 | **v25** (fila BZ, item 1): casarão do nº 1811, loja de departamento em dois andares de vitrine com laje de 1,2 m, arcada em arcos, pregas na torre anexa, corpos do lado ímpar (pavilhão e torre bronze, embasamento com torre bronze, torre clara e torre bege) | `?num=1811`, `?num=1711`, `?num=1479`, `?num=1510` par, `?num=1355`, `?num=1505`, `?num=1775`; teste de janela: 0% preto, 0 de 64 retratos vazios, 148 chamadas, 1,24 mi |
| 27/12/2026 | **v26** (fila BZ, item 2): piloto na moto e motorista nos carros, ônibus e micro-ônibus (`js/motoristas.js`): avatar do elenco sentado por cálculo e congelado numa malha sem esqueleto, desenhado por instância a menos de 70 m, fora do reflexo | seguir uma moto e olhar de frente e de lado; olhar carros e ônibus de frente, pelo para-brisa; teste de janela: 0% preto, 0 de 64 retratos vazios, 166 chamadas, 1,31 mi |
| 27/12/2026 | **v27** (fila BZ, item 3, primeira parte): mudança de faixa com rumo da carroceria e esterço das rodas da frente; quem sai da faixa continua contando como obstáculo nela até cruzar a linha; teste `tools/testes/faixa.mjs` | seguir o trânsito de cima (drone) por um minuto: os carros trocam de faixa sem se atravessar; olhar as rodas da frente durante a troca; 36 mudanças e 0 sobreposições em 90 s simulados |
| 27/12/2026 | **v28** (fila BZ, item 4, no protótipo): `fisica.html` e `js/fisica.js` com o motor Rapier (Apache 2.0, de graça): pessoas com peso e equilíbrio, esbarrão, objetos soltos, carro com suspensão, tecla E com conversar ou insultar (`data/interacao.json`, 32 falas de cada); teste `tools/testes/fis.mjs` | abrir `fisica.html`, apertar T e ler os 8 testes; esbarrar andando e correndo nas três pessoas; F para dirigir; E e depois 1 ou 2 ao lado de alguém |
| 27/12/2026 | **v29** (fila BZ, item 5): totens de esquina com placa, estação de bicicletas, oito ambulantes com vendedor, teto de pessoas de 420 para 900 (`data/pessoas_hora.json`) | `?x=17&z=11&yaw=180` (bicicletas), `?num=1475` ímpar (ambulante ao lado da arcada), cruzamentos em x -52, 127 e 261 (totens); `?modo=vivo&hora=15` e painel G: pessoas na rua; teste de janela: 0% preto, 851 pessoas, 0 de 64 retratos vazios, 170 chamadas, 1,32 mi |
| 27/12/2026 | **v30** (fila BZ, item 6): interior das lojas no shader da fachada (piso, prateleiras laterais, balcão ou gôndola, até três pessoas), interior visível de dia, luz no fundo da arcada (retoque CA d) | `?num=1429` ímpar de dia e de noite, `?num=1737` (manequins e gente), `?num=1479` (arcada); comparar o tempo de GPU com a v29 no mesmo ponto; teste de janela: 0% preto, 0 de 64 retratos vazios, 174 chamadas, 1,32 mi |
| 27/12/2026 | **v31** (fila BZ, item 7, em parte): letreiro de destino por instância com linhas fictícias, vidro fumê nos ônibus e no micro | olhar um ônibus e o micro de frente; conferir de lado se o vidro espelha; teste de janela: 0% preto, 0 de 64 retratos vazios, 176 chamadas, 1,32 mi |
| 27/12/2026 | **v32** (fila BZ, item 9): vozes na rua (`js/vozes.js`) presas a quem fala, com volume e lado pela distância; duplas andando juntas; teste `tools/testes/voz.mjs` | entrar com o Som ligado, parar ao lado de um ambulante (`?num=1475` ímpar) e ouvir o pregão; andar pela calçada e ouvir duplas e gente ao telefone; afastar-se e conferir que o volume cai; desligar o Som e conferir que cala; `window.__vozes.estado` no console |
| 27/12/2026 | **v33** (fila BZ, item 10): luz das vitrines nas pessoas, nas figuras planas e na calçada (`vitrineLight` em `js/shared.js`, brilho por metro de fachada tirado dos lotes), luz dos postes mais forte nos objetos | `?modo=noite&num=1429` ímpar: parar ao lado de uma vitrine e no meio da calçada e comparar a claridade das pessoas; conferir que quem está longe (figura plana) não fica mais escuro nem mais claro que quem está perto |
| 27/12/2026 | **v34** (fila BZ, item 8, em parte): dois SUVs convertidos pela mesma ferramenta dos outros carros, com as áreas dos emblemas apagadas; `carros.html` e `data/carros_avaliados.json` | abrir `carros.html`; no jogo, procurar os dois SUVs e olhar a frente e a traseira de perto (não pode haver emblema nem nome); conferir o motorista no banco |
As versões anteriores, na ordem: v3 primeira publicação; v4 marcas e Ao vivo; v5 fase 1; v6 etapa 2.1; v7 etapa 2.0.

---

## 10. Trânsito medido: o que existe de graça

Levantamento de 27/12/2026, pelas páginas de preço dos próprios serviços. Nada foi contratado.

| Serviço | Plano gratuito | O que o Victor precisaria criar | Serve? |
|---|---|---|---|
| TomTom Traffic Flow | A página de preços fala em 2.500 requisições por dia sem mapa, de graça e sem cartão de crédito; uma página mais nova de preços fala em cotas mensais por API (20 mil por mês para dados de fluxo por trecho). Conferir qual vale na hora de criar a conta. | Conta de desenvolvedor e uma chave | Sim: uma leitura a cada 10 minutos são 144 por dia, dentro das duas cotas |
| HERE Traffic | 5.000 transações de trânsito por mês de graça; desde 2025 a conta de entrada exige cadastrar forma de pagamento | Conta com cartão cadastrado | Em volume, sim (uma leitura a cada 10 minutos dá cerca de 4.300 por mês); descartado por exigir cartão, que foge da regra de custo zero sem risco |
| Waze | Não tem API pública | | Não |

Forma segura, se o Victor criar a chave do TomTom: guardar em Secrets do repositório; um
workflow agendado lê o fluxo da avenida e publica um `transito.json` pequeno; a página lê
só esse arquivo. A chave nunca aparece no site. Sem a chave, o movimento é estimado por
perfil de dia e hora, e a tela diz "estimado".


### Publicação (e), primeira parte: carros reais no lugar dos blocos (27/12/2026)

- Entraram 5 modelos CC BY (Uno, Civic hatch dos anos 90, HB20, Voyage antigo, Logan), sem emblema nem placa, com duas versões por distância e 3 chamadas de desenho por modelo.
- Pintura com verniz, flocos no metálico e casca de laranja; vidro que deixa ver o interior; faróis e lanternas acesos, freio mais forte.
- Não cumpre o padrão do recado AK: sem textura em pneu e interior, sem placa, sem limpador, sem sujeira, rodas não giram, 5 modelos em vez de 10.
- Obstáculo medido: os arquivos da biblioteca já vêm reduzidos e a lataria aparece ondulada de perto (HB20, Logan); dos cerca de 20 arquivos abertos, 2 têm sinal claro de origem em outro jogo (Gol com peças de BeamNG, Palio com estrutura de mod de GTA) e 4 são duvidosos (Fox, Ka, Onix, Polo); ficaram todos de fora. Alternativa: baixar os originais do Sketchfab com `SKETCHFAB_TOKEN`.
- Contador no meu teste: 50 de 73 sem textura fotográfica (antes 48 de 74).


### Publicação (f), primeira parte, e ajustes de (e) (27/12/2026)

- Tronco das árvores: 12 lados, alargamento na base e casca fotografada (Poly Haven, bark_brown_02).
- `?carro=uno|civic|hb20|voyage|logan` com `&parte=pintura|farol|roda|interior` para o trânsito e põe a câmera a 0,5 m. `?modo=` aceita `aovivo` e `dia`; `?hora=14` vale como 14:00; o endereço passa a valer mais que o último modo usado.
- Carros: versão de perto só até 20 m (era 30); 5 carros por faixa (eram 4).
- Closes a 0,5 m feitos por mim reprovam: Uno sem interior e com farol liso, HB20 com porta ondulada e calota deformada. Confirma que os arquivos da biblioteca não servem para perto.


### Publicação (e), correção da pintura (27/12/2026)

- Cada carro tem idade e sujeira sorteadas (Uno, Voyage e Civic tendem a estar mais gastos; valor por modelo marcado como estimado no código).
- Tinta: flocos em dois tamanhos no metálico, micro riscos no verniz, poeira que sobe de baixo, verniz queimado em teto e capô, ferrugem na soleira, farol amarelado; na chuva a lataria escurece, a poeira é lavada em parte e aparecem gotas em cima e filetes nos lados.
- Cores do trânsito pela frota registrada (`data/cores_frota.json`, com a fonte e o que é estimado).
- Teste: `?carro=voyage&parte=geral&estado=limpo` (ou `sujo`, `velho`); partes novas `geral` e `capo`.


### Fila BB, item 1: sombras do sol (27/12/2026)

- Duas cascatas de sombra do sol (110 m e 520 m de lado, 2048 px cada), só com o mundo parado. Os mapas ficam guardados e só são redesenhados quando a câmera anda (5 m e 40 m) ou o sol muda; no quadro comum não há passada extra.
- Recebem a sombra: chão, fachadas, troncos e todo material padrão (pessoas, carros, mobiliário), inclusive o brilho do sol.
- Carros: sombra projetada no asfalto calculada no próprio chão. Pessoas: sombra de contato macia sob os pés, que estica quando estão no sol. Nenhum dos dois entra nos mapas.
- De dia as fachadas ganharam ganho de luz (as cores das paredes tinham sido acertadas para a noite).
- Medição possível aqui (sem placa de vídeo, 1280×720, mesma vista): 11 ms por quadro com a sombra e 12 ms sem, ou seja, dentro do ruído; 2 mapas desenhados ao entrar. GPU e CPU reais ficam para o teste no PC do Victor.
- Fora: folhas não fazem sombra recortada (a sombra da árvore vem do miolo da copa e do tronco); pessoas e carros não projetam sombra em paredes; não há oclusão de ambiente em tela; a instância dos carros por material já existia desde a publicação (e).


## Lista de defeitos

Cada defeito com onde aparece, como reproduzir, gravidade e estado. Os que o testador encontrar entram aqui.

| # | Defeito | Como reproduzir | Gravidade | Estado |
|---|---|---|---|---|
| 1 | Rodas não giram nem esterçam | seguir qualquer carro | média | giram desde a v19; esterçam na mudança de faixa desde a v27 |
| 2 | Veículos sem motorista; moto sem piloto | `?carro=hb20&parte=interior`; qualquer moto | alta | aberto (fila, item 6) |
| 3 | Duas pessoas iguais lado a lado | nº 1499, esperar | média | reduzido na v18: vizinhos de calçada recebem avatares diferentes e são 16 por visita; quem anda em sentidos opostos ainda pode se cruzar igual |
| 4 | Voyage com janela sem vidro; Uno sem interior | `?carro=voyage`, `?carro=uno&parte=interior` | média | aberto |
| 5 | Pessoas mais claras que o ambiente; não recebem luz de vitrine e poste | noite, nº 1499 | alta | aberto (fila, item 5); já recebem a sombra do sol e têm sombra de contato desde a v15 |
| 6 | Dia sem sombra do sol | `?modo=sol&hora=15` | alta | resolvido na v15, a conferir no PC do Victor |
| 7 | Orçamento de triângulos estourado (2,45 mi no teste AV) e CPU de envio dobrada | Ultra, x -20, z 7 | alta | v18: no meu teste a mesma vista deu 200 chamadas e 1,43 mi de triângulos; CPU a conferir no PC do Victor |
| 8 | Moto e ônibus em blocos | qualquer trecho | média | resolvido na v17; falta o articulado |
| 9 | Interior de loja em cor chapada | nº 1499 | média | aberto |
| 10 | Lataria ondulada de perto (HB20, Logan) | `?carro=hb20&parte=pintura` | média | aberto; depende dos originais do Sketchfab |
| 11 | Calota do Uno com buraco no miolo | `?carro=uno&parte=roda` | baixa | aberto |
| 12 | Folhas não projetam sombra recortada; pessoas e carros não fazem sombra em parede | `?modo=sol` | baixa | aberto |
| 13 | Ônibus com cubo de roda verde ou azul (vem do modelo) | qualquer ônibus de perto | baixa | rodas cinza na v19; a grade azul da frente continua |
| 14 | Em janela baixa ou estreita o número da versão ficava por cima do botão Entrar (v16 e v17) | janela de 640×360 | alta | resolvido na v18 (achado pelo teste automático local) |
| 15 | Pessoa longe é figura plana parada na mesma pose; a troca para o avatar com esqueleto acontece a 34 m | olhar ao longo da calçada | baixa | aberto |
| 16 | Rosto e roupa em 1024 px (era 2048 no rosto) para caber 16 avatares na memória | pessoa a 0,5 m | média | aberto; volta com texturas comprimidas (KTX2) |
| 17 | Três avatares (Chef_Female_01, Medical_Female_03, Medical_Male_02) apareciam sem a textura do rosto ou da roupa quando sorteados (v18) | recarregar até um deles entrar | média | resolvido na v19 |
| 18 | Micro-ônibus com a roda dianteira torta, entrando no asfalto (BQ 14) | qualquer micro de perto | média | aberto |
| 19 | Ônibus e micro sem vidro que reflita, sem motorista, sem letreiro de destino e sem número de linha (BQ 15) | qualquer ônibus | média | quase todo na v26 e na v31: motorista ao volante, letreiro de destino com linha fictícia e vidro fumê. Falta o número da linha também na lateral e na traseira, e o vidro ainda deixa ver bem o interior quando olhado de frente |
| 20 | FIESP é uma caixa reta; de dia deveria ser pirâmide inclinada de metal escuro perfurado (BQ 16) | `?ir=fiesp&modo=sol` | alta | telão apagado de dia na v19; a forma entra com os térreos reais (BR) |
| 21 | Todo térreo é uma fileira de lojinhas de 4 m com a mesma placa (BR) | qualquer trecho | alta | em parte na v21: 20 lotes seguem o levantamento. Falta: palmeiras, casarão do nº 1811, pirâmide da FIESP por lote, torre anexa plissada, alturas de loja variadas, os cinco tipos de placa completos (entraram telão e letreiro no topo), nome no letreiro do topo |
| 22 | GRAVE (v18 e v19): os retratos das pessoas de longe só eram montados no modo de teste parado; no jogo de verdade todas as 82 pessoas eram desenhadas com esqueleto, a qualquer distância, e de novo no reflexo. Medido no modo real: v19 359 draw calls e 2,62 mi de triângulos; v20 cerca de 150 e 1,2 mi (BU) | x -20, z 7, Ultra, painel G | grave | corrigido na v20; o teste antes de publicar agora roda também o laço real (`tools/testes/real.mjs`), que era o que faltava |
| 23 | Cada avatar ainda sai em 2 ou 3 chamadas (corpo, cabeça, cabelo) em vez de uma (BU 2) | pessoa a menos de 34 m | média | aberto: precisa juntar as texturas de cada avatar numa só, para os 79 |
| 24 | Nº 1499: toldo verde-claro flutua na frente do letreiro do café e uma placa amarela torta fica pendurada no meio do vão (BU c) | `?num=1499` | média | corrigido na v21: toldo alinhado ao vão e abaixo do letreiro; as placas de bandeira saíram (mostravam marca sorteada, diferente da loja) |
| 25 | Interior das lojas vazio e em cor chapada (BU d) | qualquer loja de perto | média | em parte na v30: piso, prateleiras, balcão e gente dentro. As pessoas de dentro são silhuetas de cor lisa e os produtos são retângulos coloridos; não há objetos em 3D atrás do vidro |
| 26 | Trânsito não muda de faixa, então o esterço das rodas nunca aparece (BU b) | seguir um carro | baixa | em parte na v27: os carros mudam de faixa e as rodas esterçam (o ângulo está dobrado em relação ao real para dar para ver; na velocidade da avenida o real é de 1 a 3 graus). Falta a conversão nas esquinas, que é onde o esterço é grande: o trânsito ainda não entra nem sai das transversais |
| 27 | Primeira carga de 22,7 s na v19, antes 9 s (BU e). No meu teste a primeira imagem sai em 2 s nas duas versões, então não reproduzi a causa | abrir com o cache limpo | média | v20 põe barra de carga com o tempo de cada fase e baixa as pessoas depois do cenário; falta o testador medir de novo |
| 28 | Elenco convertido tem 30 mulheres e 49 homens (BU f) | `pessoas.html` | baixa | aberto: os próximos convertidos serão mulheres até igualar |
| 29 | Troncos das árvores somam 267 mil triângulos por passada (medido), e entram duas vezes por causa do reflexo | painel G | média | aberto: tronco leve para longe e para o reflexo |
| 30 | Envio do desenho alto para o número de chamadas: 13,4 ms à noite com 149 chamadas na v20 (BV 1) | painel G, noite | alta | em parte na v22. Medido no perfil de JavaScript (laço real, máquina de teste lenta): 7,2 ms por quadro, dos quais 2,5 eram three.js recalculando a posição de todos os objetos, inclusive 3.843 ossos, a cada passada; tirado, ficou 3,65 ms. O resto do envio medido no PC do Victor acompanha o tempo da placa de vídeo em todas as medições (13,4 contra 12,6; 8,5 a 10,4 contra 8,4 a 8,9; 25 contra 20,1), o que indica espera pela placa e não conta de processador; a linha "imagem em 30%" do Shift+B confirma ou derruba isso |
| 31 | Resolução interna presa em 69% no Ultra mesmo com 105 fps (BV 2) | Ultra, dia | alta | corrigido na v22: subia só com a aba em foco e a 7% a cada 3,6 s; agora sobe sem foco, até 25% por vez, e não desce por engasgo de carga |
| 32 | Primeira carga de 33 s na v20 (BV 3) | abrir com cache limpo | alta | aberto: não reproduzi (aqui a primeira imagem sai em 2 s). A barra mostra cenário, carros e pessoas em segundos; preciso desses três números e do "carregou em" do rodapé |
| 33 | Calçada quase vazia: uma pessoa em 200 m às 15h (BV 4) | x -150, 15h | alta | corrigido de verdade só na v23. Até 420 pessoas conforme a hora desde a v22, mas elas não apareciam ao longe no PC do Victor (defeito 40). Limites: 16 avatares por visita, então há repetidos; as pessoas ainda se atravessam |
| 34 | Micro-ônibus colado no meio-fio, lateral rente ao poste (BV 5) | seguir o micro-ônibus | média | corrigido na v22: ônibus e micro 32 cm para dentro da faixa (a lateral fica a 50 cm do meio-fio; os modelos têm 2,99 e 2,71 m com os espelhos, a faixa 2,95 m) |
| 35 | O corpo dos prédios é genérico: o registro por lote só mudou o térreo (BW 1) | lado par x -240 a -160, +135 a +175, +205 a +255, -300 a -240 | alta | em parte na v23 (8 lotes do lado par) e na v25 (4 lotes do lado ímpar). Alturas de 4 torres são estimadas (o mapa só traz a base); material da torre do nº 1717 a conferir; faltam a torre creme sobre colunata e o trecho de lojas do lado ímpar entre x -174 e -114, que segue com os prédios do mapa |
| 36 | Casarão do nº 1811 é um prédio escuro comum (BW 2) | `?num=1811` | alta | corrigido na v25; medidas estimadas pelo contorno do mapa, falta o testador conferir contra a casa real |
| 37 | Loja de departamento sem o segundo andar de vidro e com marquise fina (BW 3); arcada com vãos retos em vez de arcos (BW 4) | `?num=1711`, `?num=1479` | média | corrigido na v25 |
| 38 | Faltam palmeiras-imperiais, totens pretos de semáforo e placa, estação de bicicletas e ambulantes de guarda-sol (BW 6 e 7) | lado par x +270 a +300 | média | aberto |
| 39 | Pessoas atravessam umas às outras na calçada (achado meu na v22, aparece mais com a calçada cheia) | qualquer calçada no pico | média | aberto: entra com o esbarrão do recado BS |
| 40 | GRAVE (v18 a v22): os retratos planos das pessoas de longe eram montados com a área multiplicada pela proporção de pontos da tela. Com ela em 1 (todos os meus testes) saía certo; no monitor do Victor ela é 0,65 e 39 das 64 células do atlas ficavam vazias (medido): quem estava a mais de 34 m sumia. Era a causa da calçada vazia do BV e do BX | janela grande (3440×1440), olhar a calçada ao longe | grave | corrigido na v23: 0 células vazias com proporção 0,65, 1 e 1,8 (medido). O teste antes de publicar agora confere o atlas nas três (`tools/testes/atlas.mjs`) |
| 41 | A página podia rodar com arquivos de versões misturadas por até 10 minutos depois de uma publicação (o painel sem a linha nova na v22 indica isso) | abrir logo depois de publicar | média | corrigido na v23: todo endereço de módulo leva o número da versão |
| 42 | Laje clara atravessando a frente do telão de LED (BX 2) | `?num=1415` | média | corrigido na v23: era a marquise do prédio; o telão subiu para ficar todo acima dela |
| 43 | Carga dos avatares travava a imagem (BX 3) | entrar e observar os primeiros 40 s | média | em parte na v23: retratos montados um avatar por vez e medição de passo em lotes; a compilação do material dos avatares na primeira vez que alguém chega perto ainda pode dar um engasgo |
| 44 | GRAVE (v18 a v22): depois de montar os retratos, a área de desenho da tela ficava do tamanho de um retrato (128×256): tela preta com o jogo espremido no canto inferior direito, até a janela ou a resolução mudar (BY 1). Reproduzido no teste com janela 1171×741 e dpr 1,8: área de desenho [896, 0, 128, 256], 96% da tela preta | endereço do recado BY, esperar os retratos | grave | corrigido na v23 (os retratos não mexem mais na área de desenho da tela) e reforçado na v24 (guarda e devolve alvo, área, recorte, cor e limpeza, com try e finally). No mesmo teste: área [0, 0, 1171, 741], 0% preto |
| 45 | Retoques pedidos no recado CA: (a) casarão: pórtico de colunas mais visível, janelas com moldura em vez de retângulos pretos lisos, palmeiras e canteiros no jardim; (b) torre anexa: metal cinza-escuro em vez de preto, térreo envidraçado e iluminado com a entrada do museu; (c) marquise da loja de departamento ainda parece fina; (d) lojas iluminadas no fundo dos arcos | `?num=1811`, `?num=1510`, `?num=1711`, `?num=1479` | média | aberto, sem pressa; o item (d), luz no fundo da arcada, entrou na v30 |
| 46 | Motoristas e piloto (v26): não fazem gestos (recado AW), não viram a cabeça nem acompanham o mergulho da freada; não há passageiros; só três pessoas diferentes dirigem por visita; a roupa do piloto é a do avatar (sem jaqueta nem luva); a posição do banco é uma estimativa por tipo de veículo, não medida modelo a modelo (conferidos: Uno, Civic, moto, ônibus e micro) | olhar veículos de perto | média | aberto |
| 47 | EM PARTE NA v39: o boneco articulado de 15 peças existe no laboratório (motor Jolt), ainda sem músculos e fora da avenida. Texto antigo: Laboratório de física (v28): a pessoa é um corpo só (uma cápsula que se equilibra), não um boneco articulado com braços e pernas; no esbarrão andando a inclinação é de só 2 graus; correndo a 3,6 m/s a pessoa não cai (11 graus); os bonecos são formas simples; o carro é uma caixa; nada disso está na avenida ainda | `fisica.html` | média | aberto: próximos passos são o boneco articulado, depois levar esbarrão e tecla E para o jogo com os avatares de verdade |
| 48 | Calçada viva (v29): a mercadoria dos ambulantes é um padrão de quadradinhos coloridos, não objetos reconhecíveis; o vendedor fica parado, sem gesto; as barracas ficam montadas também de madrugada e na chuva; os totens não têm o foco do semáforo embutido; com 900 pessoas e só 16 avatares por visita há muito rosto repetido, e elas ainda se atravessam | `?num=1475`, qualquer calçada no pico | média | aberto |
| 49 | Ônibus articulado não entrou (BT, BZ 7). TRAVADO. O único modelo auditado é o "Cee Urbano C7 Volvo B340M" (CC BY 4.0, em `assets/veiculos/bruto`): os nomes das peças seguem o formato de um simulador de ônibus, então falta confirmar que a malha é do autor e não tirada do jogo (regra: nada extraído de jogo); tem só 11 mil triângulos, sem interior, o que não aguenta ser visto de perto; a pintura vem numa textura única com o padrão de uma empresa do Rio, que teria de ser refeita; e o trânsito precisa aprender a dobrar o carro de trás | — | média | travado: precisa de outro modelo ou da confirmação da origem |
| 50 | Roda dianteira do micro-ônibus torta (BQ): nas fotos de lado da v31 as rodas estão retas e girando; não reproduzi | seguir o micro-ônibus de lado | baixa | preciso que o testador confira de novo |
| 51 | REPROVADO PELO VICTOR (recado CC): as vozes soltas foram desligadas na v35 e o sistema vai ser refeito pelas regras do CC. Texto antigo: Vozes na rua (v32): só conferi que os arquivos tocam sem erro, não o som em si (volume, lado, se a voz combina com a pessoa); as 12 conversas longas tocam como um arquivo só, do ponto entre as duas pessoas, e a boca de ninguém se mexe; ainda não tocam as falas de esbarrão, pedido, entregador e turista; faltam as 28 conversas e as falas curtas que ainda não foram escritas nem gravadas | entrar com o Som ligado | média | aberto: precisa do ouvido do Victor |
| 52 | Luz das vitrines (v33): é uma conta pela distância até a linha das fachadas (23 m do eixo), não a luz de cada vitrine de verdade: não faz sombra, atravessa objetos, e onde o prédio recua a luz não recua junto; a cor é a mesma para toda loja | noite, ao lado de qualquer loja | baixa | aberto |
| 53 | Carros (v34): são 10 modelos, longe da meta de 30. A biblioteca de modelos avaliada até aqui não tem mais nenhum que passe direto (lista e motivos em `carros.html`); os próximos precisam vir de busca nova no Sketchfab, com auditoria. No SUV menor a tampa traseira parece amassada (sombreamento da malha) e no maior sobrou uma peça escura no lugar do emblema traseiro. Os modelos somam 27 MB, o que pesa na primeira carga | `carros.html`; olhar os SUVs de perto | média | aberto |
| 54 | Calçada (v35): ainda há gente que se atravessa. No teste de 90 s com 855 pessoas (15h de domingo), contando só até 60 m da câmera, sobraram 197 pares diferentes que ficaram um dentro do outro por algum instante (eram 1.967 na v34). Os casos que restam: encontro de frente em passagem estreita, quem anda atrás numa dupla (segue o da frente sem desviar por conta própria) e fila apertada ao contornar a entrada do metrô. Além de 75 m da câmera ninguém desvia (são figuras planas). A pessoa parada atrás de alguém usa a pose de espera, mas quem só segura o passo continua com a caminhada no ritmo normal (o pé desliza um pouco). O ambulante do nº 1793 fica encostado dentro da caixa de colisão do prédio | qualquer calçada no pico; `tools/testes/fala.mjs` | média | em parte na v35 |
| 55 | Tecla E (v35): a boca de quem responde não se mexe e não há gesto; não há empurrão de volta no insulto (depende do boneco articulado); cada pessoa responde uma vez só por visita, porque cada fala foi gravada numa voz só de homem e numa de mulher (a mesma pessoa falando duas frases sairia com duas vozes); as 128 gravações foram feitas com duas vozes por frase antes de chegar o recado CE, que pede uma voz só por frase; a dica "E falar" aparece quase o tempo todo em calçada cheia | chegar a 2 m de alguém, olhar para a pessoa, E | média | aberto |
| 56 | GRAVE (teste do Victor na v34, CB a): nos primeiros 45 s depois de entrar o jogo trava enquanto monta os retratos das pessoas: 4,5 fps, quadros de 340 ms, pior de 1 s | entrar e observar os primeiros 45 s | grave | CORRIGIDO NA v37 pelo caminho do retrato pronto no repositório (falta o Victor medir na placa dele). Histórico: Caminhos: um retrato por quadro com orçamento de 4 ms, ou o atlas pronto no repositório, só baixado. MEDIÇÃO DE 27/12 (teste novo `entrada.mjs`, laço real desde a entrada, rede limitada a 8 Mbit/s): não reproduzi a queda na máquina de teste (8 a 10 quadros por segundo em todas as fases, porque lá quem limita é o desenho por software). O que medi: cada visita baixa 14,1 MB de pessoas (16 avatares) mais 2,1 MB de animações, depois de 27 MB de veículos; a 8 Mbit/s a barra marcou carros em 35 s, cenário em 47 s e pessoas em 66 s. Ou seja, os 45 s do Victor batem com o tempo de DOWNLOAD, e o que trava nesse intervalo, numa placa de verdade, deve ser o que roda a cada arquivo que chega (leitura dos modelos, subida de textura, compilação de material), que a minha máquina não mede. Plano da v37: retrato pronto por avatar no repositório (as figuras planas aparecem assim que a lista chega, sem desenhar nada na entrada), avatares com esqueleto entrando depois, com material compilado sem bloquear e uma textura por quadro |
| 57 | Piloto da moto com a roupa do avatar sorteado (saiu de saia e bota): precisa de calça, jaqueta e tênis ou bota baixa (CB b) | seguir uma moto | média | aberto |
| 58 | Interiores iguais: café e sorveteria com as mesmas prateleiras coloridas; cada categoria precisa do seu (café com balcão e mesas, sorveteria com freezer de vitrine, farmácia com gôndolas, banco com guichês) (CB c) | olhar as lojas de perto | média | aberto |
| 59 | CPU: o teste do Victor na v34 deu 9,2 ms (8,1 de envio do desenho), acima do orçamento de 8 ms. A v35 soma perto de 0,35 ms ao passo da vida na minha máquina de teste (0,78 para 1,13 ms com 855 pessoas), por causa do desvio entre pessoas | painel G no nº 1499 | média | aberto: medir no PC dele |
| 60 | Roupas (v36): a biblioteca tem só 69 avatares que podem andar na avenida (27 mulheres e 42 homens); só 2 de esporte e 2 de sair à noite. O uniforme ainda não sabe ONDE aparecer (jaleco perto de clínica, cozinheiro na porta de restaurante, capacete perto de obra): por enquanto ele só fica raro e restrito a dia e hora; o lugar depende do cérebro do pedestre (CG). A roupa não muda quando o tempo vira no meio da visita: as 16 pessoas são sorteadas uma vez, na entrada, e no modo Ao vivo a temperatura real pode ainda não ter chegado nessa hora (aí vale 23 °C). Quatro uniformes com texto em inglês ("SECURITY", "PARAMEDIC") ficaram guardados até a textura ser refeita | `pessoas.html`; `tools/testes/roupa.mjs` | baixa | aberto |
| 61 | Esqueleto físico (v39): sem músculos, o boneco desaba pelos joelhos assim que é solto (não fica de pé nem anda); os limites das juntas são cones simétricos em torno de um eixo, aproximação da anatomia (o ombro e o quadril reais não são simétricos); mão e pé são uma peça só (sem dedos); a pele acompanha os ossos, mas ombro e quadril podem dobrar a malha de jeito estranho em poses extremas; as peças do tronco são caixas, então deitado o corpo fica uns centímetros acima do chão; numa pilha de 20 uma junta chega a passar 13 graus do limite, esmagada pelo peso; custo na máquina de teste: 0,5 ms por passo com 1 boneco caindo, 3,0 com 6 e 12,7 com 20 (120 passos por segundo, 2 subpassos), ou seja, 20 bonecos caindo ao mesmo tempo não cabem em tempo real nela | `fisica.html` | média | aberto: próximas etapas da física |
| 62 | Dirigir (v40): pessoas não reagem ao carro e são atravessadas; os outros carros são parede que anda (não são empurrados, não amassam, o motorista não reage); só carro de passeio; entrar e sair sem animação nem porta, e quem dirigia some; carro largado na faixa trava a fila atrás; câmera de trás atravessa prédio; no banco não se vê o corpo; fichas dos carros estimadas, sem fonte; 0 a 100 dos carros 1.0 em 19 s (esperava perto de 15, de memória, a conferir); sem som de pneu e batida; molhado não muda a aderência; moto, ônibus e micro sem ficha (o ônibus patina sem sair do lugar no protótipo) | `?teste=dirigir` | alta | aberto: os dois primeiros são a v41 |
| 63 | A pé, andando para a frente, o jogador atravessa a vitrine e entra na loja de interior chapado (DE 3); queda momentânea para 6 quadros por segundo nesse instante | andar contra uma vitrine | média | aberto: falta caixa de colisão na linha da vitrine; entra com os interiores |
| 64 | Rodas do Voyage tortas no arquivo de origem (inclinadas, dianteira fora do eixo) e câmera de `parte=roda` dentro do capô (DF 1) | `?carro=voyage` | alta | aberto: trocar as rodas de todos os modelos por rodas alinhadas ao eixo (as do CT), com teste de giro |
| 65 | Colisão (v41): amassado é só um ponto por carro, empurrado para dentro, sem peça solta, sem vidro quebrado; moto não vira corpo com peso (continua parede); pessoa atingida cai por rotação simples, sem boneco físico, e de longe vira figura achatada; quem cai acima de 32 km/h fica no chão até o fim da visita; ninguém socorre nem chama ajuda; o motorista atingido só freia, buzina e pisca as lanternas (sem sair do carro, sem gesto, sem fala); carro batido que ficou atravessado não volta e não é guinchado; no máximo 8 carros com peso ao mesmo tempo | `?teste=dirigir`, bater | alta | aberto: boneco físico na v43; o resto com a deformação (AF) e o cérebro do motorista (CM) |
| 66 | Na chuva o asfalto inteiro vira espelho e o carro parece afundado no reflexo (DE 2) | Ao vivo com chuva, ou Noite de chuva | média | aberto: item 5 do recado CT (poça só onde afunda) |
| 67 | Pessoas pensando (v42): a intenção ainda não muda o CAMINHO de ninguém (quem vai para o metrô não entra no metrô, quem volta para casa não some numa esquina); ninguém sobe no ônibus (o ônibus não para no ponto) nem senta em banco; na chuva ninguém se abriga nem abre guarda-chuva, só aperta o passo; quem compra para a até 3 m do ambulante, sem fila, sem gesto e sem sacola; conhecidos param no meio do fluxo, sem gesto nem fala; não há memória nem agenda do dia; motoristas não têm cérebro; os rótulos da tecla I se sobrepõem quando há muita gente; pessoa parada colada na câmera aparece como figura plana borrada (só 8 têm esqueleto) | `?entrar=1&hora=12`, tecla I | média | aberto: é a primeira camada; o resto vem com CG, CM, CO e CP |
| 68 | Boneco físico na avenida (v43): no instante da pancada a pessoa salta da pose em que andava para a pose de descanso do esqueleto (braços um pouco abertos) antes de cair; o boneco tem o tamanho padrão (homem ou mulher), não a altura exata da pessoa; quando ele para e a pancada foi fraca, a pessoa passa para a pose deitada simples (outro salto) e levanta por rotação, não por animação de levantar; sem músculos de verdade (só tônus de 18% puxando para a pose de descanso), sem equilíbrio, sem proteger a cabeça; esbarrão a pé e soco ainda não geram boneco; o jogador não cai; só vira boneco quem é atingido por carro com peso; limites das juntas e formas continuam os do laboratório (defeito 61) | `?teste=atropelo` | alta | aberto: músculos e ficar em pé (CZ) no laboratório, depois levantar por animação |
| 69 | GRAVE (v43): o jogo congelava depois de atropelar pedestres. Causa: a tabela que diz quais peças do boneco não colidem entre si é um objeto com contagem de referências do motor de física; criada pelo jogo, ela não tinha referência própria, então era apagada quando as 15 peças do PRIMEIRO boneco removido saíam; o boneco seguinte usava a tabela apagada e o passo da física chamava uma função nula. Não apareceu nos meus testes da v43 porque o `?teste=atropelo` faz um boneco só e, no teste da calçada, as pancadas eram fortes e os bonecos ficavam no chão sem ser removidos | `?teste=dirigir`, atropelar devagar duas pessoas, uma depois da outra | grave | corrigido na v44: referência própria nos dois mundos (jogo e laboratório); erro dentro do passo da física agora desliga a física e avisa na tela, sem congelar; teste novo `atr2.mjs` e reprodução `filtro.mjs` |
