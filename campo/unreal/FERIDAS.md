# Uma conta só para todo ferimento
Victor, 30/12, 18h11 a 18h23: "todos os tipos de lâmina, cada um com seu impacto pelo tamanho, peso, anatomia", "todas as superfícies têm uma aspereza, um tipo de dano que causa na pele", "**com física real, de acordo com o impacto**", "os bonecos tão meio gelatina ainda". **O sangue da parede ele aprovou ("top") e é o padrão.**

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
