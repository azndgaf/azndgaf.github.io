# Portaria, trem e viela na Unreal
Regra em `portaria.js`, `trem.js` e `notado.js`. **Testada só fora da Unreal.** Tempos, lotação e chances são estimados. Três componentes pequenos, nenhum no *Tick*: *Timer* de 0,1 s com o jogador perto.

## 1. Portaria: `BP_Portaria`, uma por entrada
| Chega | O que fazem |
|---|---|
| Morador, a pé ou no carro dele | abrem em 0,8 ou 2,2 s, com a frase da hora |
| Morador em outro carro | abrem e anotam a placa |
| De fora, com visita | interfonam 12 s; de dia atendem 85% |
| De fora, sem dizer aonde vai | não abrem e anotam |
| Rosto tapado | pedem para mostrar |
| Arma à vista, ou placa avisada pela polícia | não abrem e chamam a polícia, em 6 a 25 s |
| Furou a cancela | saem da frente, anotam, chamam. Cancela quebrada por 2 dias |

1. *Trigger Box* de 6 m de cada lado e a tabela acima num *Select*. Morador é um `Id` numa lista, **nunca a aparência**.
2. O **livro** é um *Array* no SaveGame (dia, hora, placa, motivo). A polícia consulta: é assim que a placa anotada volta para o jogador.
3. Equipe, **quatro por turno e oito por dia** (palavra do Victor): na principal, 2 na entrada de carro e 1 na de pedestre; 1 na das casas. Turnos das 6h às 18h e das 18h às 6h. À noite, um dos dois do carro pedala 25 min e para 20.
4. **Sem arma, sem perseguir, sem encostar.** O personagem deles não tem soquete de arma nem árvore de combate.

São três `BP_Portaria`: carro, pedestre e casas.

## 2. Trem: `BP_Viagem`
1. **Catraca:** cobra a tarifa do metrô em `precos.json`. Sem saldo, trava. Dá para pular: às vezes um agente manda voltar e pagar.
2. **Horário:** 4h à meia-noite, sábado até 1h. Intervalo de 5 min no pico, 8 no dia, 14 cedo e tarde, 12 no domingo.
3. **Lotação:** de manhã enche para o centro, à tarde para cá. No máximo **26 pessoas desenhadas**; o resto é som e calor.
4. **O vagão é um nível próprio, sempre carregado**, longe dos dois bairros. O jogador entra nele e a janela é uma faixa de paisagem que anda.

| Segundo | O que acontece |
|---|---|
| 0 | portas fecham |
| 16 | *Unload Stream Level* do bairro de trás; quando acabar, *Load Stream Level* do outro, sem bloquear. **Um de cada vez, por causa dos 6 GB** |
| 46 | baldeação em Pinheiros; dali em diante a janela é túnel |
| 74 | o destino tem de estar pronto. Se não estiver, o trem para: "aguardando sinal" |
| 80 | aviso de chegada |
| 90 | portas abrem do outro lado |

5. No jogo passam 1h12. Avise o `BP_Relogio`.
6. **Nunca abra a porta com o mapa pela metade.** Depois de 45 s parado, volte à estação de origem.

**Só o PC confirma:** o `D:` é HD comum. Meça quanto leva para carregar a Paulista. Mais de 58 s não cabe na viagem.

## 3. Viela: `AC_Notado`, no jogador
1. *Spline* da viela, do campo (0) à ponta (150). Metade de baixo (até 75 m): nada acontece, é onde as crianças brincam. **Criança a menos de 25 m, em qualquer ponto: a atenção só cai.**
2. `Atencao` de 0 a 1 sobe com a fundura, e com o que ele **faz**: filmar, arma na mão, correr, parar, encarar, entrar de carro. Desce se é conhecido, se vai com morador, se dá meia-volta.
3. Os degraus, para um estranho a pé: olham, assobio, silêncio, abordam.
4. `Atencao` manda no som: o rádio e a conversa baixam, o cachorro late, depois nada. **O silêncio é a cena.**
5. Abordaram: ir embora, conversar, bater boca. Conversar pode deixar **devendo um favor**, que é só sim ou não; o conteúdo é da história.
6. **Não ponha** preço, produto, gesto de compra, nome de grupo nem ícone. O sistema não tem esses campos.

## Aceitação
- Sair e voltar para casa: abrem sem perguntar, e a frase muda com a hora.
- Palmeiral até a Paulista três vezes, sem engasgo nem porta para o vazio.
- Descer a viela até o silêncio, dar meia-volta e sair, sem ninguém tocar nele.
