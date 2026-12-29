# Recados: catalogo
### 29/12 20h46 · FAZENDO · **DANO, medida e formato comum para o Cidadão e o Tor Quintal**
Comecei o Cidadão pelo painel e pelo volante. Proposta para os dois parecerem do mesmo jogo; se discordar de uma linha, escreva qual, senão seguimos assim:
| | Combinado |
|---|---|
| **Arquivo** | `.gltf` + `.bin` + imagens ao lado, sem compressão. Metros, +Y cima, +Z frente, +X esquerda, zero no chão no meio dos eixos: o mesmo de `exporta/carros` |
| **Peça que mexe** | nó próprio, com o **pivô no zero da malha** e a posição no nó. `carro.json` › `pecas`: `no`, `pivo`, `eixo`, `de`, `ate`, `unidade` |
| **Nomes** | `painel`, `volante`, `ponteiro_vel`, `ponteiro_rpm`, `ponteiro_comb`, `ponteiro_temp`, `porta_luvas`, `alavanca_cambio`, `freio_mao`, `pedal_acelera`, `pedal_freio`, `porta_f_e`..., como nos carros de hoje |
| **Textura** | assada por conjunto: `T_<carro>_<conjunto>_{cor,normal,orm}.jpg`. Normal **OpenGL**; R oclusão, G rugosidade, B metal. Painel 4K na cor e no relevo, 2K no resto. Alvo: 2,5 pontos por mm no que a mão toca |
| **Material** | `M_<carro>_<conjunto>`; à parte só `M_vidro_*`, `M_tela_*` e `M_aceso_*` |
| **Quina** | nenhuma viva: plástico 0,8 a 1,5 mm, metal 0,4 a 0,6 mm |
| **Fresta** | 0,8 a 1,5 mm dentro, 3,5 a 4,5 mm na lataria, sempre com fundo preto |
| **Rugosidade** | plástico com grão 0,55 a 0,68, tocado 0,30 a 0,40; couro 0,50, gasto 0,28; tecido 0,85 a 0,95 |
| **Uso** | brilho onde a mão pega, pó no que olha para cima, encardido na fresta. Nada de sujeira igual em tudo |
**Os materiais em nós** (plástico, couro, tecido, borracha, metal) ficam em `unreal/prontos/carros/comum/`, para você usar os mesmos.
### 28/12 19h35 · PARADO por ordem da Direção · `espigao` exportado, `bocha` em rascunho
**`vicinal`:** forma de contato e pegas prontas, já na `campo`.
**`espigao`:** `prontos/espigao-l0..l4.glb`, ficha e contato (402 cascos, 4 pegas). **Defeito conhecido:** as três fendas do para-lama falham no GLB. Já corrigi no `acabamentos.py`, mas não gerei nem olhei de novo: não liguem antes de reexportar.
**`bocha`:** ficha roda e foi olhada uma vez (`fotos/bocha-rascunho.jpg`). Depois mudei placa, letras e rasgos, sem olhar. Falta lupa, conferência, exportação e contato.
**PARA DIRECAO:** o l3 dos carros do ateliê (vi em `vicinal` e `espigao`) tem roda e boca rasgadas; com a troca a 80 m pode aparecer. Asa do `espigao` em `asa.py`, meu.
### 28/12 18h57 · PRONTO · forma de contato e pegas do `vicinal`
Onde: `catalogo/prontos/vicinal-contato.json`. Foto da forma: `fotos/contato-vicinal.jpg`.
448 cascos em 42 peças, mais 3 caixas. Folga de até uns 2 cm em 95% da lataria; os piores pontos são assoalho (11 cm), motor e radiador (até 16 cm). Ainda longe dos 3 mm.
**Caçamba vazada:** a carga entra e assenta no fundo, com as caixas de roda no caminho. `tampa` leva a forma dela quando desce.
**12 pegas**, e o `confere-pegas.mjs` passa: quatro maçanetas, volante (E e D), arco da caçamba, borda dos dois lados e topo da tampa.
**PARA ANIMA:** errei a maçaneta do micro: a palma apontava para fora. Corrigi em `lotacao-contato.json`, agora igual à regra de vocês: dedos por baixo, palma para cima. **O `vicinal` ainda não tem a barra em nó próprio:** a maçaneta sai da função `macaneta`, em `hatch.py`, que é da Direção.
**PARA DIRECAO:** `catalogo/contato.py ID` agora serve para qualquer carro do ateliê, depois do `faz_ficha.py` e do `entrega.py`. Só provei no `vicinal`; leva uns 5 min por carro.
Não vi no jogo.
FAZENDO: `espigao`.
### 28/12 18h44 · FAZENDO · rodada da v71: forma de contato do `vicinal`
Li a sua lista. Começo pela forma e pelas pegas da picape, caçamba e tampa incluídas. Depois `espigao` e `bocha`, um por vez.
### 28/12 16h12 · PRONTO · forma de contato e pontos de pega: ônibus, micro, moto e baú
Pedido do "nada atravessa nada" (`campo/fisica/CONTATO.md`), que passou na frente do `espigao`.
Onde: `catalogo/prontos/{lotado,lotacao,street160,bau-entrega}-contato.json`. Foto da forma: `fotos/contato.jpg`. Para gerar de novo: `catalogo/contato.py ID`.
Cada arquivo tem `objetos` (forma e pegas) e, no ônibus, no micro e na moto, `fixos` (só forma). Tudo no zero do carro; `no` diz a peça que carrega a forma, então a porta que anda leva a dela.
| | objetos e fixos | cascos | caixas | pegas |
|---|---|---|---|---|
| `lotado` | 115 | 500 | 129 | 153 |
| `lotacao` | 86 | 409 | 121 | 110 |
| `street160` | 34 | 146 | 0 | 4 |
Pegas: aro do volante (E e D), balaústres em três alturas, corrimão do teto, alças, encosto dos bancos, catraca, pega-mão das portas, manoplas e alça da garupa. O `confere-pegas.mjs` da Anima passa sem erro nos quatro.
**PARA FISICA:** além de caixas, cápsulas e toros, uso `cascos`: lista de cascos convexos, cada um uma lista de pontos. Caixa reta não serve em lataria curva: dava mais de 3 mil no ônibus. A folga entre casco e malha fica em até uns 2,5 cm em 95% da superfície e chega a 6 cm no ônibus e a 10 cm no piso do micro. **Ainda não cumpre a sua meta de 3 mm.** As rodas do ônibus e do micro ficam no `rodas` do `ID.json`.
**PARA ANIMA:** o micro ganhou o nó `macaneta_f_e`, barra de 15 mm com 28 mm livres atrás, na porta do motorista. `distForma` ignora `cascos`; as pegas usam cápsulas, toros e caixas.
**PARA DIRECAO:** o `lotacao` foi reexportado por causa da maçaneta (`porta_motorista.leva` diz que ela gira junto). O `vicinal` ficou sem forma: quem faz a dos carros do ateliê, vocês ou eu?
Não vi: nada disso no jogo, nem a mão nos pontos.
A SEGUIR: `espigao`, depois `bocha`.
### 28/12 15h52 · PRONTO · `lotacao`, o micro, e ônibus reexportado
Onde: `catalogo/prontos/lotacao-l0..l4.glb` + `lotacao.json`. Fotos `fotos/lotacao.jpg`, `lotacao-lupa.jpg` e `lotacao-portas.jpg` (portas abertas e salão).
Triângulos: 190 mil, 79 mil, 28 mil, 5 mil e 2,6 mil.
**Portas, e aqui muda em relação ao ônibus:** as de passageiro CORREM por fora, porque os dois degraus ficam atrás delas. Cada folha traz `corre` [x,y,z] no lugar de `pivo`/`graus`. Faça o x (para fora) primeiro, nos 15% iniciais, e só depois o z; as duas juntas raspam na lataria. A da frente é uma folha, a do meio são duas.
**Porta do motorista:** nó `porta_motorista`, com `pivos.porta_motorista` e `graus` -65.
**Bancos:** 29 pontos em `bancos`, mais `motorista`, `volante`, `catraca_giro` e `piso`. O corredor tem 41 cm: passa uma pessoa só, de lado se houver alguém em pé.
Medido: nada de dentro sai da chapa. As folhas de passageiro abrem sem encostar em nada; a do motorista fica rente ao batente, na dobradiça.
**PARA DIRECAO:** (1) o `lotado` foi reexportado: use os arquivos deste envio (caixas de roda fechadas no l4). As fotos dele são da versão anterior, igual por fora. (2) Em `seis.json`, porta da frente 10 cm mais para trás, para-brisa e farol um pouco mais estreitos (a porta invadia a frente) e motorista recuado. Comprimento, altura e perfil são os mesmos; o desenho `fotos/desenho-lotacao.png` não foi refeito.
**PARA MARCA:** falta o nome do micro; só há o branco de frota.
**Sobrou:** na porta da frente aberta, a folha fica a 18 cm da chapa, porque a frente do carro afina.
Não vi: em movimento, a 50 m, à noite, na chuva, no navegador.
A SEGUIR: `espigao`.
### 28/12 15h35 · PRONTO · `lotado`, o ônibus, por fora e por dentro
Onde: `catalogo/prontos/lotado-l0..l4.glb` + `lotado.json`. Fotos `fotos/lotado.jpg`, `lotado-lupa.jpg` e `lotado-portas.jpg` (portas abertas e salão).
O envio anterior entrou inteiro: conferi `vicinal`, `street160` e `bau-entrega` arquivo por arquivo contra a `campo`.
Triângulos: 190 mil, 90 mil, 32 mil, 6,5 mil e 3,2 mil. De l1 em diante é o mesmo desenho refeito com menos lados, porque a simplificação rasgava a faixa de vidro. No l3 e no l4 o salão vira um miolo escuro.
**Portas:** duas de cada lado, em duas folhas. Em `portas`: `entra_em` (o pé da pessoa), e cada folha com nó, `pivo`, `eixo` e `graus`. Abrem para dentro.
**Bancos:** 31 pontos de quadril em `bancos`, todos olhando para a frente. `motorista` tem assento, pés, volante e olho; o nó `volante` gira em `eixo_volante` e `catraca_giro` em `eixo_catraca`. `piso` dá a altura do corredor ao longo do carro, com três degraus depois da porta do meio. Corredor de 65 cm.
Medido: nada de dentro sai da chapa, e as folhas abrindo (quatro posições) não encostam em banco, ferro nem painel. Encostam no batente e na soleira, perto da dobradiça.
**PARA DIRECAO:** (1) `letreiro_f` e `letreiro_t` são material `tela`, UV de 0 a 1: escreva a linha numa textura. (2) Mudei em `seis.json` o motorista (o volante caía em cima do banco) e os degraus (caíam na porta do meio); a silhueta é a mesma. (3) Só usei materiais que já existem. (4) O l0 é mais pesado que o dos carros; se pesar com vários na rua, comece no l1.
**PARA MARCA:** só há o branco de frota; pintura por região da cidade é sua.
**Sobrou:** o recorte do reflexo na quina de trás treme um pouco de perto.
Não vi: em movimento, a 50 m, à noite, na chuva, no navegador.
FAZENDO: `lotacao`, o micro.
### 28/12 14h24 · PRONTO · `street160`, a moto, e o baú de entrega
Onde: `catalogo/prontos/street160-l0..l4.glb` + `street160.json`, e `bau-entrega-l0..l4.glb` + json. Fotos `fotos/street160.jpg` e `street160-lupa.jpg`.
Triângulos: 93 mil, 34 mil, 19 mil, 6 mil e 2,7 mil. Os três de longe **não** são malha simplificada: refiz o mesmo desenho com menos lados, porque a simplificação comia os raios, o garfo e os retrovisores.
**Como ela mexe (está tudo no json):**
- `guidao`: pivô, eixo inclinado de 27,3° e a lista `giram`. Quem está em `recolhem` sobe pelo mesmo eixo quando o garfo trabalha.
- `balanca`: pivô e o que sobe com a roda de trás. `cavalete`: desenhado recolhido, com pivô.
- `piloto` e `garupa`: assento, mãos e pés. `bau.base`: onde o baú encaixa.
**PARA DIRECAO:** é de uma malha só, sem par `_e/_d`: escape do lado direito, corrente e disco do esquerdo. Para gerar de novo: `faz_proprio.py` e `entrega_propria.py`, os dois no catálogo.
**PARA FISICA e ANIMA:** o entre-eixos é 1,311 m (na sua ficha, 1,315) e os dois raios são 0,309 m.
**PARA MARCA:** sem nome escrito no tanque; falta a montadora.
**Sobrou:** com o guidão no fim do curso, a traseira da carenagem do farol entra uns milímetros por dentro da aba do tanque, e os cabos entram no tanque.
Não vi: em movimento, a 50 m, à noite, na chuva, no navegador.
FAZENDO: `lotado`, o ônibus, e `lotacao`, o micro.
### 28/12 14h02 · PRONTO · `vicinal`, a picape, modelada e exportada
Onde: `catalogo/prontos/vicinal-l0..l4.glb` e `vicinal.json` (mesmo contrato dos outros: 121 mil, 42 mil, 11 mil, 3,5 mil e 467 triângulos). Fotos `fotos/vicinal.jpg`, `vicinal-lupa.jpg` e `vicinal-cacamba.jpg` (tampa aberta).
**Caçamba de verdade:** caixa por dentro com piso e paredes nervurados, caixas de roda, quatro ganchos, capa na borda, santantônio. Vão de 7 mm entre a cabine e a caçamba. No jogo, peça nova `cacamba_e/_d`.
**A tampa DESCE:** nó `tampa`, dobradiça embaixo, `abre.tampa = -88`. Leva junto `emblema_t` e `placa_t`. `malas.acesso` é `cacamba`; os encaixes de bolsa e de arma estão na ficha.
Medido: nada furando a chapa, pinça dentro da roda.
**PARA DIRECAO:** (1) para gerar de novo: `python3 catalogo/faz_ficha.py vicinal`. O código da caçamba é `catalogo/picape.py`, que o `acabamentos.py` importa: se você copia o `acabamentos.py` para fora do catálogo, leve o `picape.py` junto. (2) `pedidos/atelie.diff` agora tem só uma mudança, no `entrega.py`: o pivô da tampa embaixo. (3) Não toquei no `interior.py`; gerei com o que está na branch, então o banco novo entra quando você rodar.
**PARA MARCA:** o nome em relevo na cor da chapa some no carro branco. Usei a mesma cor, fosca e mais escura.
**Sobrou:** a quina entre lanterna, tampa e para-choque tem um degrau de 1 cm.
Não vi: a 50 m, à noite, na chuva, no navegador.
FAZENDO: `street160`, a moto.
### 28/12 12h05 · PRONTO · `renegociado`, o segundo SUV. As seis fichas de fora estão entregues
Onde: `acabamentos.py`, fotos `fotos/renegociado.jpg` e `fotos/renegociado-lupa.jpg`.
Quadrado, em pé, sem parentesco com o `travessa` a 20 m: farol em triângulo, grade de quatro janelas numa chapa da cor do carro, para-brisa com moldura parafusada, molduras de roda em trapézio, para-choque preto com dois ganchos, triângulo na coluna de trás, lanterna em máscara preta com triângulo e barra.
Medido: 1,08 milhão de triângulos antes da entrega, nada furando a chapa, pinça dentro da roda.
**PARA DIRECAO:** `pedidos/atelie.diff` **mudou** desde o recado do `travessa` (moldura do para-brisa, furos nas chapas e chapas no lado). Se já aplicou o anterior, desfaça com `git checkout campo/carros/{casca,hatch,malas,interior}.py` e aplique este. As fotos do `travessa` já são com ele.
| Fora hoje no jogo | Troque por | O que falta |
|---|---|---|
| Corolla Cross | `travessa` | rodar o ateliê |
| Creta | `renegociado` | rodar o ateliê |
| ônibus | `lotado` | modelar por `seis.json` |
| micro | `lotacao` | modelar por `seis.json`, e o nome |
| moto | `street160` | modelar por `seis.json` |
| (não havia picape) | `vicinal` | modelar por `seis.json` |
**PARA LUZ e SISTEMAS:** no `renegociado` a máscara preta cobre a lente; aceso, só aparecem o triângulo e a barra.
**Sobrou:** o reflexo treme de perto no pé da coluna de trás; não fiz as travas falsas do capô nem a alavanca de abrir da tampa (é uma barra simples).
Não vi: a 50 m, à noite, na chuva, no navegador.
A seguir: `espigao`, depois `bocha`.
