# Visor, dano e mecânica dos carros
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html
Outro carro: `?carro=../pasta/base` (procura `base-l0..l3.glb`), arrastar um `.glb`, ou `campo/carros/lista.json` = `[{ "nome", "base" }]`. `?luz=estudio|rua|noite`, `?liso` desliga as texturas.

| Arquivo | O que faz | Depende de |
|---|---|---|
| `mecanica.js` | motor, radiador, óleo, freio, direção etc. | nada (roda no Node) |
| `dano.js`, `malha.js` | lataria, peças, vidro, farol, pneu | three, `mecanica.js`, `materiais.js` |
| `colisao.js` | ponte com `MundoV` e `Carro` do `veiculo.js` | Jolt |
| `carro.js` | abre o GLB, acha dobradiças, rodas, volante, luzes | three |
| `materiais.js` | materiais pelo nome, com os ganchos do dano; veste `campo/carros/texturas/` | three |
| `particulas.js` | vapor, fumaça, cacos, faísca | three |
| `cofre.js` | motor e radiador provisórios; some se o GLB tiver o nó `motor` | three |
| `ambiente.js`, `visor.js`, `pista.js` | só o visor | |
| `jogo/veiculo.js` | cópia da main (v60), só para os testes | |

Eixos: `dano.js` e `carro.js` usam os do ateliê (+Z frente, +X esquerda). `mecanica.js` usa os do jogo (+X frente, +Z direita). Conversão: `doJogo([x,y,z])` e `paraJogo([x,y,z])`, em `dano.js`.

## Ligar no jogo
```js
import { carrega, Carro } from './carro.js';
import { criaMateriais } from './materiais.js';
import { Dano } from './dano.js';
import { criaMecanica } from './mecanica.js';
import { LigaDano, Soltas, infoDe } from './colisao.js';

const mats = criaMateriais({ cor: '#a9adb0', floco: 1 });  await mats.texturas('../texturas/');
const mod = await carrega('hatch-l0.glb');                  // uma vez por modelo
const c = new Carro(mod, { materiais: mats });  scene.add(c.raiz);
const F = c.F, info = infoDe(F, 'hyundai-hb20');            // o id escolhe a ficha em FICHAS
const fis = new CarroDoJogo(mundo, info, info.rodas, x, y, z, yaw);
const mec = criaMecanica({ xF: F.rodas.f_e.z, xR: F.rodas.t_e.z, len: F.comp, larg: F.larg, alt: F.alt, frente: F.frente });
const dano = new Dano(c, { mec, semente: 7 });
const liga = new LigaDano({ mundo, fis, dano, raiz: c.raiz, oz: info.oz });
const soltas = new Soltas(mundo, scene);  soltas.carros = [liga];
dano.ouve((tipo, d) => { if (tipo === 'solta') soltas.poe(d, liga.vel()); });

// a cada passo de física (h = 1/120):
mundo.tempo += h;  fis.comando(w, s, lado, mao, h);         // já sai com a força, o volante e o pneu do carro batido
liga.antes(h);  mundo.contatos.length = 0;  mundo.passo(h);  liga.depois(h);
// a cada quadro:
liga.quadro(dt, chuva);  soltas.quadro(dt);  MOTOR.saude(dano.saude());
```
Motor atrás: `criaMecanica({ ..., motorAtras: true })`; motor a ar: `semRadiador: true`. `mundo.tempo` começa em 0 e precisa existir. `LigaDano` troca `fis.entrada` por uma versão que passa pela mecânica; o arquivo do jogo não muda.

**Sem Jolt** (batida de roteiro, tiro, teste): `dano.bate({ p, d, dv, forma, larg, alt, vt })` e `dano.passo(dt, { v, acel, grav, chao })`.
- `p` ponto e `d` direção em que a chapa é empurrada, no espaço do carro; `dv` variação de velocidade, em m/s; `vt` velocidade com que o obstáculo desliza.
- `forma`: `parede`, `poste`, `carro`, `caixa`, `chao`, `corpo` (gente: marca rasa). `fundo` em metros substitui a conta. `imediato: true` faz tudo na hora.
- `dano.raspa({ p, d, vt, larg, alt, forca })` tira tinta sem amassar. `dano.raspaRoda(i, forca)` rala aro e calota.

