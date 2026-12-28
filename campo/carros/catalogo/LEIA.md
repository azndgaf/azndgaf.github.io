# Catálogo de carros autorais, lote 1 de 150 (50 carros)

**50 de 50 prontos.** Arquivos: `carros.json` (um objeto por carro), `montadoras.json` (12 montadoras com emblema em polígonos), `extras.json` (ônibus, micro e moto, para a física e o trânsito), `FONTES.md` (endereços e o que não foi confirmado), `valida.py` (confere tudo).

## Eixos e unidades
- Silhueta: milímetros, **origem no centro do eixo dianteiro e no chão**; x positivo para a frente, negativo para trás; z para cima.
- Limites de farol, grade e lanterna: y a partir do meio do carro (um lado só), z a partir do chão.
- Para o ateliê (`campo/carros/hatch.py`, metros, origem no meio dos eixos): `x_m = x/1000 + entre_eixos/2000`, `z_m = z/1000`. Então `ed = entre_eixos/2000`, `et = -ed`.
- `raio_roda_mm` é o raio livre do pneu, calculado pela medida (`rz` no ateliê, desconte uns 3% de peso em cima).

## Como ler um carro
- **O que pode copiar do real:** só proporção e medida geral. **O que não pode:** as peças listadas em `o_que_muda`. Em caso de dúvida vale a coluna `no_jogo`.
- `inspirado_em` cita marcas reais só para pesquisa. Nada disso vai para o jogo, para nome de arquivo nem para textura.
- `silhueta.corte_portas`: arestas de frente e de trás de cada porta na altura da maçaneta; perto da caixa de roda o corte real faz a curva do para-lama.
- `portas` conta a tampa traseira nos hatches e SUVs (3 ou 5), como se fala na rua; nos furgões conta só as laterais; sedã, cupê e picape não contam a tampa.
- `perfis.png`: os 50 perfis desenhados direto dos números da silhueta, só para conferir proporção.
- `estado_tipico`: chance em % de cada variação; o que falta para 100 é o carro comum, limpo.
- Física para o dev: `tipo` (0 hatch, 1 sedã, 2 SUV, 3 ônibus; os códigos novos 5 picape, 6 furgão ou van, 7 cupê e 8 caminhão são proposta minha), `massa` (kg), `cv`, `rpm_cv`, `torque` (kgfm), `rpm_torque`, `tracao`, `marchas`, `pneu`, `abs`, `cx`.
- `peso_no_transito`: soma 1 nos carros já entregues, então **muda a cada lote até fechar os 50**. Conta: frota registrada em SP (out/2026) x sobrevivência pela idade x afinidade com a Paulista. Os dois últimos fatores são estimativa minha. A frota registrada inclui carro que já virou sucata sem baixa.
- `raridade`: 1 em todo quarteirão, 2 comum, 3 aparece todo dia, 4 vira o pescoço, 5 evento.
- Placa: Mercosul em carro novo ou transferido; os antigos podem manter a cinza.

## Fichas de modelagem (`seis.json`)
- Quatro modelos que não saem do molde de hatch ou sedã: `vicinal` (picape), `lotado` (ônibus), `lotacao` (micro), `street160` (moto). Os dois SUVs saem do molde de hatch e estão em `acabamentos.py`.
- Em cada um: medidas, `perfil` (lado), `secao` (frente), `planta` (cima), vidros, cortes de porta, peças de frente e traseira com material, o que se move e em que eixo, e o que muda do real. Desenho em quatro vistas: `fotos/desenho-ID.png`, feito com os mesmos números.
- Mesmos eixos da silhueta. y positivo é a direita do carro.

