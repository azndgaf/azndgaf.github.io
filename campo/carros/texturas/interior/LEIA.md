# Interior por época e por carro

Cada um dos catorze carros tem o banco que a ficha do Catálogo descreve: veludo vinho com botão no Chaveco, quadriculado de 25 mm no Fiasco Um, risco roxo e verde no Racha, couro com pesponto prata no Cidadão. Fotos em `fotos/` (`chaveco-depois-antes`: à esquerda o novo; `quatro`; `fiasco`, feita antes de fechar os furos da costura).

`node campo/carros/texturas/interior/ligar-interior.mjs PASTA/paulista`, depois de `ligar-frota` e do encaixe do Dano. `?interior=nao` desliga. Mais 2,3 MB.

- **Época:** 80, 2000, 2014 e 2026 escolhem tecido, plástico, quadro de instrumentos e tela. Antes todo carro usava o de 2014. Tudo em `FICHAS`, no `interior.js`.
- **Uso conforme o ano:** aba do banco do motorista roçada, rasgo com espuma, mancha, sol no topo do encosto e do painel, trinca no painel velho, forro amarelado, areia no carpete, tapete de borracha, volante gasto às 10h e 2h.
- **Costura:** decide na conta onde acaba um tecido e começa o outro. `fechaBanco` tampa os furos que a malha enxuta deixou na divisa.
- **Conta:** 7 texturas por material, medido no jogo; seis partes dividem o mesmo programa entre os carros.
- **Não vi de perto:** rasgo, trinca do painel e areia, um por um. **Não medi** quadros na placa.
- **Falta:** terço, cheirinho, boleto e copo, que pedem malha; painel com desenho próprio por época, que é do modelo e do Marca.
