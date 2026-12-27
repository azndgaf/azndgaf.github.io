# Prompt mestre do projeto Paulista

Documento único de direção do projeto, pedido pelo Victor. Reúne a visão, as regras, o
que o mundo precisa ter, a direção de arte, o orçamento técnico e a ordem das fases.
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
9. **Quem testa.** O Victor não testa; quem testa é o Claude no Chrome, no computador dele (Ryzen 5 5600X, 32 GB, RTX 2060 6 GB, ultrawide de 34 polegadas).

## 3. Mundo

- **Fidelidade.** Prédios pelas plantas do OpenStreetMap; cada negócio no endereço real (a numeração da avenida é métrica: `x = número - 1578`; pares do lado do MASP, ímpares do lado do Trianon e da FIESP).
- **Vitrines** com interior montado de verdade e visível da calçada: balcão, gôndolas, mesas, manequins, caixas, cardápio luminoso, gente dentro. Largura de fachada e pé-direito tirados das referências.
- **Pichação e grafite** nos lugares e na densidade em que existem na avenida: pixo paulistano (letras retas, altas e angulosas, no alto das fachadas e nas portas de aço) e grafite de rua. Sempre arte e assinaturas originais, sem copiar assinatura ou mural de artista real.
- **Mobiliário de rua completo**: bancas, pontos de ônibus, entradas do metrô, floreiras, lixeiras, placas, bicicletários, gradis, postes.

### Referências observadas na Paulista real (para corrigir a cena)

- **MASP**: caixa de vidro com montantes escuros verticais e laje de concreto aparente. O vermelho fica só nos quatro pilares e nas duas vigas do topo. Sob o vão, o piso tem grandes desenhos curvos claros.
- **Canteiro central**: ciclovia vermelha com linha amarela no meio e bordas brancas, gradis baixos perto das travessias, postes altos de vários braços (a marca da avenida).
- **Luz à noite**: LED branco frio e forte; céu escuro com brilho urbano discreto, não alaranjado forte.
- **Calçadas** muito largas, piso cinza-escuro que espelha as cores dos letreiros quando molha; floreiras grandes de concreto com palmeiras; bancas; ambulantes com guarda-sol amarelo; placas azuis de rua; faixas de pedestre largas.
- **Prédios**: pele de vidro verde ou azulada, concreto em faixas, pedra bege, alguns casarões com jardim e grade; torres de antena treliçadas no topo de vários.
- **Nº 1811**: a lanchonete grande fica num casarão baixo e colorido, recuado, com jardim e grade na esquina.
- **Trânsito**: ônibus urbanos grandes, alguns articulados; muitas motos de entrega. Aos domingos a avenida fecha para carros.
- **Metrô Trianon-MASP**: concreto aparente, colunas redondas grossas, vigas à mostra, sinalização em faixa verde com letras brancas, piso tátil amarelo.

## 4. Pessoas

- Elenco diverso em idade, tom de pele, tipo físico, cabelo e estilo, com cara de São Paulo: gente de escritório, estudantes, entregadores, ambulantes, turistas, corredores, ciclistas; alguns passeando com cachorro na guia. **Nenhum rosto de pessoa real.**
- **Rosto e pele de perto**: malha de rosto densa no LOD próximo, normal map, pele com aproximação de subsurface scattering, olhos com reflexo especular, cílios, cabelo em hair cards com alpha, pele e roupa molhadas na chuva.
- **Figurino**: variação por troca de texturas e cores; guarda-chuvas de vários modelos, capas de chuva, mochilas, sacolas, celular na mão. Sem chuva, ninguém de braço erguido segurando cabo de guarda-chuva.
- **Animação**: caminhada natural em vários ritmos sem deslizar os pés, parado, esperar no semáforo, olhar o celular, conversar, correr da chuva, com mistura suave.
- **Pipeline** definido pelo Victor: LOD próximo gerado com Blender em modo headless no GitHub Actions, a partir do MPFB2/MakeHuman (saída CC0) ou da base CC0 do Vitruvian Project (texturas 4K e 8K), com pele em 2K a 4K, olhos, cílios, cabelo em cartões e roupas, exportando GLB com LODs. O Microsoft Rocketbox (MIT) fica para os LODs médio e distante. Animações do Rocketbox ou do Quaternius, por retarget. Licença de cada peça de roupa e de cabelo conferida uma a uma.
- **Desempenho**: LODs e impostores à distância para manter a multidão.
- A cada etapa de pessoas, closes de rosto no relatório.

