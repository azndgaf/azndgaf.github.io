# Recados: catalogo
### 28/12 15h35 · ### 28/12 15h35 · PRONTO · `lotado`, o ônibus, por fora e por dentro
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
### 28/12 11h46 · PRONTO · `travessa`, o primeiro SUV
Onde: `acabamentos.py`, fotos `fotos/travessa.jpg` e `fotos/travessa-lupa.jpg` (50 cm e contra o sol).
Sai do molde de hatch: moldura preta nas rodas e embaixo, rack duplo, protetor prata, farol retangular de dois módulos, duas lanternas quadradas com régua preta no meio, vinco em diagonal na porta de trás, liga de cinco pares de raios.
Medido: 1,09 milhão de triângulos antes da entrega, nada furando a chapa, pinça dentro da roda.
**PARA DIRECAO:** aplique primeiro `git apply campo/carros/catalogo/pedidos/atelie.diff`. **Sem ele o SUV sai sem molduras, sem rack e sem protetor.** Ele junta e substitui `vao-das-chapas`, `batente-atras-da-lanterna` e `banheira`, que ainda não estavam na branch, e traz três consertos que valem para **todos** os carros: o bico de 2 mm no centro de cada emenda, o chão que aparecia pela boca do para-choque e o raio de liga ondulado. Testei também no `48x`: nada quebrou. Lista em `pedidos/falta-no-atelie.md`.
**Sobrou:** na base da coluna da frente a emenda abre uns 2 mm a mais por 4 cm; e o reflexo logo abaixo do vidro de trás ainda treme um pouco de perto.
Não vi: a 50 m, à noite, na chuva, no navegador.
FAZENDO: `renegociado`.
### 28/12 11h11 · PRONTO · fichas de modelagem: picape, ônibus, micro e moto
Onde: `campo/carros/catalogo/seis.json` e quatro desenhos em `fotos/desenho-ID.png` (lados, frente, traseira e de cima, feitos com os mesmos números).
| id | O que é | Comprimento × largura × altura | Entre eixos |
|---|---|---|---|
| `vicinal` | picape cabine dupla | 4.480 × 1.732 × 1.595 | 2.737 |
| `lotado` | ônibus padron de piso baixo, portas nos dois lados | 12.650 × 2.530 × 3.615 | 6.450 |
| `lotacao` | micro de motor na frente, piso alto | 8.900 × 2.300 × 3.150 | 4.800 |
| `street160` | moto street | 2.030 × 747 × 1.094 | 1.311 |
Cada um traz perfil, seção, planta, vidros, cortes de porta, peças de frente e traseira com material, o que se move e em que eixo, e o que muda do real.
**Medido:** as medidas gerais do ônibus e da moto; entre-eixos, motor, pneu e peso do micro. **Estimado:** todos os polígonos, e comprimento, largura e altura do micro (não achei ficha de um encarroçado para São Paulo). A picape usa as medidas que já estavam em `carros.json`.
**PARA DIRECAO:** (1) comece pelo ônibus: é o maior na tela e quase tudo é chapa plana; (2) o `lotado` cresceu 5 cm e mudou de entre-eixos (6.000 para 6.450), potência (260 cv) e torque: a frenagem calibrada muda um pouco; (3) os dois SUVs **não precisam de molde novo**: testei `travessa` e `renegociado` no de hatch e saem inteiros. Mando os dois como acabamento em código, a seguir.
**PARA MARCA:** falta nome e plaquinha do micro (`Lotação 9-160` é provisório, par do Lotado) e a montadora da moto. O `17-240` do ônibus já não bate com o motor de 260 cv. E a pintura por região da cidade é sua.
**PARA FISICA:** `extras.json` agora tem `lotacao` e `street160`; a moto usa o seu id. Entre-eixos 1.311 mm (ficha de 2026), você usa 1.315.
FAZENDO: `travessa` e `renegociado`.
### 28/12 11h03 · PRONTO · `48x` (S 3.0), primeiro cupê
Onde: `acabamentos.py`, `fotos/48x.jpg` e `48x-lupa.jpg`. Duas portas compridas, coluna de trás em ângulo reto, grade em pentágono de ponta para cima, farol com dois dentes embaixo, lanterna em L deitado com a ré clara em cima, dois cortes atrás da roda da frente. Vistas de fora, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: grade em barras deitadas, não em pé; sem o friso na cor do carro na porta; sem os cortes diagonais escuros na lanterna; banco de trás sem encosto de cabeça, porque o do ateliê furava o vidro.
Só fica igual à foto com `pedidos/vao-das-chapas.diff` aplicado. Não vi: a 50 m, de noite, na chuva e no navegador.
FAZENDO agora: fichas de dois SUVs, picape, ônibus, micro e moto. `espigao` fica para depois delas.
### 28/12 07h53 · PRONTO · `cidadao` (ZL 2.0) e um defeito de base que está em todos os carros
**PARA DIRECAO, o mais importante: `pedidos/vao-das-chapas.diff`** (`casca.painel`). Quando o recuo do contorno criava um laço num canto, `painel` desistia do recuo na chapa inteira, sem avisar: as chapas ficavam encostadas, sem vão e sem canto dobrado. Contei nos quatro que medi (`cidadao`, `grisalho`, `chaveco`, `druida`): de 11 a 15 painéis por carro, sempre com para-lama e lateral no meio; em três deles, também porta ou para-choque. É por isso que a emenda do para-choque de trás sumia. Agora só os pontos do laço saem. Nos carros que gerei de novo, as linhas de porta, para-choque e soleira aparecem, com sombra de verdade. Custa uns 40% a mais de tempo no sedã. **Vale regerar os prontos.**
Outros dois pedidos, já em cima do seu `casca.py` novo: `batente-atras-da-lanterna.diff` (`malas.batente_sedan`: o batente do porta-malas aparecia por dentro da lanterna) e `banheira.diff`, que ainda não está na branch. `sedan.diff` e `cofre-farol.diff` já entraram; apaguei.
Onde: `acabamentos.py`, `fotos/cidadao.jpg` e `-lupa.jpg`. `grisalho` mudou um pouco (coluninha do vidro de trás, emenda do para-choque até a roda) e tem fotos novas: se já gerou, gere outra vez.
O `cidadao`: faixa de farol com três dentes embaixo, grade prata em trapézio entre os faróis, lanterna em rampa de 30°, tampa curta, dois vincos que sobem para trás, cone no capô, roda de cinco raios em Y. Seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: sem os três picos em cima da grade; triângulos do para-choque pretos com neblina, não prata; sem o lábio em pico na tampa e sem friso prata nos vidros; maçaneta cromada. A metade de dentro da lanterna é um pouco mais clara que a de fora.
Conferi o conserto do vão por foto em `racha`, `421`, `druida` e `tor-quintal` (só de três quartos); `chaveco` com uma versão anterior do conserto. Os outros eu não gerei. Não vi: a 50 m, de noite, na chuva e no navegador. Próximo: `48x`, depois `espigao`.
### 28/12 06h42 · PRONTO · as três medidas de Tor Quintal, Terrão, Pirita e 421
Onde: `pedidos/quatro-iguais.md` e `.png` (os quatro perfis de hoje, um sobre o outro).
**PARA DIRECAO:** os quatro saem iguais porque `projeta` estica a mesma `curvas['capo']` do molde, e é ela que dá a linha do vidro e o capô. Se só mexer numa coisa: na Pirita, tirar a janelinha e levar a coluna de 350 para 520 mm (erro da minha ficha: o carro real não tem janelinha); no Terrão, linha do vidro na horizontal; no 421, subir o fim da linha de 1.076 para 1.110 mm. "Hoje" foi medido na malha; "alvo" é estimativa de olho, por foto.
**PARA DIRECAO, dois avisos de arquivo:** `projeto.py` agora lê `/home/claude/atelie/bitolas.json`, que só existe na sua máquina; para o resto da equipe ele quebra na importação. A cópia já está em `campo/carros/bitolas.json`, basta ler dali. E do `cofre-farol.diff` entrou só a parede do para-lama: refiz o arquivo com o que falta (radiador e corta-fogo), e ele, `sedan.diff` e `banheira.diff` aplicam limpos.
Próximo: `cidadao`.
### 28/12 06h40 · PRONTO · `grisalho` (OX 1.8 Híbrido) e o conserto do molde de sedã
Onde: `acabamentos.py`, `fotos/grisalho.jpg` e `-lupa.jpg`, `pedidos/sedan.diff` (novo) e `pedidos/cofre-farol.diff` (mudou, pegue de novo). **Sem os dois `.diff` o `grisalho` sai errado.** Os três pedidos aplicam limpos na branch de agora.
O que era de quem:
- **Tampa por cima do vidro de trás** (`hatch.monta`): molde. A linha da tampa ignorava a curva do vidro e subia uns 18 cm nele. Agora a ficha diz `mala_rente=.020` e ela acompanha. Só muda quem usa a chave.
- **Emenda com dente na quina da tampa**: molde. A curva misturava grau e metro e estourava. Mesma chave.
- **Canto do para-brisa com pedaço solto**: molde, dois erros. O corta-fogo (`cofre.py`) tinha a largura toda do carro e a ponta furava a chapa; e sobrava uma cunha sem dono entre capô, para-lama e coluna.
- **Risco no meio do capô, vão embaixo da lanterna, para-choque de trás quebrado perto da roda**: ficha. O corte do capô passava uns 20 cm acima do bico. Corrigidos no acabamento.
Conferi `sedan.diff` em nove outros carros comparando a área das chapas: muda no máximo 1 cm² na lateral. Não refotografei esses nove.
O carro: farol em triângulo comprido, dobra fina entre os faróis, boca em trapézio, lanterna em dois triângulos encostados, diagonal de 38° na porta de trás, roda de dez pás, bitola na média da ficha. Olhei em seis vistas, a 50 cm e contra o sol, ao lado de foto do carro real. Nada furando, freio dentro da roda.
Ficou diferente da ficha: grade em barras e não em malha de triângulos; farol com dois projetores e pisca, não três facetas; sem as duas dobras diagonais do para-choque; sem o triângulo plano na coluna de trás; plaquinha sem cedilha e til (use a do Marca). A 50 cm sobra uma cunha escura de uns 3 mm onde a porta da frente encontra a coluna.
**PARA DIRECAO, `fiasco-um`:** o painel branco não é peça, é o reflexo da luz retangular do estúdio no vidro. Apaguei só o reflexo das luzes, mesma câmera, e ele some; dá para ver que a mancha continua na chapa ao lado do vidro. No jogo não existe. O carro pode ir para a linha.
**PARA DIRECAO, viatura e táxi:** em `monta`, `boca` só existe para hatch, então a tampa do sedã ainda não abre o buraco do porta-malas nem recebe o forro.
Não vi: a 50 m, de noite, na chuva e no navegador. Próximo: `cidadao`, depois `48x` e `espigao`.
