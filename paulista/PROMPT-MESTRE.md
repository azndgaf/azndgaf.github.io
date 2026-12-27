# Prompt mestre do projeto Paulista

Documento único de direção do projeto, pedido pelo Victor, no nível de um game design
document: visão, regras, mapa, mundo, pessoas, veículos, física, ações, sistemas, arte,
orçamento, critérios de aceite, fontes de recursos e ordem das fases.
O andamento de cada item fica em [ROTEIRO.md](ROTEIRO.md); a parte técnica, em
[ARQUITETURA.md](ARQUITETURA.md); origem e licença de tudo, em [CREDITOS.md](CREDITOS.md).

Endereço publicado: https://azndgaf.github.io/paulista/

---

## 1. Visão

Um jogo de mundo aberto em São Paulo, no navegador, no espírito dos grandes sandboxes
urbanos: cidade viva e fiel à real, em que o jogador anda, entra em prédios, dirige, pega
metrô e interage com tudo. Começa pelo trecho do MASP e cresce avenida por avenida, bairro
por bairro. Quem conhece a Paulista tem de reconhecer cada esquina.

## 2. Regras do projeto

1. **Passo a passo.** Uma etapa pequena por vez, publicada e conferida antes da próxima.
2. **Tudo anotado.** Todo pedido entra no ROTEIRO.md, com estado feito, em andamento ou pendente.
3. **Custo zero.** Nada pago: hospedagem, ferramentas, dados e assets gratuitos.
4. **Licenças limpas.** Só CC0, MIT ou CC BY, conferidas arquivo por arquivo, registradas em CREDITOS.md e numa tela de créditos dentro do jogo.
5. **Marcas.** Comércio e bancos com marca fictícia original na posição real. Museu, parque, metrô e órgãos públicos com o nome real.
6. **Referências reais** (vídeos de caminhada, Street View, fotos) servem para observar e medir: tamanho de prédio e de loja, ordem das vitrines, cores e materiais. Não entram como textura no jogo, porque as imagens têm dono.
7. **Franqueza.** A cada etapa: o que entrou, o fps medido e o que ficou de fora.
8. **Qualidade de perto é requisito.** Hiper-realismo de perto vale para pessoas, carros, vitrines e chão. Quando uma abordagem não entregar qualidade de perto, troca-se de abordagem e se diz o que foi tentado. Limite técnico só é reportado com a medição que o comprova.
9. **Primeiro o que já existe pronto.** Usar tudo o que houver pré-modelado e hiper-realista com licença livre: árvores, texturas, objetos de rua, pessoas e física. Modelagem por código fica só para o que não existir pronto e para os hero assets da avenida.
10. **Protótipo isolado antes de integrar** nos sistemas grandes (física de veículo, ragdoll ativo), com endereço próprio para teste.
11. **Quem testa.** O Victor não testa; quem testa é o Claude no Chrome, no computador dele (Ryzen 5 5600X, 32 GB, RTX 2060 6 GB, ultrawide de 34 polegadas).

## 3. Mapa

- **Trecho atual**: 340 m para cada lado do MASP.
- **Alvo**: a avenida inteira entre as três estações, do nº 620 ao nº 2100 (x de -958 a +522 no sistema da cena, cerca de 1,5 km), com todos os comércios nas posições reais, do mercado oriental do nº 726 à lanchonete do nº 2028.
- Prédios, ruas e pontos desse retângulo vêm do OpenStreetMap por um workflow do GitHub Actions, que é o gerador de trecho da seção 15. A extensão entra na fase 9, junto com o metrô; o gerador nasce preparado para ela.
- Onde OpenStreetMap e Google Maps divergirem, vale o mais recente, e a divergência fica anotada no ROTEIRO.

Âncoras conferidas no Google Maps em 27/12/2026 (número: tipo; o nome real serve só de referência de porte, o letreiro é sempre fictício):

| Nº | O que é | Nº | O que é |
|---|---|---|---|
| 620 | ótica | 1499 | bar e café |
| 726 | mercado de conveniência com produtos orientais | 1510 | restaurante brasileiro |
| 854 | galeria comercial com ótica | 1578 | museu com café (MASP) |
| 900 | cinema de rua | 1682 | fórum federal com agência |
| 1079 | brunch e café | 1754 | farmácia |
| 1111 | cafeteria | 1811 | lanchonete-conceito em casarão, 24 h |
| 1159 | restaurante por quilo e restaurante europeu | 1941 | galeria popular (roupas, celulares, lentes, milk-shake) |
| 1227 | farmácia | 2001 | galeria de escritórios |
| 1230 | shopping grande com torre | 2026 | agência bancária |
| 1274 | restaurante japonês | 2028 | lanchonete de hambúrguer |
| 1313 | centro cultural FIESP | 2064 | galeria com mercado express |
| 1483 | hamburgueria | 2073 | mercado express e farmácia |
| 1496 | agência bancária | | |