## 5. Veículos

- Frota da biblioteca `pedrosoandre/carros` (réplicas liberadas pelo Victor, ciente do aviso de marcas), priorizando o que roda em São Paulo: compactos, sedãs e SUVs populares, táxis brancos, utilitários, picapes, vans, caminhão pequeno; ônibus urbanos (alguns articulados) e muitas motos de entrega.
- Só modelos em CC BY (evitar CC BY-SA); **emblemas e nomes de marca retirados** dos modelos e das placas; placas genéricas; crédito de cada autor em CREDITOS.md e na tela de créditos.
- **Viaturas de polícia** com pintura e identificação fictícias, sem brasão oficial.
- **Materiais**: pintura com clearcoat e flake sutil, vidro com transmissão e gotas, borracha, cromados, plástico fosco, sujeira e respingos na parte baixa; interior visível pelo vidro.
- **Luz e movimento**: faróis e lanternas com lente, luz projetada no asfalto molhado, seta piscando, luz de freio, rodas girando e esterçando, balanço de suspensão, limpador, spray de água atrás das rodas.
- LODs e limite de modelos distintos carregados por vez; cores realistas de frota (muito branco, prata, preto e cinza).

## 6. Ações do jogador

- **A pé**: andar, correr, pular, agachar, subir escadas e escadas rolantes, abrir e fechar portas, entrar e sair de prédios, sentar, abrir guarda-chuva, tirar foto.
- **Interação**: falar com pedestres, comprar em bancas, lojas e lanchonetes, caixa eletrônico, botão de semáforo, chamar táxi, celular com mapa, GPS, clima e câmera.
- **Veículos**: entrar e sair, dirigir carro, moto e ônibus, primeira pessoa com interior (painel, volante que gira, retrovisores, velocímetro, limpador e gotas no para-brisa) e terceira pessoa; buzina, faróis, seta, rádio; bicicleta na ciclovia. Física arcade convincente (aceleração, freio, esterço, inércia, menos aderência no molhado), colisão com prédios, postes e trânsito.
- **Transporte**: descer ao metrô, passar a catraca, embarcar e viajar entre Consolação, Trianon-MASP e Brigadeiro; pegar ônibus no ponto.
- **Câmeras**: primeira pessoa, terceira pessoa, drone, modo foto.

## 7. Sistemas de mundo vivo

- **Trânsito com IA**: faixas, semáforos, conversões, reação ao jogador.
- **Pedestres com rotinas por horário.**
- **Polícia** que reage a infrações de trânsito, com perseguição e nível de procurado. O tom e o que mais entra aqui é decisão do Victor (em aberto).
- **Atividades e missões curtas**: entregas, corridas de táxi, passeios guiados; dinheiro do jogo e progresso salvo.
- **Áudio**: trânsito, chuva, vozes, música das lojas, anúncios do metrô, motor e pneus.

## 8. Clima ao vivo

- Como já está: hora real de São Paulo e tempo do Open-Meteo, com fonte e hora da leitura na tela, transição suave, e "Noite de chuva" como modo fixo selecionável.
- Opção de avenida aberta só para pedestres aos domingos e feriados.

## 9. Ferramentas de teste

Para testar sem depender do mouse:
- girar a câmera pelas setas do teclado;
- parâmetros no endereço para posição, direção, modo, hora e clima;
- modo benchmark que percorre pontos fixos e mostra fps médio e mínimo por preset;
- painel de depuração com draw calls, triângulos e tempo de quadro;
- qualidade automática só com aviso na tela e opção de travar o preset.

## 10. Direção de arte

Meta visual: noite chuvosa fotorrealista, com leitura de câmera real.

