# Ninguém é repetido
Victor, 30/12, 19h04: "sinais, detalhes, etnia, origem, coisa de cinema mesmo, uma variedade sem precedentes, **ninguém é repetido**", "trabalhar isso nas roupas também". E: o nível de detalhe da mão "para o resto dos corpos, de todos os tipos e cores".
Código em `gente-viva/src/`: `pessoa.js`, `metabolismo.js`, `guarda.js`. Testes: `testa-*.mjs`, todos passando.

## Como nasce cada um
**Um número por pessoa.** Dele saem sempre as mesmas coisas, então ninguém precisa ser guardado na memória, e a pessoa que você viu ontem é a mesma hoje.
1. **Rosto:** 24 medidas, cada uma solta das outras, mais a diferença entre os dois lados. Rosto de verdade é torto.
2. **Pele:** tom em régua contínua e fundo rosado, amarelado ou oliva. A receita é a da mão (`prontos/pele-viva/`).
3. **Sinais:** pinta, sarda, cicatriz, vitiligo, queloide, tatuagem, mancha de sol, marca de óculos, dente torto, calo, estria. Lugar e tamanho próprios. Cada um tem perto de 15.
4. **Corpo:** 37 a 300 kg, altura à parte (`METABOLISMO.md`).
5. **Cabelo, voz e jeito de andar** próprios. De longe, reconhece-se gente pelo andar.
6. **Roupa:** guarda-roupa de poucas peças que ela repete, suja, lava, desbota e remenda. Escolhe pelo tempo, pela ocasião e pelo que está limpo. Caimento muda com o corpo.

## Origem
São Paulo é mistura: todas as regiões do Brasil, povos indígenas, descendentes e gente que chegou agora de muitos países. **Na Unreal, a forma parte de vários rostos do MetaHuman misturados,** nunca de um molde só por origem. Aparece também no nome, no sotaque, na comida e na festa. **O Urbanista confere a proporção por bairro no censo antes de fechar.**
**Nunca:** aparência decidir profissão, dinheiro, caráter ou crime; fantasia de etnia; sotaque como piada. O teste prova que o tom de pele não puxa mais nada.

## Provado em conta
- 6.000 pessoas: nenhuma cópia, e nenhum par parecido como irmão entre 18 milhões de pares.
- Roupa: em rua de 40 pessoas, quase nunca duas iguais.
- **É conta, não é foto.** Só vale quando dez pessoas lado a lado convencerem o olho.

## O que cabe na placa de 6 GB
Mapas de pele por parte do corpo, divididos por todos; cada pessoa traz só os números e os sinais. Perto: MetaHuman completo, poucos por vez. Meio: versão leve com o mesmo rosto e roupa. Longe: silhueta, cor e andar. **A troca nunca acontece com você olhando.**

## Quem faz
- **Designer de interiores:** receita da pele e sinais. **Estilista:** peças, caimento por corpo, gasto, remendo. **Cabeleireiro:** textura e corte sem repetir. **Movimento:** andar por pessoa. **Vozes:** tom e ritmo.
- **PC:** ligar o número da pessoa aos controles do MetaHuman. **Primeira prova: dez pessoas lado a lado,** corpo inteiro e rosto. Se duas parecerem parentes, reprova.

## Kits: modela uma vez, rende centenas
Victor, 30/12, 19h06: "dá para reaproveitar pequenas coisas, adaptando às necessidades morfológicas de cada um: olho, cabelo, roupa, tamanho; gerar **kits** que compõem tipos de personagem com variações; um punk pode ter cada uma das jaquetas e cada uma das calças daquele estilo, além das peças que todos compartilham; mas tem coisa que é só de caipira, coisa que é só de velho".
**Está no código** (`KIT`, em `gente-viva/src/guarda.js`): comum, punk, caipira, sênior, skatista, escritório, esporte, obra, roqueiro, praia.
1. **Três gavetas.** *Comum:* todo mundo usa. *Do kit:* só quem é do estilo. *Da pessoa:* cor, gasto, remendo, mancha e tamanho, que são só dela.
2. **Tudo combina com tudo dentro do kit.** 4 jaquetas e 4 calças punk são 16 conjuntos, antes de cor e gasto. Por isso toda peça do kit tem que vestir com todas as outras: mesma altura de cós, gola que cabe na jaqueta, barra que entra na bota.
3. **Ninguém é fantasia.** De um terço a metade do guarda-roupa é comum. Punk de chinelo no mercado existe.
4. **A peça se adapta ao corpo,** do tamanho 32 ao 70: largura, comprimento, sobra e dobra na barra saem da medida da pessoa. **Nunca esticar a mesma malha:** quatro moldes por peça (magro, comum, forte, gordo) e o ajuste fino entre eles. O de 300 kg usa sob medida.
5. **Vale para o rosto também.** Olho, orelha, dente, sobrancelha, barba e cabelo são peças: cada uma se encaixa na medida do rosto. Olho nunca é reaproveitado parado: muda íris, pálpebra, umidade e distância.
6. **Kit sai do gosto e da idade.** Nunca de cor de pele, origem ou dinheiro. O teste confere.

**Lista de trabalho: 73 peças de kit e 33 comuns, 106 ao todo.** Não faça tudo de uma vez. Ordem: comum (camiseta, jeans, bermuda, tênis, chinelo), depois punk inteiro como prova do sistema, depois sênior e caipira.
**Prova do kit:** seis punks lado a lado, corpos e idades diferentes. Se parecerem uniforme, reprova.
