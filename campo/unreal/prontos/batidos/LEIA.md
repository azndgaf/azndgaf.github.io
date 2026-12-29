# Os outros quatro carros que amassam
`48x`, `chaveco`, `cidadao` e `grisalho`: `<id>-batido.glb`, `<id>-batido.json` (quais peças têm cada forma) e `<id>.jpg` (as nove formas, vistas no Blender). **Não vi na Unreal.**

**Monte igual ao Tor Quintal** (`campo/unreal/exporta/carros/batido/LEIA.md`): mesmos nomes de peça, pivôs e nove formas do `-l0.glb`, tudo em 0, com peso contínuo e as mesmas consequências por peso. Quatro diferenças:
1. **Na mesma ponta, a soma dos pesos vai até 1,0, não 1,2.** Acima disso o forro da roda aparece no canto do para-choque.
2. **UV `dano` (segundo canal):** no arquivo, U é quanto sofreu na ponta e V é quanto sofreu de lado, os dois com **0 = intacto**. Se a lataria toda ficar arranhada, o importador virou o V: use 1 menos V.
3. **São sedãs:** em `tras_forte` a tampa do porta-malas dobra para cima. `tras_forte` afunda 27 cm; `lado_*`, 22 cm.
4. **O pneu segura a lata:** ela para 3 cm antes. Não mexa a roda por causa da forma. Vidro lateral: estoure com `lado_*` acima de 0,35.

Tamanho: 230 a 255 mil triângulos e 17 MB cada (o Tor Quintal batido tem 164 mil). Se pesar, use este só no carro que bateu.

| Teste, nas nove formas | 48x | Grisalho | Cidadão | Chaveco |
|---|---|---|---|---|
| `atravessa.py` (peça de dentro furando a lata) | 0 | 0 | 0 | 32 |
| `confere.py` (lata dentro do pneu) | 0 | 0 | 0 | 0 |

**Os 32 do Chaveco não são furo:** 30 são a faixa preta do para-choque, que já cobre o alto da placa com o carro inteiro e desce 3 cm junto com ele; 2 são o forro visto pela fresta da tampa aberta.
**Consertado no original:** a chapa de dentro da tampa furava a pintura (Cidadão e 48x) e a parede do cofre do 48x entrava no pneu. Os `-l0.glb` de `exporta/carros/` ainda têm esses defeitos.

Refazer: `python3 faz.py 48x` (só numpy). Fotos: `python3 prova.py 48x pasta`.
