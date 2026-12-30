# Nomes: o fiscal (Diretor de marcas)

## 30/12, tarde: resposta do fiscal
**Pedidos de nome respondidos** em `PEDIDOS-DE-NOME.md`: nenhum vermelho novo, treze amarelos com duas reservas. Faltam seis rádios que chegaram depois das buscas. INPI não consultado.

**Arte trocada para Palm Lame:** letreiro da portaria (novo, em `letreiro-palm-lame/`), placa VISITANTE e etiquetas de caixa, estação (entrada e plataforma), mapa, bilhete, cartaz e recado do trem, placa da base, parede da casa 13, tampa do bueiro, lambe do poste, conta de luz da cozinha, bloco da farmácia e planta do conjunto.
**Falta:** as falas do trem, que são das Vozes; em `vozes/grajau` ainda há "Próxima estação: Palmeiral. Fim da viagem." As fotos antigas dos colegas e a cópia em `previa/` ainda mostram o nome velho. O carro Praça ainda aparece como Largo.

**30/12, 11h30, da Direção:** criei Morumbas e Baixada em `ferramentas/times.py`; `times.html` já saiu certo, falta só gerar `mundo.html`. **Pesquise:** Baixada como clube (busca minha: não achei clube com esse nome; "clube da Baixada" é jeito comum de falar do time real de lá, e há um estádio real em Curitiba com Baixada no nome: amarelo), Tigela do Barranco, Armazém Nove, e se pavão ou siri é escudo de clube profissional.

**30/12, 11h20, Victor:** clube no Brás não existe mais. Na capital só **Morumbas, Cortinas e Coqueiros**; saíram Ferroviários do Brás, Colegial, Caravela e Tecelão (dados e geradores já limpos pela Direção; faltam as páginas `times.html` e `mundo.html`). **Falta criar o Morumbas em `times.json`**: escudo, camisas, mascote; vinho, creme e grafite, listra fina na horizontal.

**30/12, 05h36: pistola = Gattolocco V9.** Busca da Direção: Pantera é vermelho (pistola SPS Pantera, marca Panther Arms); P19 já é pistola real. "V9" sozinho é **amarelo**: existe uma Wilson Combat V9, pistola de aço de outro tipo, e a VP9 da HK soa perto. Com a marca na frente, fica. Sempre escrever junto: Gattolocco V9.

## 30/12, 05h15: GECKO VIROU GATTOLOCCO (Victor)
Busca da Direção, uma só: não achei "Gattolocco" nem "Gatto Locco"; "Gatto" sozinho existe em sapato, lã, joia e café, nenhum de arma. **Para você:** segunda busca, com "Gatto Loco" e grafias próximas, e os nove modelos novos (Filhote, Siamesa, No Cio, Pulga, Vira-Lata, Jaguatirica, Suçuarana, de Botas, Novelo). O gato não pode lembrar o de fogos, rolha, energético nem time conhecido.

## 30/12, 05h10: O VICTOR ESCOLHEU: RESIDENCIAL PALM LAME, ESTAÇÃO PALM LAME
A história do erro na placa está em `historia/HISTORIA.md`. Busca da Direção: nada igual em São Paulo; parecidos, Palm Hill (Santo Amaro) e Palm D'Or (Alto da Lapa). **A Direção já trocou os textos** (guias, dados, história, falas do trem). Pastas e ids `palmeiral` ficam.
**Falta, com você na frente:**
1. Segunda busca, de rua, loteamento e marca.
2. **Artes para refazer** (o texto ainda é o antigo dentro do gerador): placas da estação em `marca/rua-do-conjunto/gera/artes_rua.py`; letreiro da portaria em `interiores/blender/portaria/portaria.py`, `desenhos.py` e `exporta.py`; letreiro do Mercadinho do Lame (antes Mercadinho do Palmeiral); mapa e bilhete do trem em `unreal/prontos/trem/fonte/arte.py`; papéis em `palmeiral/blender/papel.py`; lambe e parede em `obra/perto/poste.py` e `obra/palmeiral/fileira/parede.py`; bueiro em `obra/palmeiral/farmacia/monta_farmacia.py`; placas da base em `cidade/gerador/conjunto_tex.py`; `palmeiral/planta/conjunto.py`.
3. **O letreiro da portaria é a peça principal:** letra pintada à mão de 1979, elegante, com palmeirinha. O M é visivelmente do mesmo pintor, sem emenda: ele errou com capricho. Alguém já tentou riscar uma perna do M a chave.
4. **Voz do trem para regravar:** `vozes/grajau`, fala "Este trem termina a viagem aqui, na Estação Palm Lame". Pronúncia da locutora: "pálm lâime", séria.

