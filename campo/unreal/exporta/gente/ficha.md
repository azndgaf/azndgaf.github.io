# Ficha dos seis: três dele, três dela, para montar no MetaHuman

Manda aqui o `campo/gente/ELES.md`. **Seis pessoas inventadas, de seis famílias.** Nenhuma foto de gente como molde, nenhum nome de ator em arquivo. As nossas cabeças (`ela_cabeca`, `ele_cabeca`) **não entram**: viraram estudo de medida.

## Ordem de trabalho (uns 25 minutos por rosto)
1. **Blend:** ponha três presets **bem diferentes entre si** e misture por região, nunca a cabeça toda num só. Cada um dos seis parte de um trio que **nenhum outro usou**. Anote o trio.
2. **Head Transform:** largura do rosto, distância e tamanho dos olhos, altura do nariz e da boca, até bater a tabela 1.
3. **Head Sculpt:** desligue **Symmetric Manipulation** antes. Primeiro a tabela 2, depois a assimetria.
4. **Medir:** vista de frente, lente de 85 mm, sem expressão, `Clay`. Marque os pontos e rode `prontos/gente/mede-rosto.py`. Só siga com PASSA. Ele também acusa dois rostos **parentes**.
5. **Pele, olho, dente** (tabelas 3 e 4). `ficha.py` preenche os números; tom e íris são na mão.
6. **Folhas de pele** de `prontos/gente/pele/`, por cima de tudo.
7. **A prova feia:** luz lisa de frente, fundo cinza, rosto parado e depois piscando, falando e olhando para o lado.

## 1. Proporção (milímetro, de frente, sem expressão)
| | ELE-1 | ELE-2 | ELE-3 | ELA-1 | ELA-2 | ELA-3 |
|---|---|---|---|---|---|---|
| Largura do rosto (maçã a maçã, sem orelha) | 140 | 134 | 146 | 130 | 126 | 133 |
| Largura da mandíbula (quina a quina) | 118 | 104 | 127 | 94 | 99 | 103 |
| Sobrancelha à base do nariz | 65,5 | 68,5 | 61,5 | 62 | 55,5 | 66 |
| Base do nariz ao queixo | 66,5 | 70,5 | 64,5 | 62 | 57,5 | 63 |
| Largura do nariz (asas) | 40 | 33 | 46 | 32 | 37 | 34 |
| Largura da boca | 52 | 50 | 60 | 52 | 55 | 46,5 |
| Largura de cada olho | 31 | 31,5 | 32 | 31 | 31 | 30,5 |
| Vão entre os olhos | 32,5 | 32 | 34 | 31,5 | 32,5 | 31,5 |
| Entre as pupilas | 64 | 62 | 66 | 60 | 58 | 61 |
| Largura do pescoço | 108 | 98 | 113 | 95 | 91 | 99 |

Os mesmos números estão em `alvos.json`. Tolerância: 2 mm no osso, 1 mm no olho.

## 2. Desenho
| | Quem é | Nariz | Mandíbula e queixo | Boca | Olho e pálpebra | Sobrancelha |
|---|---|---|---|---|---|---|
| **ELE-1** o que apanhou | 33 anos. Fechado, cheio de osso | Quebrado: calombo no terço de cima, dorso desvia **3 mm para a esquerda dele**, ponta volta 1 mm | Quina marcada, queixo reto e curto, um lado 2 mm mais baixo | Lábio fino em cima, canto direito sobe parado | Pálpebra pesada, a direita cobre 1 mm a mais; olho fundo | Reta, grossa, baixa; **falha de 4 mm** no terço de fora da esquerda |
| **ELE-2** o que não dorme | 34 anos. Comprido, seco, magro | Longo e estreito, ossudo; desvio **2 mm para a direita**, calombo baixo | Estreita, queixo comprido, bochecha funda | Média, cantos retos, lábio rachado | Pálpebra caída por fora, bolsa embaixo; olho mais fechado | Fina para homem, ângulo no fim; falha de 3 mm na direita |
| **ELE-3** o que ri antes | 32 anos. Largo, pesado, gasto de sol | Largo, dorso achatado no meio, asa grossa; desvio 2 mm | Larga e carnuda, queixo com covinha rasa, papada mínima | Grande, lábio de baixo cheio, dente da frente um pouco torto | Olho puxado para baixo por fora, pé de galinha | Grossa e bagunçada, uma 3 mm mais alta |
| **ELA-1** a que encara | 28 anos. Estreita, maçã alta | Reto e fino, osso visível, ponta seca | Fina, queixo pequeno e firme | Lábio de cima desenhado, assimétrico, canto esquerdo sobe | Amendoado, dobra marcada, canto de fora 2 mm mais alto | Cheia, fio fora do lugar, uma 2 mm mais alta |
| **ELA-2** a que ri de lado | 27 anos. Curta, bochecha viva | Curto, asa mais larga, ponta redonda, dorso baixo | Curva, queixo curto e largo | Grande e cheia, um dente da frente cavalga o outro 1 mm | Grande e redondo, dobra baixa, pálpebra de baixo cheia | Grossa e reta, quase encosta no olho |
| **ELA-3** a que não dormiu | 29 anos. Longa, seca, elegante sem querer | Longo, calombo leve, ponta 1 mm caída | Definida, queixo comprido | Pequena, lábio de baixo mais cheio, cantos para baixo | Fundo, pálpebra pesada, olheira | Arqueada, rala no fim, risco de cicatriz de 3 mm |