## 4. Mundo

- **Fidelidade.** Prédios pelas plantas do OpenStreetMap; cada negócio no endereço real (a numeração da avenida é métrica: `x = número - 1578`; pares do lado do MASP, ímpares do lado do Trianon e da FIESP).
- **Vitrines** com interior montado de verdade e visível da calçada: balcão, gôndolas, mesas, manequins, caixas, cardápio luminoso, gente dentro. Largura de fachada e pé-direito tirados das referências.
- **Pichação e grafite** nos lugares e na densidade em que existem na avenida: pixo paulistano (letras retas, altas e angulosas, no alto das fachadas e nas portas de aço) e grafite de rua. Sempre arte e assinaturas originais, sem copiar assinatura ou mural de artista real.
- **Mobiliário de rua completo**: bancas, pontos de ônibus, entradas do metrô, floreiras, lixeiras, placas, bicicletários, gradis, postes.
- **Letreiros** com alturas, formatos e técnicas variados como na rua: caixa luminosa, letra-caixa, neon, lona, adesivo na vitrine, totem. Nada de placas alinhadas na mesma altura.

### Referências observadas na Paulista real (para corrigir a cena)

- **MASP**: caixa de vidro com montantes escuros verticais e laje de concreto aparente. O vermelho fica só nos quatro pilares e nas duas vigas do topo. Sob o vão, o piso tem grandes desenhos curvos claros.
- **Canteiro central**: ciclovia vermelha com linha amarela no meio e bordas brancas, gradis baixos perto das travessias, postes altos de vários braços (a marca da avenida).
- **Luz à noite**: LED branco frio e forte; céu escuro com brilho urbano discreto, não alaranjado forte.
- **Calçadas** muito largas, piso cinza-escuro que espelha as cores dos letreiros quando molha; floreiras grandes de concreto com palmeiras; bancas; ambulantes com guarda-sol amarelo; placas azuis de rua; faixas de pedestre largas.
- **Material da calçada** (fontes da Prefeitura): desde a reforma iniciada em 2007 o passeio é de concreto moldado no local, com juntas de dilatação em latão, piso tátil e cerca de 200 rampas pré-fabricadas nas travessias, em uns 50 mil m². O material certo é placa grande de concreto cinza com filete de latão, não ladrilho.
- **Mobiliário**: canteiros de árvore protegidos por grades de contenção, lixeiras e porta-bitucas; há proposta de bulevar com vasos grandes e árvores de copa de uns 4 m, porque o subsolo é ocupado por cabos, tubulações e metrô.
- **Parques**: o Trianon tem árvores centenárias e esculturas ao ar livre; o Parque Mário Covas, também na avenida, tem cerca de 5 mil m².
- **Sinalização**: placas de veículo genéricas no formato Mercosul, sinalização viária no padrão brasileiro, semáforos com contador, placas azuis de nome de rua.
- **Prédios**: pele de vidro verde ou azulada, concreto em faixas, pedra bege, alguns casarões com jardim e grade; torres de antena treliçadas no topo de vários.
- **Nº 1811**: a lanchonete grande fica num casarão baixo e colorido, recuado, com jardim e grade na esquina.
- **Trânsito**: ônibus urbanos grandes, alguns articulados; muitas motos de entrega. Aos domingos a avenida fecha para carros.
- **Ônibus**: a cidade é dividida em nove áreas, cada uma com uma cor na pintura; a área central usa cinza. A frota tem veículos de 12 a 13,2 m com dois eixos, de 15 m com três eixos e articulados de 21 m. Usar essa lógica de cores e esses tamanhos numa pintura fictícia, sem logotipo oficial.
- **Metrô Trianon-MASP**: concreto aparente, colunas redondas grossas, vigas à mostra, sinalização em faixa verde com letras brancas, piso tátil amarelo.

## 5. Pessoas

