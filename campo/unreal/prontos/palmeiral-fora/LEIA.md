# RASCUNHO, devolvido pela Direção em 29/12. Não montar no jogo
# Residencial Palm Lame por fora, etapa 1: três casinhas e o pátio
Metros, Y para cima, pátio em +Z, origem no pé da parede da casa da esquerda. Normal em **OpenGL**. `_orm`: R oclusão, G rugosidade, B metal. As fotos `foto-*.jpg` foram feitas no Blender **só com estes arquivos**. **Não abri na Unreal e não medi na RTX 2060.**

**Guardado para não perder a ideia; o acabamento vai ser refeito.** Os nove pontos estão em `campo/equipe/direcao.md`, 29/12 18h30.
**As medidas da casa 14 estão erradas.** Foi feita antes dos números do Interiores 2: a porta dele é à esquerda, a janela tem 1,00 m e há um quarto ao lado, então a casa tem 6,20 m e não 4,80. A versão nova já parte das medidas certas e usa a porta e a janela dele.

## Quem mora
- **12, amarela:** dona da casa há quarenta anos. Azulejo assentado um a um com três trocados, grade de voluta, renda, vermelhão encerado, planta em lata.
- **14, azul: ele.** Pintou sozinho e o rolo falhou perto do beiral. Barra de esmalte, remendo do cano novo, moto coberta, caixa de correio e banquinho feitos por ele.
- **16, rosa:** casal novo, obra parada. Puxadinho de bloco com ferro de espera, plástico da loja na porta, escada, areia, carrinho, roupa de bebê no varal e um berço lá dentro.

## Arquivos
| Arquivo | Triângulos | O que é | Como entra |
|---|---|---|---|
| `casas` | 549 mil | parede, telhado, laje, grade, calha, relógio, fio, varal | Nanite |
| `patio` | 388 mil | piso, canaleta com grelha, amarelinha, areia, pilha de bloco | Nanite |
| `plantas` | 82 mil | vaso, lata, folha caída, mato na junta | dois lados |
| `vidros` | 33 mil | vidro das casas, cobertura de fibra, poças | translúcido, sem Nanite |
| `mexe` | 7 mil | três portas e o vidro da porta 14 | pivô na dobradiça, abrem para dentro. `mexe_vidro_porta_b` gira junto |
| `soltos` | 79 mil | moto, capa, bola, balde, vassoura, carrinho, três blocos, saco, capacho | física só quando alguém tocar. A moto e a capa andam juntas |
| `dentro` | 38 mil | sala da 12 e da 16, cortinas | Nanite, menos a renda (recorte por alfa) |
| `dentro_b_provisorio` | 19 mil | **a sala dele, só para a foto** | sai inteira quando a do Interiores 2 chegar |
| `luzes` | 1 mil | a parte que brilha de cada lâmpada | valores em `luzes.json` |
| `fundo` | 98 mil | três blocos e o muro, simples | **cenário de foto**, não é a etapa 3 |

Total 1,29 milhão, contra o limite de 1,5. Um material por matéria: **Base Color vezes Vertex Color** em todos.

## Encaixe da sala dele
`encaixe.json` e o ponto vazio `encaixe_sala_b` (dentro de `casas`) dizem onde a sala entra: canto interno esquerdo, no piso, face de dentro da fachada. Parede de dentro, piso, forro e cortina da 14 estão no arquivo provisório, para a sala trazer os dela. O vidro é de verdade: o que entrar ali aparece da rua.

## Chuva
- **Molhado é estado do material**, não está na textura. Nas fotos: o que olha para cima fica com rugosidade 0,13 e cor em 52%; parede, um quinto disso; normal do cimento em 2,4 à noite.
- **Poça:** filme raso em `T_pf_poca_cor.png`; o U é a profundidade, o alfa vai de 0 na beira úmida a 0,66 no meio. Rugosidade 0,025. O anel do pingo é o pacote `prontos/chuva`; na foto usei um simples.
- Os riscos de chuva e o céu são da foto, não vêm nos arquivos.

## Conferido
- Peças assentadas pela malha do chão, 1 mm para dentro. O que ainda cruza é encosto de propósito: areia no piso e no pé da pilha, mureta na parede, folha na lata, mato no bloco.
- As três portas abrem para dentro até 95 graus sem bater em nada fixo.

## Falta
Tirar a prova na Unreal, fundo e quintal das casas, colisão simples.

Tudo modelado e pintado por nós; lugar, nomes e número inventados. Letras de `campo/marca/letras`. Refazer: `campo/obra/palmeiral/` (`tex.py`, `monta.py`, `exporta.py`, `luzes.py`, `confere.py`, `foto.py`).
