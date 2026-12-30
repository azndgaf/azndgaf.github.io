# Toda rua no nível da Loja da Augusta e da Farmácia, ou melhor

**Victor, 30/12, 15h58:** "acho que todas precisam de trabalho nas texturas, colisão dos objetos, precisa ficar no mesmo nível da loja da Augusta, da farmácia, pra melhor, mas nem tudo entrável, né."

**O que a foto mostra (`fotos/pronto-atalho.jpg`):** o lado esquerdo, da Obra, tem dono, tinta que soltou, varal e planta. **O lado direito é a base da Cidade com cor chapada:** parede de uma tinta só, portão igual, reboco sem trinca, janela preta. O chão é massa clara do começo ao fim. Ao lado de `fotos/loja-de-perto.jpg` parecem dois jogos.

## 1. Nem tudo abre. Tudo é verdade
| Classe | O que é | Quanto, por rua | Regra |
|---|---|---|---|
| **A. Entra** | casa, loja ou bar com interior inteiro | 2 a 4 | nível da loja e da farmácia, quatro paredes, teto e chão |
| **B. Não entra** | porta trancada, porta de aço baixada, portão com cadeado | todo o resto que o jogador toca | **por fora, a mesma qualidade da A.** A porta responde: maçaneta mexe, som de trancado, cachorro late, alguém grita lá de dentro. Janela com cortina, grade, vidro fosco ou luz acesa atrás do pano. **Nunca um cômodo pintado ou de mentira** |
| **C. Longe** | não dá para chegar | fundo | silhueta e cor certas; nenhuma parede lisa em lote repetido |
**Garagem e quintal da frente contam como fora:** dá para entrar neles mesmo na classe B.

## 2. Textura: o que cada casa precisa ter
1. **Matéria primeiro:** reboco, tijolo, telha, ferro, madeira, cada um com cor, relevo e aspereza próprios. A 50 cm se vê o grão; a 5 m, a trinca; a 50 m, a mancha.
2. **Três tintas, uma em cima da outra,** aparecendo onde bate mão, bola, para-choque e chuva.
3. **A água conta a história:** escorrido embaixo da janela, da calha e do ar-condicionado; barro no pé do muro; ferrugem que desce da grade.
4. **Vizinhos diferentes de verdade:** nunca dois portões, duas janelas ou dois padrões de luz iguais lado a lado. Cor chapada na parede inteira reprova.
5. **Chão:** remendo, tampa, sarjeta com barro, mancha de óleo na garagem, folha no canto, mato na junta, marca de pneu. Do claro ao escuro no mesmo quadro.
6. **Seis coisas de gente por fachada,** com motivo: chinelo, vaso em lata, pipa no fio, número pintado à mão, bicicleta sem roda, saco de cimento endurecido.

## 3. Colisão: o jogo inteiro é sólido
- **Ninguém atravessa nada:** corpo, carro, bala, bola, sangue e câmera batem em muro, grade, portão, escada, poste, vaso, carro parado e gente.
- **Grade é grade:** a bala, a mão e o olhar passam no vão; o corpo não. Colisão de barra por barra só até 3 m; longe, uma placa.
- **Três tipos de objeto:** **fixo** (muro, poste); **mexe** (cadeira, vaso, lata, saco, chinelo, portão: tem peso, cai e faz som); **quebra** (vidro, telha, vaso, tijolo solto: `DESTRUIR.md`).
- **Forma simples por dentro:** caixa e casco, nunca a malha bonita. Degrau de até 20 cm sobe sozinho.
- **Cada peça diz do que é feita** (`superficie`, lista em `../armas/MARCAS-DE-TIRO.md`): dali saem o som do passo, a marca de tiro, a faísca e o sangue.
- **Prova:** um boneco automático encosta em tudo o que há na rua, andando e correndo, e escreve o que atravessou, onde prendeu e onde flutuou. **Meta: zero.**

## 4. Quem faz
1. **Obra:** o lado direito da rua do Victor, casa por casa, a partir da que fica em frente ao portão dele. Lotes de três. Todas classe B, uma com quintal aberto.
2. **PC:** a prova automática de colisão nesta rua, e o campo `superficie` ligado ao material físico.
3. **Designer de interiores 1:** depois da gelatina, crítica a 50 cm de cada lote, ao lado da foto da loja.
4. **Materiais:** o chão (entra quando o limite da semana renovar).

**Aprovação:** foto do lote e foto da loja, mesma luz e mesma distância, uma do lado da outra. Se dá para dizer qual é a loja só pela qualidade, volta.
**Depressa se faz com peças, não com pressa:** a Obra guarda cada portão, janela, telha e mancha como peça. A rua seguinte nasce com elas.