**Assimetria obrigatória nos seis:** um olho 1 mm mais alto, uma orelha 3 mm mais aberta, um canto da boca 1 a 2 mm acima, o sulco do nariz à boca mais fundo de um lado.

## 3. Pele (tom em sRGB, medido na testa em luz lisa)
| | Tom | Subtom | Textura do rosto | Rugosidade | Sarda (dens., força) | Olheira | Vermelho | Marca própria |
|---|---|---|---|---|---|---|---|---|
| ELE-1 | 178, 134, 104 | quente | poro mais aberto da lista, vinco entre as sobrancelhas | 1,06 | 0,15 / 0,10 | média | nariz, orelha e nuca de sol | espinha antiga na mandíbula |
| ELE-2 | 122, 83, 60 | neutro | seca, ruga fina embaixo do olho | 1,10 | nenhuma | forte, arroxeada | nariz | cicatriz de 12 mm na maçã direita |
| ELE-3 | 201, 158, 130 | rosado | grossa, linha de sol na testa | 1,03 | 0,30 / 0,22 | fraca | maçã, nariz, pescoço | pinta de 4 mm perto da orelha |
| ELA-1 | 196, 152, 122 | oliva | lisa com poro no nariz | 1,02 | 0,35 / 0,30 | média | em volta do nariz | pinta de 2 mm acima do lábio, à esquerda |
| ELA-2 | 112, 74, 52 | quente | firme, poro fino | 1,05 | 0,20 / 0,18 | leve | maçã | cicatriz de catapora na testa |
| ELA-3 | 214, 176, 152 | rosado | fina, veia azul na têmpora | 1,00 | 0,55 / 0,42 | forte, azulada | nariz e pálpebra | cicatriz na sobrancelha |

Tom, papel e jeito de falar não têm ligação: o Victor pode trocar qualquer tom de coluna.
**Brilho só** na ponta do nariz e no lábio. Testa fosca. Maquiagem zerada nele; nela só o lápis de ontem: opacidade 0,25, preto-marrom, rugosidade 0,9.

## 4. Olho, dente e pelo
| | Íris (sRGB, meio / borda) | Pupila | Veia (força, área) | Dente | Cabelo (melanina, vermelho) | Pelo do rosto |
|---|---|---|---|---|---|---|
| ELE-1 | 74, 48, 26 / 38, 25, 16 | 0,42 | 0,50, 0,45 | marfim | 0,86, 0,35: castanho sem pente, amassado de capacete | `ele_barba_falhada.abc`, sete dias |
| ELE-2 | 44, 29, 19 / 20, 14, 10 | 0,38 | 0,65, 0,60 | mais escuro | 0,96, 0,15: raspado baixo | cinco dias, buraco na bochecha |
| ELE-3 | 92, 84, 56 / 48, 46, 34 | 0,45 | 0,40, 0,35 | marfim | 0,72, 0,55: onda curta | sete dias, bigode mais claro |
| ELA-1 | 58, 36, 21 / 28, 18, 12 | 0,52 | 0,35, 0,35 | natural | 0,88, 0,35: `ela_cabelo_solto.abc` | sobrancelha cheia |
| ELA-2 | 36, 23, 15 / 16, 11, 8 | 0,48 | 0,30, 0,30 | natural | 0,93, 0,25: o mesmo groom | sobrancelha cheia |
| ELA-3 | 84, 74, 46 / 42, 38, 28 | 0,55 | 0,45, 0,45 | natural | 0,80, 0,50: o mesmo groom | sobrancelha rala no fim |

Os dois olhos nunca iguais: gire a íris de um deles uns 40 graus. Branco do olho rosado, nunca branco: `use_custom_tint` ligado, sRGB 214, 200, 192.

## 5. Corpo
| | Altura | Corpo |
|---|---|---|
| ELE-1 / 2 / 3 | 179 / 183 / 176 cm | magro forte, ombro solto e um pouco à frente; ELE-3 mais pesado na barriga |
| ELA-1 / 2 / 3 | 168 / 165 / 171 cm | ombro e pescoço femininos, magra e ágil; sem pose nem apelo |

Fixe (*pin*) a altura antes de mexer em músculo e gordura: um puxa o outro.

## Volte um passo se
- alguém disser o nome de um famoso, ou dois rostos parecerem irmãos;
- a pele brilhar na testa, a sobrancelha parecer desenhada ou o rosto ficar simétrico;
- a prova feia parecer boneco. A chuva de noite esconde; a luz lisa não.

`ficha.py` foi escrito pela documentação da Epic e **não foi testado** na Unreal: rode primeiro com `SO_LISTA=True`, que só mostra os nomes que a sua versão tem.
