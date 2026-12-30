# Os dez da Rua do Conjunto, na Unreal
Farmácia, padaria, barbearia, salão com açaí, bar com sinuca, mercadinho, tabacaria, tatuagem, loja de tudo e borracharia. Regra em `comercio.js`; aqui o PC só **lê tabela**: a semana inteira já vem sorteada em `unreal/*.csv`. **Nunca montado na Unreal.** Movimento, dinheiro e parte dos preços são estimados.

## As cinco tabelas
| Tabela | O que diz |
|---|---|
| `DT_Loja` | dono, lotação, troco, sangria, cofre, câmera, se pode ser roubada |
| `DT_Horario` | abre e fecha por dia da semana (0 é domingo; 25 é 1h da manhã seguinte) |
| `DT_Equipe` | quem trabalha, a partir de que hora, faz o quê e onde |
| `DT_Visita` | cada freguês: chega, fica, compra, quando paga, quanto em dinheiro, se vem com criança |
| `DT_Prateleira` | item, preço, o que enche e em quantos segundos |

## Passo a passo
1. Crie uma estrutura por tabela e importe os CSV. Refazer: `node campo/sistemas/comercio/tabela.mjs "Rua do Conjunto"`.
2. **`BP_Loja`**, um por loja, com `IdLoja`. Ao carregar, separa as linhas da loja e do dia num *Array*. Não leia a tabela no *Tick*.
3. **Pontos** (*Scene*): `porta`, `balcao`, `caixa`, `prateleira`, `mesa`, `cozinha`, `fundos`, `cofre`. Os nomes são os da coluna `Onde`.
4. **Gente:** *Timer* de 1 s. Quem deveria estar (`Chega <= hora < Chega + Fica`) e não está, entra pela porta; quem passou da hora, sai. **Teto de 8 pessoas visíveis por loja**; o resto conta no dinheiro, não no desenho.
5. **Equipe:** vale a última linha com `Hora <=` agora. `Faz` é o nome da animação. Sem a animação, use `arruma`; nunca parado.
6. **Pegar:** `IA_Usar` na prateleira põe na sacola. No balcão, pede; `PagaDepois` diz se vira comanda.
7. **Comer:** toca a `Anima` e enche a barra ao longo de `Segundos`. Barra sem número.
8. **Gaveta:** `Troco` mais a soma de `Vivo` com `PagaEm <=` agora. Passou de `Troco + Sangria`, volta ao troco e a sobra vai para o cofre. Sangria 0: o dono leva no bolso ao fechar.
9. **Roubo:** só aparece se `Roubo` é `sim` e **nenhuma visita com `Crianca` está dentro**. Criança entrou no meio: para tudo. A reação de cada um está em `anuncia`, no `comercio.js`.
10. **Cofre:** o mesmo componente da mixa (`AC_Mixa`), com 2, 3 ou 4 pontos seguidos. Errou tudo, fica mudo e volta um ponto.
11. **Depois** (guarde no SaveGame): roubo fecha 1 dia, cofre 2, violência 4 com tapume; segurança novo por 14 a 30 dias. O dono lembra por 60 dias.

**Primeira entrega:** padaria e farmácia, só passos 1 a 7. **Passa quando:** em 5 minutos ninguém fica parado, o café enche a barra e a comanda bate com a etiqueta.

A **borracharia não se rouba**, e na tabacaria só entra adulto.
