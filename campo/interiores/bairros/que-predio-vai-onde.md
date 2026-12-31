# Que prédio vai onde
**Porcentagem e medida são estimativa minha, do que se conhece de cada bairro; nada foi contado em mapa.** Sai de `que_predio_vai_onde.py`.

**1. Família de fachada** (entre parênteses: aparece pouco)

| família | peças | mora em | rua | lote, m | andares | recuo, m | térreo | nunca ao lado de |
|---|---|---|---|---|---|---|---|---|
| **Casa de laje e bloco à vista** `laje` | heliopolis_*, periferia_* | Paraisópolis, Capão e Campo Limpo, Heliópolis, Grajaú, Diadema, (Baixada) | viela, ladeira, rua de bairro | 3,6 a 5,4 | 1 a 4 | 0 a 0,5 | porta na calçada, um em cada seis é comércio | muro_rico, torre_varanda, casa_moderna |
| **Casa de lote 5 x 10 com portão** `lote5` | casa_* sobre kit-portao | Paraisópolis, Capão e Campo Limpo, Santo Amaro, Interlagos, Grajaú, Diadema, (Heliópolis), (Ipiranga) | rua de bairro, ladeira | 4,5 a 5,4 | 1 a 3 | 0 | portão de garagem no alinhamento | muro_rico, torre_varanda |
| **Sobrado geminado com mureta** `geminado` | ipiranga_* | Perdizes, Pinheiros, Ipiranga, Mooca e Tatuapé, Interlagos, Santana, Baixada, (Liberdade) | rua de bairro | 5,4 | 2 | 2,5 a 4 | mureta e jardim | laje |
| **Bloco de conjunto, quatro andares** `conjunto` | palmeiral-* (peças próprias) | Capão e Campo Limpo, Heliópolis, Grajaú, (Diadema) | rua de dentro, coletora | 26 a 40 | 4 a 5 | 4 a 8 | grade em volta, térreo morado | muro_rico, torre_varanda |
| **Três andares com escada na frente** `tres` | tres_* | (Perdizes), (Pinheiros), (Paraisópolis), (Ipiranga), (Mooca e Tatuapé), (Santo Amaro), (Santana) | rua de bairro, coletora | 8,1 a 10,8 | 3 | 1,6 a 4 | soleira alta, mureta | muro_rico, laje |
| **Prédio de condomínio com guarita** `guarita` | predio_* e kit-portaria | Faria Lima, Paulista e Augusta, Jardins, Perdizes, Pinheiros, Morumbi, Ipiranga, Mooca e Tatuapé, Interlagos, Santana, (Liberdade), (Ibirapuera), (Capão e Campo Limpo), (Santo Amaro) | rua de bairro, coletora, avenida | 18 a 36 | 8 a 22 | 5 a 8 | gradil, guarita, garagem | laje |
| **Prédio de pastilha com hall** `antigo` | predio_* e hall_antigo | Paulista e Augusta, Jardins, Centro, Liberdade, Perdizes, Ibirapuera, Baixada, (Faria Lima), (Pinheiros), (Santana) | rua de bairro, coletora, avenida | 13,5 a 18 | 5 a 14 | 0 a 3 | hall no meio, sem grade ou grade tardia | laje |
| **Prédio antigo com loja embaixo** `centro` | centro_loja, centro_andar, centro_topo | Centro, Liberdade, (Paulista e Augusta) | rua do Centro, calçadão, coletora | 8,1 a 16,2 | 3 a 6 | 0 | loja | laje, muro_rico, geminado |
| **Prédio moderno do Centro** `brise` | centro_loja, centro_brise | Centro, (Paulista e Augusta) | avenida, rua do Centro | 10,8 a 27 | 6 a 24 | 0 | loja ou galeria | laje, geminado, muro_rico |
| **Sobrado de comércio** `sobrado_loja` | centro_loja + casa_janelas | Liberdade, Pinheiros, Paraisópolis, Heliópolis, Ipiranga, Santo Amaro, Santana, (Faria Lima), (Paulista e Augusta), (Jardins), (Centro), (Perdizes), (Capão e Campo Limpo), (Mooca e Tatuapé), (Interlagos), (Grajaú), (Diadema), (Baixada) | coletora, avenida de bairro | 5,4 a 8,1 | 2 a 3 | 0 | loja | muro_rico |
| **Galpão de fábrica** `galpao` | bras_* | Mooca e Tatuapé, Santo Amaro, Diadema, (Ipiranga), (Baixada) | coletora, rua de bairro perto do trem | 10,8 a 32,4 | 1 a 2 | 0 | porta de aço larga | muro_rico, torre_varanda |
| **Casa atrás de muro liso com hera** `muro_rico` | jardins_* | Jardins, Ibirapuera, (Morumbi), (Interlagos) | rua de bairro larga e plana | 18 a 30 | 1 a 2 | 5 a 8 | muro de 3,20 | laje, lote5, galpao, sobrado_loja |
| **Mansão de pedra e madeira** `casa_moderna` | morumbi_muro, morumbi_entrada, morumbi_casa | Morumbi | rua curva, ladeira | 20 a 45 | 2 a 3 | 8 a 15 | muro de pedra, portão de ripa | lote5, galpao, sobrado_loja |
| **Torre com varanda em arco** `torre_varanda` | morumbi_torre, morumbi_entrada | Ibirapuera, Morumbi, (Jardins) | avenida, rua curva | 27 a 45 | 10 a 28 | 9 a 15 | muro, portaria, jardim | lote5, geminado, galpao |
| **Torre de escritório de vidro** `vidro` | paulista_* (vidro ou aleta de concreto) | Faria Lima, Paulista e Augusta, (Pinheiros), (Santo Amaro) | avenida | 30 a 60 | 14 a 30 | 5 a 12 | praça aberta, saguão alto | laje, lote5, geminado, muro_rico |
| **Torre nova de vidro claro** `torre_nova` | farialima_torre (uma por quarteirão), farialima_andar, farialima_praca: banco, arvore, cafe | Faria Lima | avenida | 38 a 70 | 12 a 28 | 10 a 18 | praça aberta, café, saguão de 6,80 | laje, lote5, geminado, muro_rico, galpao |
| **Prédio de praia, alguns tortos** `praia` | praia_* | Baixada | avenida da praia, rua de trás | 16 a 27 | 8 a 18 | 3 a 6 | pilotis, jardim | laje, galpao |

