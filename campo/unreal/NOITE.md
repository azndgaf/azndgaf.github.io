# A noite de verdade (Victor, 29/12: "onde realmente é escuro, o quanto a lua ilumina, o quanto cada luz ilumina")
Direção. Três fontes: uma foto real de esquina paulistana na chuva, que o Victor mandou (medida ponto a ponto; não vai para o repositório porque não sabemos de quem é), a pesquisa sobre olho e luz, e o que se publicou sobre o GTA 6. **[F]** tem fonte, no fim. **[M]** eu medi. **[E]** é estimativa minha: ajuste no olho.

## A régua de ouro: a chuva de São Paulo filmada em 4K (29/12, 5h50)
Caminhada real de 2h37 pela região da Paulista, noite, chuva. Quinze quadros vistos, cinco medidos; a nossa foto `ordem5-noite-esquina.jpg` na **mesma conta**. Brilho de 0 a 255. **Essa rua é mais bonita que qualquer quadro do GTA 6 que eu vi. É ela que a gente persegue.**

| | R/B | escuro (10%) | meio (50%) | claro (90%) | pico (99%) |
|---|---|---|---|---|---|
| **Céu real** | 1,0 a 1,4 | 10 a 16 | 30 a 51 | 75 a 100 | 158 a 206 |
| Céu nosso | 1,05 | 17 | 37 | 60 | 218 |
| **Chão real** (40% de baixo) | 1,1 a 1,3 | 12 a 20 | **29 a 58** | **87 a 130** | **137 a 250** |
| **Chão nosso** | 1,06 | 9 | **21** | **39** | **90** |

**O céu está certo. O chão está três vezes mais apagado do que devia.** É isso que ainda separa a foto da vida real. Hoje só a poça reflete, como espelho recortado, e o resto do asfalto é fosco como se estivesse seco. Na rua de verdade **o asfalto inteiro está molhado** e cada luz vira uma coluna larga, comprida e **granulada**, que vem do pé da luz até o pé de quem olha.

**Como chegar lá:**
1. **Asfalto molhado inteiro, com GRÃO.** Provei a conta com as nossas texturas: `fotos/chao-molhado-prova.jpg`, em cima a receita antiga, embaixo a nova. **A nova dá 5 / 47 / 137 / 229: é a rua real.** Valores em `exporta/materiais/RECEITA.md`, seção 3: rugosidade **0,12**, normal **2,6**, pouca poça e sem recorte.
2. **Quase todo esse brilho é luz direta, não Lumen.** Sai do especular de cada lâmpada na normal da pedra, e é barato. Por isso vitrine, letreiro, semáforo e lanterna **têm de ser luz de verdade** (retangular ou foco), com *Specular Scale* 1; emissivo sozinho não acende o chão.
3. **Para o grão sobreviver na Unreal:** na textura da normal do asfalto, **desligue** o *Composite Texture* que soma a normal na rugosidade (ele apaga o grão) e ponha *LOD Bias* -1. De 12 a 25 m troque aos poucos para rugosidade 0,28 e normal 1, senão fervilha. *Source Radius* do tamanho real: poste 12 cm, farol 6. Se ferver em movimento, desça a normal para 2,0 antes de mexer na rugosidade.
4. **Luz que não chega ao chão não brilha nele:** semáforo, letreiro, vitrine e lanterna precisam ser luz de verdade, com alcance de 15 a 25 m, sem sombra os pequenos. O verde do semáforo pinta uma coluna de 4 m.
5. **Faixa, guia e piso tátil** continuam claros e foscos por cima, gastos, comidos na trilha do pneu.
6. **O fim da rua é mais claro que o meio**, uma bruma cinza com luzes boiando. Resolve o vazio do fim do mapa: névoa que clareia de 40 m em diante, e meia dúzia de pares de farol e pontos de cor lá no fundo.
7. **A chuva quase não aparece.** Só risca na frente de uma lâmpada, curta, 5 a 15 cm, fina e transparente. As nossas são traços brancos compridos na tela inteira: corte 80%, e ponha no chão os **pingos: coroinha e anel**, milhares, visíveis nos trechos claros.
8. **Gota no carro:** capô preto coberto de conta d'água, cada uma com um ponto de luz. É normal de gota mais rugosidade 0,05, no material da lata.
9. **Sujeira:** folha amarela molhada em volta da árvore, sacola rasgada na raiz, papel colado na guia. Tapume e porta de aço: **cada gomo tem o seu fio de luz**.
10. **Árvore:** folha miúda (4 a 8 cm), acesa por dentro perto da lâmpada, recorte preto no resto. As da foto têm folha grande demais; use `exporta/rua/arvore`.
11. **Tem gente:** 2 a 6 pessoas por quadro mesmo na chuva, um terço de guarda-chuva, alguém parado debaixo da marquise no celular.