- Elenco diverso em idade, tom de pele, tipo físico, cabelo e estilo, com cara de São Paulo: gente de escritório, estudantes, entregadores, ambulantes, turistas, corredores, ciclistas; alguns passeando com cachorro na guia. **Nenhum rosto de pessoa real.**
- **Rosto e pele de perto**: malha de rosto densa no LOD próximo, normal map, pele com aproximação de subsurface scattering, olhos com reflexo especular, cílios, cabelo em hair cards com alpha, pele e roupa molhadas na chuva.
- **Figurino**: variação por troca de texturas e cores; guarda-chuvas de vários modelos, capas de chuva, mochilas, sacolas, celular na mão. Sem chuva, ninguém de braço erguido segurando cabo de guarda-chuva.
- **Animação**: caminhada natural em vários ritmos sem deslizar os pés, parado, esperar no semáforo, olhar o celular, conversar, correr da chuva, com mistura suave.
- **Prioridade do Victor**: textura de pele e de roupa, jeito de andar e figurino, tudo muito real e natural.
- **Meta de perto**: pele com poros e brilho de chuva, roupa com caimento e trama, cabelo com volume. **No andar**: peso no quadril, balanço de braço e passada diferentes por pessoa, pé firme no chão, transição suave entre parar, andar e virar, olhar que acompanha o caminho.
- **Pipeline**, na ordem de teste:
  1. **Ara 3D Gen** (`olatunde85/3d-gen`, pacote npm `ara3d`, MIT): gerador sobre a base CC0 do MakeHuman, com mais de 900 morph targets, 20 peles, três níveis de detalhe, roupas, 261 animações e exportação em GLB por linha de comando (`npx ara3d export --random 1-50 --formats glb`). Opção mais promissora; testar primeiro.
  2. Blender em modo headless no GitHub Actions com MPFB2/MakeHuman (código GPLv3; assets centrais e peles em CC0; alguns pacotes extras em CC BY) ou com a base CC0 do Vitruvian Project (texturas 4K e 8K).
  3. `tim3692468-pixel/humans` e `kblood/CharacterCreator` como alternativas (ler a licença do código do segundo, que mudou em outubro de 2026).
  4. Microsoft Rocketbox (MIT) para LOD médio e distante.
- **Movimento**: animações do gerador, do Rocketbox e do Quaternius por retarget; CMU Motion Capture Database (livre inclusive para uso comercial; cópias em `Shriinivas/cmubvh`, `sfd158/cmu-mocap`, `keijiro/CMUMocap`) para dezenas de caminhadas de pessoas diferentes.
- **Proibido**: gerador que parta de foto de pessoa real; acervos de escaneamento de pessoas reais; acervos de uso não comercial.
- Licença de cada peça de roupa e de cabelo conferida uma a uma.
- **Entrega de cada etapa**: closes de rosto e um trecho de caminhada de pelo menos seis pessoas diferentes.
- **Desempenho**: LODs e impostores à distância para manter a multidão.

## 6. Veículos

- Frota da biblioteca `pedrosoandre/carros` (réplicas liberadas pelo Victor, ciente do aviso de marcas), priorizando o que roda em São Paulo: compactos, sedãs e SUVs populares, táxis brancos, utilitários, picapes, vans, caminhão pequeno; ônibus urbanos (alguns articulados) e muitas motos de entrega.
- Só modelos em CC BY (evitar CC BY-SA); **emblemas e nomes de marca retirados** dos modelos e das placas; placas genéricas; crédito de cada autor em CREDITOS.md e na tela de créditos.
- **Viaturas de polícia** com pintura e identificação fictícias, sem brasão oficial.
- **Materiais**: pintura com clearcoat e flake sutil, vidro com transmissão e gotas, borracha, cromados, plástico fosco, sujeira e respingos na parte baixa; interior visível pelo vidro.
- **Luz e movimento**: faróis e lanternas com lente, luz projetada no asfalto molhado, seta piscando, luz de freio, rodas girando e esterçando, balanço de suspensão, limpador, spray de água atrás das rodas.
- LODs e limite de modelos distintos carregados por vez; cores realistas de frota (muito branco, prata, preto e cinza).
- **Na chuva**: spray atrás de cada roda proporcional à velocidade, leque de água ao cruzar poça, rastro que seca aos poucos no asfalto, respingo nos pedestres, gotas que escorrem no para-brisa conforme a velocidade, limpador que varre de verdade, faróis com halo na névoa.
- Ônibus: `mvb78/3dcity-assets` (CC BY 4.0) e o ônibus CC0 do mint.gg. **Lacuna**: moto realista em fonte livre confiável ainda não encontrada.

