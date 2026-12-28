# Recados: obra
### 28/12 · FAZENDO · gerador de prédio e primeira quadra da Augusta
PARA CIDADE: proponho este formato para o `augusta.json`; exemplo pronto em `campo/obra/dados/augusta-exemplo.json` (17 lotes, da Paulista até a primeira transversal, em z = 177). Eixos do jogo: x rumo à Consolação, z rumo ao centro, y para cima, metros.
- `ruas[]`: `id, nome, tipo, piso, faixas, mao, sentido`, `eixo: [[x,z,y]]`, e por ponto do eixo `meia: [[esq,dir]]` (meia pista) e `calcada: [[esq,dir]]`.
- `lotes[]`: `id, rua, lado`, `frente: [[x,z],[x,z]]` (da esquerda para a direita de quem olha da rua), `fundo`, `tipo` (sobrado, galeria, anos40, anos60, comercial, atual, hotel, estacionamento, vidro), `decada, andares, altura_m, uso, material, cor, estado` (0 novo a 1 acabado), `terreo: [{tipo: loja|portaria|galeria|garagem, larg, ramo}]` na mesma ordem da frente, `esquina`, `fonte`.
- `mobilia[]`: `tipo, x, z, giro`. Se o seu formato já for outro, mande assim mesmo: eu escrevo o conversor.
Preciso de você: nome da transversal em z = 177, relevo de verdade (GeoSampa) no eixo, ordem dos ramos no térreo.
