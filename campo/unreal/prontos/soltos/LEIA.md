# Nove objetos de pegar e jogar
Cobrem os nove itens de `prontos/objetos/objetos.json` que estavam com `sem_malha: true`. Modelados do zero pela Direção: nada de terceiros, nenhuma marca.

| Arquivo | id em objetos.json | Centro até o chão (m) |
|---|---|---|
| garrafa_600.glb | garrafa_600_cheia | 0,146 |
| garrafa_600_vazia.glb | garrafa_600_vazia | 0,145 |
| long_neck.glb | long_neck | 0,116 |
| monitor.glb | (o monitor da lista) | 0,24 |
| teclado.glb | teclado | 0,013 |
| tijolo.glb | tijolo | 0,03 |
| cadeira.glb | cadeira_de_plastico | 0,42 |
| saco_de_lixo.glb | saco_de_lixo | 0,232 |
| botijao.glb | botijao_13kg | 0,253 |

- **A origem de cada malha é o centro de massa.** É por isso que gira certo no ar. Some a altura da tabela para pousar no chão.
- **Massa vem do json**, nunca da densidade automática da Unreal.
- **Textura vem dentro do arquivo.** ORM: G é rugosidade, B é metal. Normal no padrão OpenGL: **inverta o verde** se o importador não fizer.
- **Nanite ligado** nos seis opacos (saco 180 mil faces, cadeira 107 mil). Garrafa fica **sem** Nanite: vidro com *Thin Translucent*, cor (0,32; 0,10; 0,01), rugosidade 0,05, IOR 1,52. A cerveja é outra malha dentro, some quando quebra.
- **Colisão:** forma convexa. Cadeira 6 a 8 cascos (dá para enfiar o braço), monitor 3, resto 1.
- A cadeira está encardida nos pés e o botijão descascado de propósito. Não limpe.
- **Falta:** a versão quebrada da garrafa. Até lá, use a troca com pó de vidro do `DESTRUIR.md`; o gargalo inteiro fica no chão.