**Como trabalhar:** uma mudança por vez, a mesma câmera, `mede-noite.py`, compare com a tabela. **Pare quando o chão tiver meio acima de 30, claro acima de 85 e pico acima de 140, com o céu onde está.** Não suba a exposição para chegar lá: isso clareia o céu e mata a noite.

## 0. O que os vídeos mostraram (29/12, 3h: 9 vídeos, uns 100 quadros pausados e medidos no navegador)
**Isto vale mais que o resto do arquivo quando os dois discordarem.** Só olhamos e medimos; nenhum quadro foi salvo nem entra no projeto.

| Mediana de cada grupo ou faixa | meio (mediana) | 95% | 99% | tela abaixo de 10% | verm./azul no escuro |
|---|---|---|---|---|---|
| **Augusta e Paulista a pé, chuva** (2 vídeos) | 0,004 a 0,014 | 0,07 a 0,27 | 0,2 a 0,8 | 45 a 80% | **0,9 a 1,3** |
| Paulista de carro, chuva | 0,000 a 0,015 | 0,03 a 0,42 | 0,1 a 1,0 | 43 a 87% | **0,7 a 1,2** |
| **"Brilho real a olho nu"** (autor marcou na escala de ISO) | **0,005** | **0,08** | **0,30** | **62%** | 1,2 |
| GTA 6 a pé, chuva | 0,008 a 0,036 | 0,04 a 0,36 | 0,05 a 0,9 | 5 a 65% | 0,7 a 1,2 |
| GTA 6 de carro, seco | 0,005 a 0,014 | 0,03 a 0,7 | 0,2 a 1,0 | 40 a 83% | 0,4 a 1,1 |
| **Nossa (4ª ordem)** | 0,004 a 0,023 | 0,16 a 0,59 | 0,5 a 0,8 | 25 a 69% | **2,3 a 2,5** |

**O brilho nosso está perto. A cor é que está fora de tudo o que existe.**

**A exposição do olho, com número:** o vídeo da escala filmou a mesma rua a F4, 1/60, e escreveu "brilho a olho nu" em ISO 2500. Dá **EV100 = 5,3**. É o julgamento de uma pessoa, mas é o melhor que achamos. **Use EV100 fixo entre 4,8 e 5,3**; celular clareia para 3,5 a 4,3 e por isso foto de celular mente para mais.

**As doze regras que saíram dali:**
1. **A noite não tem uma cor, tem ilhas.** Base cinza fria. Em cima dela, uma ilha por lâmpada: poste branco, um poste velho quente, vitrine azulada, neon rosa, semáforo. Uma ilha não tinge a outra. No GTA 6 é igual: o parque é âmbar, a rua ao lado é cinza.
2. **Um lado da calçada quase sempre é preto.** Loja fechada, muro e portão à noite somem; lê-se só a quina e o que a luz raspa.
3. **Gente é silhueta** contra vitrine e farol, com um fio de luz no ombro molhado.
4. **Cada luz faz um risco comprido no chão, embaixo dela, até o seu pé.** Dez luzes, dez riscos, cada um da sua cor. Quebrado em pontos no asfalto; **no piso de ladrilho o desenho inteiro da pedra aparece brilhando** com o rejunte escuro.
5. **Faixa de pedestre e guia são foscas** e leem claras sobre o preto.
6. **Farol de frente na chuva forte acende o ar:** a imagem inteira sobe 5 vezes (mediana de 0,013 para 0,073) e a rua vira véu dourado ou branco; passou o carro, volta em menos de 1 s. Névoa volumétrica **ligada ao farol**, não fixa.
7. **Copa de árvore só é verde perto da lâmpada**; o resto é recorte preto contra o céu.
8. **Céu:** carvão, com nuvem só um pouco mais clara. Nunca roxo, nunca marrom.
9. **De dentro do carro:** cabine preta, painel aceso, e **as gotas do para-brisa viram centenas de pontos em volta de cada lâmpada**. O limpador deixa arcos finos riscados que brilham. Vermelho do freio da frente pinta o capô e o asfalto.
10. **Farol nosso:** mancha que começa perto do para-choque, forte até uns 25 m e some; faixa pintada, placa e olho de gato **devolvem a luz e estouram**. O carro de trás acende a traseira do nosso.
11. **Luz pequena até o fim da rua.** Sempre. Janela acesa: poucas, e quase todas de cor diferente.
12. **Só com lua:** quase sem cor, contraste baixo, gente em recorte. Câmera precisou de ISO acima de 100 mil: a olho nu é quase nada.

**Onde dá para ganhar do GTA 6:** nos quadros a pé que vimos, o chão molhado dele é discreto, mais fosco que o da Augusta de verdade. **O nosso trunfo é o asfalto.** Capriche no item 4 acima de qualquer outro.

