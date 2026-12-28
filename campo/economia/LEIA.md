# Dinheiro, preços, lojas e marcas
Pedido do Victor (28/12 03h58): "interiores triple A, tipo GTA 6 mesmo, com coisas para comprar. Um sistema de dinheiro que faça sentido, com preços exatamente como é na vida real, e marcas mock de roupa, comida etc., como foi feito no GTA, mas no contexto do Brasil. Qualidade máxima, tudo modelado lindo, parecendo realidade."

## Preço: real, com fonte e data
- Moeda: **real**. Preço de dezembro de 2026 em São Paulo. Cada item em `precos.json`: `{id, nome, marca, loja_tipo, preco, faixa:[min,max], base, fonte, data}`. `base` diz qual produto real serviu de medida; ela fica no arquivo e **nunca aparece no jogo**.
- Sem fonte não entra. Prefira dado público: pesquisa de preços do Procon-SP, cesta básica do DIEESE, IPCA do IBGE, ANP para combustível, FIPE para carro (o catálogo já usa), tabela oficial de metrô, ônibus, táxi e estacionamento. Para o resto, a média de três lojas, com endereço e data. Nada de copiar catálogo inteiro de loja.
- O bairro muda o preço dentro da `faixa`: café na Paulista não custa o mesmo que no Grajaú. Loja cara é cara pela marca.
- Uma tabela só alimenta prateleira, cardápio, etiqueta, caixa, conversa e celular. Se dois lugares mostram preços diferentes para a mesma coisa na mesma loja, é defeito.

## Dinheiro que faz sentido
1. **De onde vem:** corrida por aplicativo, entrega, bico, trabalho, venda de carro próprio, saque e serviço por fora. Trabalho honesto paga o que paga na vida real por hora; o arriscado paga mais e cobra depois.
2. **Para onde vai:** comida, combustível, conserto, roupa, aluguel, estacionamento, multa, hospital, advogado, propina que pode dar errado.
3. **Vivo e conta:** Pix, cartão e dinheiro. Dinheiro vivo é o que se perde ao ser roubado ou preso. Muita gente na rua carrega pouco ou nada em espécie, então saque pequeno é a regra.
4. **Tempo do jogo:** preço é o da vida real, mas o dia dura 48 minutos. Quem ajusta o ritmo é a **renda por hora de jogo**, nunca o preço. Meta: a primeira refeição sai em minutos; o primeiro carro velho, em uma tarde boa; apartamento na Paulista, muitas horas.
5. **Teste que decide:** simular 30 dias de um entregador, de um dono de bar e de um jogador que só rouba. Se um caminho torna os outros inúteis, está errado.
6. Compra só com dinheiro do jogo. **Nada de dinheiro de verdade, caixa surpresa ou aposta que imite cassino real.**

## Lojas: comprar de verdade
Entra, anda, pega na prateleira, vê o preço na etiqueta, leva ao caixa, a atendente fala, o Pix apita, a sacola vai na mão. Roupa se prova no provador e o espelho mostra. Comida se come: morde, mancha, embalagem vira lixo. Furtar é possível: câmera, segurança, alarme na porta, testemunha.
Estoque muda com a hora e o dia. Fila na hora do almoço. Pão sai às 17h.
**Primeiras cinco:** padaria de esquina, mercadinho, loja de roupa de rua, farmácia, lanchonete. Depois: posto com conveniência, celular, tênis, salão, oficina, brechó, feira, camelô.

## Marcas: o método, no Brasil
Cada marca tem nome, dono fictício, ano, letreiro, cores próprias, embalagem, preço e **uma ideia**: o que ela diz de quem compra. A graça vem da ideia, não do trocadilho; muita marca é só boa e pronta para existir. Cobrir todas as faixas: a de luxo, a de shopping, a da rua 25, a genérica do mercado.
Grupos: roupa e tênis, comida e lanche, refrigerante, cerveja, café, salgadinho, chocolate, mercado, farmácia, limpeza, celular, operadora, banco, posto, cosmético, móveis, eletrodoméstico, academia, escola, time, app de entrega, corrida, streaming.
**Nunca:** nome, cor com forma, mascote, desenho de garrafa ou de embalagem que faça alguém confundir com a marca real. Bebida e remédio sem promessa nem dose.

## Qualidade
Produto é objeto, não figurinha: garrafa com vidro e líquido, saco amassado, etiqueta com dobra, fruta com mancha. Perto da mão, 3 a 8 mil triângulos; na prateleira, instância com nível baixo; fundo, imagem. Régua inteira em `campo/equipe/QUALIDADE.md`.

## Quem faz
| Quem | Entrega |
|---|---|
| **Sistemas** | `campo/sistemas/dinheiro.js` (carteira, conta, renda, contas a pagar, compra, furto), `campo/economia/precos.json` com fontes e a simulação dos 30 dias |
| **Marca** | `campo/marca/marcas.json` e as artes de letreiro, rótulo, embalagem, etiqueta e sacola em SVG |
| **Interiores** | lojas, prateleiras, balcões, cozinha, provador, caixa |
| **Materiais** | vidro com líquido, plástico filme, papelão, papel couchê, alumínio, tecido, comida |
| **Gente** | roupa modelada que se compra e se veste, no corpo de qualquer pessoa |
| **Anima** | pegar da prateleira, pagar por aproximação, provar, comer, beber, carregar sacola |
| **Vozes** | atendente, caixa, segurança, feirante, camelô |
| **Som** | porta, leitor, maquininha, geladeira, chapa, embalagem |
| **Catálogo** | preço de cada carro pela FIPE do carro que inspirou, por ano e estado |
| **Dev** | liga na ordem: carteira e cinco lojas primeiro |
