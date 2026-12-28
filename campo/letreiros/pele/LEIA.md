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
