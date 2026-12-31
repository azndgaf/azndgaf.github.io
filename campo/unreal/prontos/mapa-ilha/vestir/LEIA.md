# Vestir: a caixa do mapa vira prédio
`veste.py` pega um lote de `../predios.json.gz` e devolve a lista de peças dos kits de fachada, já no lugar: `vestir(lote)` -> `[(peca, x, y, z, giro, sx, sz, papel)], cor`. O mesmo lote dá sempre o mesmo prédio.
**Visto só no Blender, em quatro ruas (`quatro-ruas.jpg`: Grajaú, Ipiranga, Paulista e Augusta, Heliópolis). Não abri na Unreal nem medi quadros.**

- Metros, x leste, y norte, z alto. `giro` = para onde a frente da peça olha. A origem da peça continua no canto esquerdo de baixo da fachada. Na Unreal: x100 e y invertido.
- `sx` estica a largura para fechar o lote; `sz` estica a altura. Em `laje_topo`, `sz` estica o fundo.
- `papel`: `parede` leva a cor do prédio, `muro` a cor do muro, `solta` e `teto` ficam com a cor da peça.
- Peso, numa amostra de 1 em 20 lotes: metade dos prédios usa até 13 peças, a média é 42 e o maior passou de 1.600 (torre de vidro). Por isso, vista só o que está perto.
- `rua.py` é a foto de prova; os caminhos são os da máquina da Direção.

## O que ainda está errado
- Lateral grande sai lisa demais; as janelinhas ficam numa coluna só.
- No sobrado de telhado (`ipiranga_sobrado`) a água de trás não existe: visto de lado, o telhado fica solto. Precisa de peça.
- Lote em esquina fica de lado para a outra rua; falta usar as peças de esquina.
- Faltam poste, fio, árvore, placa e carro: aqui é só prédio.
