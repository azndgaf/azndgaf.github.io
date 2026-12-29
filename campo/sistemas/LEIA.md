# Sistemas da cidade

Denúncia, polícia, trânsito, gente, armas e roubo de carro, em módulos ES puros: sem Three.js, sem DOM, sem `Math.random`. A mesma semente dá sempre a mesma cidade. Eixos do jogo: x ao longo da avenida, z atravessa, metro, m/s, segundo.

**Ver rodando:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/painel/index.html
**Testar:** `sh campo/sistemas/testes/roda.sh` (uns 40 s). As 24 horas corridas: `node campo/sistemas/testes/cidade.mjs --inteiro` (uns 2 min).

| Arquivo | O que faz |
|---|---|
| `cidade.js` | tudo ligado; **comece por aqui**, é o exemplo de integração |
| `mapa.js` | ruas, mãos, rota pela rua, semáforo igual ao de `life.js` |
| `transito.js` | motoristas, faixas, corredor, rodízio, buzina, batida, sirene, frota do catálogo |
| `denuncia.js` | quem viu, com que clareza, se ligou, o que descreveu; câmera e radar |
| `policia.js` | níveis, patrulha, perseguição, cerco, busca, prisão; `criaSocorro` para ambulância |
| `armas.js` | ficha, acerto por parte do corpo e do carro, saúde escondida, comerciante |
| `rotina.js` | pessoa por semente, agenda, chuva, reação, concentrações |
| `ligar.js`, `LIGAR.md` | **comece aqui para pôr no jogo**: a rua e o ciclo, uma chamada cada |
| `ciclo.js` | o primeiro ciclo jogável: tomar, fugir, despistar, vender, comprar; preso, hospital e morte |
| `reacoes.js` | chuva, barulho e briga por perto: o que cada pessoa faz, pelo temperamento |
| `ritmo.js` | quantos carros, ônibus, motos, bicicletas e pessoas por minuto em cada hora, no sábado e no domingo; o trecho do MASP; a avenida aberta; a ciclovia |
| `roubo.js` | 20 jeitos de tomar carro e 5 de moto, reação, alarme, rastreador, desmanche |
| `dinheiro.js` | carteira, Pix, cartão, contas, trabalho, CarrosOnline, bar; preço único por loja a partir de `campo/economia/precos.json` |
| `simula30.js` | 30 dias de três perfis: entregador, dono de bar, só rouba |
| `bagagem.js` | o que cabe no porta-malas pela medida do carro, perda, pátio, armário |
| `porte.js` | armas no corpo, munição, bolsas, a roda (`roda()` e `escolhe()`) |
| `loja.js` | horário, estoque, fila, sacola, caixa, provador, furto e abordagem |
| `invasao.js` | casa alheia: quem está, tranca, barulho, reação, vizinho, alarme, o que levar |
| `porta/porta.js`, `porta/mixa.js` | a porta: estado do dia, bolinha, abrir, mixa, arrombar; minijogo abstrato. Unreal: `porta/PORTA-UNREAL.md` |
| `balcao.js` | comprar no balcão: fila, balança, troco com peças contadas, Pix, cartão, freguês conhecido |
| `escuta.js` | diz ao `som.js` onde está cada motor, passo, buzina e sirene |
| `tela/roda.js` | a roda de armas; `tela/roda.html` abre sozinha |
| `tela/compra.js` | a tela do balcão; `tela/padaria.html` abre sozinha |
| `tela/avenida.html` | ouvir a avenida, vista de cima |
| `tela/icones.js` | 22 silhuetas nossas, para qualquer tela |
| `falas-balcao.json` | 120 falas de atendente, segurança e morador |
| `chamados.js` | liga loja e casa à denúncia e à polícia |
| `verifica.js`, `painel/` | fiscal de defeitos e painel |
| `falas-policia.json` | 117 falas para gravar (polícia, 190, trânsito, carro tomado) |
| `avenida.js` | cópia de `POIS`, `METRO`, `BUS` e `BANCAS` da v60 |
| `PENDENTES.md` | os 176 pedidos do roteiro |

## Ligar no jogo

