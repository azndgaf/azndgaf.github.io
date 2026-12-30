# Rua do Conjunto, porta baixada 1: Bazar Chega Quinta
Loja de tudo, lado S, x -40 da planta. 7 m de frente, dois andares, o de cima avança 42 cm sobre a calçada. **Origem no meio da frente, no nível da porta**; frente para +Z. Normal em **OpenGL**. Tudo **seco**. Fotos do Blender, só com arquivo exportado. **Não abri na Unreal.**

**A história:** "se não tem, chega quinta". A porta diz isso, a lona repete, e do lado há um caderno no barbante com o que o bairro encomendou: o ralo da 14, duas lâmpadas da dona Zulmira, o esmalte da Nair, o prego do pedreiro, de novo.

- **Porta de aço:** duas folhas, lâmina meia-cana de 7,6 cm em malha, cada uma amassada de um jeito. **Sobe 2,55 m** e enrola na caixa; dados em `encaixe.json`, bloco `porta`. Para subir, corte o que passar da verga. A coluna do meio sai junto (`guias`).
- **Letreiro:** `rc_bazar` da Marca, sem mudar nada, num requadro de ferro com parafuso. Um refletor aceso e um queimado.
- **Base Color vezes Vertex Color** nos `M_pf_*`, menos `M_pf_felpa_*` (o vermelho é o quanto está preso).
- `foto.gltf` é só chão de fotografia: **não monte**.
- `vidros.gltf` sem Nanite.

**Falta:** colisão simples, o interior (a porta fica baixada), os fundos, e assentar na cota da rua: a base da Cidade é inclinada e aqui a calçada é plana.

Modelado e pintado por nós; letras OFL; base do concreto CC0, de `exporta/materiais`. Refazer: `campo/obra/palmeiral/rua/`.
