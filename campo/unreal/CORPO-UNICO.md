# Um corpo só: onde todas as peças se encontram
Pedido do Victor, 30/12, 19h49: "precisa ver um jeito de ir juntando os trabalhos: mão com corpo, com cabeça, com braço".
**Regra:** nada mais é entregue como peça solta. Todo trabalho de gente termina **dentro do mesmo boneco**, e só conta como pronto quando aparece nele.

## O boneco mestre
**ELE 2, o MetaHuman, no projeto da Unreal do PC.** É o melhor rosto que temos. O que der certo nele passa para o ELE 3, para as ELAs, para o casal e para todo NPC.
**Quem monta é um só: o Claude do PC.** Os outros entregam para ele. Ninguém cria outro corpo.

## O que precisa ser igual para encaixar
| O quê | A regra |
|---|---|
| Esqueleto | o do MetaHuman. Movimento, soco, queda e roupa usam os ossos dele |
| Tamanho | cm, altura de verdade da pessoa. Nada de esticar peça |
| Mapa da pele | o UV do MetaHuman: um do rosto, um do corpo. Quem desenhou em outra malha **assa** no dele |
| Cor da pele | a tabela `prontos/pele-viva/` e **um número só por pessoa**, `Melanina`. Rosto, pescoço, braço e mão leem o mesmo número. É isso que acaba com o peito laranja |
| Base de cada parte | `prontos/pele-viva/regioes.json` |
| Pelo | uma cor só por pessoa, em número; barba e sobrancelha saem dela |
| Ferida | máscara por posição na pele, antes do osso mexer (`FERIDAS.md`), por cima da pele, nunca adesivo |

## As peças: de quem são, onde estão, se já entraram no mestre
| Peça | Dono | Onde | No mestre? |
|---|---|---|---|
| Rosto | PC | projeto da Unreal | **sim** |
| Pele da mão e do antebraço | Designer de interiores | `fatia1/pele_viva.py` | entrou, falta a prova de emenda: `fotos/mao-ele2-ele3.jpg` |
| Pele do rosto e pescoço | Designer de interiores | `fatia1/pele_viva.py` | entrou, falta a prova de emenda: `fotos/ele2-pele-viva.jpg` |
| Peito, costas, pernas | Designer de interiores | depois do rosto | não |
| Cabelo e barba | Cabeleireiro e PC | `prontos/cabelo-*` | em parte |
| Roupa | alfaiate e Estilista, PC veste | camiseta | ajustando: ombro no osso e gola prontos no ELE 2 e no ELE 3 (`fotos/camiseta-ombro-depois.jpg`); falta sombra granulada e prova andando |
| Andar, parar, gesto | Movimento | `movimento/` | não |
| **Pele que apanha, osso embaixo e dano por dentro** | PC, com a regra da Direção | `PELE-QUE-APANHA.md` | começou pelo rosto |
| Peso, queda, atropelamento | Direção e Física | `gelatina/src/boneco.js`, `contato.js` | não |
| Soco, corte, onde sangra | Direção | `gelatina/src/soco.js`, `laminas.js`, `rosto.js` | não |
| Quem ele é: sinais, medida, roupa, peso que muda | Direção | `gente-viva/src/` | não |

## A ordem de juntar. Uma costura por vez, com foto antes e depois
1. **Cabeça com pescoço e peito.** Mesmo número de melanina. A divisa some.
2. **Braço com mão.** Pele viva assada no corpo dele, unha e veia no lugar.
3. **Mão com braço, braço com manga.** A roupa ajustada ao corpo **dele**.
4. **Corpo inteiro parado,** respirando: é a primeira foto que o Victor julga de corpo inteiro.
5. **Andando.** Pele, pano e cabelo mexendo juntos.
6. **Levando pancada:** peso, soco, sangue e corte nele.
7. **Trocar o número:** outra altura, peso, tom e roupa no mesmo boneco. Aí nasce o NPC.
Só passa para a próxima quando a de antes não mostra emenda.

## Prova de emenda, em toda costura
Foto a 30 cm e a 2 m, de dia, de noite e contra o sol; junta dobrada ao máximo (pescoço virado, punho torcido, cotovelo fechado); nos seis tons. **Se dá para apontar onde uma peça acaba e a outra começa, não passou.**

## Entrega para o PC
Pasta em `prontos/` com os mapas, números, meia página de como pôr e foto de como tem que ficar. O PC marca **sim** na tabela acima quando entrar, com a foto.
