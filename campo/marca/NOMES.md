# Nomes: o fiscal (Diretor de marcas)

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
