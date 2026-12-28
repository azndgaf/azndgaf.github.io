# Interface de Cr1me Hed1ondo
Ver tudo por cima das fotos: `index.html`. PageUp e PageDown trocam de cena; Alt mostra o que sumiu; o canto troca entre janela, 16:9 e 21:9.

## A ideia
**Letra limpa sobre a cidade.** Tudo que enche ou esvazia é um traço liso: vida, colete, giro do motor, carga, volume, a busca que esfria. Amarelo é só você, o alvo e a escolha, num traço fino. Vermelho com azul é só polícia. O resto é branco sobre a cidade, com muito espaço vazio.
- **Uma família, dois pesos:** Libre Franklin 400 e 600 (OFL). Maiúscula só na primeira letra. Nada de condensada, inclinada ou contorno na letra. Os dez algarismos têm arquivo próprio, todos com a mesma largura, para número que corre não tremer.
- **Tamanho e contraste:** menor letra 20 px em 1080p; 7 para 1 na mediana do fundo. No menu, o item não escolhido é branco a 62%, porque a 55% dá 5,8 para 1.
- **Pixo só na abertura:** a Meio-Fio mora em `campo/marca/abertura/letra/` e não vai para o jogo.
- **Procurado** são as seis luzes do giroflex, os seis níveis de `policia.js`. Acesas alternando: estão vendo você. Apagadas pela metade: perderam, e a linha embaixo mostra quanto falta.
- **Mapa e vida** são um objeto só: vida no lado esquerdo do aro, colete no direito.

## Pôr no jogo
```
node campo/marca/ligar-interface.mjs PASTA/paulista          (por último, depois da receita; --ver só confere)
```
Cria `js/interface/` (394 KB), monta o mapa com as ruas e os prédios do próprio jogo e troca o que era da tela velha em `index.html`, `main.js`, `dica.js` e `rua/missao.js`. Se um trecho mudou, diz qual e não grava nada. Rodar de novo só atualiza os arquivos.
- **`ponte.js`** é o encaixe: lê o jogo por funções que o `main.js` entrega em `UI.liga({...})` e não tem regra. `ponte.css` veste o que sobrou da tela antiga (escolha de conversa, avisos de teste, medidor do motor).
- **Teclas novas:** Esc pausa (menu, salvar, carregar, opções); Tab mostra de novo o que sumiu.
- **Jogos gravados:** `localStorage`, chave `crime-hediondo-jogos`, seis espaços; o primeiro é automático. Guarda lugar, hora, personagem, foto e `ciclo.salva()`. Não grava dirigindo, voando, procurado ou no meio da missão.
- **Opções:** chave `crime-hediondo-opcoes`.

## Quando cada coisa aparece
| Peça | Aparece | Some |
|---|---|---|
| Lugar | ao trocar de rua | 5 s |
| Objetivo | ao mudar | com alvo, depois de 8 s fica só a distância; sem alvo, 10 s |
| Dinheiro | ao mudar, com a diferença | 5 s |
| Mapa | dirigindo, com alvo ou procurado: sempre. A pé, sem nada disso | 8 s |
| Vida | ao se ferir | 8 s; abaixo de 30% não some |
| Colete | junto da vida, só se tiver | com ela |
| Procurado | do nível 1 em diante | ao esfriar |
| Velocidade | dirigindo | ao sair. Combustível, motor e pneu só com problema |
| Arma | ao trocar ou gastar bala; mirando, sempre | 4 s |
| Tecla | perto do que ela faz | ao se afastar |

## Ligar (Dev)
```html
<link rel="stylesheet" href="marca/interface/interface.css">
```
```js
import { criaInterface } from './marca/interface/interface.js';
const ui = await criaInterface({ raiz: document.body, mapa });      // mapa: { vias: [{ nome, larg, pts: [x, z, ...] }], predios: [[x, z, ...]], parque: [[...]] }
// pode chamar a cada quadro: só mexe na página quando o valor muda
ui.dinheiro(conta.vivo);
const o = ciclo.objetivo(); ui.objetivo({ ...o, metros: o.alvo ? Math.hypot(o.alvo.x - P.x, o.alvo.z - P.z) : undefined });
ui.procurado(cid.policia.tela('eu'));
ui.vida({ saude, colete });                                         // 0 a 1
ui.carro(dirigindo ? { kmh, marcha, giro, nome, combustivel, motor, pneu, farol } : null);   // marcha -1 é ré; giro, combustivel e motor de 0 a 1
ui.arma(arma ? { id, pente, bolso, mirando } : null);               // id de armas.js
ui.mapa({ x, z, rumo, raio: 150, sempre, alvo, rota: [x, z, ...], busca, pontos: [{ x, z, icone: 'metro' }, { x, z, cor: '#4b97ff', prende: true }] });
ui.lugar('Rua Augusta', 'Consolação'); ui.dica(['F', 'Entrar'], ['E', 'Falar', 0.4]); ui.legenda({ quem: 'Atendente', texto: 'Que mais?' }); ui.aviso({ app: 'recado', titulo, texto });
ui.roda({ sel, pos }); ui.mala({ carro, vao, dentro, acoes, ao }); ui.celular({ hora, data, avisos, dados });
ui.carga({ arte, titulo, texto }); ui.progresso(.4); ui.cartao({ titulo, texto }); ui.fim({ titulo, linhas, ao }); ui.preso({ linhas, ao }); ui.hospital({ ... }); ui.morreu({ texto, ao });
ui.menu({ itens, ao }); ui.ajustes({ grupos, ao }); ui.creditos({ grupos }); ui.rolagem({ grupos, acabou }); ui.fecha();
ui.jogos({ modo: 'carregar', vagas, ao, apaga, voltar }); ui.personagem({ quem, i, ao, voltar }); ui.negocio({ titulo, texto, linhas, acoes, ao, arte });     // compra e desmanche
addEventListener('keydown', (e) => { if (ui.aoTeclar(e)) e.stopImmediatePropagation(); }, true);     // seta, Enter, Esc, Q e E nas telas cheias
```
- `rumo` em radianos, 0 olhando para +x, girando para +z. `ui.opcoes({ escala, legenda, fundoLegenda, calmo, alerta, aparece })` liga a tela de Opções.
- Texto de fora entra sempre como texto, nunca como HTML.
- Medida: `--u` é 1 px em 1080 de altura. Em tela larga, a margem cresce para o canto não fugir do olho (`--lado`).
- Só um ícone: `<svg class="ic"><use href="#ih-metro"/></svg>`, depois de criar a interface. Arquivos soltos em `icones/`.
- `exemplo/` é só da página: não vai para o jogo.

## Refazer
`ferramentas/interface/`: `fonte.py` (Meio-Fio, só da abertura), `icones.mjs` (ícones, com as silhuetas de `sistemas/tela/icones.js`), `fundos.py` (fotos sem a interface velha), `mapa.mjs` (mapa de exemplo), `retratos.html` (Ele e Ela da tela Personagem).

## Créditos
Lista única em `creditos.js`: o menu e a rolagem do fim leem dela. Cada linha tem uma prova, um trecho que precisa existir no `CREDITOS.md` do jogo; o `ligar-interface.mjs` deixa fora da tela o que não tem prova e escreve quais foram. Entrou material novo? Primeiro o `CREDITOS.md`, depois a linha aqui. No fim do jogo, chame `__UI.fim(acabou)`: `acabou()` roda uma vez, no fim ou no pulo; sem ela, volta ao menu.
