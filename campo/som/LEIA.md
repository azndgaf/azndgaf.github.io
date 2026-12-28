# Som: como ligar

## No jogo: um comando
`node campo/som/ligar-som.mjs PASTA/paulista` e abra com `?som=novo`. `--ver` só confere, `--padrao` já deixa ligado (`?som=velho` volta). Pode rodar antes ou depois de `ligar-rua` e dos outros. Se o jogo mudou um trecho, ele diz qual e não grava nada.
- Na prévia: `node campo/som/ligar-som.mjs campo/previa --base=../som/`. Não copia os 59 MB, lê direto de `campo/som/`.
- O que faz: 5 trocas em `main.js`, 1 em `dirigir.js`, módulos em `js/som/` e arquivos em `som/`. Quem casa o jogo com o som é `jogo/jogo.js`.
- O som de antes toca até o novo ter baixado o começo (cerca de 8 MB) e volta sozinho se o novo falhar.
- Pelo console: `__som.som.est` (vozes, memória, erros), `__som.cont` (passos, buzinas, batidas) e `__som.tiro('pistola', {x, y, z, meu: true})`, para a missão.

`som.js` é o motor, `jogo.json` a lista, `carros-som.json` diz o motor e a buzina de cada carro do catálogo. O exemplo de uso está no começo do `som.js`.

## Quem chama o quê
| Aviso do jogo | Chamada |
|---|---|
| batida, `f` de 0 a 1 | `som.toca('batida-' + (1 + Math.min(4, Math.floor(f * 5))), {x, y, z})` |
| batida em poste, muro, plástico | `bate-poste`, `bate-concreto`, `bate-plastico` |
| vidro lateral / para-brisa | `vidro` / `para-brisa` |
| peça soltou / capô ou porta batendo | `peca-cai` / `impacto-lataria` com `forca: f` |
| peça arrastando | `fonte('metal-arrasta')`, `vol` pela velocidade |
| raspada de lado | `fonte('metal-raspa')` |
| radiador furado | `fonte('vapor-radiador')` |
| pneu | os seis laços de `som_pneu.js`: `pneu-chiado`, `pneu-canto`, `pneu-travada`, `pneu-arrasto`, `pneu-agua`, `pneu-areia`. Paralelepípedo: `pneu-pedra`. ABS: `pneu-abs-seco`, `pneu-abs-molhado` |
| tiro | `som.tiro(arma, {x, y, z, meu, piso, calibre})`, arma: `pistola`, `revolver`, `submetralhadora`, `fuzil`, `fuzil762`, `calibre12` |
| bala no ar | `som.bala(x0, y0, z0, x1, y1, z1, velocidade)` |
| bala acertou | `impacto-parede`, `impacto-lataria`, `impacto-vidro`, `impacto-corpo` |
| corpo caiu, soco, chute, tapa | `corpo-cai`, `soco`, `soco-forte`, `chute`, `tapa` |
| passo | `passo-<piso>`: `concreto-sapato`, `concreto-tenis`, `concreto-salto`, `concreto-corrida`, `piso-chinelo`, `madeira`, `escada`, `brita`, `grama`, `poca`, `lama` |
| viatura, ambulância | `fonte('sirene-uivo')`, `fonte('sirene-curta')`, `fonte('sirene-ambulancia')` |
| alguém falando perto | `som.falando(segundos)`; ligue as vozes em `som.entrada('fala')` |
| virou a esquina | `som.lugar({tipo, largura, altura})`; chame `som.preparaLugar(...)` antes, porque a conta leva uns 40 ms |
| raio | `som.toca('trovao', {x, y, z, atraso: distancia / 343, semAtraso: true, validade: 60})` |

`ambiente({'paulista-dia': 1, 'chuva-asfalto': .6})` cruza sozinho com o que estava tocando. Conte com `som.est` para vozes, erros e memória.

## Pesos
Etapa 1 com a rua, 2 com o carro, 3 com arma e resto: `som.etapa(2)` baixa tudo até a 2. Sem chamar, cada som baixa na primeira vez, e essa primeira vez pode sair muda.

## Custo: baixa sozinho
`__som.custo` diz a média em ms, o degrau e o porquê. Acima de 2 ms por quadro por 2 s, ou com o áudio atrasando mais de 4%, desce um degrau (60, 44, 32 e 22 vozes; 8, 6, 4 e 2 motores ao vivo; 26, 18, 12 e 8 carros). Com folga por 20 s, sobe um.

