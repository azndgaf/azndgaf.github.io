# Feridas do rosto, volta 4: primeiro o motivo, depois o sangue
**Alvo:** `quatro-motivos.jpg`. Montagem sobre a foto limpa do ELE 2, não é jogo. O Victor sobre a volta 3: "tá legal mas tá video game".

## 1. Quem decide é o osso
A cara é carne com osso embaixo. **Bate, a carne é espremida contra o osso, e abre onde ele é quina e a carne é fina.** Onde é fofo, incha e fica roxo.

| Onde pegou | O que tem embaixo | O mais comum | Só se for forte ou no lugar exato |
|---|---|---|---|
| **Ponte do nariz** (Victor, 00h23) | osso com pele fina em cima | **abre um corte pequeno**, incha a raiz | **quebra**, mais fácil de lado: entorta, sangra pelas duas narinas e fica roxo no canto dos dois olhos |
| **Ponta e asa do nariz** | cartilagem, cede | vermelho e lágrima, **sem sangue** | estoura vasinho por dentro: **uma narina só**. Quase nunca corta por fora |
| **Supercílio** | quina viva, carne fina | corte curto | corte maior, sangue no olho, olho fecha |
| **Maçã do rosto** | osso largo | incha | corte pequeno em cima do osso |
| **Boca** | dente | lábio corta por dentro, gosto de sangue, fio no canto | lábio racha |
| **Testa** | o osso mais duro da cara | nada, ou galo. **A mão de quem bate é que sofre** | com quina abre e sangra muito |
| **Bochecha e queixo** | carne grossa; queixo é alavanca | roxo; o queixo derruba | quase nunca abre |

**Força que quebra metade das vezes** (medida em laboratório, relatório AD1099144 do exército americano): nariz de lado **115 N**, nariz de frente **616**, maçã **834**, maxilar **1226**, testa **2523**. Soco de boxeador amador de elite numa placa: jab 1645, direto 2425, cruzado 2624 (PLoS One, jan. 2023). **No rosto chega bem menos,** porque a cabeça foge: `F = força do soco x 0,21 x acerto`, acerto de 0,2 (raspou) a 1 (em cheio). Quem não sabe se defender leva mais em cheio: some 0,45 ao acerto.

**A conta de cada soco** (regulada em 6 mil lutas sorteadas, `fonte/sorteio.py`):
```
Fnariz  = 616*(1 - 0.30*lado)*(ponte ? 0.92 : 1.25)    // lado: 0 de frente, 1 de lado
quebra  = 1/(1+exp(-(F/Fnariz - 1)*18))
vasinho = (0.06 + 0.40*saturate(F/616) + 0.15*jaSangrou)*(ponte ? 0.7 : 1.25)
corte   = saturate(F/900)*quina*0.38                   // quina: supercílio .55, ponte do nariz .45, lábio .45, maçã .20, testa .12, queixo .08, ponta do nariz .04, bochecha .02
```
Sorteia uma vez por soco; quebrou, não sorteia vasinho. **Abriu, não fecha na briga;** outro soco ali abre mais e volta a sangrar. Cicatriz: quina x 1,5. Cotovelo, anel e quina de móvel: x 2.
**Régua para saber se está certo.** Luta sem luva, 282 lutadores (PubMed 34380362): **98 cortes, 80 deles no rosto; só 6 narizes quebrados**, 2 órbitas, 2 dentes, 8 olhos roxos de verdade e 8 mãos quebradas. Ou seja: **corte é comum, nariz quebrado é raro.** Se no jogo o nariz quebra toda briga, está errado.
**O que a conta dá:**
| Luta | Sai com corte | Vasinho | Nariz quebrado |
|---|---|---|---|
| Lutador sem luva, 25 socos na cara | 37% (na vida real, perto de um terço) | 46% | 3% (na vida real, 2%) |
| Rua, sabe se defender, 10 socos | 9% | 15% | quase nunca |
| Rua, não sabe se defender, 10 socos | 16% | 22% | quase nunca |
| Soco de lutador em quem não sabe, 6 socos | 18% | 20% | 6% |

**Botão `drama`** (1 a 3) multiplica corte e vasinho e soma no `quebra`: com 1 é a vida, e na vida a maioria das brigas de rua não sangra. **Comece com 2 e deixe o Victor escolher jogando.**
A primeira versão desta conta quebrava o nariz em 71% das lutas. Não regule de cabeça: rode o sorteio.

## 2. Como o sangue de verdade se comporta (visto em foto de lutador e de sangramento comum)
1. Sai de **uma narina**, fio de uns 3 mm, colado na pele. Não é bolha nem geleia.
2. Desce até o risco da boca, **enche o risco**, mancha o beiço e só então cai, por um ou dois lugares.
3. **Escuro e fosco.** Só brilha em ponto pequeno, onde está molhado. Risco branco comprido em cima do fio é cara de jogo.
4. **O que mais convence é a sujeira:** a pessoa passa as costas da mão, e fica um borrão marrom riscado para o lado.
5. Nunca igual dos dois lados.
6. **Corte na ponte cai para um lado só,** contorna a asa do nariz e desce pela dobra da bochecha até o canto da boca. Não abre em leque. Foto: `ponte-do-nariz.jpg`.

## 3. As folhas (vista `frente` de `../pele-viva/ROSTO.md`, 2048 x 4096, sem sRGB)
| Arquivo | R | G | B |
|---|---|---|---|
| `T_ferida_cortes` | corte do supercílio | corte do lábio | corte da ponte do nariz |
| `T_ferida_sangue_nariz_vasinho` | espessura (1 = 0,4 mm) | hora em que chega | **borrão da mão** (x 0,12) |
| `T_ferida_sangue_nariz_quebrado`, `_supercilio`, `_boca`, `_ponte_do_nariz` | igual | igual | igual |
| `T_ferida_corte_roxo_inchaco` | cortes | roxo | inchaço (1 = 8 mm) |

**Mudou da volta 3:** a espessura agora é sobre 0,4 mm (era 0,8), o B virou borrão, e `sangue_nariz` virou duas: vasinho e quebrado. **Espelhe o vasinho** quando estourar o outro lado.
```hlsl
e = R*0.4*saturate((correu-G)/0.05);  b = B*0.12*limpou;       // limpou sobe quando ele passa a mão no rosto
pele *= exp(-b*float3(3.6,13,19));                              // borrão velho, marrom
cor   = pele*exp(-e*float3(5,24,27)) + float3(.034,.0016,.0016)*(1-exp(-e*14));
```
Roughness 0,30 no fio, 0,12 só onde `e` > 0,25, 0,55 no borrão. Vermelho do soco: `pele *= exp(-v*float3(.06,.72,.62))`, em mancha com ruído, nunca bola lisa. Roxo: `float3(.62,1.12,.92)`.
**Medidas da forma:** pálpebra de cima desce 6 mm e a de baixo sobe 3; nariz quebrado é um **S** (meio 4 mm para um lado, ponta 2,5, raiz volta 1,5); maçã 4 mm; lábio 3.

## Limites
Só a vista de frente, cabeça em pé, golpe no lado esquerdo **dele** (espelhe o `u` para o outro). Caiu no chão ou virou a cabeça: o caminho novo é do PC. Fonte: `fonte/escorre.py` (gotas que escorrem no relevo) e `fonte/folhas4.py`.