**Vídeos** (YouTube, para o PC só olhar, se puder): Augusta na chuva a pé `B3bDnT2s-vw`; *Sao Paulo. Night Rain. 4K Walk* `WeJ5bbpR_7M` (veja 40:00, 51:40 e 51:50); Paulista de carro `5ZAM7KwWHcc` (8:00 e 29:00); Zona Leste à Paulista `XJxwFOC5wVQ`; escala de ISO `gpadRSEHfWA` (2:09); lua `qOencBlvFrc`; GTA 6 `HQvJ-AIxOz4`, `CUamH_acGmQ`, `WgsrRHyp8iE`.

## 1. O que está errado hoje [M]
| | Foto real | Nossa noite |
|---|---|---|
| **Cor do asfalto aceso** (R:G:B) | 1 : 0,93 : 0,90, quase cinza | **1 : 0,56 : 0,26, caramelo** |
| Vermelho sobre azul na parte escura | 1,55, e só por causa de um semáforo vermelho | 2,3 a 2,9 sem semáforo nenhum |
| **Quanto o brilho do chão molhado se quebra** | **0,87** | 0,36 na calçada, 0,48 na rua |
| Tela quase preta (abaixo de 10%) | 35% | 25% a 69%, muda demais de foto para foto |
| Meio da imagem (mediana linear) | 0,018 | 0,004 a 0,023 |

**A nossa noite é marrom.** Parte é erro da Direção: a ordem 2 pediu nuvem laranja, que é a cidade da lâmpada de sódio. Hoje a luz é LED: **nuvem cinza neutra**. Prova na nossa própria foto, só trocando a cor: `fotos/noite-cor-antes-depois.jpg` (a de baixo passou um pouco do azul; o alvo fica entre as duas, mais perto da de baixo).

## 2. Quanto cada luz ilumina
Ponha **valor físico em tudo e uma exposição só**. Se estoura, mexa na exposição, **nunca** na lâmpada: baixar uma por uma (os 4,5% da quitanda) quebra a proporção, e é a proporção que o olho reconhece.

| Fonte | No chão ou na superfície | Cor | |
|---|---|---|---|
| Noite sem lua, céu limpo, fora da cidade | 0,002 lux | | [F] |
| **Lua cheia, céu limpo** | **0,1 a 0,3 lux** | 4100 K; o azul é do olho, não dela | [F] |
| **Nuvem de cidade grande, chovendo** | **0,3 a 1 lux, mais que a lua** | cinza neutro | [F] |
| Rua local, entre dois postes | 1 a 4 lux | | [F] |
| Rua pequena, média | 3 a 5 lux | | [F] |
| **Rua da demo, debaixo do poste** | **20 a 30 lux** | **4000 K; um em cada seis, velho, 2200 K** | [F]/[E] |
| Avenida bem acesa | 30 lux | 4000 a 5000 K | [F] |
| Loja popular, dentro | 300 a 500 lux | 4000 a 6500 K | [E] |
| Calçada em frente à vitrine | 30 a 80 lux, cai pela metade a cada 1,5 m | a da loja | [E] |
| Apartamento aceso visto da rua | 50 a 150 lux dentro | 2700 a 6500 K misturado; TV azulada tremendo | [E] |

| O que brilha (nits) | | |
|---|---|---|
| Farol baixo halógeno, 4300 K no vidro | 5.000 a 9.000 | [F] |
| Farol baixo LED, 5000 a 6500 K | 10.000 a 20.000 | [F] |
| Lanterna / freio | 1.000 a 3.000 / 3.000 a 8.000 | [F] |
| Semáforo | 3.100 a 5.000 | [F] |
| Letreiro de lona com luz atrás | 150 a 400 | [E] |
| Lâmpada do poste, olhando para ela | mais de 20.000 | [E] |

- **A lua não aparece na chuva.** Só serve no mapa de noite limpa, e lá ela é **80 vezes mais fraca** que o poste: só se nota onde não chega lâmpada (terreno, beco, quintal, laje).
- **Farol:** 700 a 1.200 lm por lâmpada halógena [F]. Facho com corte reto em cima e degrau à direita; forte até uns 25 m, some perto de 40 m, **não** a parede toda.

