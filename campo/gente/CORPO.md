# O corpo dos dois: a régua que faltava (29/12, 21h45)
O Victor viu a foto da calçada: **"a qualidade dos bonecos tá podre, braços de ET, nem se compara com os interiores"**. Ele tem razão. A Direção elogiou cedo demais. **Nenhuma foto dos dois sai para ele antes de passar nesta folha.**

## O que está errado, olhando de perto
1. **Braço esticado e fino, nela principalmente:** o antebraço é comprido demais e a mão passa da barra do short. Cara de osso puxado pela animação de outro esqueleto, não de corpo mal feito: no estúdio o ombro dela está certo.
2. **Mão grande e mole,** dedo aberto igual aos dois lados.
3. **Camiseta a vácuo:** gruda embaixo do peito e na cintura. Pano de verdade cai do peito reto e dobra na cintura.
4. **Cabelo em lâmina,** com a raiz branca vista de trás e borda serrilhada no rosto. Vira capacete.
5. **Granulado** no braço e na roupa na contraluz.
6. **Pose de boneco:** braços longe do corpo, peso nos dois pés, olhar no chão.
7. **Montagem na qualidade média:** o rosto perde o que tem de lindo no estúdio.

## O corpo certo
| | Ele | Ela |
|---|---|---|
| Altura | 1,81 m | 1,68 m |
| Do ombro ao punho | 59 cm | 53 cm |
| Mão | 19 cm | 17,5 cm |
| Braço, antebraço, punho (volta) | 34, 28,5 e 17,5 cm | 27, 23 e 15,5 cm |
| Peito, cintura, quadril (volta) | 102, 81 e 97 cm | 88, 69 e 96 cm |

**Três testes de olho, com os braços soltos:** o cotovelo fica na altura da cintura; o punho, na altura da virilha; a ponta do dedo, no meio da coxa. De braços abertos, a envergadura é a altura, com 3% de folga. Ela é magra e forte, não frágil: antebraço com músculo, ombro com volume.

## A ordem do conserto
1. **Prova do culpado:** ponha os dois parados, sem animação nenhuma, e meça os ossos do braço. Depois com a animação. **Se mudar mais de 1%, é o repasse da animação.** Conserto: no esqueleto do MetaHuman, *Recursively Set Translation Retargeting Skeleton* da coluna para baixo na árvore, raiz em *Animation* e bacia em *Animation Scaled*; acerte a pose de base (*Edit Retarget Pose*) até ombro, cotovelo e dedo casarem. Se já saírem errados parados, é a medida do corpo no criador: use a tabela.
2. **Qualidade alta** para os dois, não média. Só **um** aparece por vez jogando; o outro fica fora da tela ou longe. Meça o custo antes de cortar.
3. **Cabelo de fio** até 6 m, com o encaixe novo da Gente. Fio some? Confira se todos os níveis de detalhe do cabelo estão visíveis e com o tipo certo.
4. **Sombra limpa** neles.
5. **Parado como gente:** peso numa perna, ombro solto, cotovelo a 5 graus, dedos em alturas diferentes, respiração, olhar em alguém.
6. **Roupa da Gente,** com folga e dobra. Até ela chegar, a mais solta que o MetaHuman tiver, calça comprida e tênis. Descalço e de short, nunca mais.

## A prova
Uma folha: **corpo inteiro de frente, de lado e de costas**, os dois, na `Luz_Estudio`; os mesmos na calçada da Quitanda; e quatro quadros andando. Ao lado, `fotos/protagonistas.jpg` e `fotos/loja-de-perto.jpg`. A pergunta é uma só: **parecem ter saído do mesmo jogo que a loja?** Se a resposta demorar, é não.
