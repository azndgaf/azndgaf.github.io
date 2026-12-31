# Regra de partida em C++, para o executável
C++ puro (std), sem nada da Unreal dentro: compila e se prova fora do editor. Metros, Z para cima; na Unreal, x100 e Y invertido.
**Compilado e testado só no g++ do Linux. Nunca passou pelo compilador da Microsoft nem pela Unreal.**

| Arquivo | O que faz | Prova |
|---|---|---|
| `Sangue.h` | `gelatina/src/pintas.js` + `escorridos.js`: gota no ar, mancha com o ângulo certo, escorrido que afina e para | `prova/prova.cpp`, 0 falhas; `prova/parede.jpg` |
| `Bairro.h` | quando toca o letreiro ao entrar num bairro, com a opção do menu | `prova/bairro.cpp`, 0 falhas, no mapa de verdade |

**`Sangue.h`:** `Tiro()` cria as gotas; a cada quadro, trace uma linha entre `Lugar(g, antes)` e `Lugar(g, agora)`; bateu, `Marca()`; desenhe na folha e chame `Escorrido::Junta` e `Passa`.
- Serve em qualquer superfície. O "para baixo" é a gravidade do mundo deitada nela, então **não escorre mais de cabeça para baixo**. Testado em parede reta, torta e inclinada; no chão não escorre.
- Mesma semente, mesma mancha.
- Peso aqui: 0,17 ms para calcular as 350 gotas inteiras, sem os traços na cena; o escorrido é desprezível. **Sobra para subir a V9 de 350 até umas 1.000 gotas**, que é o que dá a névoa fina da foto aprovada. Meça com os traços ligados antes de fixar.
- Força e abertura do cone (`Tiro`: 9 m/s e 0,42 na saída; 3,2 e 0,8 na volta) são escolha minha a olho. A conta da gota é a da versão 7. A foto não tem a mancha de massa do tiro nem o material: é só a prova do lugar e do caminho.

Próximos, nesta ordem: braço na ferida (`reage.py`, `mao-na-ferida.json`), bala (`bala.py`), soco (`soco.py`), porta (`interacao.py`).
