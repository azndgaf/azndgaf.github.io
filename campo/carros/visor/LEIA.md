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
| `resistencia.js` | quanto cada um dos 50 carros aguenta (lataria, frente, mecânica, vidro, por baixo). Gerado de `carros.json` por `node jogo/notas.mjs` | nada |
| `bocas.js` | por onde o fogo do motor sai: grade, frestas do capô, caixas de roda, por baixo | three |
| `particulas.js` | vapor, fumaça, cacos, faísca | three |
| `cofre.js` | motor e radiador provisórios; some se o GLB tiver o nó `motor` | three |
| `ambiente.js`, `visor.js`, `pista.js` | só o visor | |
| `jogo/veiculo.js` | cópia da main (v60), só para os testes | |

Eixos: `dano.js` e `carro.js` usam os do ateliê (+Z frente, +X esquerda). `mecanica.js` usa os do jogo (+X frente, +Z direita). Conversão: `doJogo([x,y,z])` e `paraJogo([x,y,z])`, em `dano.js`.

## Ligar no jogo: `ligar.js`
```js
import { abreDano } from 'campo/carros/visor/ligar.js';
const kit = await abreDano({ cena, base: 'campo/carros/prontos/tor-quintal', texturas: 'campo/carros/texturas/', cor: '#a9adb0', floco: 1 });      // na tela de carga
const o = kit.liga({ mundo, fis, semente: 7 });      // fis = o Carro que o jogo já criou: js/veiculo.js de hoje ou ponte-jolt.js
// passo (h = 1/120), depois do comando():   kit.antes(h);  mundo.contatos.length = 0;  mundo.passo(h);  kit.depois(h);
// quadro:                                   kit.quadro(dt, chuva, alturaDaTela);
```
- Ele descobre sozinho qual das duas físicas está em uso e onde fica o centro do carro. Traz lataria, vidro, peças soltas, partículas, fumaça, poça e mecânica.
- `kit.P.graos.chao = (x, z) => altura` faz o vidro assentar na calçada; sem isso o chão é 0. `o.saude()`, `o.dano`, `o.mec`, `o.ouve(f)`, `o.guarda(itens, malhas)` para o porta-malas, `o.solta()` tira o carro da cena.
- O corpo do carro no jogo antigo troca de caixa de colisão quando amassa (`encolhe`). Quem já lê `mundo.contatos` deve ler **antes** do próximo `length = 0`.
- Exemplo inteiro em 25 linhas: `teste/ligar.html` (`?fisica=nova` usa a ponte).