## 7. Colisão e física

### Colisão em tudo
- **Jogador**: cápsula de 0,35 m de raio e 1,75 m de altura; sobe degrau de até 0,30 m; desliza em rampa acima de 45 graus; pulo de 1 m; agachado com 1,10 m.
- **Mundo estático**: colisores gerados das plantas dos prédios, mais meio-fio, canteiro, floreiras, gradis, postes, bancas, pontos de ônibus, troncos, grades do parque e muretas. Nada visível pode ser atravessado e nada invisível pode barrar.
- **Portas**: colisor móvel que abre com a interação, com gatilho de entrada e saída para carregar o interior.
- **Pedestres**: cápsulas que desviam do jogador e entre si, com empurrão leve.
- **Veículos**: caixa orientada ou casco convexo; colidem com mundo, entre si, com pedestres e com o jogador, com perda de velocidade, giro e som.
- **Câmeras**: a de terceira pessoa recua por raycast para não entrar em parede; o drone colide com prédios e árvores.
- **Estrutura**: BVH para o estático, grade espacial para os móveis, camadas de colisão (jogador, pedestre, veículo, mundo, gatilho).
- **Aceite**: percorrer o trecho a pé, de carro e de drone sem atravessar nada, sem ficar preso e sem cair do mapa.
- A colisão completa entra junto com interiores e portas (fase 7); o que for criado antes já nasce com colisor.

### Física de verdade
- **Motor**: corpos rígidos em WebAssembly de licença livre, passo fixo com interpolação. Um motor só para tudo; candidatos: **Jolt** (`jrouwe/JoltPhysics.js`, MIT, npm `jolt-physics`; tem demos de Wheeled Vehicle e Motorcycle Controller e de ragdoll com motores, e o three.js traz um addon) e **Rapier** (`@dimforge/rapier3d`, com `DynamicRayCastVehicleController`). Conferir licença e versão antes de adotar.
- **Veículos**: chassi rígido com quatro rodas por raycast, suspensão com mola e amortecedor, transferência de peso em freada e curva, modelo de pneu com curva de aderência, tração e freio por roda, direção com retorno. No molhado a aderência cai, a frenagem alonga e há aquaplanagem em poça funda. Batida com deformação visual simples, vidro trincado, peças soltas e som conforme a energia.
- **Personagens, ragdoll ativo**: esqueleto físico de juntas limitadas e motores que perseguem a pose da animação; equilíbrio com passo de recuperação ao ser empurrado, tropeço em meio-fio, braços que se protegem na queda, mão que busca apoio; reação a impacto proporcional à força e ao ponto atingido; levantar a partir da pose em que caiu; mistura contínua entre animação e física; pés plantados com IK em degraus e rampas; cabeça e olhar que seguem o que chama atenção; tecido e cabelo com simulação leve. Limitado aos personagens perto do jogador, para caber no orçamento.
- **Apoios de código aberto**: `three-mesh-bvh` (MIT) e `hh-hang/three-player-controller` (MIT) para colisão e controlador do jogador; `rapierjs-ragdoll`; `ashleve/ActiveRagdoll` e `V-Sekai/godot-active-ragdoll-physics-animations` (MIT) como referência de algoritmo; `Aditya02git/Leg-IK_In_ThreeJS_With_Rapier` para IK de pernas.
- **Protótipos isolados antes de integrar**, com endereço para teste: um carro num pátio molhado; um personagem sendo empurrado.
- **Onde entra**: física de veículos na fase 8; ragdoll ativo logo depois da fase 3.

## 8. Ações do jogador

- **A pé**: andar, correr, pular, agachar, subir escadas e escadas rolantes, abrir e fechar portas, entrar e sair de prédios, sentar, abrir guarda-chuva, tirar foto.
- **Interação**: falar com pedestres, comprar em bancas, lojas e lanchonetes, caixa eletrônico, botão de semáforo, chamar táxi, celular com mapa, GPS, clima e câmera.
- **Veículos**: entrar e sair, dirigir carro, moto e ônibus, primeira pessoa com interior (painel, volante que gira, retrovisores, velocímetro, limpador e gotas no para-brisa) e terceira pessoa; buzina, faróis, seta, rádio; bicicleta na ciclovia. Física arcade convincente (aceleração, freio, esterço, inércia, menos aderência no molhado), colisão com prédios, postes e trânsito.
- **Transporte**: descer ao metrô, passar a catraca, embarcar e viajar entre Consolação, Trianon-MASP e Brigadeiro; pegar ônibus no ponto.
- **Câmeras**: primeira pessoa, terceira pessoa, drone, modo foto.