## Modelos que não saem do molde comum
- `picape.py`: cabine do molde de hatch, caçamba e tampa próprias. Liga sozinho ao importar `acabamentos.py` e só age em quem tem `c['cacamba']`.
- `contato.py`: forma de contato e pontos de pega desses modelos e dos carros do ateliê (nestes, depois do `faz_ficha.py` e do `entrega.py`). `python3 catalogo/contato.py ID`, depois do `faz_proprio.py`, grava `ID-contato.json`.
- `moto.py` (moto) e `onibus.py` (ônibus e micro): malha própria. `python3 catalogo/faz_proprio.py ID` gera, `python3 catalogo/entrega_propria.py ID` exporta. `leve.py` refaz o mesmo desenho com menos triângulos para os níveis de longe (precisa de `pip install fast-simplification`).
- `prontos/`: GLB em cinco níveis e ficha, no mesmo contrato de `campo/carros/prontos`.

## Porta-malas (`malas`)
- Mesmo formato do `prontos/tor-quintal.json`: metros, **x esquerda, y cima, z frente**, origem no chão e no meio dos eixos (não é o eixo da silhueta).
- `litros` vem da ficha do carro real quando há `fonte_litros`; o comprimento é o que fecha esse volume dentro da silhueta. `estimado` diz o que é conta minha. No `tor-quintal` tudo foi medido na malha.
- `z` é [parede do fundo, parede da porta]. `encaixe_bolsa` é o centro da base de cada bolsa e `giro_bolsa` é 90 quando ela entra de comprido.
- `encaixe_arma_max` diz quanto comprimento cabe em **cada** posição: entre as caixas de roda cabe menos que junto da porta.
- `tampa`: `sobe`, `desce` (caçamba), `folhas` ou `capo`, com eixo e graus. `xbanco_t` é onde o banco de trás do ateliê precisa ficar para dar esse volume.
- `malas.png`: vista de cima e de lado, desenhada com esses números.

## Medido ou estimado
`fonte: medido` quer dizer que peso, potência, 0 a 100 e final vieram de ficha publicada. `estimado.campos` lista, carro a carro, tudo que é estimativa minha. **Todas as silhuetas e os limites de farol, grade e lanterna são estimativa de proporção**, conferida em desenho de perfil, não medição de blueprint.

## Montadoras
| Montadora | Lugar que ocupa | Marca de família |
|---|---|---|
| Doppelgänger | alemã popular de volume | Tudo vem em par: dois copos por farol, dois filetes por grade, duas luzes por lanterna |
| Fiasco | italiana popular, picapes e furgões | O degrau de 18 mm: a linha do capô, a coluna C ou a caçamba sempre desce um patamar |
| Kaassouffle | americana popular e sedãs grandes | Meia-lua: entrada de ar, puxador da tampa e recorte da lanterna são semicírculos |
| Vau | americana popular que foi embora | Linha d'água: saia em segunda cor até 260 mm do chão em todos os modelos |
| Kazan | japonesa dos sedãs | Grade em cratera: trapézio de boca larga com borda superior serrilhada em três picos |
| Origami | japonesa que não quebra | Dobra seca: superfície plana e quina viva, raio máximo de 6 mm nos vincos |
| Myownnight | coreana de garagem de prédio | Luz diurna em lua minguante, arco de 200° com 9 mm de espessura |
| Perrengue | utilitários esportivos | Triângulo de sinalização como tema: vigia lateral, ponteira do retrovisor, furo da roda |
| Méquetrèfe | francesa de custo baixo | Aba de chapéu: pestana de 20 mm sobre faróis e lanternas |
| Tomada | chinesa elétrica | Hexágono alongado em tudo: frente fechada, lanterna, tampa da recarga |
| Überpreis | alemã cara e furgões | Grade única em etiqueta de preço: pentágono em pé com furo no alto |
| Missô | japonesa de esportivo | Tigela: lanternas e molduras em trapézio de fundo arredondado |

