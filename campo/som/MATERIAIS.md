# Cada coisa soa pelo que é (Victor, 29/12)
**Pedido dele:** "cada barulho vem da peça colidindo mesmo", plástico amassando em coisa de plástico, metal em forças diferentes em coisa de metal, vidro também. Peças do carro **e** objetos da rua.
**O que se sabe da Rockstar:** a palestra pública de áudio do GTA V (GDC 2014) mostra colisão como categoria própria, camadas de suspensão e chassi no carro, e efeitos gerados na hora junto com gravação. **Ela não explica material nem batida.** O que segue é desenho nosso, no método comum de jogo grande.

## A conta de cada toque
1. **Dois materiais.** Quem bate e onde bate: porta (chapa) no asfalto toca `chapa` + um fundo de `asfalto`.
2. **Força**, pelo impulso da física, em quatro degraus: encosta, bate, amassa, arrebenta. Abaixo do primeiro, silêncio.
3. **Tamanho**, pela massa: dobrou a massa, desce uns 2 semitons e dura mais. Uma calota e um capô são a mesma chapa em alturas diferentes.
4. **Variação:** no mínimo 5 gravações por degrau, sorteio que não repete as 2 últimas, altura ±6%, volume ±2 dB, corte de agudo sorteado.
5. **Deforma, quebra, arrasta, rola, assenta** são sons próprios. Amassar tem duração: segue a deformação, não é um tiro só.
6. **Limite:** 12 toques por vez; a mesma peça só repete depois de 70 ms; o mais fraco e longe sai primeiro.

## Materiais
| Nome | Onde | Como soa |
|---|---|---|
| `chapa` | porta, capô, teto, porta de enrolar | grave, abafada; **nunca tine** |
| `ferro` | roda, escape, poste, grade, trilho | curto, denso, com um resto de sino |
| `plastico_duro` | para-choque, retrovisor, farol, lixeira, engradado | oco, seco; estala ao rachar |
| `plastico_mole` | garrafa, copo, sacola, cone | estalo leve, amassa crepitando |
| `lata` | latinha, placa, calota | fino e curto |
| `temperado` | vidro lateral, vitrine | baque, e só então a chuva de cubinho |
| `laminado` | para-brisa | estalo surdo que cresce, não cai |
| `garrafa` | garrafa, copo de vidro | agudo, caco que rola |
| `borracha` | pneu, vedação | baque surdo |
| `madeira`, `papelao`, `saco` | caixote, caixa, lixo | oco; fofo; abafado com miolo |

## Uma batida de carro é a soma das peças
Para-choque (`plastico_duro`) toca **primeiro**, depois a chapa que amassa, o farol, o vidro se a força chegar lá, e as peças que caem tocam **cada uma quando bate no chão**. `batida-1` a `batida-5` ficam só como o **corpo** grave por baixo, a uns 60% do volume. Assim nenhuma batida sai igual.