## No jogo, da v64 em diante: um comando
`node campo/carros/visor/jogo/encaixa.mjs paulista/js` troca os trechos certos de `cheio.js`, `cars.js`, `solta.js`, `dirigir.js` e `env.js` e copia `d_chapa.js`, `d_abre.js` e `frestas/`. Serve nos arquivos originais e também por cima do encaixe da v65/v66 (só atualiza), antes ou depois do `ligar-frota.mjs`. Pode rodar de novo. Se um trecho mudou, ele para, diz qual e não grava nada.
- **Carregar sem travar:** descompactar, dividir a malha e montar a armação rodam num Worker (`d_abre.js`). O resto entra em fatias: um vetor, um material ou uma textura por quadro (`vez()`). Se o Worker não abrir, faz como antes e avisa no console.
- **Frestas:** o vão entre as chapas é uma fita com a largura certa em qualquer distância. **Carro novo ou `.c.pac` refeito:** `node jogo/frestas.mjs ../frota/*.c.pac` antes do encaixe. Sem o arquivo, a conta (1 a 2 s) é feita no Worker.
- **Painel:** ponteiros e velocidade giram no shader; o desenho só é refeito quando muda aviso, noite ou combustível.
- **Batida sem engasgo:** uma lataria pronta por modelo, já na placa, só dos modelos perto de quem dirige.
- **Tiro:** `dirigir.tiro(c, [x, y, z], [dx, dy, dz], forca)` no mundo, `forca` de 0 a 1 (pistola .6, fuzil 1). Devolve `null` ou `{ d, parte, em, ponto, normal, passou, dentro, vidro }`. Faz o furo na chapa (12 por carro), a teia no laminado (8), estoura o temperado, fura pneu, radiador e tanque, quebra farol. **Já mexe na mecânica: não chame também o `noCarro` de `armas.js`.** Entra em `guarda()`/`devolve()`.
- **Pneu:** `mec.fura(i)` murcha; rodando murcho, a borracha sai em tiras em uns 250 m (`est.banda`) e sobra o aro (`efeito.aro`, de 0 a 1), com faísca e sulco no asfalto.
- **Vapor, fumaça e fogo:** `fumoDaRua(scene, { chao, U })` em `d_chapa.js`, texturas em `js/fumo/`. Vêm de uma simulação de fluido nossa: `fumo/assa.c` e `fumo/assa.py`.
- **Fogo não atravessa chapa:** `P.incendio` (`bocas.js`) acha as saídas na malha do carro, sem arquivo a mais, na primeira vez que ele pega fogo. Capô fechado: línguas pelas frestas. Amassado: a língua cresce com a fresta medida na malha. Aberto ou arrancado: chama alta, do motor. Abrir com fogo dentro faz a chama crescer por 1,5 s. Quem manda é `mec.est.fogo` (0 a 1); `mec.fogo = { q, onde }` é para o Som e a Luz. A tinta em cima do motor cozinha com `mec.est.queima` e isso vai no carro guardado.
- **Motor por energia:** a pancada em joules gasta a estrutura e só o que sobra chega em cada peça, conforme as notas do carro. `mec.est` tem radiador, correia, ignicao, oleo, escape, cambio, bateria, direcao (`folga`), motor; `mec.sintoma` é para o Som; `mec.efeito` para a Física; `mec.luzes()` para o painel.
- **Fumaça de pneu:** `fum.pneu(dt, fis, c, rodas, molhado)`. A borracha esquenta com a velocidade em que raspa no chão (acima de 3,2 m/s) e só quente solta fumaça, rente ao chão. Arrancada normal e freio com ABS não chegam lá.
- **Aba ao fundo:** `vez()` anda por tempo; sem quadro, as fatias seguem por mensagem.
- **Grade:** ao abrir o modelo cheio, `info.grade = [x, y de baixo, y de cima, meia largura]` sai da malha.
- **Lataria:** dobra, tinta lascada e risco. O jogo segue dono da pintura, da luz da rua e da física.
- **Para-brisa:** laminado. `c.pecas.vF.trin` guarda até 4 teias, que crescem aos saltos com o carro andando. Coluna que entra 9 cm ou mais faz a folha ceder: `alvo` é até onde vai e `cede` é quanto já foi (0 a 1); em 1 ela fica pendurada para dentro. `est` só vira 3 se a frente entrar mais de 34 cm nele, ou se, já pendurado, levar outra forte. `c.vidroAberto` (0 a 1) é quanto de rua entra. Fonte: `jogo/vidro-jogo.js`.
- **Vidro lateral e traseiro:** estoura em grão, que fica no chão (5000 no máximo, os mais velhos somem primeiro), e deixa dente na moldura.
- **Peça solta:** é a mesma chapa do carro. Porta e tampa levam o próprio vidro e o retrovisor (`est` 4 = foi junto).
- **Carro guardado:** `guarda(c)` devolve um texto de cerca de 1 KB; `devolve(c, texto, cars.corte(c.model))` refaz tudo. Os dois saem de `d_chapa.js`. Texto estragado devolve `false` e não mexe no carro.

Só o carro no modelo cheio (o do jogador e o encostado nele) tem teia, dente e peça com a mesma dobra. O trânsito usa a lataria antiga, mas o grão vale para todos.
Fonte: `jogo/chapa-jogo.js`. Teste dentro do jogo: `jogo/teste-no-jogo.js`. Refazer os pacotes: `esbuild jogo/chapa-jogo.js --bundle --format=esm --external:three --charset=utf8 --outfile=jogo/pronto/d_chapa.js` e `esbuild jogo/abre-worker.js --bundle --format=esm --alias:three=./jogo/tres-minimo.js --charset=utf8 --outfile=jogo/pronto/d_abre.js`.

## Ligar peça por peça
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
- `dano.pecas[nome].est`: `presa`, `frouxa`, `aberta`, `pendurada`, `fora`; `.ang` em radianos; `.emperrada` de 0 (livre) a 1 (soldada), em porta, capô e tampa.
- `dano.vidros[nome].est`: 0 inteiro, 1 trincado, 2 estilhaçado. `carro.quebradas.farol_e` e as outras luzes.
- `mec.est` e `mec.efeito`: contrato do `dev.md`, mais `mec.efeito.vaza`, `marchas`, `arrasto`, `altura`, `estouro`. Ângulos em graus, + para a direita.
- `dano.golpesDoJogo()` devolve `c.golpes` no formato do jogo, para o amassado visto de longe.
- `dano.salva()` guarda só a lista de pancadas (menos de 100 bytes cada). `new Dano(c, { semente: o.semente, pelicula: o.pelicula }).refaz(o)` devolve o mesmo carro; a mecânica tem `mec.salva()` e `mec.abre()` à parte. Aro ralado não é salvo.

