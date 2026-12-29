# Equipe da Unreal: quem faz o quê na esquina

O Victor quer ficar chocado com **uma esquina** (Augusta com Paulista) na Unreal 5.9: mais bonita que jogo de PS5. A rua já roda no PC dele, 87 fps. Quem monta lá é o **Claude da Unreal**; ele segue `ORDENS.md`. **Nós fazemos as peças e a Direção manda montar.**

## Regras de todos
- **Você não abre a Unreal.** Entrega arquivo em `campo/unreal/exporta/<sua pasta>/`, com um `LEIA.md` de até 40 linhas dizendo como montar.
- **Formato:** `.gltf` com `.bin` e imagens do lado, sem compressão, metros, Y para cima. O que fica na rua usa a **origem (570, 0, 20)** do jogo, a mesma de `exporta/obra`. Textura JPG ou PNG até 2K (4K só em rosto e chão), com cor, normal (**OpenGL, diga no LEIA**) e oclusão/rugosidade/metal no padrão do glTF. Até 60 MB por pasta.
- **Prove antes de entregar:** renderize o que exportou (Blender, `bpy`) e olhe com olho ruim. Entrega é a foto mais o arquivo.
- **Limite de uso curto até 04/01.** Uma entrega cada um, sem reler o projeto, uma rodada de fotos, e pare. Aproveite o que já existe; **não refaça.**
- Só arquivo livre (CC0, CC BY, MIT, OFL), marcas nossas, nada de rosto real. Só o ramo `campo`; ninguém envia para a `main`.
- Recado curto no seu mural, `campo/equipe/`, começando com **UNREAL**.

## INTERIORES: a primeira loja de entrar
Você já tem a **Quitanda** (`o2:2`), a **Trapo** (`o1:3`) e a **Flor da Augusta** (`o1:2`) prontas no jogo. Exporte **a que ficar mais bonita das três**, em `exporta/loja/`:
1. Cômodo completo, na posição certa do vão, com vitrine, prateleira, balcão, luminária e mercadoria. Até 300 mil triângulos.
2. **Porta, gaveta e produto que se pega são objetos separados**, com o pivô no lugar certo; mercadoria repetida vira uma malha só mais uma lista de posições.
3. `loja.json`: pivô, eixo e curso de cada porta e gaveta; lâmpadas (posição, cor, força); caixas de colisão; posição do atendente e do caixa; preços.
4. A parede da frente com o vão aberto, e o nome dos objetos de `40_predios_*` que o montador esconde no lugar.
**Pronto quando:** a foto de dentro, com a rua aparecendo na vitrine, parece foto de loja.

## GENTE: os dois protagonistas
O caminho é o **MetaHuman**, que vem na Unreal, é de graça no nosso caso e já traz pele, olho, cabelo e expressão de cinema. **O rosto continua sendo o nosso:** a ferramenta *Mesh to MetaHuman* veste a cabeça que você esculpiu.
Entregue em `exporta/gente/`:
1. `ela_cabeca` e `ele_cabeca`: cabeça e pescoço em pose neutra, boca fechada, olhos abertos, **olho como malha separada**, sem cabelo, cílio nem roupa, pele em 4K já com a cor final. Malha fechada, sem fio solto. A versão com os sete pontos corrigidos.
2. `ficha.md`: altura, corpo, tom de pele, cor de olho, corte e cor do cabelo, barba, idade aparente e roupa de cada um, com as medidas que você já tem, para o montador escolher igual no MetaHuman.
3. Três fotos por rosto (frente, três quartos, perfil), luz neutra, para comparar.
**Pronto quando:** dá para reconhecer cada um só pela cabeça cinza, sem cabelo.

## MATERIAIS: o chão e a parede que enganam o olho
Entregue em `exporta/materiais/`, repetíveis e na escala real (diga quantos metros cada um cobre):
1. **Asfalto velho de São Paulo**, 4K: cor, normal, rugosidade e altura. Mais dois remendos e uma trinca com piche.
2. **Calçada:** o piso do mapa de São Paulo em preto e branco e o cimento gasto, 4K, com altura.
3. **Parede,** 2K: reboco pintado, pastilha, granito polido e concreto. **Claros e neutros**, porque a cor vem do Vertex Color.
4. **Sujeira, em máscara cinza:** escorrido embaixo de janela, encardido de rodapé, mancha de óleo e poça.
5. `RECEITA.md`: como misturar isso num material da Unreal, com variação grande para não repetir, e a versão molhada (quanto escurece, quanto a rugosidade cai, onde a água junta). Valores em número, não em adjetivo.
**Pronto quando:** 30 m de rua renderizados, no seco e no molhado, não mostram repetição.

## DIREÇÃO
Carros: o Tor Quintal dirigível, mais quatro estacionados. Depois junto as três entregas, confiro foto por foto e escrevo a ordem de montagem.

## Os outros, por enquanto parados
Luz, Som, Física, Animação e os demais entram quando a peça deles tiver onde encaixar: chuva com som, trânsito, gente andando. **Não comecem sem recado.**
