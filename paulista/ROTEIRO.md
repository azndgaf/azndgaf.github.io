# Roteiro do projeto Paulista

Endereço publicado: https://azndgaf.github.io/paulista/

Lista viva de tudo o que foi pedido, alinhada ao [PROMPT-MESTRE.md](PROMPT-MESTRE.md).
Estados: **feito**, **em andamento**, **pendente**. Regra: uma etapa pequena por publicação,
conferida antes de seguir, com o aviso do que olhar. Quem confere é o Claude no Chrome, no
computador do Victor (Ryzen 5 5600X, RTX 2060 6 GB, ultrawide 34").

Limite que vale para todas as etapas: o ambiente em que o código é escrito não tem placa de
vídeo. Ali dá para ver as imagens e achar erros, mas **não dá para medir fps de verdade**.
O fps de cada etapa é o do benchmark (tecla B) rodado no computador do Victor, e entra na
seção 8.

---

## 1. Pedidos, na ordem em que chegaram

| # | Pedido | Estado |
|---|---|---|
| 0a | Cena navegável da Paulista (MASP, FIESP, Trianon), noite de chuva, a pé e de drone | feito (v1 a v3) |
| 0b | Teleportes 1 a 5, contador de fps fora do canto inferior direito, colisão do drone com árvores | feito (v3) |
| 0c | Plantas dos prédios do OpenStreetMap com crédito na tela | feito (v3) |
| 0d | Pelo menos 5 interiores em que dê para entrar | pendente (fase 7) |
| 1 | Projeto em `paulista/` no azndgaf.github.io, sem mexer no que já existe | feito |
| 2 | Recursos profissionais com licença livre e arquivo de créditos | em andamento (seção 5) |
| 3 | Modo Ao vivo com hora e tempo reais, fonte e hora na tela; Noite de chuva selecionável | feito; conferido com o serviço real em 27/12/2026 |
| 4 | Marcas fictícias originais, sem imitar marca real e sem repetir no quarteirão | feito (56 marcas); conferência de perto pendente |
| 5 | Cada negócio na posição real; bancas, metrô e pontos de ônibus como mobiliário | feito (seção 6) |
| 6 | Metrô fiel e trem funcional entre Consolação, Trianon-MASP e Brigadeiro | pendente (fase 9) |
| 7 | Documentação e base pronta para crescer | em andamento (ARQUITETURA.md feito; gerador de trecho e chunks na fase 11) |
| 8 | Dirigir os carros | pendente (fase 8) |
| 9 | ROTEIRO.md com todos os pedidos e publicação em etapas pequenas | feito, permanente |
| 10 | Art bible e orçamento técnico registrados | feito (PROMPT-MESTRE.md, seções 10 e 11) |
| 11 | Direção para pessoas e para veículos; fontes de carros; decisão de liberar as réplicas | registrado (PROMPT-MESTRE.md, seções 4 e 5) |
| 12 | Hiper-realismo de perto como requisito; pipeline de pessoas com Blender headless | registrado (regra 8 e seção 4 do PROMPT-MESTRE); execução na fase 3 |
| 13 | PROMPT-MESTRE.md como documento único, e ROTEIRO.md alinhado a ele | feito |
| 14 | Ferramentas de teste sem mouse | feito (fase 1) |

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
| Letreiros não conferidos de perto | setas giram a câmera; `?x=&z=&yaw=` leva a qualquer ponto |
| Braço erguido sem guarda-chuva quando não chove | corrigido: sem chuva o braço desce |

Ferramentas de teste (detalhe em ARQUITETURA.md):
- [x] Setas giram a câmera; WASD anda
- [x] Atalhos: N noite, L ao vivo, C próximo clima de teste, O/P hora -1/+1, T travar/destravar qualidade, 7/8/9 Baixa/Média/Ultra, G depuração, B benchmark, H esconder painéis, U gravar o endereço da vista, M soltar o mouse
- [x] Parâmetros no endereço: `ir`, `x`, `y`, `z`, `yaw`, `pitch`, `drone`, `modo`, `hora`, `q`, `res`, `auto`, `entrar`, `hud`, `debug`, `bench`, `mouse=livre`
- [x] Benchmark: 5 pontos por preset, resolução travada em 100%, fps médio, pior 1% e tempo de GPU por quadro
- [x] Painel de depuração: draw calls, triângulos, tempo de quadro, tempo de GPU, resolução, posição
- [x] Qualidade automática com aviso e trava

### Fase 2. Luz e materiais: **em andamento**
- [x] 2.1 Luz de LED branco frio nos postes e céu noturno escuro com brilho urbano discreto (era alaranjado). Só cores: não muda o custo por quadro.
- A etapa 2.2 mexe no shader do chão, que pesa no fps; por isso só entra depois do benchmark da fase 1, para haver número de comparação.
- [ ] 2.2 Texturas PBR fotografadas no asfalto, na calçada e no vão (já baixadas), com quebra de repetição e máscara de umidade
- [ ] 2.3 HDRI nos reflexos (noite) e no céu (dia)
- [ ] 2.4 Sombras em cascata no modo dia; sombra de contato e oclusão de ambiente em tela
- [ ] 2.5 Letreiros e vitrines que iluminam a calçada e a rua
- [ ] 2.6 Reflexo em tela (SSR) nas poças e fachadas
- [ ] 2.7 Anti-aliasing (SMAA ou TAA), LUT de cor, profundidade de campo sutil
- [x] Aberração cromática quase nula; ACES com exposição por modo

### Fase 3. Pessoas: pendente
- [ ] Pipeline do LOD próximo: Blender headless no GitHub Actions, MPFB2/MakeHuman ou Vitruvian Project, GLB com LODs
- [ ] Rocketbox convertido para LOD médio e distante; animações por retarget
- [ ] Elenco, figurino, guarda-chuvas, acessórios, cachorro na guia
- [ ] Animações e mistura; pés sem deslizar
- [ ] Closes de rosto no relatório de cada etapa

### Fase 4. Veículos: pendente
- [ ] Conferir licença modelo por modelo em `pedrosoandre/carros` (só CC BY) e retirar emblemas e nomes
- [ ] Tela de créditos dentro do jogo
- [ ] Frota, ônibus (alguns articulados), motos de entrega, táxis brancos, viaturas com identificação fictícia
- [ ] Materiais, luzes, rodas, limpador, spray; LODs

### Fase 5. Vegetação, mobiliário, pichação e set dressing: pendente
- [ ] Árvores com modelo de verdade; floreiras grandes de concreto com palmeiras
- [ ] Mobiliário completo; ambulantes com guarda-sol amarelo; gradis do canteiro
- [ ] Pixo e grafite originais, na densidade da avenida
- [ ] Decalques de chão (remendos, óleo, faixas gastas)
- Já existe em versão simples: bancas, entradas do metrô, pontos de ônibus, canteiros, bicicletários, placas, totens, base comunitária, posto de informações, estátua.

### Fase 6. Fidelidade dos hero assets: pendente
- [ ] MASP: caixa de vidro com montantes escuros e laje de concreto aparente; vermelho só nos quatro pilares e nas duas vigas; desenhos curvos claros no piso do vão (hoje a fachada está em painéis creme, o que está errado)
- [ ] Canteiro central: ciclovia vermelha com linha amarela e bordas brancas, gradis, postes altos de vários braços
- [ ] FIESP; casarões com jardim e grade; nº 1811 como casarão baixo, colorido e recuado
- [ ] Prédios: pele de vidro verde ou azulada, concreto em faixas, pedra bege, torres de antena treliçadas; silhuetas de fundo menos chapadas

### Fase 7. Interiores e portas, pelo menos 5 prédios: pendente
- [ ] Vitrines com interior montado e visível da calçada (hoje são salas quase vazias)
- [ ] Portas que abrem; entrar e sair

### Fase 8. Dirigir: pendente
### Fase 9. Metrô entre as três estações: pendente (referências na seção 7)
### Fase 10. Sistemas de mundo vivo e atividades: pendente
- Em aberto, por decisão do Victor: tom da polícia, perseguição e nível de procurado.
- [ ] Avenida aberta só para pedestres aos domingos e feriados

### Fase 11. Expansão: pendente
- [x] ARQUITETURA.md
- [ ] Gerador de trecho a partir do OpenStreetMap; chunks com streaming; registro de assets e marcas; hero assets por região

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
| fase 1 | benchmark (B) | a medir | a medir |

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