### Metrô funcional

- **Estações fiéis às reais**: entradas na calçada, escadas e escadas rolantes, mezanino com bilheteria e catracas, plataformas, sinalização em faixa verde, piso tátil, colunas e vigas de concreto aparente. Começa pela Trianon-MASP, depois Brigadeiro e Consolação.
- **Trem em escala real**: comprimento, número de carros, largura, altura de plataforma, aceleração, velocidade de cruzeiro e tempo de parada tirados de fonte oficial do Metrô e citados no ROTEIRO. Nada estimado a olho.
- **Embarque**: o trem chega, freia, alinha as portas, abre, espera e fecha; o jogador entra andando; o interior tem colisão completa (bancos, barras, portas, passagem entre carros) e passageiros.
- **Viagem**: portas travadas em movimento; balanço do carro, som de trilho, anúncio da próxima estação, túnel passando pela janela.
- **Freio de emergência**: alavanca interativa em cada carro; ao puxar, o trem freia até parar no túnel, as portas podem ser abertas à mão e o jogador desce para a passarela de emergência; dali só resta caminhar pelo túnel até a estação seguinte, com iluminação de serviço, cabos, sinais, trilho energizado como perigo e marcos de distância.
- **Operação**: trens nos dois sentidos com intervalo regular, mais curto no pico; no modo Ao vivo, respeita o horário de funcionamento real.
- **Expansão**: a linha é um dado (lista de estações, traçado, distâncias); cada bairro novo acrescenta suas estações e trechos de túnel, até cobrir a rede da cidade.

- **Controles padrão**: WASD anda, mouse olha, Shift corre, Espaço pula, Ctrl agacha, E interage e entra no veículo, F drone, V troca a câmera, Tab celular, M mapa. (As teclas de teste de hoje serão remanejadas quando esses controles entrarem.)

## 9. Sistemas de mundo vivo

- **Trânsito com IA**: faixas, semáforos, conversões, reação ao jogador.
- **Pedestres com rotinas por horário.**
- **Polícia** que reage a infrações de trânsito, com perseguição e nível de procurado. O tom e o que mais entra aqui é decisão do Victor (em aberto).
- **Atividades e missões curtas**: entregas, corridas de táxi, passeios guiados; dinheiro do jogo e progresso salvo.
- **Áudio**: trânsito, chuva, vozes, música das lojas, anúncios do metrô, motor e pneus.

## 10. Modo Ao vivo: clima, movimento e eventos

- Como já está: hora real de São Paulo e tempo do Open-Meteo, com fonte e hora da leitura na tela, transição suave, e "Noite de chuva" como modo fixo selecionável.
- **Movimento acompanha o dia e a hora reais.** Base sem custo: perfis por dia da semana e hora (madrugada quase vazia, pico da manhã, almoço cheio de pedestres, pico do fim da tarde, noite de sexta e sábado movimentada, domingo com avenida aberta), modulados pelo clima (chuva esvazia a calçada e trava o trânsito) e por feriados.
- **Calendário de eventos** em `eventos.json`, com data, horário e efeito na cena: avenida aberta a pedestres aos domingos e feriados, feira no vão do MASP aos domingos, decoração de Natal em dezembro, corrida de São Silvestre e Réveillon em 31 de dezembro, e os grandes eventos de data variável. Cada data confirmada em fonte oficial antes de gravar; arquivo fácil de atualizar.
- **Trânsito medido**: só se houver fonte gratuita. Se a única opção for uma API com chave, um workflow agendado do GitHub Actions lê a API com a chave guardada em Secrets e publica um JSON pequeno que o jogo consome; a chave nunca vai para a página.
- **Na tela**, junto do clima: o nível de movimento e se o dado é medido ou estimado.

## 11. Ferramentas de teste

Para testar sem depender do mouse:
- girar a câmera pelas setas do teclado;
- parâmetros no endereço para posição, direção, modo, hora e clima;
- modo benchmark que percorre pontos fixos e mostra fps médio e mínimo por preset;
- painel de depuração com draw calls, triângulos e tempo de quadro;
- qualidade automática só com aviso na tela e opção de travar o preset;
- diagnóstico que desliga uma parte da cena por vez e mede o custo de cada uma.

## 12. Direção de arte

