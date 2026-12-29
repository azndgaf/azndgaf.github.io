# Peças de rua para ver a 40 cm
Modeladas por nós em `campo/obra/perto/` (`base.py` tem as funções; um arquivo por peça). Metros, Y para cima, frente = +Z. UV `metros`: 1 unidade = 1 m, para a textura de detalhe repetir na escala certa. `COLOR_0` é a sujeira, multiplica a cor. **Testadas no Blender, não na Unreal.**

| Peça | Triângulos | Notas |
|---|---|---|
| `orelhao.glb` | 76 mil, Nanite | desenho nosso, operadora Linha Cruzada. Casca de fibra, aparelho, fone no gancho, cordão de aço, papéis colados |
| `semaforo.glb` | 65 mil, Nanite | coluna, foco de carro, foco de pedestre e botoeira. LED por LED. Lentes por material: `lente_vermelha`, `lente_amarela`, `lente_verde`, `ped_pare`, `ped_siga`; acenda mudando só a emissão, e dê uma luz fraca da mesma cor em cada uma |
| `poste.glb` | 325 mil, Nanite | concreto de 9,2 m com luminária. Emenda de forma, furinho de ar, lascas com ferro à mostra, sete cartazes em camadas, fita de aço, conduíte. A ferrugem escorrida está em `COLOR_0` |
| `lixeira.glb` | 240 mil, Nanite | corpo de plástico com boca aberta e lixo dentro, cano galvanizado, bitucas e lata no chão em volta |
| `banca.glb` | 187 mil, 6 MB; Nanite em tudo menos `plastico_vitrine` | banca fechada de noite, 2,6 x 1,7 x 2,5 m, frente +Z. Porta direita emperrada torta com luz fria na fresta, cadeado, vitrine de revista na lateral atrás do plástico remendado, adesivo, tinta descascada, maço de jornal amarrado na porta |
| `poste-alto.glb` | 183 mil, 5,3 MB, Nanite | o alto do poste: cruzeta de madeira, chave fusível, transformador, rede baixa na roldana, sobra de fio enrolada, caixa de emenda, conector, fita isolante velha, fio cortado e pipa enroscada. Mesma origem do `poste.glb`: ponha os dois no mesmo ponto |
| `fio-vao.glb` | 65 mil, 1,7 MB, sem Nanite | os 26 fios de um poste ao outro, **35 m**, com a barriga certa, mais cinco finos enrolados |
| `arvore.glb` | 314 mil de tronco, galho e canteiro, 12 MB no total, mais 3 ramos de 21 mil repetidos 883 vezes | inspirada na sibipiruna. Folha composta de verdade, casca com fissura, raiz, guia quebrada e calçada levantada. 6,3 m de altura |

- **Um orelhão só na demo.** Troca o de `40_rua` e some com o outro. Na cidade são raros: um a cada quatro ou cinco quadras, metade quebrada ou sem fone (Victor, 29/12).
- **Papéis:** nomes inventados e números que não existem (0555). Dá para ler, e um dia dá para ligar.
- Material por nome: `fibra_azul` com verniz e gota; `fibra_dentro` fosca e seca, porque a casca protege; `inox`, `plastico_preto`, `borracha`, `aco_pintado`.
- Gotas na foto são do material do Blender. Na Unreal, use as de Materiais, só no que toma chuva.
- **Poste:** o grão de areia do concreto da foto é do material do Blender e não vai no GLB. Na Unreal, use o concreto de `materiais/detalhe` ou um ruído fino de 2 mm na cor e no relevo; sem isso ele parece massa de modelar. A luz da rua continua sendo a sua (4000 K), na altura de 9 m; `led_poste` é só a parte que brilha. Os cartazes são iguais em todos: **um poste destes por quadra**, girado, e os outros sem cartaz (tire `papel_*`, `papel_fibra` e `tinta_preta`).
- **Banca:** `revista`, `jornal` e `adesivo` têm textura (vem no GLB) e usam a **segunda UV** (`TEXCOORD_1`); a primeira continua em metros. `plastico_vitrine` é translúcido, 6% de cor, rugosidade 0,10: malha à parte, sem Nanite. `luz_fresta` só brilha; ponha **uma luz retangular fria** (7500 K, 1,1 m x 6 cm) por dentro da porta direita, a 26 cm do chão, virada para a rua, que faz o risco no chão. Pixo: decalque com `T_pixo_tinta`, posições em `banca-pixo.json` (canto de baixo à esquerda, metros, plano da frente). O maço de jornal pede chão reto. Os nomes das oito revistas são meus e provisórios; os jornais são do Marca.
- **Leve:** se pesar no disco, o poste é o primeiro a emagrecer. O que não pode sumir é a beira rasgada do papel e a lasca.
- **Lixeira:** uma só na demo. As bitucas e a lata do chão são da mesma peça e pedem chão reto; em calçada inclinada, separe.
- **Árvore:** os ramos são **instância**: importe os 3 e espalhe pelos nós do GLB, nunca 883 malhas soltas. Folha de dois lados com luz atravessando (`folha`), 3 cm de balanço no vento. `COLOR_0` traz a fenda escura, o líquen e o musgo. Raio da copa: 2,4 m. **É a peça mais cara da rua:** ponha uma, meça, e só então repita, girando. Se custar mais de 3 ms à noite, corte metade dos ramos do alto antes de mexer nos de baixo.