## 3. Exposição
Travada, **a mesma para a rua toda**, com alvo na imagem e não no número: mediana 0,006 a 0,015; 95% em 0,08 a 0,27; 99% em 0,3 a 0,7; estourado abaixo de 1%; 45 a 65% da tela abaixo de 10% (linear nas primeiras, sRGB nos 10%). **EV100 entre 4,8 e 5,3** (seção 0). Vitrine estourando: *Local Exposure* em realce perto de 0,75.
- **Balanço de branco da câmera em 4300 K.** Em 6500 K, toda lâmpada quente vira caramelo. Confira se a cor da luz não está sendo aplicada duas vezes (temperatura **e** Light Color) e se a cor do asfalto e do concreto é cinza: a lâmpada diz 4000 K e o chão está saindo com 2200 K.
- **Entrar e sair da loja:** só aí a exposição anda, até 1,5 EV, em 0,6 s para o claro e 1,5 s para o escuro.
- **Farol na cara:** véu claro na tela toda e contraste baixo; volta em **0,8 s** [F]. É o tempo medido para gente jovem. Nada de 20 s cego.

## 4. O olho no escuro
O olho de rua à noite trabalha no meio do caminho entre cor e cinza (0,005 a 5 cd/m²) [F]. Um material de pós-processo só:
- Abaixo de uns 0,1 cd/m², **a cor some aos poucos**, até 60% no mais escuro. Vermelho apaga primeiro, azul fica [F].
- O escuro puxa de leve para o azul: 0,86 / 0,98 / 1,22. Se der para perceber que é azul, passou.
- No mais escuro, **perde detalhe fino**, sem borrão visível. **Preto de verdade existe:** vão de porta, embaixo de carro, copa de árvore. Não levante sombra para "ficar jogável"; quem ajuda é silhueta contra chão molhado.
- Sem grão de câmera, sem vinheta, sem aberração.

## 5. Chão molhado: o que mais vende a noite
Na foto, o asfalto **na mancha** do poste é **43 vezes** mais claro que o asfalto fora dela [M]. Molhado não é "mais claro": é **mais preto em volta e mais aceso na mancha**.
- **A mancha é comprida, na sua direção, e feita de milhares de pontinhos**, porque cada pedra aponta para um lado. A nossa é uma poça lisa. Pedra de fora da água: rugosidade 0,25 a 0,45 com a normal forte. Água parada só no fundo: 0,03. Misture pela **altura** da textura.
- Semáforo vermelho pinta uns 8 m de rua. Freio, 4 a 5 m. Letreiro também. **A cor da noite vem do chão.**
- Faixa de pedestre molhada quase não brilha: fica cinza-claro fosca no meio do espelho.
- Correnteza rasa na sarjeta, com o brilho andando. Gota cria coroa e anel; perto do poste, centenas.

## 6. O ar
Embaixo do poste a chuva sai **10 vezes** mais clara que o céu ao lado [M]: um cone de riscos finos. Fora dele, invisível. Halo macio na lâmpada, um pouco esticado; quanto mais longe, mais névoa. **Lâmpadas até o horizonte:** a foto tem nove postes seguidos sumindo na rua, e quem analisou o GTA 6 destacou a mesma coisa [F]. A nossa acaba num tapume. Ponha mais 10 a 15 pontos de luz de mentira (só brilho e reflexo comprido, sem luz de verdade), farol e lanterna ao longe, e prédio com 8% das janelas acesas, cada uma de uma cor. Custa quase nada.

## 7. O que o GTA 6 faz e o que dá para nós
Pelo que se publicou da análise da Digital Foundry (resumos escritos) e do que vimos em três vídeos de jogo: luz que rebate e reflexo por *ray tracing* em todos os consoles; no PS5 comum a sombra direta ainda é mapa de sombra; cerca de 1440p a 30 quadros; e ainda assim tem ruído quando a porta abre para sala escura, e uma atualização teve de consertar sombra piscando.
- **O nosso Lumen é a mesma ideia.** O que falta é proporção, cor e chão, e isso não custa placa.
- **Teste de uma hora: *MegaLights*.** Feito para muita luz com sombra; se rodar na 2060 a menos de 3 ms e sem ferver, **acaba com a troca de sombra entre postes**. Se não, fique com os quatro em rampa. Meça e escreva.
- Nada dele se copia: nem cena, nem placa, nem cor de Miami. Nossa noite é branca de LED, com ilhas quentes e vermelho no asfalto.

## Pronto quando
Uma foto da esquina, sem carro nosso, com poste, semáforo vermelho e vitrine, cujos números caiam nas faixas da seção 3 (`campo/unreal/mede-noite.py foto.jpg`), e outra de um ponto **sem** poste, onde só se vê silhueta. Perda máxima: 4 fps.

**Fontes:** documentação de iluminação do BeamNG (nits, lux, EV); Reeves, Grayhem e Hwang 2018, *Rapid Adaptation of Night Vision*, PMC5787096; polab.se, *Mesopic photometry*; Kyba e outros sobre luz da lua e céu de cidade; NBR 5101 e Manual de Desenho Urbano de SP; resumos da Digital Foundry em neogaf.com e ben3d.ca. Parte lida só em trecho de busca.
