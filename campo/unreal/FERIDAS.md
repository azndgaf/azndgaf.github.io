# Uma conta só para todo ferimento
Victor, 30/12, 18h11 a 18h23: "todos os tipos de lâmina, cada um com seu impacto pelo tamanho, peso, anatomia", "todas as superfícies têm uma aspereza, um tipo de dano que causa na pele", "**com física real, de acordo com o impacto**", "os bonecos tão meio gelatina ainda". **O sangue da parede ele aprovou ("top") e é o padrão.**

**Regra-mãe desde 31/12: `PELE-QUE-APANHA.md`** (corpo inteiro, osso, dano por dentro).
**31/12:** como o corte se parece, enche, piora e escorre está em `prontos/feridas-rosto/LEIA.md` (2 e 2b), e vale para o corpo todo.

**Proibido sortear ferimento.** Ele sai de: velocidade no contato, massa que empurra, área que encosta, dureza, aspereza, quina e o que tem embaixo da pele naquele ponto. Números do jogo, acertados no olho, não de medicina.

| O que acontece | Conta | O que aparece |
|---|---|---|
| Lâmina pesada (facão) | energia do golpe, com o peso do braço junto; cada fatia de pele, músculo e osso cobra um preço; acabou, parou | talho que abre; osso marcado; membro fino sai limpo; dois golpes no mesmo lugar somam |
| Lâmina leve (faca, estilete, vidro) | fundo pequeno, boca pela lâmina | mostra a borda clara da pele e só depois enche e escorre; vidro deixa borda rasgada |
| Ponta (punhal, faca) | entra até o osso ou até o cabo | boca pequena, estrago fundo, atinge órgão |
| Batida (queda, parede, para-choque) | energia dividida pela área, vezes dureza; quina multiplica | mole só incha e fica roxo; osso perto da pele abre em linha torta |
| Arrasto (asfalto, cimento) | aspereza x peso x distância | risco na direção do arrasto: seco, depois pontinhos, depois carne viva com sujeira; pano rasga; rastro no chão |

- **Superfícies** em `gelatina/src/contato.js` (`SUP`): azulejo, cimento, asfalto, quina, borracha, grama. Toda peça da cidade já tem `superficie`: ligar uma na outra.
- **Lâmina também sofre:** estilete e vidro quebram no osso; vidro corta a mão de quem segura.
- **Gente não é gelatina.** Gelatina imita só músculo. Moleza por parte: crânio, canela e mão quase zero; peito pouco; barriga e coxa balançam uma vez e param. Está em `moleza()`, no `corpo.js`.
- **Atropelamento:** nada de animação pronta. Para-choque pega a canela, o corpo sobe no capô, voa e arrasta. Na Unreal, usar o carro de verdade.
**Para a Unreal:** esta tabela vira uma função só, chamada pelo contato da física. Primeiro o arrasto e a batida; lâmina depois.
**Falta:** machado, canivete, navalha, serrote e garrafa quebrada; osso que quebra e muda a forma do membro; roupa que rasga e solta pedaço; quina de verdade no laboratório.

## A régua: o boneco medido contra gente (30/12, noite)
Victor: "precisa medir melhor a batida, peso, física, pesquisa bastante". Medidor em `gelatina/regua.py`. **Todo corpo novo passa por esta tabela antes de ir para o jogo.**

| Medida | Estava | Ficou | De onde vem o alvo |
|---|---|---|---|
| Peso do corpo | 53 kg | 76 kg | homem médio; cada parte em % por de Leva 1996 (cabeça 6,9; coxa 14,2 cada; canela 4,3 cada) |
| Atrito deitado no chão | 1,2 (medida ruim: batia nos outros) | 0,60 a 0,64 | 0,6 é o valor usado nas contas de atropelamento (arXiv 0803.2402) |
| Luva no contato | 5,1 m/s | 7,7 m/s | olímpico: 9,1 em média, com 2,9 kg de massa (Walilko 2005) |
| Cabeça depois do direto | 1,4 m/s | 2,9 m/s | conta da massa repartida |
| Cabeça batendo no capô a 30 por hora | 80 ms, 8,6 m/s | 80 ms, 9,5 m/s | 50 a 140 ms na maioria; 83% da velocidade do carro, com folga de 23 (PMC8724547). O nosso está no alto |
| Corpo depois do carro a 30 | 5,8 m/s | 7,0 m/s | perto de 0,9 da velocidade do carro |
| Cabeça no chão em queda mole | 2,6 a 4,0 m/s | 3,0 a 4,4 m/s | 2,0 a 7,4 (PubMed 25608913) |
| Empurrão do tiro | até 3 vezes o real | peso x velocidade do projétil | bala fura, não arremessa: quem cai, cai porque a perna falha |

**Regras que saem daqui:** 1) peso é por parte do corpo, nunca um número só; 2) susto e empurrão são coisas separadas; 3) soco do jogador começa mais lento e chega ao olímpico treinando na academia; 4) gordo e magro mudam o peso de cada parte, não só a forma.
**Não medido:** distância do arremesso a 45 e 60 por hora (a sala acaba antes), fluidez na máquina do Victor.

## Onde a gente sangra (Victor, 30/12, 18h46: "não é um corte aleatório")
**31/12: a regra que vale agora está em `prontos/feridas-rosto/LEIA.md`, parte 1** (osso embaixo, força, sorteio e a régua dos 282 lutadores). A lista abaixo é a ordem antiga.
Cada parte do rosto **soma** a pancada que levou. Ordem do que cede primeiro, do mais fácil ao mais difícil:

| Parte | Primeiro | Se continuar apanhando |
|---|---|---|
| **Nariz** | sangra pelas duas narinas, desce pelo lábio e pinga do queixo | quebra: estala, entorta para o lado do soco, sangra o dobro |
| **Boca** | lábio corta no dente por dentro, fio no canto da boca, cospe sangue | lábio racha para baixo; voa um dente |
| **Maçã do rosto** | incha e fica roxa, quase nunca abre | corte pequeno e deitado, em cima do osso |
| **Supercílio** | abre na linha da sobrancelha, o sangue entra no olho | corte maior, e o olho fecha de inchado |
| **Testa** | quase não corta com luva | com quina ou cabeçada abre e sangra em lençol |
| **Queixo e mandíbula** | quase não sangra | é onde mais derruba |
| **Orelha** | incha | fica deformada |

Em lutas de verdade, corte em volta do olho é a lesão de olho mais comum no boxe e no MMA (PMC10926996), e o nariz é o osso do rosto que mais quebra (PMC2966561).
**Lâmina, quanto sangra por lugar:** pescoço de lado, em jato; parte de dentro da coxa e do antebraço, muito; couro cabeludo, muito e em lençol; rosto, bastante; peito e barriga, médio; costas e canela, pouco (na canela aparece o osso). Mapa em `irriga()`, no `gelatina/src/rosto.js`.
**Golpes:** o corte segue o movimento do mouse; parado, alterna diagonal, de volta, revés, de lado, de cima e de baixo. Furo reto, por baixo e de lado, conforme onde ele mira.
