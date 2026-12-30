# Os dois, parados e andando

**30/12, 02h11: o método mudou.** O que está abaixo fica só como medida. O caminho agora é captura de gente de verdade: `CAPTURA.md` (o que usar e como levar) e `ROTEIRO-12-GESTOS.md` (o que filmar).
`anima-ele.glb` e `anima-ela.glb`: oito clipes cada um, já no corpo certo, com os ossos no nome dos do MetaHuman. **Feito e provado fora da Unreal.** Movimento todo escrito por nós, em conta; sem captura de ninguém.
**Antes de ligar, leia `LEVAR-SEM-ESTICAR.md`:** é o que mantém o braço do tamanho certo.

## Os clipes
| | Ele | Ela |
|---|---|---|
| parado, 10 s em laço, 30 quadros | `bolsos`, `cos`, `bracos_cruzados`, `celular`, `jaqueta`, `parede` | `cos`, `bolso`, `bracos_cruzados`, `celular`, `jaqueta`, `parede` |
| quadril inclina | 5,4 a 6,7° | 6,1 a 7,8° |
| `andar`, 60 quadros | 1,30 m/s, 106 passos por minuto | 1,27 m/s, 116 |
| `corridinha`, 60 quadros | 2,72 m/s, 160 | 2,60 m/s, 167 |

- **O jeito dele:** passo largo, ombro que rola, braço direito mais preso que o esquerdo. **O dela:** passo curto numa linha só, mais quadril, cotovelo mais dobrado. Na corridinha ela cruza mais o braço.
- **Mão em cada parado:** `cos` é polegar no cós (nele, a outra no bolso; nela, na cintura). `celular` dela: uma mão no telefone, a outra ampara o cotovelo. `parede` dele: costas e sola do pé; dela: ombro direito, tornozelo cruzado, braço cruzado.
- **Todos respiram** três vezes em 10 s, balançam no pé de apoio e olham para um lado uma vez. No `celular` o polegar rola a tela; na `jaqueta` ele puxa a gola aos 2,2 s.
- **Sorteie:** 10 a 30 s em cada, 0,4 s de mistura, nunca o mesmo duas vezes. Comece os dois em tempos diferentes.

## Ligar
1. Importe o GLB como malha com esqueleto e clipes. A `figura_de_prova` é só para conferir: não vai para o jogo.
2. Repasse para o MetaHuman pela ficha. Rode `mede-osso.py`. Só siga se passar.
3. `andar` e `corridinha` têm o avanço no osso `root`. Movendo por cápsula, trave a raiz e use as velocidades da tabela: noutra velocidade, mude o ritmo do clipe na mesma proporção, senão o pé escorrega.
4. **IK de pé ligado; IK de mão, só onde a mão toca o próprio corpo:** alvo preso na coxa (bolso), na bacia (cós, cintura), em `spine_04` (braço cruzado, cotovelo) e em `spine_05` (celular, gola).
5. **Parede:** nele fica atrás, encostada nas costas; nela, à direita, a 6 cm da junta do ombro. Ponha a cápsula nessa distância antes de tocar.
6. O olhar em alguém é por cima: some o alvo de olhar no `head` e nos olhos.

## Medido
- **Osso animado contra parado: 0,00%.** Outro programa (Blender) abriu os GLB e deu a mesma posição de osso, diferença de 0,001 mm.
- **Pé parado:** 0,0 mm em onze dos doze; 1,4 mm no pé cruzado dela na parede. **Andando e correndo:** a bola do pé fica imóvel no apoio, 0,0 mm. A pele da sola em volta cede até 2,1 mm por quadro.
- **Emenda do laço parado:** até 0,06°. **Punho:** até 45°, no cós dele na parede.
- **Corpo da figura:** a tabela do `CORPO.md` das 21h45 (ombro ao punho 59 e 53 cm), com erro máximo de 3 mm. **O alvo depois mudou para 60 e 55,5:** regravo quando os corpos do PC fecharem. Braço solto: cotovelo na cintura, punho na virilha, nos dois.

## O que não está bom
- **A roupa das fotos é casca da pele**, só para prova. O bolso é remendo; a jaqueta também. Quando a da Moda chegar, mande: refaço a mão no bolso e na gola de verdade.
- **Gola dela:** a mão está perto da beira, mas o pano não fica preso entre os dedos.
- Um joelho de apoio dele na corridinha dobra 49°, um pouco sentado.
- **Dedo contra dedo** conferi por cápsula, não na pele.
- Não há entrar e sair de cada pose, nem começar, parar e virar andando: por enquanto é mistura.

**Corpo da figura:** malha do MakeHuman (CC0), esculpida nas medidas da tabela. Fotos: `parados-ele.jpg`, `parados-ela.jpg` (frente, lado, costas), `andar-ele.jpg`, `andar-ela.jpg`, `corridinha-ele.jpg`, `corridinha-ela.jpg` (seis quadros de uma volta), `maos-de-perto.jpg`. `fonte/`: `corpo.py` monta o corpo, `poses.py` as poses, `andar.py` o passo, `clipes.py` grava (os caminhos são os da minha bancada).
