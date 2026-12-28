# Protótipo da criação de personagem (27/12, 20:50)

Abrir `index.html` por um servidor (usa three r160 do jsdelivr). Arrastar uma parte do rosto muda a forma na hora; a roda do mouse muda o tamanho; arrastar o fundo gira.

- **Origem**: malha base e formas do repositório `makehumancommunity/makehuman`, que declara os materiais em CC0 (`LICENSE.ASSETS.md`). Nada de pele, cabelo ou roupa deles: as cópias que achei traziam AGPL. Pele, olhos, cílios, sobrancelha, cabelo, barba e roupa são calculados aqui, nossos.
- `extrai.py`: recorta o busto (5.471 vértices), monta a matriz de subdivisão de Catmull-Clark (21.767 vértices, 43 mil triângulos), junta 80 controles de rosto (cada um para mais e para menos) e as formas de sexo, idade, origem, peso e músculo, calcula a sombra de contato e grava `rosto-dados.js` (4 MB, comprime bem).
- `rosto.js`: soma as formas e subdivide na CPU em cerca de 4,5 ms (medido aqui), pele com poros, linhas, sardas, pintas, olheira, corado, brilho e fio de barba no shader; fios de cabelo e barba por instância presos à pele por coordenadas baricêntricas.
- Estado inteiro em `PJ.S` (um JSON pequeno): é o que o jogo salva.

## Falta para virar o personagem do jogo
Corpo inteiro com esqueleto (a mesma malha tem o corpo todo), dentes e boca que abre para falar, roupa por peça com tecido, cabelo mais leve para andar na rua (assar em cartões), cabelo longo respeitando os ombros, sombra do cabelo na testa.

## Versão 2 (27/12, 21:16)

Pele: linhas de idade desenhadas onde a pele dobra (testa, glabela, pés de galinha, sob os olhos, bigode chinês, canto da boca, lábios, pescoço), sardas com tamanho e área, pintas, manchas de sol, espinhas, vitiligo, 5 cicatrizes, poros, corado por zona. Idade puxa tudo isso sozinha.
Cabelo: 15 cortes em fios (até 44 mil), mechas por fio guia; cacho e trança usam fita de 30 segmentos, o resto 7. Comprimento de cima e dos lados, volume, onda, mechas, frizz, franja, risca, entradas, grisalho, pontas coloridas, qualquer cor.
Barba: 7 desenhos, densidade, comprimento, grisalha. Maquiagem, óculos, brinco, corrente, 5 peças de roupa, assimetria, expressão, piscar.
`PJ.S` é o personagem inteiro em JSON. No jogo: usar a versão completa só na tela de criação e no close; na rua, assar textura e trocar os fios por cartões.
Falta: corpo inteiro com esqueleto, roupa por peça, cabelo comprido sobre o ombro.

## Versão 3 (27/12, 21:40)

- Cabelo com inércia: duas molas (raiz 130/11, ponta 46/4,6) recebem o giro da cabeça; `PJ.DIN.uGA/uGB/uLin`. No jogo, alimentar com a velocidade angular do osso da cabeça.
- Encaixe: mapa 96 x 64 do raio real da cabeça, pescoço e peito (`fazMapa`), refeito a cada mudança de forma; o fio assenta nele e não atravessa. Serve também para boné e capacete.
- Pele: duas texturas de 1024 px geradas na placa (poros e rede de sulcos), aplicadas por três projeções; penugem; brilho de óleo por zona; luz atravessando a orelha.
- Idade: `IDD(st)` concentra tudo que a idade muda (forma, linhas, manchas, grisalho, rarefação, entradas, calvície, sobrancelha, barba, íris). É a mesma função para gerar pedestres de qualquer idade.

## Versão 4 (27/12, 21:50): "tá meio Oblivion"

O que tirou a cara de boneco: tom de filme AgX no lugar do ACES, luz principal lateral e mais dura, preenchimento fraco, albedo com mais variação e sombra sem vermelho, base da sobrancelha pintada na pele, branco do olho mais escuro, olho com movimentos rápidos e rosto inicial com osso (maçã, mandíbula, fundo do olho). Nagô em fileiras de 16 mm com risco de pele. Vale a mesma receita para a luz dos pedestres no jogo.

## Versão 6 (27/12, 22:20): 20 pessoas prontas, limites e expressões

- `MODELOS` (em `modelos.py`): 20 pessoas de 20 a 71 anos, todas editáveis. "Sortear" mistura duas do mesmo sexo e varia pouco; não sai mais cabeça absurda.
- Limites: cada controle vai só até o que existe em gente (`LIMV`) e cada região tem um teto somado (`TETO`). Vale para jogador e pedestre.
- Expressões: `EMO`, dez estados com olhar e giro de cabeça próprios; `S.emo` e `S.emof`; transição com inércia em `passoEmo`. Nos pedestres, as mesmas formas viram alvos de forma no glb.
- De perto: barba com 34 mil fios finos, lábio sem rachadura, carúncula, veias, linha d'água e cílio de baixo curto.

## Versão 7: pele medida
Brilho e cor da pele por zona do rosto, medidos num escaneamento real: testa brilha mais (0,80), maçã 0,50, nariz 0,42, bochecha 0,31, queixo 0,30, área da barba quase nada (0,03). A luz difusa usa relevo suavizado, diferente para cada canal de cor (o vermelho espalha mais), e o poro aparece só no brilho. Entraram imperfeições: manchinhas, vermelhidão irregular, assimetria.
Crédito da medição: escaneamento de Lee Perry-Smith, Infinite-Realities, CC BY 3.0. Só os números foram usados; nenhuma textura dele está aqui. Colocar em CREDITOS.md.
