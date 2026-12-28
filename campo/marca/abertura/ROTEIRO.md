# Abertura: roteiro da cidade e do título
Prancha: `planos/prancha.jpg`. A lata é da Direção (`campo/filme`); câmera, luz e foco no jogo são da Luz (`campo/luz/prova/planos.json`).

**A música manda na ordem.** O `tema.mp3` é calmo até 25,4 s e aí entra com tudo. O filme da lata já ocupa de 14,4 a 25,4 s. Então a cidade quieta vem antes, a lata cai no meio, e a parte rápida vem depois. Um compasso tem 3,15 s (76 batidas por minuto, medido por conta, falta conferir de ouvido).

| s | Plano | Câmera: um movimento só | Letra | Depende de |
|---|---|---|---|---|
| 0 a 4,7 | **2 Neblina.** Paulista às 5h10, vista do alto; clarão da cidade atrás dos prédios | desce 6 m, bem devagar | nenhuma | Luz: o céu precisa receber a neblina |
| 4,7 a 9,5 | **3 Direção.** Rente ao asfalto, MASP vermelho no molhado | parada; o farol passa por cima da lente | escrita ao vivo na barreira de concreto | quadro da Luz, mais a barreira |
| 9,5 a 14,4 | **4 Roteiro.** Rua escura, porta de aço, luz quente na calçada, vapor | chega 60 cm enquanto a porta sobe | já escrita; some quando a porta enrola | Interiores: porta que enrola |
| 14,4 a 25,4 | **1 A lata** | filme da Direção | no rótulo | pronto |
| 25,4 a 29,3 | **5 Augusta**, no ataque da música | segue o Lampião a 6,5 m | nenhuma | aprovado |
| 29,3 a 33,2 | **6 Volante.** Só as mãos, em contraluz; no espelho, vermelho e azul | presa no carro; o foco vai da mão ao espelho | nenhuma | Anima: `aovolante.js`; interior novo do carro |
| 33,2 a 37,2 | **7 Vultos.** Dois, sem rosto, um passo no muro | anda de lado, junto com quem corre | nenhuma | Anima: `parede_1`; muro da Obra |
| 37,2 a 45 | **8 Título.** A música para. Só chuva. As duas balas caem em pé, uma e depois a outra, no lugar das letras | recua 40 cm e para | CR1ME HED1ONDO, concreto e metal | Som: silêncio, dois toques de metal |

## Três versões, sorteadas
- **Chuva**, a de cima. **Garoa de fim de tarde:** 17h50, planos 3, 5 e 7 com o céu laranja no molhado. **Noite seca:** sem chuva, vapor saindo do bueiro no 3 e no 8. O 2 e o 4 são sempre de madrugada.

## O pixo
`pixo/`, gerador `ferramentas/abertura/pixo.py`. Alfabeto desenhado aqui, em traço: alto, magro, sem curva, barra em V raso, ponta que vira para fora. A mão tem velocidade: onde demora, a tinta junta e escorre. `-tempo.webp` guarda o instante em que a tinta chega em cada ponto; mostrar só o que é menor que `t` escreve o nome ao vivo.

## Como as fotos foram feitas
No jogo montado (v66 com a receita da v67, menos a Animação), sem placa de vídeo, com os roteiros de `estudio/` (rascunho: os caminhos apontam para a minha máquina). Barreira, porta de aço, luz no chão, vapor, muro e letras do título são peças de cena minhas. **O desfoque de 3, 6, 7 e 8 foi calculado na foto**, com a profundidade do jogo; no jogo, usa-se `luz.foco`. No 2, a cor da neblina no céu foi posta à mão. No 6, escureci os materiais do carro por dentro e desenhei a imagem do espelho.