Meta visual: noite chuvosa fotorrealista, com leitura de câmera real.

- **Luz**: workflow linear com saída sRGB, tone mapping fílmico (ACES ou AgX) com exposição controlada e color grading por LUT; IBL com HDRI noturno urbano filtrado por PMREM; postes como spots com cone e falloff físico; letreiros e vitrines emissivos que de fato iluminam o entorno (area lights aproximadas ou light probes); cascaded shadow maps no modo dia; sombras de contato e ambient occlusion em tela (GTAO ou SSAO) sempre.
- **Reflexos**: manter o planar reflection do asfalto e somar screen space reflections nas poças e fachadas, com roughness variável por máscara de umidade; poças com normal animado e fresnel correto; vidro com transmissão, IOR e reflexo do ambiente; pintura automotiva com clearcoat.
- **Materiais**: PBR metal-rough completo (albedo, normal, roughness, metalness, AO), texel density consistente, quebra de repetição com detail maps, decals (remendos, manchas de óleo, faixas gastas, bueiros, pichação), sujeira por vertex color, trim sheets para fachadas, interior mapping nas janelas.
- **Assets**: hero assets com modelagem dedicada (MASP, FIESP, entradas do metrô, bancas, pontos de ônibus) e kit modular para os demais prédios; set dressing denso de calçada; LODs, instancing e impostores.
- **Clima e VFX**: chuva em camadas (streaks, respingos em flipbook, gotículas na lente), névoa volumétrica com light shafts nos postes, vapor nos bueiros.
- **Volumétricos de verdade**, não só fog por distância: neblina que recebe luz dos postes, faróis, semáforos e letreiros (cada luz desenha seu cone e tinge a névoa com a própria cor); névoa baixa junto ao asfalto molhado; névoa de chuva que engrossa com a intensidade; vapor de bueiros e grelhas; fumaça de escapamento de ônibus e de carrinho de comida; raios de luz entre as copas e entre os prédios de dia; nuvens com volume no céu do modo Ao vivo. Técnica: ray marching em meia resolução com ruído azul e reprojeção temporal (ou grade de froxels), densidade por altura mais ruído 3D animado pelo vento, e partículas iluminadas para fumaça e vapor localizados. Ultra com tudo, Média com menos passos, Baixa só com fog por altura. Custo em ms no painel de depuração.
- **Pós-processamento**: bloom com threshold, TAA ou SMAA, profundidade de campo e motion blur sutis, film grain e vinheta leves, aberração cromática quase nula.

### Ray tracing e luz interagindo com tudo

O sol e todas as luzes rebatem e interagem com a cena. Três camadas (licença e maturidade de cada biblioteca a conferir antes de adotar):

1. **Modo foto com path tracing de verdade**: `three-gpu-pathtracer` (gkjohnson, MIT, WebGL 2, sobre `three-mesh-bvh`). Quando a câmera para, a imagem converge aos poucos, com iluminação global, sombras suaves e reflexos reais. Disponível em todos os presets.
2. **Tempo real com o renderer WebGPU do three.js**: SSGINode (iluminação global em espaço de tela), VXGINode (GI por voxels, que conta superfícies fora da tela) e, como alternativa, speedball-gi (GI difusa dinâmica traçada em BVH); mais reflexo em tela e sombras do sol e das luzes principais.
3. **Tempo real em WebGL 2**, para quem não tem WebGPU: `realism-effects` (0beqz), com SSGI, SSR, TRAA e HBAO.

- **Sol**: posição pela data, hora e latitude reais (já é assim no modo Ao vivo), céu físico, sombras em cascata, luz quente no fim da tarde rebatendo nas fachadas de vidro e entrando sob o vão do MASP.
- **Luzes**: cada letreiro, vitrine, farol e poste contribui para a luz indireta; sombras dinâmicas para as N luzes mais próximas, o resto por GI.
- **Presets**: Ultra com GI em tempo real, Média com SSGI leve, Baixa sem GI.
- **Decisão pendente**: migrar ou não para o renderer WebGPU com fallback WebGL 2. Só depois de medir os dois caminhos numa cena de teste, no computador do Victor.

### Texturas