- **Luz**: workflow linear com saída sRGB, tone mapping fílmico (ACES ou AgX) com exposição controlada e color grading por LUT; IBL com HDRI noturno urbano filtrado por PMREM; postes como spots com cone e falloff físico; letreiros e vitrines emissivos que de fato iluminam o entorno (area lights aproximadas ou light probes); cascaded shadow maps no modo dia; sombras de contato e ambient occlusion em tela (GTAO ou SSAO) sempre.
- **Reflexos**: manter o planar reflection do asfalto e somar screen space reflections nas poças e fachadas, com roughness variável por máscara de umidade; poças com normal animado e fresnel correto; vidro com transmissão, IOR e reflexo do ambiente; pintura automotiva com clearcoat.
- **Materiais**: PBR metal-rough completo (albedo, normal, roughness, metalness, AO), texel density consistente, quebra de repetição com detail maps, decals (remendos, manchas de óleo, faixas gastas, bueiros, pichação), sujeira por vertex color, trim sheets para fachadas, interior mapping nas janelas.
- **Assets**: hero assets com modelagem dedicada (MASP, FIESP, entradas do metrô, bancas, pontos de ônibus) e kit modular para os demais prédios; set dressing denso de calçada; LODs, instancing e impostores.
- **Clima e VFX**: chuva em camadas (streaks, respingos em flipbook, gotículas na lente), névoa volumétrica com light shafts nos postes, vapor nos bueiros.
- **Pós-processamento**: bloom com threshold, TAA ou SMAA, profundidade de campo e motion blur sutis, film grain e vinheta leves, aberração cromática quase nula.

## 11. Orçamento técnico

- 60 fps em 1080p no preset Ultra numa RTX 2060 (16,6 ms por quadro), com Baixa e Média escalando efeitos.
- Controle de draw calls; texturas comprimidas (KTX2/Basis); geometria comprimida (Meshopt ou Draco); carregamento progressivo com tela de loading.
- Avaliar o renderer WebGPU do Three.js com fallback para WebGL2, só se não quebrar o que já funciona.
- Medir o fps a cada etapa, com o benchmark.

## 12. Arquitetura e expansão

- ARQUITETURA.md explica módulos, sistema de coordenadas, formato dos dados e como rodar e publicar.
- Pipeline data-driven: um script gera um trecho novo a partir do OpenStreetMap (prédios, ruas, pontos de comércio), dado um retângulo de coordenadas.
- Mundo em chunks com streaming (carrega e descarrega por distância), LODs e orçamento de memória.
- Registro de assets e de marcas fictícias reutilizável entre bairros.
- Lista do que é hero asset feito à mão, por região.
- Não precisa expandir já; só não construir nada que impeça.

## 13. Fontes de recursos aprovadas

| Para quê | Fonte | Licença |
|---|---|---|
| Céus HDRI, texturas PBR fotografadas, modelos | Poly Haven | CC0 |
| Materiais PBR | ambientCG | CC0 |
| Pessoas, LOD próximo | MPFB2/MakeHuman; Vitruvian Project | CC0 (conferir cada peça) |
| Pessoas, LOD médio e distante; animações | microsoft/Microsoft-Rocketbox | MIT |
| Animações extras | Quaternius, Universal Animation Library | CC0 |
| Carros | pedrosoandre/carros | CC BY por modelo (um em CC BY-SA, evitar) |
| Ônibus, trens, LOD distante | mvb78/3dcity-assets | CC BY 4.0 |
| Objetos de rua onde o estilo não destoar | ToxSam/open-source-3D-assets, ToxSam/cc0-models-Polygonal-Mind, pmndrs/market-assets, KhronosGroup/glTF-Sample-Assets | CC0 ou CC BY, por arquivo |
| Índice de acervos | madjin/awesome-cc0 | por acervo |
| Carros gerados por ferramenta (avaliar a malha) | mintdotgg/free-3d-models | CC0 |
| Só LOD muito distante | Kenney Car Kit, Quaternius LowPoly Cars | CC0 |
| **Não usar** | Mixamo | redistribuir os arquivos brutos em repositório público não é permitido |

Quando o ambiente de trabalho não alcança um site, o download é feito por workflow do
GitHub Actions, que é gratuito em repositório público.

## 14. Ordem das fases

1. Correções da publicação e ferramentas de teste
2. Luz e materiais
3. Pessoas
4. Veículos
5. Vegetação, mobiliário, pichação e set dressing
6. Fidelidade dos hero assets (MASP, FIESP, casarões, canteiro central)
7. Interiores e portas, pelo menos 5 prédios
8. Dirigir
9. Metrô entre as três estações
10. Sistemas de mundo vivo e atividades
11. Expansão para as próximas avenidas e bairros
