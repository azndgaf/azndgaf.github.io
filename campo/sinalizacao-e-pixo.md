# Placas de rua, nome da rua na tela, minimapa e pixação

Levantado em 27/12/2026. Fontes: norma da CET-SP "Placa de identificação de via e logradouro" (Rev. 00) para as placas; estudos acadêmicos sobre pixo reto para o estilo. Tudo aqui é descrição em texto; nenhuma imagem copiada.

## 1. Placa de rua de São Paulo (modelo da CET)

| Item | Valor |
|---|---|
| Modelo comum | chapa de duas faces, 64 × 30 cm; 80 × 40 cm em via expressa, arterial com canteiro central (caso da Paulista) ou quando o nome não cabe |
| Cores | faixa de cima azul com letras brancas; parte de baixo branca com letras pretas. Azul: CMYK 100/60/10/10 (aproximadamente #0F5FA0) |
| Centro histórico | chapa toda branca, letras pretas e filete preto (não é o caso da Paulista) |
| Conteúdo | em cima, o topônimo em letras grandes (ex.: PAULISTA, AUGUSTA); embaixo, tipo e nome oficial completo (ex.: Avenida Paulista), número do primeiro e do último imóvel daquela quadra, CEP e um código QR |
| Altura das letras, 64 × 30 | topônimo 10 cm; nome completo 3 cm; numeração 3 cm; CEP 1,5 cm |
| Altura das letras, 80 × 40 | topônimo de 8,8 a 13 cm; nome completo 4 cm; numeração 4 cm; CEP 2 cm |
| Letra | sem serifa condensada no topônimo e sem serifa média no resto (a norma cita uma fonte comercial; usar fonte livre parecida, por exemplo Roboto Condensed e Roboto Medium, e dar crédito) |
| Suporte | coluna própria de 6,35 cm de diâmetro e 4,10 m de altura; borda inferior da chapa a pelo menos 2,10 m do chão |
| Posição | duas chapas por conjunto, na mesma altura, uma para cada rua do cruzamento, paralelas à guia, a 0,30 m dela (0,40 m em curva) |
| Quantos por cruzamento | via de mão dupla: conjunto nas quatro esquinas; mão única: dois conjuntos em diagonal; entroncamento em T: um conjunto |

Regras para o jogo:
- Nome de rua é nome real (rua é pública). Sem brasão nem logotipo de órgão na chapa.
- Numeração da quadra: tirar da calibração em `paulista.json` (campo `numeracao`).
- CEP: usar só quando houver no dado aberto (etiqueta `postal_code` do OpenStreetMap); se não houver, deixar a linha sem CEP em vez de inventar.
- Código QR: desenho que codifica apenas o nome da rua.
- Desgaste: uma em cada cinco chapas com adesivo colado, leve desbotado ou coluna torta.

## 2. Nome da rua na tela

- Canto inferior direito, pequeno (cerca de 2% da altura da tela), branco com sombra escura suave.
- Fonte: **Pixo Reto SP**, de Bruno Corrente, divulgada como de uso livre e gratuito (SIL Open Font License). Antes de pôr no repositório, conferir a licença nos metadados do próprio arquivo da fonte e copiar o texto da licença para `CREDITOS.md`.
- Aparece quando o jogador entra numa rua (troca de rua confirmada por 1,5 s ou 8 m, para não piscar em esquina), fica 5 s em opacidade total e depois cai para 50%. Em esquina mostra "Rua A × Rua B".
- A rua atual vem do trecho de rua mais próximo no grafo de ruas (dado aberto), não de retângulos fixos.
- A fonte só tem maiúsculas e acentos do português; testar todos os nomes do mapa e trocar caractere ausente por equivalente sem acento.

## 3. Minimapa giratório

- Canto inferior esquerdo, circular, cerca de 18% da altura da tela.
- Gira com a direção do jogador (a frente do jogador fica sempre para cima), com marca de norte na borda. Tecla para alternar entre girar e norte fixo.
- Mostra: ruas do grafo com largura por classe, quadras, parque em verde, entradas de metrô, pontos de ônibus, seta do jogador, veículos de emergência quando o sistema de procurado existir.
- Escala: raio de 150 m a pé e 300 m dirigindo.
- Desenhado em canvas 2D separado, atualizado a 15 quadros por segundo, para não pesar no orçamento.

## 4. Pixação (pixo reto) com grupos inventados

Não copiar assinatura de pixador ou grupo real: a assinatura é obra e nome de quem fez. O jogo usa grupos e nomes inventados, no mesmo estilo.

Estilo, pelo que os estudos descrevem:
- Nasceu em São Paulo nos anos 1980, com influência de punk, metal, hip hop e skate.
- Letras maiúsculas, retas, alongadas na vertical, pontiagudas, bem espaçadas, ocupando o máximo do suporte.
- Cada grupo tem alfabeto próprio; uma assinatura costuma juntar nome do grupo ou da pessoa, símbolo da aliança ("grife"), sigla da zona da cidade e ano.
- Uma cor só, quase sempre preta; spray para traço fino e rolo de tinta para letra grande.
- Onde aparece: muro, porta de aço de loja fechada, janela, topo de prédio, parede lateral cega (empena). Modalidades descritas: chão, prédio, pé nas costas, cabo, escada, janela, escalada e corda.
- Parede com muitas assinaturas juntas é chamada de "agenda".

Regras para o jogo:
- Gerar de 30 a 40 grupos inventados, cada um com variação própria do alfabeto (inclinação, largura, serifas em ponta, ligaduras), símbolo de grife inventado, zona (ZN, ZS, ZL, ZO, Centro) e anos entre 1995 e 2026.
- Distribuição: quase nada na frente das torres corporativas da Paulista (são limpas); mais em transversais, portas de aço à noite, empenas, topos de prédios antigos, tapumes de obra, e bastante na Augusta e na Consolação.
- Altura coerente com a modalidade: até 2,2 m do chão (mão), até 3,5 m (pé nas costas), faixa logo abaixo do topo (prédio), ao redor de janelas (janela).
- Traço com tremor de mão, escorrido de tinta, falhas, sobreposição de assinaturas antigas desbotadas; parte coberta por tinta cinza de limpeza.
- Aplicar como decalque com rugosidade própria, reagindo à luz e à chuva como o resto da parede.