**Regra direta do Victor: nada só com cor.** Toda superfície visível precisa de textura fotográfica: prédio, carro, poste, lixeira, roupa, pele, folha. Material de cor chapada conta como defeito no critério de aceite. 4K onde for possível; para caber nos 6 GB de memória de vídeo da RTX 2060: 4K nos hero assets e no que o jogador vê de perto (chão, fachadas do térreo, personagens e carros próximos), 2K no restante, versões menores por distância carregadas sob demanda. O painel de depuração mostra a memória de textura em uso e a contagem de materiais sem textura fotográfica, que tem de chegar a zero. Ordem de ataque: postes e lixeiras, carros, pedestres, prédios de fundo, copas das árvores.

Tudo em PBR metal-rough e KTX2, com densidade de texel mínima:

| Superfície | Densidade |
|---|---|
| asfalto, ciclovia, calçada, concreto | 512 px por metro |
| piso do vão do MASP, metal de gradis e postes, portas de aço | 1024 px por metro |
| pele | 2K a 4K por personagem |
| tecido | 1K a 2K por peça |

Obrigatório por superfície:
- **Asfalto**: remendos, trincas, trilhas de roda, óleo, tampas de bueiro em decal, faixas gastas.
- **Ciclovia**: vermelho desbotado, linha amarela central, bordas brancas, pictogramas.
- **Calçada**: placas cinza-escuras, juntas, piso tátil amarelo, manchas, poças nas depressões.
- **Concreto**: marcas de fôrma e escorridos.
- **Vidro**: tinta verde ou azulada e interior mapping.
- **Portas de aço**: onduladas, com pichação original, adesivos e amassados.

Quebra de repetição com detail maps e mistura por ruído. Nenhuma textura esticada, borrada ou com costura visível a 0,5 m.

## 13. Orçamento técnico

- 60 fps em 1080p no preset Ultra numa RTX 2060 (16,6 ms por quadro), com Baixa e Média escalando efeitos.
- **Por quadro no Ultra**: até 300 draw calls, 2 milhões de triângulos e 12 ms de GPU, com imagem interna de cerca de 2 megapixels.
- Controle de draw calls; texturas comprimidas (KTX2/Basis); geometria comprimida (Meshopt ou Draco); carregamento progressivo com tela de loading.
- Avaliar o renderer WebGPU do Three.js com fallback para WebGL2, só se não quebrar o que já funciona.
- Medir o fps a cada etapa, com o benchmark.

## 14. Critério de aceite de cada etapa

1. Benchmark registrado no ROTEIRO.
2. Console sem erro.
3. Colisão do que entrou percorrida.
4. Capturas de perto (0,5 m) e de longe do que mudou.
5. O que ficou de fora, escrito.
6. Nenhum material novo de cor chapada (contagem no painel de depuração).

## 15. Arquitetura e expansão

- ARQUITETURA.md explica módulos, sistema de coordenadas, formato dos dados e como rodar e publicar.
- Pipeline data-driven: um script, rodando em workflow do GitHub Actions, gera um trecho novo a partir do OpenStreetMap (prédios, ruas, pontos de comércio), dado um retângulo de coordenadas. O primeiro uso é a extensão do nº 620 ao 2100.
- Mundo em chunks com streaming (carrega e descarrega por distância), LODs e orçamento de memória.
- Registro de assets e de marcas fictícias reutilizável entre bairros.
- Lista do que é hero asset feito à mão, por região.
- Não precisa expandir já; só não construir nada que impeça.

### Caminho de expansão para os próximos bairros

- **Grade única para a cidade**: um plano métrico local ancorado no MASP, dividido em chunks quadrados de tamanho fixo (por exemplo 250 m). Cada chunk tem um identificador pela posição na grade e um arquivo de dados próprio (prédios, ruas, pontos, árvores, mobiliário), gerado pelo mesmo script a partir do OpenStreetMap. O sistema da avenida (x ao longo, z atravessado) vira só uma transformação sobre essa grade.
- **Por bairro**: um manifesto com limites, lista de hero assets, registro de marcas fictícias reaproveitado, perfil de movimento por horário e checklist de fidelidade.
- **Carregamento por distância em três anéis**: perto com tudo; meio com LODs e sem interiores; longe só com volumes e luzes.
- **Ordem de crescimento**: 1) avenida inteira, da Praça Oswaldo Cruz à Rua da Consolação; 2) paralelas e transversais imediatas (Alameda Santos, São Carlos do Pinhal, Rua Augusta, Brigadeiro Luís Antônio, Consolação); 3) Jardins e Bela Vista; 4) Paraíso e Higienópolis; 5) Centro, Liberdade, Ibirapuera e Pinheiros.
- **Critério para abrir um bairro novo**: o anterior fecha com benchmark dentro do orçamento e checklist de fidelidade conferido.
- **Prova cedo**: gerar um chunk de teste fora da Paulista (um quarteirão da Alameda Santos), só com volumes, para validar a grade e o streaming, sem publicar como conteúdo.

