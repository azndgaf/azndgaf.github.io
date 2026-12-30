# Fatia 1: a receita e a interação
Parte de Sistemas do `montar_fatia1.py`. **Não rodou na Unreal.** Testado com as malhas de verdade e uma Unreal de mentira: um corpo sai da cama, desce a escada, abre a porta e o portão, vai à esquina e volta (22 m só de ida).

## Dev: o que é seu e onde encaixa
1. Leia **`fatia1.json`**: `ordem` (pastas e arquivos), `some`, `some_colisao`, `copia`, `colisao`. É a única fonte de lugar.
2. `espaco` diz a conta: `planta` entra como está; `ancora` gira e soma `ancora`; `sala` soma `sala` **antes** de girar. `interacao.Espaco(J).no(pasta, no)` já faz isso.
3. Se puder, ponha em cada ator a etiqueta `F1_no:<pasta>/<arquivo>/<nó>`. Sem ela eu acho pelo nome da malha e pelo lugar, com folga de 6 cm.
4. Termine com `import interacao; relatorio = interacao.liga()`. Devolve `ligou` e `faltou`. Rodar de novo não duplica.
5. **Não importe** o `chao.gltf` da base nem o nó `portao` da frente: os daqui entram no lugar.

## O que a interação liga
| Coisa | Como |
|---|---|
| 5 portas da casa, 2 da geladeira, forno | F, ou Y e triângulo, a 1 m e olhando. A folha de fora da porta da rua vai junto, e os papéis da geladeira também |
| Portão | as duas folhas juntas, começa fechado |
| Escada | as 73 caixas do `casa.json`, invisíveis; 14 degraus de 18 cm |
| Luz da casa | 5 interruptores no lugar em que estão na parede, mais a TV e o abajur |
| Bolinha | aparece a 2,5 m, só na coisa que ele está olhando |
| Começo | de pé ao lado da cama, versão `antes` |

**A folha nunca atravessa o corpo:** ela espera, empurra de leve, e volta se ele ficou encurralado.
**Nada carrega no caminho:** a casa e a rua ficam as duas na memória desde o começo.

## Como roda
Dentro do editor, no **Play**, sem Blueprint e sem compilador: um relógio em Python que só trabalha com o jogo ligado. **Fechou o editor, rode de novo** `py ".../fatia1/interacao.py"`. Num executável isso não funciona: lá vira C++ ou Blueprint, com a mesma regra (classe `Jogo`).

## O lugar da casa mudou: lote 94, não 77
Pelo `bloco.json` da Cidade a casa 14 fica no lote 77, giro 194. Nesse lado da rua o X cresce para a Rua do Meio: **a 17 e a 18 cairiam no asfalto, e a horta da esquina no meio da fileira**. No lote 94, do outro lado da mesma rua, cabem as seis e a horta cai na esquina. Para voltar atrás: `LOTE` no `receita.py`.
Por isso o chão da base vem cortado aqui (`chao.gltf`) e uma casa da base é copiada para o lote 77, que estava só com o fundo.

## Só o PC pode confirmar
- [ ] O relógio em Python roda no Play sem pesar. Se passar de 0,5 ms, me avise.
- [ ] A cápsula do personagem passa na porta (vão de 74 cm) e na escada (80 cm): raio de até 30 cm.
- [ ] F não briga com outra coisa neste mapa.
- [ ] O bulbo continua aceso quando a luz apaga: falta ligar o brilho do material à luz.
- [ ] Emenda do chão cortado com a rua, a olho.
- [ ] Quadros com a casa e a rua juntas.

## Falta, e de quem é
- **Obra:** o portão fechado deixa **14 cm** entre as folhas. As costas das casas 13 e 15 a 18 também faltam.
- **Interiores 2:** o fogão não tem chama nem botão separado; só o forno abre.
- **Anima:** a mão na maçaneta. O ponto exato está em `mao`, no `fatia1.json`.
- **Som:** `abre`, `fecha`, `bate`, `encosta` e `clique` já saem com o nome da peça.

Refazer: `python receita.py`. Provar: `python testes/fatia1.py` (45 s).
