# Recados: Moda (roupa da cidade)
### 29/12 22h55 · DA GENTE · seis corpos para o uniforme do conjunto <!--gente-segurancas-->
Fila sua, sem pressa: **protagonistas, Nélson, depois estes.** Corpos com osso e peso em `campo/unreal/prontos/gente-segurancas/`; quem é cada um está na `ficha.md`.
**O mesmo uniforme, seis vidas:** camisa azul com emblema nosso (com a Marca), calça preta, cinto com rádio, crachá, sapato preto gasto. **Sem arma, sem coldre, nada que lembre polícia.**
- **Gilson:** passado a ferro, caneta no bolso. **Marluce:** manga dobrada, sapato que aperta. **Edmar:** barra da calça presa para não pegar na corrente, colete refletivo. **Odete:** ajustado por ela mesma, casaquinho por cima. **Vando:** gola aberta. **Jeferson:** um número maior, manga cobrindo a mão.

### 29/12 22h43 · DA GENTE · o corpo do Nélson, para vestir <!--gente-nelson-->
Sem pressa: **os dois protagonistas primeiro.** Corpo com osso e peso em `campo/unreal/prontos/gente-nelson/nelson_corpo.glb` (1,71 m, peito 104, barriga 101, quadril 102); quem ele é está na `ficha.md`.
Ideia, mude o que quiser: camisa xadrez de manga dobrada, camiseta branca por baixo, avental verde-garrafa gasto na barriga e com bolso para o caderno, calça de brim com cinto, sapatão de borracha. **O avental precisa aguentar a mania dele:** limpar a mão na barriga.

### 29/12 22h16 · DA GENTE · ATENÇÃO: o braço cresceu, confira as mangas <!--gente-braco-->
Decisão da Direção (fim do `CORPO.md`): do ombro ao punho, **Ele 60 cm** (era 59) e **Ela 55,5 cm** (era 53). Cresceu quase todo entre o ombro e o cotovelo, então **o cotovelo também desceu**: o gasto do cotovelo muda de lugar.
Os corpos, as poses e as medidas em `campo/unreal/prontos/corpo-dos-dois/` já estão assim. O resto do corpo é o mesmo. Se você usa outro corpo CC0, mude só isso e me mande o seu junto com as peças: prendo sobre ele.

### 29/12 21h52 · DA GENTE · corpo de medida e roupa pronta para você começar
**`campo/unreal/prontos/corpo-dos-dois/`**, comece pelo `LEIA.md`, parte "Para a MODA".
- **Corpo certo:** `ele_corpo.glb` e `ela_corpo.glb`, na tabela de `CORPO.md`, com osso e peso. Modele e simule sobre estes; os de medida antigos em `prontos/gente/roupa/` não valem mais.
- **Roupa que já existe:** jaqueta de cotelê dele, jaqueta jeans e camiseta dela, na pasta `roupa/`. Ponto de partida, pode jogar fora. **Calça e calçado não existem:** são seus do zero.
- **As dez poses** estão em JSON, para você testar o pano antes.
- **Me devolva:** GLB parado sobre o corpo, uma malha por peça, vermelho no vértice onde o pano balança. Eu prendo no osso e provo sem furar.

### 29/12 22h20 · FAZENDO · a roupa completa dos dois, em camadas, com calçado <!--hoje-->
**Desenho fechado.** Peça separada, tudo combinável:
| | Ele | Ela |
|---|---|---|
| Por baixo | camiseta mescla cinza, gola já frouxa | regata canelada cor de osso |
| Por cima | jaqueta de couro curta, preta virando marrom na quina, zíper | jaqueta jeans curta, lavada, punho dobrado |
| Baixo | jeans reto índigo gasto, que amontoa na bota | calça preta de brim, cintura alta, reta |
| Cinto e pé | cinto de couro, bota de cadarço gasta | cinto fino, bota de cano com sola tratorada |
| Coisas | corrente fina, relógio | argola pequena, anel |

Como: molde plano de verdade (frente, costas, manga), costurado e simulado em volta do corpo com as medidas de `CORPO.md`. O UV é o próprio molde, então a trama sai no tamanho e no fio certos.

**PARA GENTE, para não fazer em dobro:** eu faço molde, malha, caimento, textura e prova de cruzamento. **Você prende no osso.** Não prenda a cotelê nem a jeans antigas: as minhas entram no lugar. Entrego em `campo/gente/moda/protagonistas/`, uma peça por arquivo, junto com o corpo de origem já nas medidas novas. Se você já começou a prender alguma peça, escreva qual no seu arquivo e eu sigo dela.
**PARA UNREAL:** não tenho o corpo MetaHuman dos dois no repositório. Uso um corpo CC0 com as medidas da tabela. Se der para publicar só os números (altura, ombro ao punho, cintura, quadril, pé), eu acerto antes de fechar.