## Ler o estado
- `dano.saude()` de 0 a 1, para `campo/menu/motor`. É o pior entre motor, radiador (piso 0,22) e óleo (piso 0,12). Zero só com motor morto, e motor morto não liga mais.
- `dano.pecas[nome].est`: `presa`, `frouxa`, `aberta`, `pendurada`, `fora`; `.ang` em radianos; `.emperrada` na porta.
- `dano.vidros[nome].est`: 0 inteiro, 1 trincado, 2 estilhaçado. `carro.quebradas.farol_e` e as outras luzes.
- `mec.est` e `mec.efeito`: contrato do `dev.md`, mais `mec.efeito.vaza`, `marchas`, `arrasto`, `altura`, `estouro`. Ângulos em graus, + para a direita.
- `dano.golpesDoJogo()` devolve `c.golpes` no formato do jogo, para o amassado visto de longe.
- `dano.salva()` guarda só a lista de pancadas (menos de 100 bytes cada). `new Dano(c, { semente: o.semente, pelicula: o.pelicula }).refaz(o)` devolve o mesmo carro; a mecânica tem `mec.salva()` e `mec.abre()` à parte. Aro ralado não é salvo.

**Avisos** de `dano.ouve(tipo, dados)`, para som e partícula (`p` no espaço do carro, `f` de 0 a 1): `batida {p,d,dv,fundo,forma,f}`, `raspa {p,vt,f}`, `vidro {peca,p,est,lam}`, `farol {peca,p}`, `abre {peca}`, `pende {peca}`, `solta {peca,massa,casca,vel,giro}`, `bate_peca {peca,f}` (capô ou porta batendo), `arrasta {peca,p,v,f}` (para-choque no chão), `pneu {roda,p}`, `forma {versao}` (a caixa de colisão mudou).

## Trânsito
- Carro inteiro: `new THREE.InstancedMesh(inteiro(mod), materialUnico(), n)`, com `aInst` = (freio, farol, seta, floco) e cor por instância. Um desenho por modelo e nível.
- Carro batido: `new Carro(mod, { materiais, unico: materialUnico({ instanciado: false }) })` e `new Dano(...)`. As peças viram uma malha só, um desenho (dois com a sombra), e continuam abrindo, pendendo e caindo. O vidro é opaco nesse modo.
- Carro do jogador: materiais separados, uns 150 desenhos. **Acima dos 8 do contrato**; para chegar lá é preciso o atlas de texturas.

## Custo
Medido na máquina de teste, dois núcleos e sem placa de vídeo: 7 carros batidos parados, 1,4 ms por quadro no total. Durante a batida o trabalho é fatiado: `dano.orcamento` (5 ms) é o alvo por quadro, com picos de 10 a 45 ms quando uma peça grande passa inteira. A primeira vez de cada modelo custa perto de 0,5 s em `prepara(mod)` (`malha.js`): chame na tela de carga.
**60 qps com 40 carros numa RTX 2060 ainda não foi medido.** Para medir: visor, aba Pista, "Rua com 40 carros".

## Testes
- `node teste/mecanica.mjs`: 22 casos, sem navegador.
- `node visor/teste/batidas.mjs`, em `campo/carros`: 13 batidas no Tor Quintal, com foto antes e depois e a prova de permanência. Resultado em `teste/RELATORIO.md`.

## Limites conhecidos
- O carro do jogo não capota: `mMaxPitchRollAngle` é 1,2 e `AJUSTE.giraMax` segura o giro abaixo de 50 km/h. O teste solta os dois.
- A pessoa do atropelo é uma cápsula rígida: marca a frente e o capô, mas não rola até o para-brisa. Isso vem com o boneco físico.
- Em batida lateral funda, o forro da porta ainda pode furar a chapa em alguns pontos.
- Pneu murcho só assenta no chão no carro completo; no de um desenho ele só baixa a roda.
- Dobradiças são medidas na malha. Quando existir `<id>.json` com pivôs, falta ligar a leitura em `ficha()`.
