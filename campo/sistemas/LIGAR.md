# Encaixar no jogo com um comando

```
node campo/sistemas/ligar-ciclo.mjs PASTA/paulista            a rua viva e o ciclo, desligados por padrão
node campo/sistemas/ligar-ciclo.mjs PASTA/paulista --padrao   a rua viva já vem ligada (?rua=velha volta à de antes)
node campo/sistemas/ligar-rua.mjs PASTA/paulista [--padrao]   só a rua
```
`?rua=nova` liga a rua; `&missao=1` liga o ciclo. `--ver` só confere. Se um trecho do jogo mudou, o comando diz qual e não grava nada. Convive, em qualquer ordem, com os da Luz, da Obra, das Vozes e do Dano.
Na missão: **F** faz a ação da tela; **2 a 9** escolhem as outras; nas telas, **1 a 9** ou o mouse.

# Ligar a rua viva

Uma chamada, uma lista por quadro. Nada aqui conhece Three.

```js
import { ligaRua } from './campo/sistemas/ligar.js';
const rua = ligaRua({ catalogo, extras, hora: 18.3, dia: 3 });      // carros.json e extras.json de campo/carros/catalogo

// a cada quadro
rua.passo(dt, { hora, dia, chuva, cega, caminho });
for (const c of rua.carros)  desenhaCarro(c);
for (const p of rua.pessoas) desenhaPessoa(p);
for (const b of rua.bicis)   desenhaBici(b);
for (const e of rua.eventos) toca(e);
```

**Ver funcionando:** `campo/sistemas/tela/masp-vivo.html`. Ela abre `campo/luz/masp.html` sem mudar nada lá, põe caixas na cena e confere sete coisas na tela. O código dela é o exemplo completo.

## O que entra em `passo`
| Campo | O que é |
|---|---|
| `dt` | segundos desde o quadro anterior. Pode variar: por dentro anda em passos de até 0,05 s |
| `hora`, `dia` | 0 a 24 e 0 (domingo) a 6. Sem `hora`, o relógio daqui anda: 1 hora de jogo em 2 minutos |
| `chuva` | 0 a 1 |
| `cega(x0, z0, x1, z1)` | verdadeiro se há parede no meio. Sem ela, vale uma conta simples: quarteirão cheio, vista livre na rua e no vão do MASP |
| `caminho(x0, z0, x1, z1)` | próximo ponto `[x, z]` para o policial a pé desviar de obstáculo. Opcional |

## O que cada passo devolve
Os objetos são reaproveitados: use `id` para casar com a sua malha e copie o que quiser guardar. Metros e radianos. `rumo` é o giro em Y de um modelo que olha para **+Z**.

| Lista | Campos |
|---|---|
| `carros` | `id, modelo, forma, cor, placa, x, z, rumo, v, len, larg, alt, freio, pisca` (-1 esquerda, 1 direita), `sirene, batido, servico, podeTomar` |
| `pessoas` | `id, x, z, rumo, v, altura, crianca, idoso, policial, estado, gesto, olha` (ponto para onde a cabeça vira), `guarda` (guarda-chuva), `celular, calcada, aparencia` |
| `bicis` | `id, x, z, rumo, v, entrega` |
| `eventos` | o que houve neste passo, com `tipo`, `x`, `z`: `buzina, batida, discussao, onibus_no_ponto, denuncia, despacho, preso`... |
| `sinal` | `avenida` e `transversal`: `verde`, `amarelo` ou `vermelho` |
| `policia` | `nivel, visto, x, z, raio, esfria, texto`, para o minimapa |

`modelo` é o `id` do Catálogo, e `forma` serve de reserva: `hatch, seda, suv, onibus, moto, picape, furgao, cupe, caminhao`.
Altura do chão é sua: `calcada` diz se a pessoa está fora do asfalto.
`gesto` vem por cima do andar: `vira_a_cabeca, para_e_olha, susto, encolhe, olha_o_ceu, estende_a_mao, cobre_a_cabeca, afasta, desvia, filma, chama, aparta`. Barulho seu entra por `rua.cidade.rotina.barulho('freada', x, z)`; briga, por `.briga({ x, z, nivel, dura, quem })`.
`estado` da pessoa vira clipe: `anda, fica, sinal, abrigado, foge, deita, olha, ajuda, filma, liga, caido`...

## O jogador entra por `rua.jogador`
Escreva `x, z, vx, vz, v, ux, uz`, `noCarro`, `armado` e `ativo = true` antes de `passo`. O trânsito freia, as pessoas veem, a polícia procura. Quem quiser o ciclo inteiro pronto (tomar, fugir, vender, comprar) usa `ciclo.js`.

## Se pesar
A regra custa perto de 0,6 ms por quadro com 230 veículos e 450 pessoas; o resto é desenho. `parte: .6` tira carros na mesma proporção. `maxCarros` e `maxPessoas` são teto duro.

## Regras que não se desligam
Carro com criança vem com `podeTomar: false` e `transito.toma` recusa. A travessa em x -52,5 é fechada para carro. Domingo, das 9h às 16h, a avenida é das pessoas.