**Avisos** de `dano.ouve(tipo, dados)`, para som e partícula (`p` no espaço do carro, `f` de 0 a 1): `batida {p,d,dv,fundo,forma,f}`, `raspa {p,vt,f}`, `vidro {peca,p,est,lam}`, `farol {peca,p}`, `abre {peca}`, `pende {peca}`, `solta {peca,massa,casca,vel,giro}`, `bate_peca {peca,f}` (capô ou porta batendo), `arrasta {peca,p,v,f}` (para-choque no chão), `pneu {roda,p}`, `emperra {peca,p,quanto}`, `forca {peca,p,f,abriu}` (alguém forçando), `carga_bate {id,tipo,p,f}` (volume batendo lá dentro), `derruba {id,item,p,v,giro,ang,meia,massa}` (caiu na rua: crie o corpo com isso), `forma {versao}` (a caixa de colisão mudou).

## Trânsito
- Carro inteiro: `new THREE.InstancedMesh(inteiro(mod), materialUnico(), n)`, com `aInst` = (freio, farol, seta, floco) e cor por instância. Um desenho por modelo e nível.
- Carro batido: `new Carro(mod, { materiais, unico: materialUnico({ instanciado: false }) })` e `new Dano(...)`. As peças viram uma malha só, um desenho (dois com a sombra), e continuam abrindo, pendendo e caindo. O vidro é opaco nesse modo.
- Carro do jogador: `const bib = await biblioteca(base, veste)` uma vez, depois `new Carro(mod, { materiais, completo: true, bib })` e `carro.atualiza()` a cada quadro. São **3 desenhos**: opaco, vidro e sombra. Porta, capô, tampa, roda e volante continuam se mexendo, porque a posição de cada peça vai num vetor lido pelo shader. No visor, `?separado` volta ao modo antigo para comparar.
- O Tor completo tem 126 mil triângulos no arquivo e 119 mil no visor, já subdividido para amassar: `enxuga.mjs` gera `leve/tor-quintal-l0.glb` (106 mil), sem mexer em nome, material ou UV. `?inteiro` abre o original para comparar. Carro novo: rode o `enxuga.mjs` e ponha o nome em `LEVES`, em `carro.js`. A sombra só desenha o que muda a silhueta (`FAZ_SOMBRA`, em `completo.js`).

## Batida inteira, com a Física e o Som (`real.js`)
Aba **Batida**, ou direto em `index.html?batida=inteira` (também `traseira`, `muro`, `poste`, `cruzamento`, `capota`, `toque`). O navegador só solta o som depois de um clique.
- `LigaReal({ mundo, fis, dano, raiz })` liga o carro de `campo/fisica/ponte-jolt.js` ao `Dano`. A cada passo de 1/120 s: `antes()`, `mundo.passo()`, `depois(h)`; a cada quadro: `quadro(dt)`. No caminho, `mecanica.efeito` entra em `carro.fis.dano`, e `furo`, `torto` e `travada` nas rodas.
- A chapa cede **junto** com o contato: `dano.abreGolpe({ p, d, dv, forma, larg, fundo })` devolve `g`; escreva `g.alvo` (m, contados da chapa de fábrica) a cada passo; `dano.fechaGolpe(g, { fundo, dv })` quando a compressão acaba. `dano.cedeJa(g)` solta trinco, vidro e farol no meio do tranco.
- `Ouvido` toca a pancada no primeiro toque, com força = velocidade × parte da massa ÷ 18 m/s. O painel mostra essa previsão ao lado da medida no fim.
- `node teste/batida-inteira.mjs` roda as sete cenas e salva as fotos em `teste/img/cena3/`.

- Altura do contato: `y0` e `y1` da Física; para-choque de SUV amassa mais alto que o de hatch. Capotamento: os golpes com `dy` de `c.golpes` viram pancada `chao`, com a fundura dela, e `carro.fis.arrasta` vira raspada. O teto para de ceder perto de 20 cm por ponto, porque a coluna segura (com as dobras, o pior vértice chegou a 33).