## Carro quebrando e cidade viva: `jogo/quebra.js` e `jogo/vida.js`
Sobem sozinhos com o `ligar-som.mjs`. Nomes e quem escreve cada um em `NOMES.md`. Quem já tem o comando antigo rodado: rode de novo, ele acrescenta o mapa de chão sem refazer o resto. Se o som novo der erro por 20 quadros ou por 1,5 s, volta o antigo.

## Testes
`node teste/contato.mjs` (porta e mão no instante certo) e `node teste/jogo-porta.mjs PASTA/paulista` (no jogo, com a Animação ligada: cena de entrar, cabeça no volante, loja e custo). `node teste/quebra.mjs` (motor, vidro, fogo, pneu, chão e cidade, com a mecânica de verdade do Dano). `node teste/som.mjs` (contas) e `python3 teste/cena.py` (cenas inteiras no Chromium, com medida). Dentro do jogo: `node teste/jogo.mjs PASTA/paulista` e, para o teste cego sem as falas, `node teste/jogo-cenas.mjs PASTA/paulista saida`.

## Motor por ciclos (novo)
`som.motor('popular', ...)` toca sozinho ciclos de uma sessão gravada do mesmo carro (128,8 s, 850 a 6.500 giros, com carga e no alívio), escolhidos pelo giro e pela carga do instante. Não há laço, a ordem nunca se repete e a emenda cai sempre no mesmo ponto do ciclo.
- Arquivos: `motor-grao.js` (roda na thread de áudio), `bancos.json` (marcas) e `arquivos/motor/banco-popular.flac`. Os três vão para o jogo junto com `som.js`.
- Os 8 motores mais próximos usam ciclos (`criaSom(AC, { motoresVivos: 8 })`); os outros usam os laços `motor-popular-*`, refeitos com o mesmo banco, 8 s cada.
- Se o navegador não tiver AudioWorklet (página sem https, por exemplo), o som cai sozinho para os laços. Nada muda na chamada.
- `som.preparaMotor('popular')` baixa o banco antes, na tela de carregamento. Dentro do carro: `som.motor('popular-cabine', { meu: true })` e `cabine: true` no `poe`.
- Para o som ficar vivo, mande `rpm` e `carga` a cada quadro. Na troca de marcha, `carga: 0` por 0,3 s.

## Avenida viva (novo): `rua-eventos.js`
Obra, avião, guarda noturno, passarinho, ônibus e moto na transversal, buzina e sirene ao longe. Cada evento tem lugar, hora e dia; as variações saem de um saco sorteado, então nenhuma volta antes de todas tocarem.
```js
import { criaRua } from './rua-eventos.js';
const rua = criaRua(som, { semente: 7 }); await rua.prepara(hora, dia);
rua.quadro(dt, { x, z }, { hora, dia, chuva });   // antes do quadro do escuta.js
```
`fora: ['aviao']` desliga um evento; `ritmo: 2` deixa a rua duas vezes mais calma. `rua.est.diario` lista hora, evento, arquivo e posição.
Pneu no asfalto seco (`pneu-asfalto`) entrou dentro de `som.motor`: sobe com `vx` e `vz`. `pneu: false` desliga.

## Tiro na rua, ouvido 3D e chuva por superfície (novo)
- `som.fachadas([{ eixo: 'z', em: -23 }, { eixo: 'z', em: 23 }])`: diga onde estão as fachadas. Cada tiro volta delas com atraso, lado e distância certos. Sem isso, vale a largura do lugar em volta de quem ouve. `som.opcoes.rebate = 0` desliga.
- Os 8 sons importantes mais próximos passam por HRTF (`criaSom(AC, { hrtf: 8 })`), que separa frente de trás. `hrtf: 0` desliga. Só funciona bem de fone.
- `criaChuva(som, pontos)` em `rua-eventos.js`: `poca`, `lata`, `bueiro`, `toldo` e `carro`, cada um no seu lugar; tocam os 5 mais próximos.
- `trovao-perto` tem 6 gravações com estalo. Toque até 1 km; além disso, `trovao`.

## Motores e peso (atualizado)
Por ciclos: `popular`, `popular-cabine`, `turbo`, `gasto`, `scooter`, `moto160`, `seis`, `onibus`. Só em laços: `diesel`, `moto600`, `eletrico`.
Modo leve, para máquina fraca: `criaSom(AC, { vozes: 36, motoresVivos: 4, hrtf: 4 })`.
