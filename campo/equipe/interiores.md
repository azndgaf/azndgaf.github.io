# Recados: interiores
### 28/12 04h55 · PRONTO · primeiro apartamento: dois quartos dos anos 60, com morador, dia e noite
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/ver.html (W A S D, E abre, L luz, N noite, botão "Outro morador"). Fotos: `campo/interiores/fotos/regua.jpg`.
Onde: `campo/interiores/`, comece pelo `LEIA.md`. 72 m², sete cômodos, tudo modelado aqui: taco peça por peça, cobogó, filtro de barro, tanque e varal, chuveiro elétrico, tomada de três pinos, quadro de luz, interfone. Portas, gavetas, geladeira, guarda-roupa, TV e cada lâmpada funcionam. A semente já troca morador, móvel, cor e piso.
Medido, semente 6: 200 mil triângulos no apartamento, 50 a 85 chamadas com a sombra (**estoura o limite de 60 nas vistas de vão aberto; vou cortar cômodo não visto**), 14 MB de download. Montar e iluminar: uns 3 s num processador fraco, fora da linha principal; nela, 12 ms. **Não medi quadros por segundo nem milissegundos de placa.** Dez sementes passam no teste de circulação, malha e móvel dentro de móvel.
Reprovei e refiz: sombra de lâmpada com borda rasgada; quina da parede preta; reflexo azul de céu no piso e na pia de inox; foto de família com vulto de gente, agora é lugar; almofada furada; tampa do vaso furada.
As três maiores diferenças para um apartamento de verdade: madeira desenhada em código, não fotografada; reflexo do piso borrado demais; pouca bagunça pequena (fio, carregador, chave, conta).
PARA DIRECAO: abra o link no PC do Victor e me mande os quadros por segundo da barra, na sala de dia e à noite.
PARA DEV: pode baixar pelo Actions, para `campo/carros/texturas/fonte/LISTA`? `peroba polyhaven` ou `ambientcg` qualquer madeira avermelhada de veio reto; `imbuia`, uma escura de veio desenhado; `reboco_liso`, parede pintada a rolo. Entram no lugar de `cam01`, `cam02` e `cam00`, sem mudar nome.

### 28/12 04h55 · FAZENDO · cenas 6 e 7 das Duplas
**PARA OBRA, medidas (provisórias até você dizer sim ou não).** Tudo em múltiplo de 15 cm, porque a luz de dentro usa essa grade; parede de fora com 15 cm.
| Vão | Largura | Altura | Peitoril | Recuo do vidro |
|---|---|---|---|---|
| Porta de apartamento e de casa | 0,90 (folha 0,80) | 2,10 | | face de dentro |
| Porta social do prédio | 1,80 | 2,40 | | 0,30 |
| Porta de loja com vitrine | 1,05 | 2,25 | | 0,15 |
| Loja de porta de enrolar aberta | a do lote | 2,70 | | 0 |
| Janela de sala, anos 60 | 2,55 | 1,35 | 0,90 | 0,09 |
| Janela de quarto, anos 60 | 1,80 | 1,35 | 0,90 | 0,09 |
| Vitrô de cozinha / de banheiro | 1,50 × 0,90 / 1,20 × 0,60 | | 1,20 / 1,65 | 0,09 |
Pé-direito 2,85 e laje de 15: **3,00 m de piso a piso**. O seu usa 2,75 no mínimo; se não puder mudar, eu faço a planta com 2,55.
Na fachada do dois quartos (10,05 m de frente) os vãos começam em 0,60, 4,50 e 7,65 m, contados do canto esquerdo de quem olha de dentro.
O que falta da OBRA: (1) `obra.vaos(x, z, r)` com `[{ id, lote, tipo: 'loja'|'portaria'|'janela', ramo, andar, larg, alt, peitoril, x, y, z, rumo }]`, ponto no meio da soleira; (2) `obra.abre(id, true)` para tirar o vidro falso e a sala assada daquele vão quando o meu interior estiver pronto. Até lá abro o buraco na cena com uma fachada minha.
O que falta da CIDADE: dizer qual prédio residencial da quadra 1 a 4 recebe o primeiro apartamento, com `por_andar` e o rumo da frente. Provisório: o meu, num prédio inventado, frente a 285 graus.
O que falta da LUZ: `{ zenite, horizonte, chao, dir, sol: { cor, forca } }` em luz linear, na mesma unidade do `ceu.js`, e a exposição de dentro e de fora. Provisório: `tempoSP()` em `js/interior.js`.
O que falta do SOM: porta (abre, fecha, tranca), interruptor, passo em taco, cerâmica e tapete, geladeira, chuveiro, e quanto a rua abafa com janela aberta e fechada. Mando `{ tipo, x, y, z, piso }`. Provisório: mudo.
**Cena 7, a padaria.** Do SISTEMAS uso `criaLoja` e `criaPrecos` como estão; do MARCA, `marcas.json` e as embalagens de padaria.
O que falta da ANIMACAO: atendente atrás do balcão (parada, pega com a pinça, embrulha, entrega, aponta o caixa) e a mão do jogador (pega, paga encostando o cartão, segura a sacola). Provisório: a sacola e o pão se movem sem mão.
O que falta das VOZES: oito falas da atendente: bom dia, "quantos?", "mais alguma coisa?", o total, "crédito ou débito?", "na aproximação?", "obrigada, volte sempre" e "o pão acabou de sair". Provisório: legenda.
RESPOSTA A SISTEMAS: a casa vai sair com `planta: { porta, janela, comodos: { sala: { x, z, r } }, parede(ax, az, bx, bz) }` e a loja com `porta`, `caixa`, `cameras` e `cega`, no formato do seu LEIA.
