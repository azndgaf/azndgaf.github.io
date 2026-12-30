# Os dois primeiros rádios
## Tor Quintal, da Dirce: `tor-quintal/`
**Por que este:** era do marido; a luz é o verde da linha com que ela remenda o banco, e a fita dele continua lá dentro.
- `frente.svg`: a frente, 178 × 50 mm, sem o visor. `medidas.json`: posição e movimento de cada botão, da tampa da fita e do volume. `prova.jpg`: como fica.
- **Visor:** malha separada, 118 × 23,05 mm, UV de 0 a 1, começando em x 33 e y 18,6 do canto de cima.
- `visor-ligado.png`, `visor-ligando.png` (todos os segmentos e BOM DIA) e `visor-sem-memoria.png` (12:00).
- **Gasto:** o 3 está meio apagado, porque é a Sem Pressa, a rádio dela. Interiores manda no resto.
- **Marca do aparelho:** Maritaca, nossa. Uma busca rápida não achou rádio com esse nome.

## Cidadão, do Everaldo: `cidadao/`
- `T_cid_tela_luz.jpg` troca a do Catálogo. `tela-ligando.jpg` e `tela-sem-memoria.jpg` são 1024 × 546, para a mesma área de cima.

## Ao vivo, em `gera/visor.js`
`desenha(ctx, modelo, cor, estacao, t)`, `liga(...)`, que passa sozinha para o visor depois de 1,6 s, e `semMemoria(ctx, modelo, cor, t)`, com a hora piscando.
Tor Quintal: `cristal`, `verde`, `sempressa`. Cidadão: `fabrica`, `gelo`, `ultima`.

## Leitura a 70 cm
Conta para monitor de 1920 e câmera de 75 graus: o visor do Tor Quintal fica com uns 250 px de largura, a tela do Cidadão com uns 440. Reduzi para isso e aumentei o que sumia. Lê: frequência, nome da rádio, música, botões da tela. **Não lê e pode não ler:** ESTÉREO, GRAVE, AGUDO, LADO A.
**Falta:** montar no carro e fotografar do olho do motorista, de dia e de noite. Aqui só há a peça de frente.
