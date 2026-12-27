# Roteiro do projeto Paulista

Endereço publicado: https://azndgaf.github.io/paulista/

Este arquivo é a lista viva de tudo o que foi pedido. Cada item tem um estado:
**feito**, **em andamento**, **pendente** ou **fora do alcance** (com o motivo).
Regra de trabalho combinada: uma etapa pequena por publicação, conferida antes de seguir,
com um aviso do que olhar. Quem confere fps, rostos, carros e letreiros é o assistente do
Chrome, no computador do Victor (Ryzen 5 5600X, RTX 2060 6 GB, ultrawide 34").

Limite que vale para todas as etapas: daqui eu só consigo renderizar num computador sem
placa de vídeo. Vejo as imagens e confiro erros, mas **não meço fps de verdade**. O fps de
cada etapa é o que for medido no computador do Victor, e entra na tabela do fim.

---

## 1. Pedidos, na ordem em que chegaram

| # | Pedido | Estado |
|---|---|---|
| 0a | Cena navegável da Paulista (MASP, FIESP, Trianon), noite de chuva, a pé e de drone | feito (v1 a v3) |
| 0b | Teleportes 1 a 5, contador de fps fora do canto inferior direito, colisão do drone com árvores | feito (v3) |
| 0c | Plantas dos prédios do OpenStreetMap com crédito na tela | feito (v3) |
| 0d | Pelo menos 5 interiores em que dê para entrar | pendente |
| 1 | Levar o projeto para `paulista/` em azndgaf.github.io, sem mexer no que já existe | feito |
| 2 | Recursos profissionais com licença livre e arquivo de créditos | em andamento (ver seção 4) |
| 3 | Modo Ao vivo: hora real de São Paulo e tempo real (Open-Meteo), com fonte e hora na tela; Noite de chuva continua selecionável | feito (primeira versão; ver limites na seção 3) |
| 4 | Marcas fictícias originais nos letreiros, sem imitar marca real e sem repetir no quarteirão | feito (56 marcas) |
| 5 | Cada negócio na posição real (pontos do OpenStreetMap + endereços conferidos); bancas, metrô e pontos de ônibus como mobiliário | feito (ver seção 5 para o que ficou de fora) |
| 6 | Estações de metrô fiéis (começando pela Trianon-MASP) e trem funcional entre Consolação, Trianon-MASP e Brigadeiro | pendente (depois de dirigir; referências pedidas na seção 6) |
| 7 | Documentação e base pronta para crescer: ARQUITETURA.md, gerador de trecho a partir do OpenStreetMap, chunks com streaming, registro de assets e de marcas, lista de hero assets por região | em andamento (ARQUITETURA.md feito; o resto pendente, sem nada construído que impeça) |
| 8 | Dirigir os carros (1ª pessoa com interior, 3ª pessoa, física arcade, colisão, trânsito que reage, som) | pendente (depois de luz, pessoas e veículos; antes do metrô) |

Correções pedidas no teste da v3:

| Item | Estado |
|---|---|
| Rótulo dizia Parque Trianon no teleporte 1 MASP | feito |
| Piso do vão do MASP com ladrilho grande e repetido | feito (paralelepípedo miúdo, sem repetição) |
| Calçadas largas e vazias | em andamento (entraram bancas, metrô, pontos de ônibus, canteiros, bicicletários, placas, totens de anúncio, base comunitária, posto de informações, estátua; falta densidade e modelagem melhor) |
| Árvores ainda são bolas de folhagem | em andamento (copa em tufos irregulares; modelo de árvore de verdade fica na etapa de vegetação) |
| Prédios ao fundo são silhuetas chapadas | pendente (etapa de luz e materiais + kit modular) |
| Carros e pedestres simples de perto | pendente (etapas de pessoas e de veículos) |
| Ultra em tela cheia derruba a resolução para 64 a 77% | pendente (medir de novo a cada etapa; ver seção 7) |

---

## 2. Ordem das etapas daqui para a frente

Ordem pedida: luz e materiais, pessoas, veículos, vegetação, mobiliário, depois dirigir e metrô.
Os itens 6 e 7 da ordem sugerida (letreiros nas posições reais e modo Ao vivo) já estavam
quase prontos quando a ordem chegou, por isso saíram primeiro.

### Etapa A. Luz e materiais (próxima)
- [ ] HDRI noturno urbano filtrado (PMREM) para os reflexos; HDRI de dia para o modo Ao vivo
- [ ] Texturas PBR fotografadas em asfalto, calçada, concreto e paralelepípedo (albedo, normal, rugosidade, AO), com quebra de repetição
- [ ] Máscara de umidade: rugosidade varia com poças e chuva (já existe em parte; refazer sobre as texturas)
- [ ] Sombras: mapa de sombras em cascata no modo dia; sombra de contato e oclusão de ambiente em tela (GTAO/SSAO) sempre
- [ ] Letreiros e vitrines que iluminam a calçada e a rua em volta
- [ ] Reflexo em tela (SSR) nas poças e fachadas, somado ao reflexo plano do asfalto
- [ ] Anti-aliasing melhor (SMAA ou TAA), LUT de cor, profundidade de campo sutil
- [x] Aberração cromática quase nula (reduzida a um quarto)
- [x] Tone mapping fílmico ACES com exposição controlada por modo

### Etapa B. Pessoas
Direção do Victor: elenco diverso em idade, tom de pele, tipo físico, cabelo e estilo, com
cara de São Paulo numa noite de chuva (escritório, estudantes, entregadores, ambulantes,
turistas, corredores); nenhum rosto de pessoa real. Rosto com boa malha no LOD próximo,
normal map, pele com aproximação de subsurface scattering, olhos com brilho, cabelo em
cartões com alpha, pele e roupa molhadas. Figurino variado, guarda-chuvas de vários
modelos, capas, mochilas, sacolas, celular na mão. Animação: vários ciclos de caminhada,
parado, esperar no semáforo, olhar o celular, correr da chuva, com mistura suave e sem
deslizar os pés. LODs e impostores à distância. Mostrar closes no relatório da etapa.
- [ ] Converter avatares e animações do Microsoft Rocketbox (MIT) de FBX para GLB, com texturas reduzidas
- [ ] Multidão com malha com esqueleto, LODs e impostores
- [ ] Closes para avaliação dos rostos

### Etapa C. Veículos
Direção do Victor: frota com cara de carro de verdade (hatch, sedã, SUV, picape, van, táxi
branco, moto de entrega, ônibus urbano, caminhão pequeno), sem nome nem logotipo, placas
genéricas, interior visível; pintura com clearcoat, vidro com gotas, faróis com lente que
iluminam o asfalto, seta, luz de freio no semáforo, rodas que giram e esterçam, suspensão,
limpador, spray de água; LODs; cores realistas da frota (muito branco, prata, preto, cinza).
Decisão registrada em 27/12/2026: o Victor **liberou as réplicas de modelos reais** da
biblioteca pedrosoandre/carros, ciente do aviso de marcas do próprio repositório, com estas
condições: priorizar o que roda em São Paulo; só modelos em CC BY (evitar CC BY-SA);
retirar emblemas e nomes de marca dos modelos e das placas; créditos de cada autor em
CREDITOS.md e numa tela de créditos dentro do jogo; materiais do brief por cima; controle
de peso com LODs e limite de modelos distintos. Isso substitui a orientação anterior de
"design próprio, sem reproduzir modelo específico". Ressalva minha: tirar o emblema não
muda o formato do carro, que continua reconhecível; é uma decisão do Victor, e fica anotada.
- [ ] Conferir a licença de cada modelo escolhido, um por um, antes de baixar
- [ ] Tela de créditos dentro do jogo
- [ ] Trocar os veículos atuais pelos modelos, com LODs

### Etapa D. Vegetação
- [ ] Árvores com modelo de verdade (tronco, galhos, folhagem com alpha) e impostores à distância
- [ ] Mata do Trianon mais densa e variada

### Etapa E. Mobiliário e detalhe de rua (set dressing)
- [ ] Hero assets com modelagem dedicada: MASP, FIESP, entradas do metrô, bancas, pontos de ônibus
- [ ] Kit modular para os outros prédios; decalques (remendos, óleo, faixas gastas, pichação)
- [ ] Interiores de loja com conteúdo (hoje são salas quase vazias vistas de perto)

### Etapa F. Dirigir (pedido 8)
### Etapa G. Metrô (pedido 6)
### Em paralelo. Documentação e expansão (pedido 7)
- [x] ARQUITETURA.md
- [ ] Script que gera um trecho novo a partir do OpenStreetMap, dado um retângulo de coordenadas
- [ ] Mundo em chunks com carregamento por distância, LODs e orçamento de memória
- [ ] Registro de assets e de marcas reutilizável entre bairros (as marcas já estão numa lista única)
- [ ] Lista de hero assets por região

---

## 3. Art bible resumida (brief de direção de arte)

Meta visual: noite chuvosa fotorrealista, com leitura de câmera real.

- **Luz**: workflow linear com saída sRGB, tone mapping fílmico (ACES ou AgX) com exposição controlada, grading por LUT; IBL com HDRI noturno urbano filtrado por PMREM; postes como spots com cone e queda física; letreiros e vitrines emissivos que iluminam o entorno; sombras em cascata no modo dia; sombra de contato e oclusão de ambiente em tela sempre.
- **Reflexos**: manter o reflexo plano do asfalto e somar SSR nas poças e fachadas; rugosidade por máscara de umidade; poças com normal animado e fresnel correto; vidro com transmissão e IOR; pintura automotiva com clearcoat.
- **Materiais**: PBR metal-rough completo; densidade de texel consistente; quebra de repetição com detail maps; decalques; sujeira por vertex color; trim sheets nas fachadas; interior mapping nas janelas.
- **Assets**: hero assets dedicados; kit modular; calçada densa; personagens com esqueleto, mistura de animações e variação de roupa; veículos com faróis que projetam luz e spray de água; LODs, instancing e impostores.
- **Clima e efeitos**: chuva em camadas, respingos, gotas na lente, névoa volumétrica com fachos de luz nos postes, vapor nos bueiros.
- **Pós-processamento**: bloom com limiar, TAA ou SMAA, profundidade de campo e motion blur sutis, grão e vinheta leves, aberração cromática quase nula.
- **Orçamento**: 60 fps em 1080p no Ultra numa RTX 2060 (16,6 ms por quadro), com Baixa e Média escalando efeitos; controle de draw calls; texturas comprimidas (KTX2/Basis); geometria comprimida (Meshopt ou Draco); carregamento progressivo com tela de loading. Avaliar WebGPU com fallback para WebGL2, só se não quebrar o que funciona.

O que já existe hoje desse brief: reflexo plano com poças, rugosidade e ondulação; interior
mapping; luz de poste com cone e queda; chuva em três camadas com respingos, gotas na lente
e vapor; bloom, grão, vinheta; ACES; instancing; resolução dinâmica e três presets.

Franqueza sobre os limites do navegador:
- Nível GTA 6 não é alcançável numa página web. O alvo realista é "jogo bonito de alguns anos atrás, em noite de chuva", que é onde a cena mais convence.
- SSR, GTAO, TAA, sombras em cascata e névoa volumétrica **somados** não cabem em 16,6 ms numa RTX 2060 em tela cheia de ultrawide. Vão entrar um por vez, medindo, e alguns vão ficar só no Ultra ou em meia resolução.
- O modo de dia é o mais fraco: sem sombras projetadas ainda, a cena fica com cara de maquete. Só melhora de verdade com as sombras da etapa A.

---

## 4. Recursos com licença livre: o que dá para usar e de onde

O ambiente em que eu trabalho só alcança o GitHub e os registros de pacotes (npm, PyPI).
Poly Haven e ambientCG eu **não** alcanço direto; por isso existe o workflow
`.github/workflows/paulista-assets.yml`, que roda no próprio GitHub (grátis em repositório
público), baixa os arquivos de `paulista/assets/lista.json`, já em tamanho de web, e grava
em `paulista/assets/` com um manifesto de origem e licença.

| Fonte | O que tem | Licença (conferida onde) | Uso previsto | Estado |
|---|---|---|---|---|
| Poly Haven | HDRIs, texturas PBR fotografadas, modelos | CC0 (página de licença do site; API gratuita com identificação do app) | etapa A e D | **primeiro lote baixado** pelo workflow em 27/12/2026: 3 céus HDRI (noite urbana, dia nublado, dia de sol) e 5 materiais (asfalto, calçada, concreto, paralelepípedo, casca de árvore), 15 MB no total; ainda não aplicados na cena |
| ambientCG | materiais PBR | CC0 | complemento da etapa A | pendente |
| microsoft/Microsoft-Rocketbox | 115 avatares com esqueleto comum e centenas de animações (andar, parado, celular, sacola), em FBX; textura de 2048 px em TGA | MIT, Copyright (c) 2020 Microsoft (LICENSE.md lido no repositório) | etapa B | alcanço daqui; conversão FBX → GLB pendente |
| @pmndrs/assets (npm) | HDRIs do Poly Haven em baixa resolução | CC0-1.0 (campo de licença do pacote) | reserva para a etapa A | conferido, não usado ainda |
| pmndrs/market-assets | modelos, texturas e HDRIs reduzidos | conferir arquivo por arquivo | etapas A e E | pendente |
| KhronosGroup/glTF-Sample-Assets | modelos glTF de alta qualidade | por modelo, no metadata.json (CC0 e CC BY) | objetos pontuais | pendente |
| ToxSam/open-source-3D-assets, ToxSam/cc0-models-Polygonal-Mind | cerca de mil GLB estilizados | CC0 (conferir) | objetos de rua onde o estilo não destoar | pendente |
| madjin/awesome-cc0 | índice de acervos (The Base Mesh) | por acervo | base de modelagem | pendente |
| Quaternius, Universal Animation Library | animações em glTF | CC0 (conferir) | animações extras | pendente |
| pedrosoandre/carros | 530 GLB de carros vendidos no Brasil, com metadados e créditos | CC BY por modelo (um em CC BY-SA); conferir um por um | etapa C, nas condições da seção 2 | pendente |
| mvb78/3dcity-assets | ônibus, carros, trens leves | CC BY 4.0 (conferir) | LOD distante, base do ônibus e do trem | pendente |
| mintdotgg/free-3d-models | catálogo com carros gerados por ferramenta | CC0 (conferir); avaliar malha | reserva | pendente |
| Kenney Car Kit, Quaternius LowPoly Cars | carros estilizados | CC0 | só LOD muito distante | reserva |
| Mixamo | personagens e animações | **não usar**: redistribuir os arquivos brutos em repositório público não é permitido | | descartado |

Nada dessa tabela está no repositório ainda, a não ser o que o workflow baixar. CREDITOS.md
lista só o que de fato está em uso.

---

## 5. Posições reais: o que entrou e o que não coube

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

## 6. Metrô: referências de que vou precisar (pedido 6)

Para modelar a estação Trianon-MASP com fidelidade, antes de começar:
1. Fotos de cada entrada na calçada (as quatro bocas): escada, corrimão, totem, cobertura se houver, e para que lado a escada desce.
2. Fotos do mezanino: bilheteria, linha de bloqueios (catracas), piso, teto, pilares, comunicação visual.
3. Fotos da plataforma: se é central ou lateral, revestimento das paredes, faixa amarela, bancos, placas, altura do teto.
4. Medidas, mesmo aproximadas: profundidade (quantos lances de escada ou degraus), comprimento da plataforma (um trem de seis carros tem cerca de 130 m), largura da plataforma.
5. Planta ou esquema da estação, se existir público (mapa de acessos do Metrô).
6. Fotos do trem da Linha 2-Verde por fora e por dentro (portas, bancos, cores), para um trem genérico parecido.
7. Posição das estações Consolação e Brigadeiro em relação ao MASP (número do imóvel das entradas), para o traçado do túnel.

---

## 7. Desempenho medido

Só entram aqui números medidos no computador do Victor.

| Versão | Onde | Ultra, janela pequena | Ultra, tela cheia |
|---|---|---|---|
| v2 | Chrome | | 52 a 58 fps, resolução 60 a 77% |
| v3 | Chrome | 81 fps a 100% | 51 a 70 fps, resolução 64 a 77% (de frente para o MASP 51; vão 70 a 64%; FIESP 67 a 69%) |
| marcas + Ao vivo | Chrome | a medir | a medir |

---

## 8. Publicações

| Data | O que entrou | O que conferir |
|---|---|---|
| 27/12/2026 | v3 levada para `paulista/` | abre em azndgaf.github.io/paulista/ |
| 27/12/2026 | marcas fictícias nas posições reais, mobiliário real, modo Ao vivo, correções da v3 | ver o relatório desta etapa na conversa |
| 27/12/2026 | ROTEIRO.md, ARQUITETURA.md, CREDITOS.md e workflow de assets (primeiro lote do Poly Haven em `assets/`) | arquivos visíveis no repositório; nada muda na cena |
