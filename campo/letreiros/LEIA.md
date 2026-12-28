# Letreiros fabricados
Ver: `ver.html` (`?luz=sol|chuva|noite|noite_chuva&cam=5m|50cm|letra|luminoso|dentro|porta|toldo|rua|chao|50m`). Fotos: `fotos/cantina.webp`.

| Arquivo | Faz |
|---|---|
| `js/letreiro.js` | peças: `neon`, `vidroNeon`, `chapaEsmaltada`, `acrilico`, `luminoso`, `letraCaixa`, `cabo`, `poeLuz` |
| `js/mat.js` | `foto(nome, {...})` e `liso({...})`: foto em metros sem UV, chuva, sujeira com causa, luz derramada |
| `js/geo.js` | `Pilha`: junta tudo numa malha por material; caixa com quina quebrada, tubo, torno, letra extrudada |
| `js/cantina.js` | `criaCantina({ noite, dia, nivel, neonGasto })` devolve o grupo pronto |
| `ferramentas/marca.py` | lê **qualquer** SVG do Marca e devolve contorno e tubo em metros |
| `ferramentas/neon.py` | dobra o tubo: volta por trás pintada de preto, cruzamento por cima, pontas para dentro |
| `ferramentas/cantina.py` | refaz `tex/` |

**Espaço:** x à direita de quem olha da rua, y para cima, z para a rua, parede em z = 0, piso em y = 0, metros. É o mesmo da Obra: ponha o grupo com `position` e `rotation.y` da loja `o2:0`.

**Neon:** `material.userData.u`: `uLiga[k]` 0 a 1, `uDoente[k]` 0 a 1, `uGanho`. Na cantina, tubo 0 é o "Z", 1 é "uleika", 2 é o risco amarelo, que pisca quando chove.

**Luz derramada:** `D = grupo.userData.D`: até 26 pontos (`uP` posição, w = 1 se está atrás do vidro; `uC` cor vezes metros de tubo). Quem está atrás do vidro só ilumina o que se vê pelos três vãos de `uPortal`. É aproximação: um objeto no caminho não faz sombra dessa luz.

**Chapa:** `tex/cantina_placa.webp` guarda a luz do tubo na chapa (R e G, em raiz) e o próprio tubo (B), que o esmalte espelha.

**Tinta descascada:** `descasca` (cor da massa) e `vaza` (até 8 vazamentos: x0, y, x1, comprimento) em `foto()`. Só descasca onde há água: subindo do chão ou descendo do vazamento. Aparece a demão antiga, depois a massa, com borda levantada e mancha de umidade em volta.

**Refazer:** `pip install shapely fonttools Hershey-Fonts opencv-python playwright` e `python3 ferramentas/cantina.py`.

## O que é provisório ou falta
- A vitrine tem mureta de tijolo e esquadria de madeira; a ficha da Obra pede vidro do piso a 2,64 m. Falta decidir qual fica.
- "Vinhos" e a taça em tubo, no segundo vidro, são proposta minha: não estão na ficha do Marca.
- Força da luz escolhida no olho, não em cd/m².
- Só existe o nível de perto. Falta o de longe, com um retângulo que acende igual.
- O espelho do chão é da página de prova; no jogo, usar o do dev.
