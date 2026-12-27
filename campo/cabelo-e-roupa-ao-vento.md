# Cabelo e roupa com física: vento, chuva e movimento (27/12/2026, 15:08)

Pedido do Victor: os cabelos precisam ter física e reagir ao vento, à água e ao resto.

## 1. Cabelo
- **Comprido e médio:** de 2 a 6 cadeias de ossos de mola por penteado (rabo, franja, mechas dos lados), criadas por roteiro no Blender a partir da malha de cabelo de cada avatar. Simulação de mola com amortecimento, com colisão em cápsulas na cabeça, no pescoço e nos ombros, para não atravessar o corpo.
- **Curto:** só balanço leve por sombreador, sem ossos.
- **Forças:** inércia do próprio movimento (andar, correr, virar a cabeça, cair); vento do tempo ao vivo (velocidade e direção, com rajadas); deslocamento de ar de ônibus e caminhão passando perto; janela aberta no carro.
- **Molhado:** na chuva e sem guarda-chuva, o cabelo molha em 30 a 90 s conforme a intensidade: escurece (uns 40%), ganha brilho, perde volume e fica mais pesado (cadeias mais rígidas e coladas à cabeça), com gotas pingando das pontas. Seca em 10 a 20 min fora da chuva. Respingo de poça levantada por carro molha de uma vez.
- **Capacete, boné e capuz** prendem o cabelo: só as pontas de fora se mexem.

## 2. Roupa
- Saia, vestido, casaco aberto, camisa solta e cachecol balançam com o vento e com o passo (ossos secundários nas peças compridas; sombreador nas curtas).
- Roupa molhada escurece e cola no corpo; seca com o tempo.
- Guarda-chuva puxa na rajada; em vento muito forte, raramente, vira do avesso.

## 3. Custo
- Simulação completa só para os avatares com esqueleto perto da câmera (hoje 8); os demais usam o balanço por sombreador; figuras planas de longe, nada.
- Passo da simulação junto com o da física, no máximo 0,3 ms por pessoa.

## 4. Teste
Página com três avatares (cabelo curto, médio e comprido) e controles de vento de 0 a 60 km/h, chuva ligada e desligada, e botão de virar a cabeça de repente; sequência de fotos de cada caso.