```js
import { criaCidade } from './sistemas/cidade.js';
const cid = criaCidade({ catalogo, extras, semente });     // carros.json e extras.json
// só o trecho do MASP, com o movimento contado pela CET: trecho: TRECHO (ritmo.js), maxCarros: 260, maxPessoas: 450
// máquina fraca: parte: .6 baixa os carros na mesma proporção, sem mudar o desenho do dia
cid.povoa({ hora, dia });
cid.jogador.ativo = true;

// uma vez por quadro
Object.assign(cid.jogador, { x, z, vx, vz, v, ux, uz, noCarro, armado, atirando, rende, escondido });
cid.jogador.aparencia = { pessoa: { sexo, altura, corCima, corBaixo, peca, bone, mochila }, carro: noCarro ? { tipo, modelo, cor, placa } : undefined };
cid.passo(dt, { t, hora, dia, chuva, luz, cega, caminho });
for (const e of cid.eventos()) { /* som, legenda, animação */ }

cid.crime('agressao', { vitima: id });                     // o jogador fez algo
cid.aplica(usa(arma, origem, direcao, { pessoas, carros, parede }, sorte, { id: 'eu', mirando, v }));
```

- `cega(ax, az, bx, bz)`: devolve `true` se há parede entre dois pontos. **Sem ela, todo mundo vê através de prédio.**
- `caminho(ax, az, bx, bz)`: próximo ponto `[x, z]` para o policial a pé. Sem ela, ele corre em linha reta.
- Cor vem por nome. `nomeDaCor('#7E1B22')` devolve `vinho`.
- Dá para usar um módulo sozinho; o que cada um espera do outro está em `cidade.js`, função `ouve()`.

### Desenhar
- Carro: `cid.transito.veics`, com `x, z, ux, uz, v, freio, pisca (-1, 0, 1), sirene, estado, carro.modelo, carro.cor, carro.placa`. `x, z` é o **centro**. O carro agora faz curva: `life.js` só sabe `dir` de +1 ou -1, então passe a matriz por `c.fis`, como no carro do jogador.
- Motorista: `cid.transito.gesto(c)`.
- Pessoa: `cid.rotina.pessoas`, com `x, z, ux, uz, v, estado, reacao, cel, guarda, crianca, colo, desacordado`. Tecla I: `cid.rotina.pensamento(p)`.
- Gesto de testemunha: `cid.denuncia.gesto(id)`. Quem está ligando, para o minimapa: `cid.denuncia.ligando()`.
- Policial a pé: `cid.policia.aPe()`. Bloqueios: `cid.policia.bloqueios`.
- Nível e círculo de busca: `cid.policia.tela('eu')`.
- Corpo ferido: `sinais(saude)` em `armas.js` (palidez, manca, mira, segura).

### Eventos
| Tipo | Campos | Para |
|---|---|---|
| `buzina` | x, z, f | SOM, no formato que o jogo já usa |
| `batida` | a, b, dv, causa, grave, x, z | FÍSICA, DANO, SOM |
| `discussao` | a, b, tom, dura | ANIMA, SOM; `tom` é chave de `falas-policia.json` |
| `fechada`, `onibus_no_ponto`, `guincho` | id, x, z | SOM, ANIMA |
| `crime`, `reacao`, `ligando`, `falando`, `interrompida`, `video` | quem, acao, crime | ANIMA, tela |
| `denuncia` | por (190, policial, camera, video), texto, qualidade | rádio da polícia |
| `nivel`, `avistado`, `perdido`, `esfriou`, `bloqueio`, `despacho` | caso, para, nome | tela, SOM |
| `ordem` | agente, fala | SOM; `fala` é chave de `falas-policia.json` |
| `policial_atira` | agente, alvo, precisao | ANIMA, SOM |
| `preso` | horas, multa, perdeDinheiro, recolheArmas, passagens | tela de prisão; depois chame `cid.policia.solto('eu')` |
| `socorro_chegou`, `socorro_levou` | para | ANIMA |
| `tentativa`, `alarme`, `rastreador` | jeito, reacao, levou, t | ANIMA, SOM |