## Carros
| # | Carro | Ano | Raridade | Frota SP | Fonte |
|---|---|---|---|---|---|
| 1 | Doppelgänger Tor Pátio | 1991 | 3 | 689.000 | medido |
| 2 | Doppelgänger Tor Várzea | 1997 | 3 | 459.000 | estimado |
| 3 | Doppelgänger Tor Terrão | 2001 | 2 | 418.000 | medido |
| 4 | Doppelgänger Tor Quintal | 2010 | 1 | 522.000 | medido |
| 5 | Fiasco Um | 2005 | 1 | 1.045.682 | estimado |
| 6 | Fiasco Páreo | 2005 | 1 | 956.146 | estimado |
| 7 | Kaassouffle Seixo | 1996 | 2 | 655.641 | medido |
| 8 | Kaassouffle Pirita | 2008 | 2 | 540.119 | estimado |
| 9 | Vau Balada | 2005 | 2 | 536.890 | medido |
| 10 | Vau Matinê | 1999 | 2 | 429.317 | medido |
| 11 | Doppelgänger Raposão | 2009 | 1 | 485.612 | estimado |
| 12 | Kaassouffle Bijuteria | 2014 | 1 | 508.054 | estimado |
| 13 | Myownnight 421 | 2014 | 1 | 423.966 | medido |
| 14 | Méquetrèfe Mocassim | 2010 | 2 | 209.092 | medido |
| 15 | Doppelgänger Fofoca | 1974 | 3 | 680.061 | estimado |
| 16 | Doppelgänger Trambolho | 1995 | 2 | 383.549 | estimado |
| 17 | Doppelgänger Taguatinga | 1977 | 3 | 239.441 | medido |
| 18 | Kaassouffle Chaveco | 1990 | 3 | 189.939 | medido |
| 19 | Kaassouffle Tarumã | 1989 | 3 | 354.090 | medido |
| 20 | Kaassouffle Sílex | 1993 | 3 | 151.503 | medido |
| 21 | Kaassouffle Diamantina | 1988 | 3 | 112.976 | estimado |
| 22 | Doppelgänger Pampeiro | 1979 | 4 | 181.087 | estimado |
| 23 | Doppelgänger Viração | 1991 | 2 | 336.685 | estimado |
| 24 | Vau Vice-Rei | 1990 | 3 | 75.663 | medido |
| 25 | Doppelgänger Alísio | 1987 | 3 | 196.501 | medido |
| 26 | Fiasco 171 | 1979 | 4 | 104.131 | estimado |
| 27 | Fiasco Vicinal | 2025 | 1 | 405.154 | medido |
| 28 | Doppelgänger Mormaço | 2024 | 1 | 246.737 | estimado |
| 29 | Doppelgänger Chuvisco | 2026 | 2 | 34.806 | estimado |
| 30 | Doppelgänger Neblina | 2025 | 1 | 207.585 | estimado |
| 31 | Fiasco Largo | 2024 | 1 | 133.664 | medido |
| 32 | Tomada Boto | 2025 | 2 | fora da lista | estimado |
| 33 | Origami Jaçanã | 2024 | 1 | 323.676 | medido |
| 34 | Kazan Cidadão | 2018 | 2 | 276.514 | estimado |
| 35 | Perrengue Bússola | 2023 | 1 | 158.489 | estimado |
| 36 | Perrengue Lampião | 2019 | 1 | 205.650 | estimado |
| 37 | Myownnight Madrugada | 2025 | 1 | 175.211 | estimado |
| 38 | Origami Curió | 2026 | 2 | fora da lista | estimado |
| 39 | Fiasco Garrote | 2025 | 2 | 131.098 | estimado |
| 40 | Origami Acauã | 2022 | 2 | 101.198 | medido |
| 41 | Méquetrèfe Galocha | 2023 | 1 | 153.659 | estimado |
| 42 | Doppelgänger Garoa | 2025 | 1 | 105.457 | estimado |
| 43 | Fiasco Balaio | 2025 | 1 | 206.094 | medido |
| 44 | Überpreis Maratona | 2019 | 2 | fora da lista | estimado |
| 45 | Doppelgänger Chalana | 2020 | 2 | 397.533 | estimado |
| 46 | Doppelgänger Carreto | 2021 | 2 | fora da lista | estimado |
| 47 | Méquetrèfe Jaleco | 2019 | 2 | 64.044 | estimado |
| 48 | Missô Espigão | 1999 | 5 | fora da lista | estimado |
| 49 | Überpreis 48X | 2003 | 4 | fora da lista | medido |
| 50 | Kaassouffle Carbonado | 1979 | 5 | fora da lista | estimado |