- **Árvore, 29/12:** os três galhos agora nascem do tronco num volume só, com casca contínua e colarinho; a foto é `arvore-forquilha.jpg`. **Troque o GLB inteiro**: os ramos e suas posições não mudaram.

- **Fiação:** `poste-alto` tem a mesma frente do poste (+Z, rua); os fios correm no X. `fio-vao` começa no poste e vai até x = +35, onde está o próximo; repita um por vão. **Os postes têm de ficar a 35 m, na mesma altura.** Para outro vão, estique só no X: de 30 a 38 m continua bom. Em ladeira, incline o vão (cisalhe em Y), não gire.
- Barriga no meio do vão: 36 a 40 cm na rede de cima, 46 a 56 cm na baixa, 38 a 115 cm na telefonia. São medidas de olho, não de norma. O fio mais baixo passa a uns 4 m do chão: confira com o caminhão.
- **Transformador é raro:** um a cada três ou quatro postes. Nos outros use o mesmo GLB girado 180 graus só se a rua pedir; não fiz versão sem ele. Um poste destes perto da câmera na demo já basta.
- Fio fino pisca de longe: se piscar na Unreal, engrosse pela distância no material (até 1 pixel). Balanço de vento: 2 cm no meio do vão, zero nas pontas. `fio_preto` molhado: rugosidade 0,25.
- A cinta de aço corta o conduíte do `poste.glb` a 4,4 m; quase não se vê do chão.

## Pixo que pega na parede (Victor, 29/12: "parece que tá flutuando")
**Por que flutuava:** era uma placa 2 cm na frente da parede, reta sobre lâmina ondulada, com brilho borrado em volta da letra. **Agora é tinta.**
- **Tire o material `M_recorte_1`** (152 placas de pixo na `40_rua` e na `41_rua`) e ponha **decalque de projeção (DBuffer)** no lugar, com as posições de `pixo.json` (centro, normal, direita, largura, altura, célula do atlas 4 x 8). Profundidade de 12 cm; apague onde a parede vira mais de 60 graus.
- **`T_pixo_tinta.png`**, 4096, dado linear: **R** tinta cheia, **G** névoa e pingo do spray, **B** espessura da borda e do escorrido. Os nomes são inventados.
- **O decalque muda cor, rugosidade e metal, e NÃO muda a normal da parede.** É isso que faz a lâmina da porta aparecer por baixo da tinta. O canal B só soma um relevo de 0,3 mm.
- **Tinta:** preto 0,012, rugosidade 0,50, metal 0. Na dobra funda da lâmina pega 40%; na barriga, risco fino horizontal de abrir e fechar. Ferrugem nova passa **por cima** da tinta. Molha junto com a parede.
- Alvo: `campo/obra/pixo/prova.jpg`.
