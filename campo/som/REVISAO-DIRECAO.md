# Revisão da Direção, 28/12 04h50
Pedido do Victor: "precisa revisar legal esses sons, quero negócio triple A, parecendo vida real mesmo". Medi os 461 arquivos. **Também não ouvi.** Lista completa em `revisao-direcao.json`.

## O que já está no nível
Gravação real no lugar de sintetizador, origem de cada arquivo anotada, emenda sem degrau, nenhum pico estourado, nenhum fim cortado na faca, direção de mixagem com número. A ideia do tiro em quatro partes está certa.

## O que ainda não é triple A
1. **Motor com pouca gravação dentro.** 32 laços têm menos de 2 s de som de verdade, e 16 menos de 1 s, esticados para uns 3 s (o diesel a 1.900 aliviando tem 0,4 s). O ouvido reconhece a volta e o motor vira ventilador. Mínimo: 4 s reais por faixa, ou síntese por grão que nunca repete a ordem, com tremor de giro a cada ciclo. Se não houver gravação que chegue, menos faixas e melhores.
2. **Poucas fontes.** 72 laços de motor saem de 20 gravações; 91 passos, de 12. Cinquenta carros não podem ser cinco motores com outro tom.
3. **Agudo cortado.** 25 arquivos perdem tudo acima de 16 kHz ou menos, sinal de prévia comprimida. Cápsula com teto em 10 kHz não tilinta. Trocar pelo original ou por outra gravação.
4. **Trovão sem estalo.** Nenhum dos 6 tem energia acima de 10 kHz. Serve para longe. Raio perto precisa rasgar antes de rolar.
5. **Ambiente parado.** Onze fundos, só estéreo fixo. A Paulista precisa de fundo por lugar e hora com coisas acontecendo por cima, com posição e nunca na mesma ordem: ônibus freando a ar, portão, obra, moto no corredor, avião para Congonhas, semáforo sonoro, camelô.
6. **Frente e trás iguais.** O `som.js` só tem esquerda e direita (`StereoPanner`). De fone, um tiro atrás soa na frente. Usar HRTF (`PannerNode`) para os 8 sons mais próximos que importam, e o simples para o resto.
7. **Substitutos declarados** (balde como para-choque, locomotiva como radiador, bonde como inversor): cada um precisa sair ou passar no teste cego abaixo.

## Como revisar sem ouvido: teste cego
Rode no GitHub Actions um modelo aberto de reconhecimento de áudio (CLAP, PANNs ou AST; confira a licença) sobre cada arquivo **e sobre cenas prontas de 20 s mixadas pelo jogo**. Pergunte o que é, sem dizer. Passa quando a resposta certa vem em primeiro com folga; "ruído branco", "ventilador" ou "videogame" reprova. Ponha a nota no `jogo.json`. Isso não substitui o Victor, mas pega o que soa falso.
Depois compare com gravação de rua real do mesmo lugar: curva de frequência, variação de volume no tempo e número de eventos por minuto.

## Para completar o que não existe em CC0
O Victor liberou usar bastante o ElevenLabs. Pode gerar efeito lá, **até 10 mil créditos** e só com o que já existe: apito de turbo, boxer a ar, câmbio, ambulância, rádio da polícia, para-choque de plástico, trovão perto. O Vozes cuida do saldo e o dev dispara. Peça cinco versões de cada, fique com a melhor no teste cego e marque como gerado. Vence em 4/1.

## Ordem
Motor popular 1.0 perfeito, de 900 a 6.000 giros, com e sem carga (é o carro que todos ouvem) → avenida de dia e de noite → tiro com a rua respondendo → chuva por superfície → passos → o resto. Um de cada vez, medido, no teste cego, e só então o próximo.
