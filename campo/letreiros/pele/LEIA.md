# Pele e cabelo das pessoas do jogo
Veste por cima do material da Gente (`personagem/jogo.js`) e do `lit()` do jogo. Não troca arquivo de ninguém.
```js
import { vestePeleJogo, vesteCabelo } from '../letreiros/pele/pele.js';
vestePessoa(raiz, base, nome);                                    // Gente
raiz.traverse((o) => { if (!o.isMesh) return; const m = o.material, ob = m.onBeforeCompile, ck = m.customProgramCacheKey; m.customProgramCacheKey = () => ck.call(m) + 'lit'; lit(m, (s) => ob.call(m, s));
  if (o.name === 'cabeca' || o.name === 'corpo') vestePeleJogo(THREE, o, { mapa: o.name === 'cabeca' ? mapaPele : null, chuva, suor, tempo });
  if (o.name === 'cabelo') vesteCabelo(THREE, o, { chuva }); });
```
`chuva`, `suor` e `tempo` são `{ value }`. `suor` vai de 0 a 1 e aparece primeiro onde há óleo.

**Pele:** luz espalhada por cor (o vermelho passa da beira da sombra), dois brilhos somados, óleo na testa, no nariz, no queixo e no lábio, luz que atravessa orelha e asa do nariz, penugem de contraluz, gota e filete de chuva com relevo. Vale para sol, poste, vitrine e rebatida do jogo.
**Cabelo:** duas faixas pela direção do fio, desvio fio a fio e mecha a mecha, raiz escura, luz por trás, molhado, alfa afiado para o alpha-to-coverage.

**Mapa da pele:** `python3 campo/letreiros/ferramentas/assa_pele.py pessoa-l0.glb saida_pele.webp 1024`, 3 segundos. R espessura (raiz de mm/40), G óleo, B oclusão. Se a escultura nova trouxer espessura e oclusão assadas, basta gravar neste formato. Custa 1 textura.
**Falta:** poro próprio de perto (hoje é o relevo da Gente), veia e cor em três camadas, pano com costura, versão leve para quem está longe. A conta chama a luz dos postes duas vezes por ponto: só para quem está perto. **Quadros em placa: não medi.** O alpha-to-coverage só foi visto sem MSAA.

## Rodada 3 (28/12): poro, pálpebra, pelo e cabelo leve
Fotos: `fotos/rodada3-antes-depois.webp` (em cima antes) e `fotos/rodada3-olho.webp`.

- **Pele:** duas camadas de poro e uma ondinha, em metros, que quebram o brilho; o que é menor que o ponto da tela vira aspereza. Mancha pequena de cor. Penugem com a luz **atrás** (antes acendia com a luz de frente, erro meu). Borda da sombra com menos vermelho.
- **Pálpebra:** o amarelo que parecia cílio era a pele da pálpebra de cima. O sol batia inteiro nela. Agora é pele fina e rosada, achada pelo atributo `_PISCA`.
- **Cílio, sobrancelha e barba:** a malha chamada `pelo` ganha material próprio, escuro, sem luz atravessando.
- **Cabelo leve:** passe `perto` (os uniformes de `SombraPerto`). Sol, céu, poste e vitrine são feitos por vértice; no ponto ficam o fio e o brilho. Os cartões são desenhados de fora para dentro.

### Encaixe em `personagem/protagonista.js` (da Gente)
1. `vesteCabelo(THREE, o, { chuva });` vira `vesteCabelo(THREE, o, { chuva, perto: som.u });`
2. `preve = true` vira `preve = false` em `criaProtagonista`. Com o cabelo leve, a passada de profundidade virou o maior custo.
3. Apague a troca que procura `vec3(.55, .95, 1.10)); }`: já está no meu arquivo, mais fraca. Até lá só aparece um aviso.

Sem os passos 1 e 2, pele, pálpebra e cílio já valem; o cabelo continua no preço antigo.

### Custo do cabelo a 0,6 m, 1376 x 472, MSAA 4x, sem placa de vídeo
| | antes | agora |
|---|---|---|
| ela | 1.837 ms | 322 ms |
| ele | 1.297 ms | 326 ms |

É proporção, não tempo de placa. Pela proporção dela, os 11,6 ms da RTX dariam perto de 2. **Estimado: tem de medir com `__casal.mede()`.**

## Rodada da v71 (28/12): pele de perto mais leve
Mesma chamada, nada muda em `protagonista.js`. Fotos, em cima antes: `fotos/v71-sol.webp`, `fotos/v71-chuva-sombra.webp`.

- **Sombra do sol, céu, poste e vitrine** saem do ponto e vão para o vértice (`PELE_V`). Era a maior conta: a sombra da rua era lida duas vezes por ponto. A sombra de perto da pessoa continua por ponto. Quando o rosto fica pequeno na tela, volta para o ponto (`pelPerto`, decidido sozinho pelo tamanho em pontos), porque aí é mais barato.
- **Poro e mancha** vêm de um ladrilho de 512 feito na carga (`poroTex`), um só para todas as peles: 5 leituras no lugar de umas 50 contas de ruído. Uma textura a mais: 10 no material.
- **Segundo brilho do céu** só na pele molhada.

Custo só da pele, 2752 x 943, MSAA 4x, **sem placa de vídeo**, em ms (vale como proporção):
| | antes | agora | |
|---|---|---|---|
| ela, sol, 0,6 m | 1.752 | 1.145 | -35% |
| ele, sol, 0,6 m | 1.844 | 1.201 | -35% |
| ela, chuva, 0,6 m | 1.517 | 1.232 | -19% |
| ela, sol, 3 m | 350 | 299 | -15% |
