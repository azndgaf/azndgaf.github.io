# Feridas do rosto, volta 5: rasga, enche, transborda
**Alvos:** `corte-enche-escorre.jpg` (as cinco etapas), `sangue-de-dentro.jpg` (vasinho, quebrou por dentro, corte na ponte) e `fim-de-briga.jpg`. Montagem sobre a foto limpa do ELE 2, não é jogo.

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
**Sem dado rolando a cada soco** (regra do `FERIDAS.md`). Cada pessoa **nasce** com a sua resistência em cada parte: `R = -ln(aleatório)`, sorteada uma vez e guardada. Cada soco soma ali `-ln(1 - chance da conta acima)`. **Passou de R, abriu.** Dá exatamente a estatística da tabela abaixo, mas com motivo: tem cara que corta fácil, e apanhar no mesmo lugar sempre piora. **Abriu, não fecha na briga.** Cicatriz: R cai pela metade.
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

## 2. As etapas do corte (o Victor: "primeiro acumula no corte e escorre eventualmente")
Soco não corta como faca: **esmaga a pele contra o osso até rasgar.** Beirada irregular, ralada e inchada; no fundo, fiapo que não rompeu. O da sobrancelha segue a curva dela, 2 a 3 cm, 2 a 3 mm aberto.
| Tempo | O que se vê | Variável |
|---|---|---|
| 0 s | rasgo aberto, carne por dentro, **quase sem sangue** | `abriu` |
| 0,3 a 1 s | pontinhos brotam no fundo | `enche` 0 a 0,3 |
| 1 a 4 s | enche do fundo para a boca; superfície lisa, escura e brilhante | `enche` até 1 |
| depois | passa da beirada **no ponto mais baixo** e desce. Um fio, às vezes dois | `correu` sobe só com `enche` = 1 |
| **outra pancada ali** | **só agora o sangue voa:** respingo para todo lado, `enche` cai para 0,5 e volta a encher | `voou` |

Coração acelerado enche mais rápido: divida os tempos por 1,5 depois de correr ou brigar um minuto.
**Regra do respingo:** soco em pele seca não espirra nada. Quantidade = `enche` x força. Vai parar no rosto dele, no punho e na camisa de quem bate e, forte, na parede.

## 2b. O corte conta a briga, e cada golpe corta de um jeito (Victor, 00h33)
Alvo: `piora-e-tipos.jpg` (1 soco, 3 socos, muitos socos, cotovelada, lâmina).
**Piora sozinho:** `T_ferida_cortes_piora`, canal R, é uma folha só que vai se revelando. `p` = 0,34 (abriu), 0,67 (3 pancadas ali), 1 (muitas): cresce para os lados, alarga e **racha em ramos**.
```hlsl
c = saturate((R-(1-p))/0.34);      // o mesmo c da parte 6
```
O sangue acompanha: `T_ferida_sangue_piora_espessura` e `_hora` (R muitas pancadas, G cotovelada). O olho fecha de vez em `p` = 1.

| Golpe | Beirada | Forma | Em volta |
|---|---|---|---|
| **Soco** | torta, ralada | segue o osso, 2 a 3 cm | vermelho e inchaço grandes |
| **Cotovelada** (`cortes_piora`, G) | um pouco torta | **reta, na diagonal do golpe, 3 a 5 cm, funda**. Abre na primeira | pouco inchaço no começo, muito sangue |
| **Cabeçada** | torta | curta e larga, na testa ou no supercílio **dos dois** | galo |
| **Lâmina** | **lisa** | o caminho da lâmina | quase nada: nem roxo, nem ralado |

**Lâmina corta tudo. Pele é pele** (Victor, 00h34). **Não existe folha pronta para ela,** nem lugar marcado: rosto, braço, mão, barriga, costas, perna. Pinte na hora, na textura da própria pessoa, no caminho que o fio fez:
```hlsl
// u: 0 a 1 ao longo do corte; v: distância até o caminho, em mm
boca = 0.5*abre*pow(sin(3.14159*u), .55);        // abre: 1 mm raspando, 4 mm fundo; pele esticada (testa, canela, articulação dobrada) abre mais
c    = pow(saturate(1 - abs(v)/boca), .7);       // sem ruído na beirada: é o que separa lâmina de pancada
```
- **Fundo e comprimento** saem da tabela do `FERIDAS.md` e do `gelatina/src/laminas.js`: peso, velocidade, fio, e o que tem embaixo. Osso perto para a lâmina; barriga e coxa deixam entrar.
- **O pano corta primeiro,** no mesmo caminho, e só depois a pele. Pano grosso come força.
- **Mostra a borda clara por meio segundo, depois enche.** Mesma ordem da parte 2: enche, transborda, escorre.
- **Vidro** é o meio-termo: fino como lâmina, torto como pancada. Use ruído de 15%.
- O respingo da lâmina sai **na direção do golpe**, não em volta.