## Resumo de 30/12
**93 nomes na lista: 3 vermelhos** (Palmeiral, Gecko e Ferroviários do Brás, à espera do Victor), **8 amarelos, 64 verdes, 18 sem busca.** O quarto vermelho, o carro Largo, já virou Praça. Lista completa em `fiscal-nomes.json`.
Foi busca comum na web. **INPI: não consultado.** Sugestão sem busca está marcada na lista e passa por aqui antes de entrar. Faltam as lojas da Fatia 1 e o resto.

### 1. Conjunto e estação: o Victor escolhe
Soa como Conjunto X e Estação X. Uma busca na web por nome, INPI não consultado.

| Nome | De onde vem | Apelido | O que a busca deu |
|---|---|---|---|
| **Curiango** | Pássaro da noite, que canta no chão da estradinha | o Curi | não achei condomínio, conjunto, bairro ou estação com o nome |
| **Sete Varais** | O que se vê da linha do trem: roupa de sete janelas | os Varais | não achei nada com o nome; perto disso só há Sete Praias, bairro da zona sul |
| **Mutamba** | Árvore de mato ralo, dessas que nascem sozinhas no barranco | a Mutamba | não achei condomínio, conjunto, bairro ou estação com o nome |
| **Marimbondo** | A casa cheia de portinha: mexeu com um, saem todos | o Marimba | não achei condomínio, conjunto, bairro ou estação com o nome na capital |
| **Taperebá** | A fruta que o Sudeste chama de cajá, trazida por quem veio do Norte | o Tapera | não achei com o nome; achei Residencial Taperaçu, em Artur Alvim, que só soa parecido |
| **Samburá** | O cesto do pescador, por causa da represa | o Samba | achei um Edifício Samburá em Santos, fora da Grande São Paulo; nada na capital |

**Eu iria de Curiango:** curto, tem cara de placa de 1978, e o bicho é da noite, como o jogo. Segundo: Sete Varais, que já é título de música.
**Caíram na busca:** Candeeiro (há um residencial no Tremembé) e Lua Cheia (há um edifício em São Bernardo).
**Falta:** depois da escolha, uma segunda busca só do nome escolhido, incluindo rua e loteamento.

### 2. Armas e carros
| Nota | Nome | O que a busca deu | O que fiz |
|---|---|---|---|
| **Vermelho** | **Gecko** (do Victor) | GECO, marca alemã de munição com mais de cem anos; há loja que escreve "Gecko" | **não troquei.** Sugestão: Lagartixa, que já é o símbolo |
| **Vermelho** | **Largo**, carro | Nissan Largo, van dos anos 80 e 90 | **virou Praça.** Largo é praça pequena; a ideia fica |
| Amarelo | Bússola, carro | tradução do Compass, que é a referência | sugestão: Norte |
| Amarelo | Páreo, carro | soa como Palio, que é a referência | sugestão: Turfe |
| Amarelo | Silva & Wilson (do Victor) | piada direta com Smith & Wesson | só aviso |
| Amarelo | Nonna Tempestade, arma | Cx4 Storm, da Beretta | sugestão: Nonna Bronca |

**Não achei nada:** Buffalo, Nonna, Kalma, Coice e Dois Primos.
**Artes e textos do Largo para refazer:** `marca/placas/largo.svg` (minha); `carros/catalogo/carros.json`, `LEIA.md` e `FONTES.md` (Catálogo); `economia/precos.json` (Sistemas); `menu/index.html` e `cidade/mundo/index.html`. O id `largo` fica.
**Não pesquisado:** nove marcas de arma e os cerca de 140 nomes de modelo de arma. Os outros 47 carros têm só a conferência antiga, na base brasileira; o Largo passou por ela, então carro de fora ainda pode aparecer.