**2. Bairro**

| bairro | as três que mandam | o resto | a cara do lugar |
|---|---|---|---|
| **Faria Lima** | torre_nova 50%, vidro 25%, guarita 15% | sobrado_loja, antigo | só na avenida: vidro claro, praça com café e árvore; a uma quadra dali já é Pinheiros ou Jardins |
| **Paulista e Augusta** | antigo 40%, guarita 20%, vidro 20% | brise, centro, sobrado_loja | Augusta: antigo e sobrado com loja, colados, descendo a ladeira. Na avenida Paulista a conta é outra: vidro 60%, brise 25%, antigo 15% |
| **Jardins** | muro_rico 45%, antigo 25%, guarita 20% | sobrado_loja, torre_varanda | muro com hera e copa de árvore fechando a rua |
| **Centro** | centro 40%, brise 35%, antigo 20% | sobrado_loja | cimalha antiga colada em lâmina de concreto |
| **Liberdade** | sobrado_loja 40%, antigo 30%, centro 20% | guarita, geminado | sobrado de loja com placa em pé |
| **Perdizes** | guarita 45%, antigo 20%, geminado 20% | tres, sobrado_loja | prédio com guarita em ladeira forte, sobrado que sobrou no meio |
| **Pinheiros** | guarita 30%, geminado 25%, sobrado_loja 25% | tres, vidro, antigo | sobrado que virou bar encostado em prédio novo |
| **Ibirapuera** | muro_rico 50%, torre_varanda 25%, antigo 15% | guarita | casa plana e verde, prédio raro e largo |
| **Morumbi** | torre_varanda 45%, casa_moderna 35%, guarita 15% | muro_rico | pedra, ladeira e torre isolada |
| **Paraisópolis** | laje 75%, lote5 12%, sobrado_loja 10% | tres | laje sobre laje no morro, com a torre do Morumbi atrás |
| **Capão e Campo Limpo** | lote5 40%, laje 25%, conjunto 15% | sobrado_loja, guarita | portão de lata e laje com varal |
| **Heliópolis** | laje 75%, sobrado_loja 12%, conjunto 8% | lote5 | tijolo à vista, fio por cima, comércio em toda porta |
| **Ipiranga** | geminado 45%, sobrado_loja 20%, guarita 15% | tres, galpao, lote5 | fileira de sobrado com telhado e mureta |
| **Mooca e Tatuapé** | geminado 30%, galpao 25%, guarita 25% | sobrado_loja, tres | galpão de tijolo pintado; no Tatuapé, a torre nova |
| **Santo Amaro** | sobrado_loja 30%, galpao 25%, lote5 20% | guarita, vidro, tres | comércio de calçada cheia, galpão perto do rio |
| **Interlagos** | lote5 40%, geminado 20%, guarita 20% | muro_rico, sobrado_loja | casa baixa e muro comprido; perto da represa, casa grande |
| **Grajaú** | lote5 40%, laje 30%, conjunto 18% | sobrado_loja | o Residencial Palm Lame no meio de lajes |
| **Santana** | geminado 35%, guarita 30%, sobrado_loja 20% | tres, antigo | sobrado em ladeira, prédio nas partes altas |
| **Diadema** | lote5 35%, galpao 25%, laje 22% | sobrado_loja, conjunto | fábrica e casa na mesma rua |
| **Baixada** | praia 50%, antigo 20%, geminado 15% | laje, sobrado_loja, galpao | parede de prédios na praia, um ou outro torto; galpão no porto |

**3. O que muda**

- **Esquina:** Sempre comércio em coletora e avenida; em rua de bairro, uma em cada três. Centro: `esquina_*`, chanfro de 1,80. Periferia: `sobrado_loja` com portas nas duas ruas. Bairro rico: nunca loja, o muro dobra.
- **Frente do metrô, até 150 m:** `sobrado_loja` e `centro` sobem para metade dos lotes, sem recuo; no resto, `guarita` ou `vidro`. Nada de `muro_rico`, `casa_moderna` ou `laje` na mesma face.
- **Beira de parque, primeira fileira:** O mais alto que o bairro tem, com varanda virada para o verde: `torre_varanda` ou `antigo`. Sem galpão nem loja, só quiosque dentro do parque. Exceção: na represa, a beira é casa e mato.
- **Embaixo e ao lado do viaduto:** Primeira fileira cega ou fechada: `galpao`, `sobrado_loja` com porta baixada, lateral de prédio. Nenhuma sacada a menos de 8 m da pista. Embaixo: estacionamento, quadra, depósito.
- **Vizinho que não combina:** A coluna "nunca ao lado" vale para o mesmo lado da rua. Do outro lado da rua, ou de fundos, pode: Morumbi e Paraisópolis se encostam assim.
- **Contra a repetição:** Nunca três iguais seguidos com a mesma cor; exceção: `geminado` e `conjunto`, que nascem em fileira. Altura do vizinho muda ao menos um andar em `laje`, `antigo` e `brise`.