## Tinta e vidro de perto (`chapa.js`)
- Tudo é desenhado no shader, em metros, na posição de fábrica: não depende da malha nem de textura, e só custa onde há dano.
- Tinta: verniz moído, cor, fundo cinza, metal. Lasca em placas na quina do vinco; risco no sentido do deslize (`aRis`); chapa apertada sem deslizar marca e lasca, não risca.
- Para-brisa laminado: teia a partir do ponto da pancada, afunda e fica no lugar; muito batido, rasga só no centro. Vidro temperado: vira grão, sobra dente na borda, e o grão cai como corpo e **fica** no chão (até 6 mil, um desenho; depois recicla os mais velhos).
- Fotos a 50 cm: `teste/img/perto/`.

## Porta-malas (`malas.js`)
- `const carga = new Carga(carro.F.malas); const sobrou = carga.poe([{ id, tipo: 'bolsa' }, { id, tipo: 'arma', comp: 1.05 }]); dano.guarda(carga);` Usa os encaixes do `<id>.json`. `sobrou` traz o que não coube. `carga.tira(id)` devolve o volume.
- Passe `acelBruta` (aceleração do carro sem filtro, m/s², eixo do carro) em `dano.passo`: é ela que joga a carga contra a tampa.
- `dano.tenta('tampa', forca)`: 1 mão, 2 chute, 3 pé de cabra. Devolve `{ abriu, motivo, quanto }`. Vale para porta e capô. `dano.fecha('tampa')` devolve `false` se o trinco estourou.
- Traseira a 45: a tampa amassa e emperra. A 75: o trinco estoura, a tampa abre e a carga cai na rua.

## Custo
Medido na máquina de teste, dois núcleos e sem placa de vídeo: 7 carros batidos parados, 1,4 ms por quadro no total. Durante a batida o trabalho é fatiado: `dano.orcamento` (3 ms) é o alvo por quadro, com picos de 10 a 45 ms quando uma peça grande passa inteira. A primeira vez de cada modelo custa perto de 0,5 s em `prepara(mod)` (`malha.js`): chame na tela de carga.
Rua com 40 carros: 23 desenhos e 845 mil triângulos, já com a sombra. **60 qps com 40 carros numa RTX 2060 ainda não foi medido.** Para medir: `index.html?medir=tudo&luz=rua` e ler `window.__medida` (uns 60 s com a aba na frente). `resumo` traz a rua com 40 e se passou de 60 qps; as outras etapas são carro sozinho, câmera andando, uma batida por segundo e duas cenas da aba Batida.

## Testes
- `node teste/mecanica.mjs`: 22 casos, sem navegador.
- `node visor/teste/batidas.mjs`, em `campo/carros`: 14 batidas no Tor Quintal, com foto antes e depois e a prova de permanência. Resultado em `teste/RELATORIO.md`. `CARRO=tor-caixote` (ou outro de `prontos/`) roda no carro pedido e grava `teste/RELATORIO-<id>.md`.
- `node visor/teste/batida-inteira.mjs`: 7 cenas com a física real; aceita `CARRO`. A malha tem de bater com a fundura da Física em até 5 cm.
- `node visor/teste/auditor.mjs <ids>`: procura rasgo, emenda aberta, chapa esticada e miolo que atravessa, em 7 pancadas por carro. Rode em todo carro novo.

## Limites conhecidos
- O carro do jogo não capota: `mMaxPitchRollAngle` é 1,2 e `AJUSTE.giraMax` segura o giro abaixo de 50 km/h. O teste solta os dois.
- A pessoa do atropelo é uma cápsula rígida: marca a frente e o capô, mas não rola até o para-brisa. Isso vem com o boneco físico.
- Pneu murcho só assenta no chão no carro completo; no de um desenho ele só baixa a roda.
- As bolsas e o estojo do visor são formas de prova; no jogo entram os modelos de verdade nos mesmos encaixes. A carga não bate volume contra volume, só no vão do porta-malas.

