# Os seis seguranças do conjunto

Camisa azul, calça preta, rádio na mão, **sem arma nenhuma**. Conhecem todo mundo e não correm atrás de ninguém. Vozes: `campo/vozes/grajau/segurancas.json`. **Todos inventados.** O tom de pele foi sorteado, sem ligação com função, cabelo ou jeito.
Fotos: `fotos/corpo-e-manias.jpg` (corpo de medida, malha neutra) e `../cabelo-segurancas/fotos/cabelos.jpg` (manequim sem rosto). **O rosto ainda não existe:** nasce no MetaHuman, com o PC.

| Arquivo | O que é |
|---|---|
| `alvos.json`, `ficha.py` | os números; o script preenche corpo, pele e olho |
| `*_corpo.glb` | corpo com osso e peso, para a Moda vestir |
| `*_poses.json` | em pé e a mania de cada um, para a Anima (sem dedos) |
| `../cabelo-segurancas/*.abc` | cabelo fio a fio, com a cor em `groom_color` |

## Quem é quem
| | Parta de | Rosto | Pele e marca | Mão | Mania |
|---|---|---|---|---|---|
| **Gilson**, 57, chefe do turno | ELE 2, **bem mais largo** | cara grande e calma, pálpebra pesada, papada curta, boca de quem escuta | poro aberto, vinco entre as sobrancelhas, óculos de leitura na testa | grande, caneta marcada no dedo médio | escreve no livro de ocorrência inclinado, com a língua no canto da boca; para, relê, põe a vírgula |
| **Marluce**, 45, tarde | ELA 1 | bochecha cheia, dente da frente separado 1,5 mm, olho rápido, riso já marcado no canto | base que acaba no queixo, batom comido, pinta na maçã | unha pintada descascando, três anéis | mão no quadril, aponta com o queixo, nunca com o dedo |
| **Edmar**, 38, ronda de bicicleta | DELE 3 | seco, maçã alta, olheira de quem dorme de dia, sobrancelha que sobe com latido | testa marcada pelo capacete, cicatriz de mordida no antebraço | calo de guidão na palma | confere os bolsos na ordem: chave, rádio, celular, foto das gêmeas |
| **Odete**, 61, manhã nas casas | DELA 5, **envelhecida** | miúda, queixo pequeno, olho fundo e vivo, ruga de sol em leque | pele fina, mancha na mão, brinco de argola pequena | pequena, junta grossa, aliança dele no mesmo dedo da dela | mão na testa para enxergar quem vem; reconhece antes de ver |
| **Vando**, 29, tarde e noite | DELE 5 | mandíbula limpa, nariz um pouco torto de cotovelada, sorriso fácil | linha de sol do uniforme do time, ralado no joelho | dedo mindinho torto de bola | cotovelo na apostila, queixo na mão, um olho no campo |
| **Jeferson**, 24, folguista | DELE 4 | rosto estreito, olho grande, orelha que aparece, boca que pede desculpa | espinha na mandíbula, barba que não fecha | comprida, unha roída | puxa a manga, que é um número maior, e segura o crachá quando fala |

**Envelheça com carne, não só com ruga:** pálpebra, lóbulo, ponta do nariz e pescoço caem um pouco. Ruga desenhada em rosto jovem parece maquiagem.

## Rosto (mm, de frente)
| | Gilson | Marluce | Edmar | Odete | Vando | Jeferson |
|---|---|---|---|---|---|---|
| Largura do rosto | 149 | 139 | 138 | 128 | 141 | 133 |
| Mandíbula | 130 | 112 | 113 | 99 | 120 | 106 |
| Sobrancelha ao nariz | 60 | 57 | 62 | 55 | 61 | 63 |
| Nariz ao queixo | 66 | 60 | 69 | 56 | 67 | 63 |
| Nariz (asas) | 45 | 36 | 44 | 39 | 42 | 37 |
| Boca | 57 | 55 | 56 | 50 | 55 | 50 |
| Cada olho | 30 | 31 | 31 | 29 | 31,5 | 32 |
| Vão dos olhos | 35 | 32,5 | 34 | 32 | 33,5 | 32 |
| Pupilas | 65 | 61,5 | 65 | 59 | 65 | 64 |
| Pescoço | 126 | 108 | 112 | 94 | 121 | 101 |
| Tom (sRGB) | 141, 99, 73 | 192, 150, 120 | 84, 57, 43 | 108, 72, 51 | 168, 122, 92 | 181, 137, 107 |

## Corpo (cm; a cintura do Gilson é na barriga)
| | Gilson | Marluce | Edmar | Odete | Vando | Jeferson |
|---|---|---|---|---|---|---|
| Altura | 176 | 163 | 174 | 151 | 180 | 177 |
| Ombro ao punho | 58,4 | 54,0 | 57,8 | 50,0 | 59,8 | 58,8 |
| Mão | 19,0 | 17,6 | 18,8 | 16,6 | 19,4 | 19,0 |
| Braço | 33,5 | 33 | 30 | 27,5 | 33 | 27 |
| Antebraço | 28 | 25,5 | 27 | 22,5 | 28 | 24,5 |
| Punho | 17,8 | 16,5 | 17 | 15 | 17,5 | 16,4 |
| Peito | 108 | 106 | 96 | 89 | 100 | 89 |
| Cintura | 104 | 94 | 82 | 80 | 80 | 74 |
| Quadril | 104 | 110 | 94 | 94 | 98 | 90 |

## Cabelo
Gilson: social curto, têmpora grisalha, entrada leve. Marluce: cacho solto quase no ombro, castanho avermelhado com raiz escura. Edmar: máquina três. Odete: curto, cacho pequeno, quase todo branco. Vando: crespo baixo com degradê. Jeferson: liso com franja e redemoinho rebelde.
Escala: largura do crânio acima da orelha dividida por **15,0** (eles) ou **13,3** (elas). Melhor: rode `../cabelo-gente/mede_cranio.py` em cada cabeça e eu gravo na medida.

## Uniforme: quem faz é a Moda, com a Marca
Pedido em `campo/equipe/moda.md`. O mesmo uniforme, seis vidas: o do Gilson é passado a ferro, o do Jeferson sobra.

**Ainda não:** nada testado na Unreal. Em pé, o peso está numa perna só; dedo e respiração são da Anima.
