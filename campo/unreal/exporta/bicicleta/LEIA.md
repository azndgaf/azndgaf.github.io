# Magrela, a bicicleta de cidade
`magrela.glb`, metros, 71 mil triângulos, modelada por nós em `campo/carros/bicicleta/magrela.py`. Frente = +X, cima = +Y. **Testada no Blender, não na Unreal.** Fotos: `magrela.jpg`, `magrela-de-perto.jpg`.

| Objeto | Mexe como |
|---|---|
| `quadro` | parado: quadro, selim, bagageiro, para-lama de trás, descanso, garrafa |
| `garfo` | vira com o guidão. Eixo inclinado: de (0,480; 0,735) a (0,445; 0,845) em X e Y |
| `roda_f` (filha do garfo), `roda_t` | giram no próprio eixo Z. Raio de 0,337 m |
| `pedivela` | gira no eixo Z. Uma volta dela dá 2,44 voltas da roda |
| `corrente` | parada; parece andar se a cor correr. Elo por elo |
| `corrente_tranca` | cadeado azul. **Escondida: dá para levar. Visível: não dá.** |

- **Cor:** `COLOR_0` é a sujeira de uso; multiplique pela Base Color. Troque só o material `pintura` para variar: laranja, verde-garrafa, preto, azul, vinho.
- **Peso 15 kg.** Colisão: caixa fina no quadro, cilindro em cada roda. Cai de lado se empurrada.
- **Regra:** nos 6 pontos da rua, metade com corrente e metade sem, sorteio fixo por bicicleta. F leva a que está solta; o dono sai da loja mais perto e grita.
- Nanite: ligue. Longe, a partir de 25 m, metade dos raios some sem ninguém notar.
