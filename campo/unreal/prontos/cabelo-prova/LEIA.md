# Cabelo dela, prova fio por fio (Cabeleireiro, 30/12/2026)
**Na foto, ganha do cabelo da Epic em forma, risca, raiz, orelha, onda e ponta. No jogo, não está provado.** Ver `fotos/contra-a-epic.jpg`: a Epic está na Unreal em tempo real, o nosso está no Blender, com outra luz. Até o PC testar, fica vestido o da Epic.

**Fotos** (`fotos/`): `frente`, `lado`, `costas`, `testa-20cm`, `perto-40cm`, `contra-a-luz`. As voltas 1, 2 e 3 têm as mesmas câmeras e a mesma luz. Manequim sem rosto.

## `ela_cabelo_prova.abc` (23 MB)
| nó | fios | pontos | `groom_group_id` | `groom_guide` |
|---|---|---|---|---|
| `guia` | 1.253 | 24 | 0 | 1 |
| `massa` (com 2.900 fios de penugem na testa e na nuca) | 42.400 | 30 | 0 | 0 |
| `solto` (2,9%) | 1.310 | 30 | 1 | 0 |

Total 44.963. Diâmetro médio de 0,062 mm no meio, afinando. Leva `groom_clumpid` (mecha), `groom_root_uv`, `groom_width`, `groom_color` e `groom_id`.
Cm, x lado (+ esquerda dela), y frente, z alto, origem entre os olhos.

## Para o PC
1. Importe com rotação 0 e escala 1, e faça o *Groom Binding* na cabeça dela. Se vier deitado, X = 90.
2. **Tamanho:** a prova foi feita na cabeça de `corpo-dos-dois/ela_corpo.glb`. `corpo_Ela.json` não tem medida de crânio, então comparei com os outros dois:
   - `cranio_Ela.json`: couro 2,5 mm maior em média, pior ponto 12 mm. Deve assentar com o binding.
   - `cranio_DELA_3.json`: couro 8 mm menor em média, pior ponto 17 mm. Use escala 0,925 ou me peça outro sobre ele.
3. A UV da raiz é esférica, porque o corpo não tem UV.
4. Material de partida: melanina 0,885, vermelho 0,42, rugosidade 0,30. Ponta mais clara. Escureça o couro uns 70% debaixo do cabelo.
5. Meça ms e memória. Se pesar, corte a `massa` para 60% e engrosse o fio 1,3 vez.

**Aviso sobre os `.abc` antigos:** abri `cabelo-gente/ela_cabelo_seco` e `cabelo-escolhidos/ombro_seco`; a curva é linear, mas a base ficou marcada como Bézier (padrão da biblioteca). O Blender lê só um terço dos pontos. Não sei se a Unreal faz o mesmo. Neste arquivo está corrigido, em `fonte/grava_groom.cpp`.

## O que ainda me incomoda
- A marca do elástico existe na conta, mas quase não se vê.
- Nas costas o cabelo deita no ombro e abre como capa curta.
- Contra a luz, a borda ainda está um pouco laranja para castanho muito escuro.
- De lado, o alto do lado cheio ainda fica ralo contra o fundo.

## Não provado
Nada foi testado na Unreal: importação, eixo, encaixe, física, ms, memória. Falta o cartão para longe.

## Refazer
Python com `bpy` 5.3, `scipy` e `scikit-image`, dentro de `fonte/`, na ordem dos números: `4_fio.py fios.npz`, `5_foto.py fios.npz pasta frente,lado 90 1080`, `6_exporta.py fios.npz saida.abc` (compile antes `grava_groom.cpp` com Alembic 1.8 e Imath). `previa.py` mostra a forma em segundos. Custo zero; nenhuma foto real guardada.