## Contato e peças soltas (28/12, com a v68)
- **`forma.js`**: distância até a lataria de agora, com porta, capô e tampa na posição em que estão. `new Forma(S, { cz, rodas })`, `refaz(...)` em pedaços, `dist(x, y, z, o)` com normal e parte. No jogo: `dirigir.contato.dist(c, X, Y, Z, o)`, em coordenada do mundo, **negativo dentro, `null` longe**.
- **`jogo/contato.js`**: porta aberta para no que encontra; com o carro andando fecha, dobra para trás ou arranca. `contato.cabe(c, 'portaF-1', de, ate, h, max)` diz até que ângulo a porta abre **antes** de a animação começar. `contato.perigos` traz a pessoa que a porta derrubou.
- **`jogo/pronto/pecas.json`** (gerado por `jogo/pecas.mjs`): por carro e por peça, `kg`, `mat`, centro e dois a cinco cascos convexos, com o vão da janela aberto. O peso é estimado pela área da malha e pelo ano; só a ordem de grandeza foi conferida.
- **Teste:** `NM=<node_modules> node teste/forma.mjs`. Foto do jogo: `teste/img/jogo/contato.jpg`.
- **Medido no jogo, só no Tor Quintal:** folga da porta 4 mm; 0 mm no chão; em 60 peças soltas junto do carro, 6 ficaram apoiadas entre 4 e 9 mm dentro da lataria. No instante em que cai, a peça ainda pode estar dentro do carro (tampa, 186 mm) e é empurrada para fora em menos de 1,2 s.


## Dano da moto `street160` (28/12)
Página de prova: `moto/index.html` (clique bate; botões derrubam). Regra em `moto/regra.js`, sem Three; desenho em `moto/moto.js`. Uso, no topo do arquivo.
- **O que quebra:** retrovisor gira, trinca e sai; seta pendura e sai; pedaleira e manete dobram e saem; baú destranca, a tampa abre de verdade e cai; tanque amassa e vaza; roda fica torta e ovalada; garfo recua até 8°; para-lama e placa saem; farol e lanterna trincam; o que arrasta no chão fica ralado.
- **`M.efeito()`** devolve o que muda para dirigir (`bate` e `bamba` em metros, por roda, `garfo`, `guidao`, `freioF`, `pe`). `M.solta(nome)` devolve a peça com peso e cascos. `M.guarda()` e `M.abre()` para o jogo salvo.
- **Teste:** `NM=<node_modules> node teste/moto.mjs [pasta]`. Fotos em `teste/img/moto.jpg`.
- **Estimado:** todos os limites em joules e os pesos das peças. **Custo:** 101 desenhos no L0, só para a moto que já apanhou; 175 a 240 ms para montar, sem placa. `M.daFisica(evento, moto)` está escrito, mas não foi testado com um evento de verdade.

## Fogo no carro inteiro (28/12)
Regra em `incendio.js`, sem Three; imagem no jogo em `jogo/queima-jogo.js`. Entra pelo `encaixa.mjs`.
- **Ordem, no seco:** motor; capô aos 13 s; cabine aos 29; vidros aos 34; pneus aos 47; carcaça aos 89. Chuva atrasa, janela aberta acelera. Os tempos são escolha minha, dentro dos 60 a 90 s do pedido.
- **`c.mec.fogo`:** `q` e `onde` continuam como eram (cofre). Novos: `fase` (0 a 6), `cabine`, `mala`, `pneu[4]`, `calorCabine`, `cinza` e `carvao`. `mec.poeFogo(q)` acende; `mec.apagaFogo(dt, forca)` é o extintor, por quadro.
- **Chama só sai por abertura:** janela que caiu, caixa de roda, fresta ou vão da tampa. Vidro inteiro mostra brasa atrás.
- **Tanque furado:** avisa antes; a bola de fogo saiu em 20 de 60 sorteios.
- **Teste:** `node teste/incendio.mjs`. Foto: `teste/img/jogo/fogo-etapas.jpg`.

## Rodada da v71 (28/12)
- **Peça solta contra carro:** `contato.solta` varre o caminho do quadro passado para este, contra carro completo (chapa amassada) e carro leve (perfil pelas medidas). Prova: voo a 8, 18 e 30 m/s, carro de 20 a 180 km/h, a 20, 60 e 165 quadros. Antes, até 584 mm dentro; agora 17 de 21 mil quadros passam de 15 mm, com pico de 89.
- **Carcaça:** cinza, fuligem e cal; sem ferrugem. **Chama das janelas:** cada vão tem ritmo, tamanho e inclinação próprios.
- **`encaixa.mjs`** agora diz `LIGOU AGORA:` com o que entrou, e para com erro se algo ficou de fora.