## 3. O nariz sangra de dentro
O osso ou o vasinho rompe **lá dentro**; por fora pode não ter corte nenhum. Ordem: dor e lágrima; 1 a 3 s depois a narina **escurece e enche por dentro**; aí passa da beirada de baixo. **O fio nasce dentro do buraco do nariz, nunca na pele da asa.** Quebrado: pelas duas, uma bem mais que a outra. Cabeça para trás: vai para a garganta, ele tosse e cospe.

## 4. Boca, mandíbula e pancada no queixo (Victor, 00h31)
- **A mandíbula mexe:** soco de lado empurra o queixo 8 a 12 mm para o lado e abre a boca uns 10 graus por 0,05 s; volta em 0,15 a 0,25 s passando um pouco do ponto. O crânio vai atrás, com atraso. Use os controles de mandíbula do MetaHuman **somados** ao tranco da cabeça.
- De baixo para cima: os dentes **batem** (som seco), a boca fecha na língua ou no lábio e pode sangrar.
- **Desencaixar ou quebrar é raro:** só soco muito forte de lado (perto de 890 newtons já há 10% de chance, AD1099144). Aí a boca fica aberta e torta, ele segura o queixo e fala embolado.
- É no queixo que apaga: a cabeça gira rápido. Já está no `reacao.json`.

## 5. Suor (Victor, 00h30)
Número `suor` de 0 a 1 por pessoa: **calor** (acima de 27 graus, mais se estiver abafado), **esforço** (correr, brigar) e **medo** (rendido, fugindo da polícia: sobe até no frio). Seca em uns 5 minutos; vento seca antes; chuva cobre tudo.
| `suor` | O que se vê |
|---|---|
| 0,2 | brilho na testa, no nariz e em cima do lábio |
| 0,5 | gotinhas na testa e na têmpora; cabelo da nuca grudando; mancha na axila e nas costas da camisa |
| 0,8 | gota que junta, escorre pela têmpora e pinga do queixo; camisa colada |

Roughness da pele cai 0,15 x `suor`, em mancha, não por igual. **Suor com sangue:** acima de 0,4 o sangue afina, corre mais rápido e espalha num **véu rosado** (`T_ferida_respingo_suor`, canal G). É o que dá a cara de luta de verdade. Sem suor, não use o véu.

## 6. As folhas (vista `frente` de `../pele-viva/ROSTO.md`, 2048 x 4096, sem sRGB)
| Arquivo | R | G | B |
|---|---|---|---|
| `T_ferida_cortes` | corte do supercílio | do lábio | da ponte do nariz |
| `T_ferida_sangue_supercilio`, `_ponte_do_nariz`, `_boca`, `_nariz_vasinho`, `_nariz_quebrado` | espessura (1 = 0,4 mm) | hora em que chega | borrão da mão (x 0,12) |
| `T_ferida_respingo_suor` | respingo (1 = 0,4 mm) | véu de suor com sangue (x 0,05) | |
| `T_ferida_roxo_inchaco` | | roxo | inchaço (1 = 8 mm) |

O canal do corte é **profundidade** (0 beirada, 1 fundo):
```hlsl
// carne por dentro; fundo escuro, parede clara
carne = float3(.36,.075,.058)*pow(1-c,1.3) + float3(.060,.006,.005)*pow(c,.8);
cheio = smoothstep(1-enche, 1.1-enche, c);                       // enche do fundo
corte = lerp(carne, lerp(float3(.17,.0075,.006), float3(.070,.003,.0028), c), cheio);   // roughness .08 no cheio, .45 na carne seca
pele *= exp(-ralado*float3(.22,1.05,1.05));                      // ralado: corte borrado 1 mm, com ruído
// sangue que escorre, borrão e véu
e = R*0.4*saturate((correu-G)/0.05);   b = B*0.12*limpou;   s = veu*0.05*suor;
pele *= exp(-b*float3(3.6,13,19)) * exp(-s*float3(1.4,14,13));
cor   = pele*exp(-e*float3(4.6,24,27)) + float3(.040,.0018,.0018)*(1-exp(-e*14));
```
Vermelho do soco: `exp(-v*float3(.06,.72,.62))`; roxo: `exp(-r*float3(.62,1.12,.92))`. Sempre com ruído, nunca bola lisa. Fio: roughness 0,30, e 0,12 só onde `e` > 0,25. **Dê volume ao corte cheio com normal:** a superfície é abaulada.
**Forma:** pálpebra de cima desce 6 mm e a de baixo sobe 3; nariz quebrado é um **S** (meio 4 mm para um lado, ponta 2,5, raiz volta 1,5); maçã 4 mm; lábio 3; beirada do corte sobe 1.
**Como sangue de verdade se comporta:** nunca igual dos dois lados; enche o risco da boca antes de cair; na ponte do nariz cai para um lado só e contorna a asa; não brilha em risco comprido.

## Limites
Só a vista de frente, cabeça em pé, golpe no lado esquerdo **dele** (espelhe o `u` para o outro). Caiu no chão ou virou a cabeça: o caminho novo é do PC. Fonte: `fonte/escorre.py` (gotas que escorrem no relevo) e `fonte/folhas5.py`.
