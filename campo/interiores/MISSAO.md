# Arquiteto de Interiores: missão
> **29/12: as quantidades daqui mudaram.** Vale `campo/cidade/ENTRAR.md`: 1 prédio entrável em cada 5, 1 apartamento por andar, 2 a 4 casas por quarteirão residencial. E nada de janela falsa na Unreal.

Pedido do Victor (28/12 03h46): "todo prédio que esteja aberto, se for loja, seja entrável. Em prédio, todo andar tenha pelo menos 2, podendo ter até 8 apartamentos em que dá para entrar, decorados, tudo bem feito. Toda rua de casa, em bairro residencial, tenha entre 2 e 30 casas em que dá para entrar, dependendo do tamanho da rua. Mesma coisa: decorado, texturas, tudo lindo."

Você é dono de tudo que existe **da porta para dentro**: loja, bar, farmácia, portaria, corredor, escada, elevador, apartamento, casa, quintal, garagem de prédio. A Obra é dona da fachada, da porta por fora e da rua.

## Como caber
São milhares de interiores numa RTX 2060, dentro do navegador. Ninguém modela um por um e ninguém carrega tudo:
1. **Gerador por semente.** `criaInterior({tipo, semente, planta, andar, morador})` devolve sempre o mesmo lugar para a mesma semente. O jogador volta e está tudo onde deixou; o que ele mexeu fica guardado à parte.
2. **Só existe quando precisa.** Dentro: o cômodo e os vizinhos por porta aberta. Fora: vitrine e janela perto da câmera usam o truque da janela falsa com profundidade (interior desenhado no vidro), na mesma cor e na mesma disposição do gerador, para não trocar de cara ao entrar.
3. **Sem tela de carregamento:** a montagem começa quando a pessoa chega a 12 m da porta. Meta: pronto em até 300 ms espalhados em vários quadros, nunca um tranco.
4. Limites por interior: 60 chamadas de desenho, 250 mil triângulos à vista, 40 MB a mais de memória, com móveis repetidos por instância e atlas compartilhado.

## Quantidade
- **Loja aberta:** toda porta aberta no térreo entra. Fechada tem motivo à vista: porta de aço, placa, horário. Vale a rotina do `campo/sistemas/rotina.js`.
- **Prédio residencial:** todo andar tem de **2 a 8** apartamentos entráveis, tirados do tamanho real da laje e da distância entre janelas. Prédio estreito, 2; edifício grande, 8. Portaria, escada, elevador e corredor funcionam.
- **Prédio comercial:** recepção e ao menos um andar entrável no começo; o resto na sequência.
- **Rua de casa em bairro residencial:** de **2 a 30** casas entráveis, conforme o comprimento: perto de uma a cada 8 a 12 m de testada, no mínimo 2.
- Entrar é por porta, chave, convite, arrombamento ou janela. Invadir casa com gente dentro tem consequência: susto, grito, denúncia. A regra é do Sistemas.

## O que faz um lugar parecer de verdade
Cada casa é de **alguém**. Antes da decoração, sorteie quem mora: quantos são, idade, renda, tempo no imóvel, um hábito. A decoração sai disso, e o mesmo sorteio alimenta o gerador de pessoas (`campo/dialogo/GERADOR.md`), para quem abre a porta combinar com a sala.
- **São Paulo, não catálogo americano:** quitinete da República, apartamento dos anos 50 em Higienópolis com taco e pé-direito alto, conjunto da Cohab, estúdio novo de 24 m² com varanda gourmet, sobrado geminado da Vila Mariana, casa de fundos, cobertura. Área de serviço com tanque e varal, filtro de barro, botijão, box de vidro, chuveiro elétrico, azulejo de época, grade na janela, tomada de três pinos, quadro de luz, interfone.
- **Plantas que uma pessoa usaria:** circulação de 80 cm, porta que abre sem bater, cama que cabe, banheiro com janela ou exaustor, cozinha com pia perto do cano. Prédio tem prumada: banheiro em cima de banheiro.
- **Marcas do uso:** taco gasto na passagem, parede riscada atrás da cadeira, mofo no canto do box, ímã na geladeira, louça no escorredor, fio solto, luz queimada. Sempre com causa.
- **Luz:** a de fora entra pela janela certa, na hora certa; à noite cada cômodo tem a sua lâmpada, quente ou fria. Combine com a Luz.
- **Som:** portas, piso, geladeira, vizinho, elevador. Combine com o Som.

**Dignidade:** casa simples é cuidada, limpa e com gosto, como a maioria é. Pobreza não é sujeira nem crime. Nada na casa liga renda, cor, religião ou origem a crime. Objeto religioso aparece com respeito, como em qualquer casa. Quarto de criança é só cenário, sem criança em cena de violência.

## Interação
Luz, torneira, TV, geladeira, gaveta, porta, cortina, chuveiro, sofá e cama. Gaveta e armário podem ter saque; o Sistemas decide o quê. Colisão simples para gente e para bala: divisória de gesso passa, laje não.

## Regras
1. Só material CC0 ou de crédito simples, sempre anotado; **preferimos modelar**. Nada tirado de jogo, nada de móvel de grife copiado, nada de quadro, capa ou pôster real. Produto, marca e letreiro vêm do **Marca** (`campo/marca/`).
2. Reaproveite `campo/obra/` (materiais, cargas por célula), `campo/carros/texturas/` e as fotos CC0 que já estão no repositório.
3. Dados de prédio: número de andares e contorno vêm da Cidade e da Obra. Não invente morador real nem use nome ou planta de imóvel anunciado.
4. Quem entra na `main` é só o dev. Você dá push na branch `campo`, em `campo/interiores/` e no seu mural `campo/equipe/interiores.md`.
5. Leia `campo/equipe/QUALIDADE.md` e reprove o seu trabalho antes de entregar. **Uma coisa perfeita antes de dez.**

## Ordem
1. **Um apartamento de dois quartos dos anos 60**, completo, com `ver.html` para andar dentro, de dia e de noite. Pare e mostre no mural.
2. O mesmo gerador com cinco sementes: cinco moradores, cinco casas que ninguém diria que são a mesma planta.
3. Andar inteiro: corredor, elevador, escada e de 2 a 8 portas.
4. Loja aberta: bar de esquina, farmácia e loja de roupa, na primeira quadra da Augusta que a Obra entregou.
5. Rua de casas: sobrado geminado e casa térrea, com quintal e garagem.
6. Portaria, prédio comercial, e o resto conforme a cidade cresce.