### 3. Clubes e rádios (o Victor decide; não troquei nada)
| Nota | Nome | O que a busca deu | Sugestão |
|---|---|---|---|
| **Vermelho** | **Ferroviários do Brás** | Ferroviário é clube profissional em Fortaleza, e há outros pelo país | Trilho do Brás; o apelido já é o Trilho |
| Amarelo | Agulha Cega | não achei igual; existe a Rádio Agulha, em Porto Alegre | pode ficar, sempre com o nome inteiro |
| Amarelo | Lovezinhos | Lovezinho é música conhecida; não achei rádio | pode ficar, sem nada que lembre a música |
| Amarelo | Zero a Cem | 0 a 100, podcast de carro | pode ficar, sempre por extenso |
| Amarelo | Teto Baixo | Teto Preto, grupo de São Paulo | pode ficar, sem preto e branco |

**Tabaxixe: não achei nada.** Também não achei nada nas outras dez rádios.
**Clubes que faltam:** sete só entraram numa busca com vários nomes juntos, que vale pouco; Cortinas e Tecelão não foram pesquisados.


---

Victor, 30/12, 04h47: **"já existe condomínio Palmeiral, vamos ter que mudar de nome"** e **"vai ter que ter alguém pra pesquisar o nome de tudo e ir mudando"**. Esse alguém é você, de agora em diante. **Nome novo nenhum entra no jogo sem passar por aqui.**

## 1. Listar tudo
Todo nome que o jogador lê ou ouve: conjunto e estação, lojas, marcas, produtos, carros, armas (`armas/dados/*.json`), clubes, rádios, programas, artistas e músicas, bancos, apps, bebidas, escolas de samba, candidatos, ruas inventadas, personagens com nome completo. Junte de `marca/`, `sistemas/comercio/dados`, `armas/dados`, `musica/radios`, `obra` e `unreal/prontos`.

## 2. Pesquisar, um por um
Busca comum na web: o nome entre aspas, mais o ramo, mais São Paulo ou Brasil. Nos importantes (conjunto, marcas de carro e arma, clubes, rádios, bancos), também a busca pública de marcas do INPI, se abrir sem conta. **Registre o que procurou e o que achou.** "Não achei" não é prova de que não existe: escreva "não achei", nunca "livre".

| Nota | Quando | O que fazer |
|---|---|---|
| **Vermelho** | existe igual ou quase, no mesmo ramo, ou é marca famosa em qualquer ramo | troca |
| **Amarelo** | existe em outro ramo ou cidade, pequeno; ou soa parecido com marca conhecida | proponha troca e diga por quê |
| **Verde** | não achei nada relevante | fica |

Nome de gente comum (Nair, Juninho) não precisa de busca; nome e sobrenome juntos, sim. Lugar público real continua com o nome real.

## 3. Trocar
- **Conjunto e estação:** quem escolhe é o **Victor**. Traga **seis opções já pesquisadas**, com cara de conjunto paulistano dos anos 70 e 80, fáceis de falar, que virem apelido e música. Fora: qualquer nome de condomínio, conjunto, bairro ou estação que você encontre em São Paulo ou na Grande São Paulo, e qualquer pista do lugar real que serviu de referência.
- **Nomes que o Victor criou ou aprovou** (Gecko, Buffalo, Vick Junior, Silva & Wilson, rádios, clubes): só avise a nota e sugira. Ele decide.
- **O resto, vermelho:** troque você, mantendo o humor e a cara. Atualize o texto e **liste as artes** que precisam ser refeitas.
- **Só o que o jogador vê muda.** Pasta, código e id técnico (`palmeiral`, por exemplo) ficam, senão quebra a montagem do PC. Anote para uma limpeza futura.
- Um lugar só para o nome: `marca/fiscal-nomes.json` (id, nome, ramo, nota, buscado em, observação; o `nomes.json` antigo continua como está e serve de lista de partida). Daqui para frente os sistemas e as placas leem dali.

## 4. Entrega
`marca/fiscal-nomes.json` e, no topo deste arquivo, um resumo que se leia em um minuto: quantos vermelhos, amarelos e verdes; os dez piores; as seis opções para o conjunto. **Hoje, nesta ordem:** opções do conjunto, armas e carros, clubes e rádios, lojas da Fatia 1. Suba a cada bloco. Economia: uma busca por nome, duas só nos importantes.