### Loja, casa e porta-malas
```js
const precos = criaPrecos(await (await fetch('economia/precos.json')).json()), chamados = criaChamados(cid);   // usa cid.denuncia e cid.policia
const loja = criaLoja({ id: 'padaria-1', tipo: 'padaria', bairro: 'Paulista', precos, planta, base: { x, z } });
loja.passo(minutosDeJogo, hora, dia); loja.pega('eu', 'cafe_coado'); loja.paga('eu', conta, 'pix'); loja.sai('eu');
const casa = criaCasa({ id, semente, tipo: 'apartamento', padrao: 1, moradores, planta }); casa.relogio(hora, dia); casa.passo(dt, jogador);
chamados.recebe([...loja.le(), ...casa.le()], { id: 'eu', aparencia }, amb); chamados.passo(dt);   // o que sobra é da tela, do som e da animação
```
`planta` da loja: `{ porta, caixa, cameras: [{ x, z, ux, uz }], cega(ax, az, bx, bz) }`. Da casa: `{ porta, janela, comodos: { sala: { x, z, r } }, parede(ax, az, bx, bz) }`, que devolve quantas paredes há no meio.

### Tomar o celular ou o carro
`cid.denuncia.interrompe(id)` corta a ligação. Se a pessoa já disse metade, a denúncia sai pela metade.
`cid.roubo.pode(c, ctx)` antes de mostrar a dica da tecla; `tenta(c, jeito, ctx)` devolve a cena; `cid.transito.toma(c.id)` tira o carro do trânsito.

### Ruas novas (CIDADE)
`criaMapa({ nos: [{ id, x, z, sinal, portal }], vias: [{ id, nome, de, para, pts, faixas, vmax, bus, grupo, semEsquerda, zona, recuoIni, recuoFim }], pontos })`. `faixas` são as distâncias do eixo para a direita de quem vai; `pts` aceita curva; `portal` é ponta do mapa. Uma via por mão.

### Salvar
`cid.policia.salva()` e `abre(d)`. Pessoa e agenda não se salvam: saem da semente.

## Regras do Victor, e onde estão
- **Criança:** a mira recusa, o projétil que passaria por ela não existe, `fere` ignora, carro com criança não sai em `pode`, `tenta` nem `toma`, ninguém dentro dele leva tiro, e a polícia não atira com criança perto. Criança só anda com adulto e só foge. Testado com 40 mil disparos e 6 mil tentativas de roubo.
- **Criança, loja e casa:** não se assalta loja com criança dentro, e casa com criança não abre para invasão. Se uma chega depois, fica na rua com um adulto. Explosivo perto de criança não é arremessado.
- **Desconfiança na loja** vem do que a pessoa faz. `loja.js` e `invasao.js` nem recebem a aparência; um teste confere.
- **Papel nunca pela aparência:** `papelDe(semente)` só recebe a semente; rosto e roupa saem de outro sorteio. A descrição tem uma lista fechada de campos, sem pele nem origem. Um teste muda a pele e exige o mesmo resultado, evento por evento.
- **Polícia fictícia:** nomes em `NIVEIS`. O recado CB pedia o nome real; vale o pedido mais novo, fictício.
- **Placa:** letra, letra, letra, número, número, letra, número. O padrão real é outro, então nunca é a de alguém.

## Medido e estimado
- Custo, no Node, em máquina sem placa de vídeo: quarta às 18h, 195 pessoas e 82 carros a 60 quadros por segundo, **0,17 ms no quadro típico**, 0,55 ms no pior 1%, 8,5 ms no pior de 36 mil (não sei a causa desse caso isolado). Falta medir no notebook do Victor.
- Vieram do Victor: 1% de reação no roubo (deu 0,6% na mistura com e sem arma), 0,08% de furto por minuto, 1% ao celular. Rodízio é a regra pública da cidade.
- **Estimado, para calibrar jogando:** personalidades, distração, tempos de resposta, preços, consequências, volume de carros por hora, dano.
- **Aproximado:** as duas paralelas e a mão das transversais. Só a Paulista e a posição dos cruzamentos são as do jogo.

## Limites conhecidos
- Dois carros ainda se encostam por um instante em troca de faixa ou junção: 3 a 4 vezes em 24 horas corridas, em duas cidades. O fiscal aceita 1 a cada 4 horas.
- Perseguição fecha a rua: carro comum pode esperar até 10 minutos na quadra da ocorrência.
- Viatura não anda na contramão nem sobe calçada. Perto do suspeito, `u.cola` avisa que a física pode assumir.
- Pessoa só anda nas calçadas da Paulista. `concentracoes()` sorteia as filas e rodas, mas ninguém é levado até elas ainda.
- Loja, casa, porta-malas e dinheiro ainda não estão dentro de `cidade.js`: quem liga é o DEV, como no exemplo acima.
- Saque de casa (`SAQUE`) e preço de arma (`PRECOS`) são de jogo, sem fonte.