# Ligar o primeiro ciclo

```js
import { criaCiclo } from './campo/sistemas/ciclo.js';
const ciclo = criaCiclo({ rua, precos, falas, conta, padaria: { x, z } });      // lugares em metros; troque os provisórios pelos seus

// a cada quadro: ponha a posição do jogador em rua.jogador e chame SÓ o ciclo; ele anda a rua
ciclo.passo(dt, { chuva, cega, caminho, escondido, coberto });
tela(ciclo.objetivo());                       // { texto, alvo, area, esfria }
dica(ciclo.acoes()[0]);                       // o que cabe apertar agora. Vazio: nada na tela
for (const a of ciclo.avisos()) mostra(a);    // { tipo, texto, ... }
// tecla: ciclo.faz(acao.id, acao.onde)       batida do carro: ciclo.bateu(dv)
```

| Fase | O que acontece | O jogo mostra |
|---|---|---|
| `procura` | carro parado ao alcance vira ação `toma`. Com criança a bordo, nada aparece | rua viva |
| `tomando` | cena de 2 a 9 s. O aviso traz `jeito`, `reacao`, `dura` e `clipe` (uma das cinco cenas da Animação) | clipe, jogador travado |
| `dirige` | denúncia, viatura, câmera que lê placa | o carro do jogador |
| `a_pe` | largar o carro, trocar de roupa, esperar. Viatura perto do carro o recolhe | corpo do jogador |
| `viagem` | sair pela borda, com a rua calma e 150 s depois do roubo | corte de 4 s |
| `desmanche` | ofertas de quem está aberto; rastreador precisa sair antes | tela de escolha |
| `padaria`, `balcao` | volta de metrô, 40 min depois. `ciclo.balcao` é o de `criaCompra` | padaria dos Interiores |
| `detido` | multa, parte do dinheiro vivo e armas tomadas se vão; a conta do banco fica. O relógio pula a pena | tela de 6 s |
| `hospital` | público, sem custo. Procurado sai de lá sob guarda, com multa | tela de 6 s |
| `morto` | volta ao último ponto salvo: começo, venda, soltura ou compra | tela de 6 s |

Depois de `viagem`, `detido`, `hospital` e `morto`, ponha o corpo onde `rua.jogador` mandar. Os números para calibrar ficam em `REGRA`, no topo de `ciclo.js`.

## Augusta, cenas e entrega
- `criaCidade({ augusta })` e `ligaRua({ augusta })` recebem `dados/augusta-vias.json` (cópia do da Obra). Sem ele, tudo como antes. No jogo só entra com `?augusta=nova`; `?augustaviva=nao` desliga só a gente e as faixas novas.
- `ciclo.abre(dados)`: o par de `ciclo.salva()`.
- `entrega.js`: a regra do segundo trabalho. `jogo/moto.js` e `jogo/guidao.js`: a moto. `jogo/cenas.js`: as cenas. Testes: `entrega`, `guidao`, `augusta`.
- O main.js passa à missão `scene, chao, bate, corta, vira, olhar, teclas` e chama `MISSAO.filma(camera, dt)` depois de pôr a câmera.


## Tiro, parkour, cidade viva e contato
Entram pelos mesmos comandos (`ligar-rua.mjs` e `ligar-ciclo.mjs`), sem passo novo. Rode depois do `ligar-obra.mjs`: as vias da Augusta usadas são as que estão no jogo.
- **Tiro** (`tiro.js`, `jogo/arma.js`): `?arma=pistola9` põe a arma no porte para testar; na história, ninguém a dá ainda. X saca e guarda, botão direito mira, esquerdo atira, R recarrega. Todo acerto em carro vira o evento `tiro_no_carro { id, meu, o, dir, forca, parte }`, e o jogo chama `dirigir.tiro`. Carro com criança: a arma baixa e nenhum projétil o acerta.
- **Parkour** (`sobe.js`, `jogo/sobe.js`): Espaço sobe, C desce. `CLIPES` diz que movimento da Física usa que clipe; os curtos (até 1,35 m) sem clipe seguem a curva do quadril. `jogador.alto` é a altura acima do chão, e a polícia lê dali.
- **Cidade viva** (`viva.js`, `jogo/viva.js`): `?viva=nao` desliga. Eventos: `porta_aco { abre }`, `camelo { monta }`, `pombos`, `gari_varre`, `lixo_para`, `cachorro_late`. A porta das lojas antigas desce no material de `city.js`; a das lojas da Obra é régua por régua, pela ficha de `obra.lojas()`.
- **Contato** (`contato.js`): última conta da gente em cada passo. `rotina.contato.livre(x, z, pessoas)` e `.acha(x, z, pessoas, quem, { ate })` servem a quem for pôr alguém na rua. `pessoa.ct.ombro` é quanto ela gira o ombro (rad). Evento `licenca { quem, a, x, z }`. Mede-se com `node testes/contato.mjs 200 z`.
