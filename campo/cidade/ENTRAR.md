# Bairro com cara própria e lugar onde dá para entrar
Pedido do Victor, 29/12, 12h52. **Vale para cidade, obra, interiores e sistemas.** Substitui os números antigos (2 a 8 apartamentos por andar).

## Peças por distrito
Cada distrito tem o seu jogo de peças (piso, portão, janela, muro, letreiro, planta, móvel, bagunça). Na hora de montar um lugar, o sorteio puxa:
- **60%** do básico paulistano, que existe em todo canto;
- **30%** do próprio distrito, que dá a identidade;
- **10%** de outros distritos, com os vizinhos pesando mais. É o que quebra a repetição sem apagar a cara do bairro.

As três ou quatro peças-símbolo do distrito quase não vazam para fora. Os números são ponto de partida: afinar olhando foto.

## Onde dá para entrar
| O que | Quanto |
|---|---|
| Loja aberta | todas. Fechada tem porta de aço baixada |
| Rua sem loja | pode, é normal |
| Casas | 2 a 4 por quarteirão residencial |
| Prédios | **1 em cada 5**, e pelo menos 1 por quarteirão que tenha prédio |
| Dentro do prédio entrável | portaria, escada ou elevador, corredor de todo andar, **1 apartamento por andar**, e telhado quando fizer sentido |

- **Nada de sorteio cego.** Os entráveis se espalham, não se juntam num quarteirão só.
- **Como o jogador sabe:** de longe, só pelo mundo (luz na portaria, portão encostado, som de TV). De perto, **uma bolinha branca pequena na maçaneta**: aparece a 2,5 m, abre as opções a 1 m, some quando se afasta ou olha para outro lado. Sem texto, sem seta, nada no mapa. Porta sem bolinha não abre, e pronto.
- **Três níveis:** *à mão* (história, lojas importantes), *montado e revisto* (peça + regra, alguém olhou), *montado na hora* (peça + regra + número de semente; é o mesmo apartamento toda vez que se volta, e o que o jogador mexeu fica guardado).
- **Cada um tem dono:** quem mora ali, idade, quanto ganha, o que acabou de fazer. A arrumação sai disso. Apartamento sem dono é cenário vazio.
- **Todo entrável serve para algo:** fuga, vista, esconderijo, coisa para pegar, vizinho que chama a polícia, vista do interior de outro prédio.
- **Criança em casa:** a casa não pode ser invadida nem roubada (regra já existente).
- **Nada entra em nada, e tudo se usa:** o montador testa todo par de peças e recusa o cômodo se um móvel atravessar outro, se uma porta não abrir inteira ou se sobrar menos de 70 cm para passar. Refaz com outra arrumação; nunca aceita quebrado.
- Só carrega o andar em que se está.

## A porta: abrir, mixa ou arrombar (Victor, 29/12, 13h03)
| Estado da porta | Chance de partida |
|---|---|
| Trancada | **80%** |
| Fechada sem tranca | 14% |
| Encostada | 6% |

A chance muda com o lugar: prédio com porteiro e bairro rico trancam mais; vila, cortiço e loja aberta, menos; de madrugada, mais 10 pontos. **O estado é sorteado uma vez por dia do jogo e fica guardado:** sair e voltar não sorteia de novo. A fechadura já vem com a tranca de `invasao.js` (comum, reforçada, multiponto).

**Opções na bolinha**, só as que valem naquela hora:
- **Abrir:** aparece sempre. Trancada, a maçaneta mexe, a porta não vai, e aí surgem as outras duas. Tentar também faz um barulhinho.
- **Mixa:** só se tiver uma no bolso. Silenciosa. Errou, **ela quebra** e fica um pedaço no chão.
- **Arrombar:** ombro ou chute. Rápido e barulhento: vizinho acorda, cachorro late, alguém liga 190. Porta de aço e portão não cedem no ombro. A porta **fica quebrada** e quem passa vê.

**Item novo: mixa.** Pequena, empilha até 10, vem com quem vende coisa sem nota ou no bolso de alguns personagens. Dura mais na tranca comum (3 erros), menos na reforçada (2) e na multiponto (1). Quem usa muito melhora devagar.
**Minijogo nosso, não o do Skyrim:** na mão do personagem, sem tela separada, com o mundo correndo em volta. O jogador procura o ponto pelo **som e pela vibração** do controle; quanto mais perto, mais seco o clique. Forçou fora do ponto, quebra. É abstrato de propósito: **não ensina a abrir fechadura de verdade**, nem no texto, nem na animação. Opção de acessibilidade: sinal visual e modo automático com chance fixa.

**Criança:** casa com criança em casa não mostra a bolinha para invasão (regra de `invasao.js`).

## Variedade: o que torna cada um único
Cada interior leva, além das peças do bairro:
- **1 a 3 coisas únicas da história do morador**, que não se repetem no mesmo distrito: aquário enorme, coleção de camisa dos Cortinas, máquina de costura com encomenda, oratório, bateria no quarto, parede de disco, parto de gata na gaveta, mala pronta na porta.
- **1 acontecimento recente:** jantar pela metade, mudança, pia vazando, festa de ontem, luz cortada.
- **1 raro de verdade em cada 40:** estufa de orquídea, estúdio de rádio pirata, apartamento vazio com só uma cadeira, quarto fechado há anos. Jogador conta para o amigo.
- Planta com 6 a 10 variações por tipo de prédio, espelhada, com parede derrubada ou puxadinho.

## Prova antes de crescer
Um prédio inteiro perto da Quitanda, por esta regra. O primeiro teste inclui as três formas de passar pela porta. Se cinco andares seguidos não parecerem o mesmo apartamento, a regra serve.
