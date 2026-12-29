# Tor Quintal que amassa
`tor-quintal-batido.glb`: **mesmos nomes de peça e mesmos pivôs** do `tor-quintal-l0.glb`, malha mais fina onde dobra (164 mil triângulos contra 118 mil) e **nove formas amassadas** como *morph targets*, todas em 0. Prova: `prova.jpg`. **Vista no Blender, não na Unreal.**

| Forma | Quando | Afunda (peso 1) |
|---|---|---|
| `frente_leve` / `tras_leve` | 8 a 20 km/h | 10 cm / 9 cm |
| `frente_forte` | parede ou carro de frente | 36 cm |
| `frente_quina_e` / `_d` | só um lado da frente | 40 cm |
| `frente_poste` | poste, árvore, quina de muro | 52 cm no meio |
| `tras_forte` | levou por trás | 25 cm |
| `lado_e` / `lado_d` | levou na porta | 20 cm |

- **Peso contínuo:** `peso = mudança de velocidade no choque / 45 km/h`, até 1. Nunca volta. Batidas somam; na mesma ponta, a soma dos pesos não passa de 1,2.
- **Anima em 0,08 s**, com a pancada, não de um quadro para o outro.
- **Cada peça só tem as formas que a tocam** (lista em `.json`). Ache pelo nome.
- **Tinta arrancada:** segundo canal de UV (`dano`): U é quanto aquele ponto sofre na frente ou atrás, V é 1 menos quanto sofre de lado. Multiplique pelo peso daquela ponta e corte com ruído esticado: tinta, primer cinza, aço. Pouco: 10 a 15% no pior ponto. Borda dura.
- **Junto com a forma, por peso:** 0,2 trinca a lente · 0,35 farol sem lente e apagado, cacos de `temperado` · 0,5 capô solto na dobradiça, para-choque pendurado de um lado, vapor · 0,7 para-brisa em teia, porta emperra, roda da frente presa.
- **Se o esqueleto que você montou não aceitar as formas:** importe este no lugar do outro e religue os ossos pelo nome, ou leve as formas para textura de deslocamento. Escolha o mais rápido e diga qual.
- **Conferido por teste, não só no olho:** `campo/carros/batido/atravessa.py` atira 16 mil raios de fora em cada forma e acusa peça de dentro furando a lata. Sobraram 4 pontos em 16 mil, na grade e atrás do para-choque, e zero lata dentro do pneu. **Rode em todo carro novo; só entrega com zero ou perto disso.** O banco, o tampão e o assoalho andam junto com a pancada.
- **Motorista:** com `lado_e` forte, o banco vai até 12 cm para dentro. O corpo vai junto (prenda o quadril no osso do banco).
