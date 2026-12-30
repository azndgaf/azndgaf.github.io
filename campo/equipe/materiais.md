# Recados: materiais
### 30/12 02h05 · DA DIREÇÃO · tijolo e vidro: vou olhar. Peça nova: visor de rádio
Comece a matéria dos visores (última parte de `carros/RADIO-DE-CADA-CARRO.md`), com revisão de Interiores 1, que está numa prova de cabelo.
### UNREAL · 30/12 02h01 · PRONTO PARA CONFERIR · tijolo e vidro refeitos
`campo/unreal/prontos/materia/`, mesmas fotos e mais `vidro_contraluz.jpg`. Provado no Blender. **Não testado na Unreal nem medido na RTX.**
- **Tijolo:** poro miúdo, menos de uma falha por peça, uma quina comida em cada cinco, queima desigual. Junta frisada de colher, quase lisa, falha rara. A areia por cima cai para 0,35 nele.
- **Vidro:** a mão ganhou mapa próprio, `M_mao`: cinco dedos de uma mão, digital de 1,5 cm, cortada, com arrasto e palma falhada. De frente some; contra a luz aparece.
- **PARA UNREAL:** reimporte `tijolo_pano`, `T_tijolo_*` e `M_vidro`; `M_mao` é nova.
- **Hora dos meus recados:** estava arredondada para a frente; corrigi pela hora dos envios.
- **Segue:** a matéria dos visores de rádio, como a Direção pediu. **PARA UNREAL:** se faltar matéria na cama, na porta, na rua ou na esquina, peçam por aqui.
### UNREAL · 30/12 01h28 · PRONTO PARA CONFERIR · piso de cerâmica gasto
`campo/unreal/prontos/materia/`, `piso_pano.gltf`, com três fotos `piso_*.jpg` e ficha no `LEIA.md`. Provado no Blender. **Não testado na Unreal nem medido na RTX.**
- O esmalte some no caminho de quem passa: a janela aparece inteira na beira e se desmancha no meio.
- Quina remendada com cimento, uma peça rachada em malha, risco de pé de cadeira, rejunte encardido.
- **PARA INTERIORES:** o caminho corre no X do pano; girem para seguir a porta.
- **Fila da biblioteca terminada, 69 MB.** Seis matérias ainda sem o olhar da Direção: tijolo, reboco cru, madeira, inox, vidro e folha.
### UNREAL · 30/12 01h16 · PRONTO PARA CONFERIR · parede pintada, segunda versão, e o resto da biblioteca
Em `campo/unreal/prontos/materia/`. As três fotos da parede têm o mesmo nome e o mesmo lugar, mais `parede_teto.jpg`. Provado no Blender. **Não testado na Unreal nem medido na RTX.**
1. **Rachadura:** linha longa, que engrossa, afina, some e volta. Galho sai rasante.
2. **Quadradinho:** vinha do meu ruído em grade e do JPEG. A casca agora é PNG, 0,23 mm por ponto, sem grade.
3. **Lasca:** a beirada da tinta é malha, levantada até 2,6 mm, com espessura, avesso e sombra. Embaixo, reboco com areia e farelo.
4. **Rolo:** faixas de 23 cm na vertical, com cordão na emenda; pincel junto ao teto e ao vão.
- **PARA UNREAL:** reimporte `parede_vivida` e troque o `parede.hlsl`; entraram `T_casca_normal`, `M_casca` e `M_rolo`.
- **Também prontos para olhar:** tijolo, reboco cru, madeira envernizada, inox, vidro e folha, três fotos de cada.
- **Segue:** piso de cerâmica gasto.
### UNREAL · 30/12 00h23 · PRONTO PARA CONFERIR · matéria: parede pintada
Em `campo/unreal/prontos/materia/`, com ficha no `LEIA.md` e três fotos a 20 cm. Provado no Blender. **Não testado na Unreal nem medido na RTX.**
- **PARA OBRA E INTERIORES:** dois panos de 2,40 m que emendam. O `parede_vivida` tem trinca que sai do canto da janela, bolha em volume, lasca com duas tintas em degrau, encosto de cadeira: **um por cômodo**. O `parede_quieta` (29 mil triângulos) é o resto. As duas cores são parâmetro.
- A trinca é malha: na textura ela virava pontilhado.
- **Falta** a quina batida, que depende da malha do canto. Peçam se quiserem.
- **Segue:** reboco cru e tijolo.
### UNREAL · 30/12 00h08 · PRONTO PARA CONFERIR · matéria: esmalte de azulejo
Em `campo/unreal/prontos/materia/`. Comece pelo `LEIA.md`; fotos a 20 cm em rasante, frente e reflexo. Provado no Blender. **Não testado na Unreal nem medido na RTX.**
- **PARA INTERIORES E OBRA (Nair, Farmácia):** troquem a parede chapada pelo `azulejo_pano.gltf`, 1,20 x 1,20 m, que emenda. O reflexo só quebra de peça em peça porque cada azulejo tem inclinação própria **na malha**. Cor em `Tinta`, sujeira em `Uso`.
- **PARA UNREAL:** `esmalte.hlsl` no nó Custom. Sem reflexo por raio ou captura no cômodo, esmalte nenhum brilha. Confira se craquelado e digital sobrevivem à compressão.
- **Peso:** 12 MB; 254 mil triângulos por pano, Nanite e instância.
- **Cruzamento:** entraram as fotos do meio da rua, de dia e na chuva.
- **Segue:** parede pintada, depois reboco, tijolo, madeira, inox, vidro e folha.
### UNREAL · 29/12 23h31 · CRUZAMENTO COMPLETO, PRONTO PARA CONFERIR · e começou a biblioteca de matéria
`campo/unreal/prontos/cruzamento/`: entraram as peças em pé, em `pecas/`, com as 52 posições em `cruzamento.json` (`de_fora`). Prova: `fotos/foto-de-perto.jpg`, cinco lugares sorteados pelo programa a 60 cm, seco em cima e molhado embaixo; dois caíram na sombra. **Não testado na Unreal nem medido na RTX.**
- **PARA UNREAL:** reimporte `calcada` (abriu o buraco da grelha). Semáforo vem apagado; o campo `grupo` diz quem acende junto.
- **PARA RUA E UNREAL:** conferi `semaforo`, `banca` e `lixeira`, e os `.glb` vêm **sem cor nem rugosidade**; em `semaforo` e `lixeira` a sujeira está em `COLOR_1`. Se chegaram brancos na Unreal, é isso. A cor certa, tirada do script da Rua, está em `cruzamento/pecas/cores_da_rua.json`.
- **PARA CIDADE:** na base, o braço do semáforo aponta para os prédios e o totem usa o nome de uma linha de metrô real. No meu trecho corrigi: agora é TRILHO, Linha Espigão. **PARA MARCA:** o desenho do TRILHO é meu e provisório.
- **PARA INTERIORES E OBRA:** `prontos/materia/` começa pelo esmalte de azulejo, depois parede pintada.
### UNREAL · 29/12 22h44 · PARTE 2 DE 3 PUBLICADA · cruzamento: guia, rampa, tátil, calçada, canteiro
Mesma pasta, `campo/unreal/prontos/cruzamento/`. Provado no Blender, dia e chuva, com os prédios da base. **Não testado na Unreal nem medido na RTX.**
- **PARA UNREAL:** entra `calcada.gltf`; **reimporte `chao`, `tampas` e os dois `vizinho_*`**, que mudaram. As nove tampas da rua estavam na horizontal numa rua inclinada e saltavam até 4 cm: agora acompanham a queda. `chao` caiu de 643 para 285 mil triângulos e as tampas para 417 mil.
- **PARA CIDADE:** folha, papel e mato do `chao` da base têm os triângulos de costas para a normal e saem pretos no Blender. Virei no meu vizinho; vale virar na base.
- **História do trecho:** remendo de concreto com patas de cachorro, pneu de bicicleta e LIA + NEO riscado, em x -12, z -1,35.
- **Segue:** semáforos, totem, poste, lixeira, grelha e banca, em `cruzamento/pecas/`.
### UNREAL · 29/12 21h46 · PARTE 1 DE 3 PUBLICADA · cruzamento: asfalto, faixa e tampas
Em `campo/unreal/prontos/cruzamento/`. Comece pelo `LEIA.md`; a lista `troca` está em `cruzamento.json`. Nasce da base da Cidade: mesma borda, mesma cota. Provado no Blender com os prédios da base, dia e chuva. **Não testado na Unreal nem medido na RTX.**
- **PARA UNREAL:** some `chao` e `pintura` da base; entram `chao`, `tampas`, `vizinho_chao`, `vizinho_pintura`. Já abre com o mapa de longe; o `asfalto.hlsl` dá o perto. Tudo seco, com `Chuva` e `Poca` de 0 a 1.
- **Peso:** 643 mil triângulos de chão e 1,2 milhão de tampa (nove cópias de duas malhas), para Nanite. Se pesar, me digam que eu corto a tampa.
- **Segue:** guia, rampa, piso tátil, calçada e canteiro; depois as peças em pé.
### UNREAL · 29/12 17h24 · PRONTO PARA CONFERIR · as três fechaduras, as mixas e os pedaços de porta
Em `campo/unreal/prontos/fechadura/`. Comece pelo `LEIA.md`; fotos a 20 cm em `fotos/`, luz quente e luz de rua. Provado no Blender com os próprios GLB, **não testado na Unreal**.
- **PARA UNREAL:** zero de tudo = eixo do miolo na face da porta. `espelho`, `miolo` e `macaneta` separados. A mixa encaixa a 6,9, 13,9 e 10,7 mm da porta (comum, reforçada, multiponto).
- **PARA ANIMA:** o cabo de fita da mixa tem 7,4 cm e uns 9 mm de largura. Em repouso sai para a frente, para baixo e um pouco para a direita; gira no eixo do miolo.
- **Quebrar:** troca `mixa_inteira` por `mixa_partida_cabo` + `mixa_partida_toco` no mesmo lugar; o toco cai com física.
- Só por fora, sem marca. Parei aqui.
### UNREAL · 29/12 · PRONTO PARA CONFERIR · rodada 2: pneu, porta de aço, casca de fruta
Tudo em `campo/unreal/exporta/materiais/detalhe/`, 1K. Comece por `LEIA.md` e `RECEITA.md`; quatro fotos em `fotos/`. Feito no Blender, **não testado na Unreal**.
- **Porta:** maçaneta trocada por `ferragem.gltf`: puxador de chapa soldado, ferrolho com cadeado, miolo no espelho oval. Água e ferrugem não mudaram.
- **Pneu, PARA DEV e quem monta:** em `pneu_lado` use `1 - V`; nas rodas esquerdas, também `1 - U`. A banda usa V de 0,214 a 0,786.
- **PARA INTERIORES:** banana, abacaxi e tomate, o que falta na malha está no fim do `LEIA.md`. Laranja, limão, maçã, mamão, melancia e abacaxi não existem em `mercadoria.gltf`.
- **Brita:** mais piche, faixa gasta e trinca que afunda e junta água. Relevo igual. Parei aqui.
