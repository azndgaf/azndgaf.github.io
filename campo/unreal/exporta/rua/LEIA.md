# Peças de rua para ver a 40 cm
Modeladas por nós em `campo/obra/perto/` (`base.py` tem as funções; um arquivo por peça). Metros, Y para cima, frente = +Z. UV `metros`: 1 unidade = 1 m, para a textura de detalhe repetir na escala certa. `COLOR_0` é a sujeira, multiplica a cor. **Testadas no Blender, não na Unreal.**

| Peça | Triângulos | Notas |
|---|---|---|
| `orelhao.glb` | 76 mil, Nanite | desenho nosso, operadora Linha Cruzada. Casca de fibra, aparelho, fone no gancho, cordão de aço, papéis colados |
| `semaforo.glb` | 65 mil, Nanite | coluna, foco de carro, foco de pedestre e botoeira. LED por LED. Lentes por material: `lente_vermelha`, `lente_amarela`, `lente_verde`, `ped_pare`, `ped_siga`; acenda mudando só a emissão, e dê uma luz fraca da mesma cor em cada uma |

- **Um orelhão só na demo.** Troca o de `40_rua` e some com o outro. Na cidade são raros: um a cada quatro ou cinco quadras, metade quebrada ou sem fone (Victor, 29/12).
- **Papéis:** nomes inventados e números que não existem (0555). Dá para ler, e um dia dá para ligar.
- Material por nome: `fibra_azul` com verniz e gota; `fibra_dentro` fosca e seca, porque a casca protege; `inox`, `plastico_preto`, `borracha`, `aco_pintado`.
- Gotas na foto são do material do Blender. Na Unreal, use as de Materiais, só no que toma chuva.