## 16. Fontes de recursos

Regra: licença conferida arquivo por arquivo antes de entrar, registro em CREDITOS.md, e
avaliação de qualidade de perto. Quando o ambiente de trabalho não alcança um site, o
download é feito por workflow do GitHub Actions (gratuito em repositório público), com
redução e LODs no próprio workflow (gltf-transform, meshoptimizer).

| Para quê | Fonte | Licença | Observação |
|---|---|---|---|
| Céus HDRI, texturas PBR fotografadas | Poly Haven | CC0 | workflow já em uso |
| Árvores, plantas e objetos urbanos escaneados | Poly Haven (modelos) | CC0 | malhas de milhões de triângulos: reduzir e gerar LODs; listar pela API o que serve para a Paulista |
| Materiais PBR | ambientCG; `Kimbatt/cc0-textures` (pacotes) | CC0 | |
| Árvores geradas | EZ-Tree (`dgreenheck/ez-tree`, npm `@dgreenheck/ez-tree`) | MIT | parâmetros, LODs, casca do ambientCG, exporta GLB |
| Árvores com LOD, vento e impostor | ProcThreeTree (`SamG-Coder/ProcThreeTree`) | conferir | |
| Objetos de rua realistas | Urban Street Kit do grab3d (60 GLB); coleção de cidade e rua do mint.gg (63 GLB) | CC0 | fora do GitHub: baixar pelo Actions; parte é gerada por ferramenta, avaliar |
| Objetos onde o estilo não destoar | `ToxSam/open-source-3D-assets`, `ToxSam/cc0-models-Polygonal-Mind`, `pmndrs/market-assets`, `KhronosGroup/glTF-Sample-Assets` | CC0 ou CC BY, por arquivo | |
| Pessoas, LOD próximo | Ara 3D Gen (`olatunde85/3d-gen`, npm `ara3d`) | MIT, base CC0 do MakeHuman | testar primeiro |
| Pessoas, alternativas | MPFB2/MakeHuman; Vitruvian Project; `tim3692468-pixel/humans`; `kblood/CharacterCreator` | CC0 nos assets; código GPLv3 ou a conferir | |
| Pessoas, LOD médio e distante | `microsoft/Microsoft-Rocketbox` | MIT | |
| Movimento | CMU Motion Capture Database; Quaternius Universal Animation Library | livre; CC0 | |
| Carros | `pedrosoandre/carros` | CC BY por modelo (um em CC BY-SA, evitar) | emblemas retirados |
| Ônibus, trens, LOD distante | `mvb78/3dcity-assets`; ônibus do mint.gg | CC BY 4.0; CC0 | |
| Carros gerados por ferramenta | `mintdotgg/free-3d-models` | CC0 | avaliar a malha |
| Só LOD muito distante | Kenney Car Kit, Quaternius LowPoly Cars | CC0 | |
| Física | Jolt (`jrouwe/JoltPhysics.js`); Rapier (`@dimforge/rapier3d`) | MIT; conferir | escolher um |
| Colisão e controlador | `three-mesh-bvh`; `hh-hang/three-player-controller` | MIT | |
| Índice de acervos | `madjin/awesome-cc0` | por acervo | |

**Lacunas** sem fonte livre confiável até agora: cachorro realista com animação de passeio; moto realista.

**Fora**: Mixamo (redistribuir os arquivos brutos em repositório público não é permitido); acervos de escaneamento de pessoas reais; acervos de uso não comercial.

## 17. Ordem das fases

1. Correções da publicação e ferramentas de teste
2. Luz e materiais (começando pelo desempenho: teto de resolução e vegetação)
3. Pessoas; em seguida, ragdoll ativo (com protótipo isolado antes)
4. Veículos
5. Vegetação, mobiliário, pichação e set dressing
6. Fidelidade dos hero assets (MASP, FIESP, casarões, canteiro central)
7. Interiores e portas, pelo menos 5 prédios, com a colisão completa
8. Dirigir, com a física de veículos (protótipo isolado antes)
9. Metrô entre as três estações e extensão do mapa do nº 620 ao 2100
10. Sistemas de mundo vivo, movimento e eventos ao vivo, atividades
11. Expansão para as próximas avenidas e bairros
