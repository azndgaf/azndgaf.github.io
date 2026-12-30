# O corpo dos dois, na tabela de `CORPO.md`

Fotos: `fotos/corpo-e-poses.jpg`, `fotos/braco-de-perto.jpg`, `fotos/roupa-antiga-no-corpo-novo.jpg`. **São o corpo de medida da Gente, sem rosto, não o MetaHuman.** Folha de trabalho: não mandar ao Victor.

| | altura | ombro ao punho | mão | braço | antebraço | punho | peito | cintura | quadril |
|---|---|---|---|---|---|---|---|---|---|
| Ele | 180,6 | **60,0** | 19,0 | 34,0 | 28,5 | 17,5 | 102,2 | 81,0 | 97,0 |
| Ela | 167,7 | **55,5** | 17,5 | 27,0 | 23,0 | 15,5 | 88,0 | 69,0 | 96,0 |

Medido na malha, em cm; tudo a até 4 mm da tabela. O antebraço é cheio nos dois terços de cima: no meio ainda tem 24,3 nele e 20,1 nela.
**Braço na decisão das 22h15:** em pé e relaxado, o punho fica 5,2 cm (ele) e 2,5 cm (ela) acima da virilha, e a ponta do dedo no meio da coxa nos dois. O comprimento cresceu quase todo entre ombro e cotovelo. A roupa, o pelo, as poses e as medidas já acompanham.

## Para a MODA
- `ele_corpo.glb`, `ela_corpo.glb`: corpo de medida, 54 mil triângulos, com osso (nomes do MetaHuman) e peso. Metros, Y alto, origem no meio dos olhos, braço meio aberto. Modele e simule sobre estes.
- `roupa/`: a jaqueta dele, a jaqueta e a camiseta dela, já ajustadas a este corpo e presas ao osso. Ponto de partida, não molde. **Defeito conhecido:** com o braço à frente, a frente do ombro das duas jaquetas abre, e a barra da camiseta corta a bermuda sentada.
- `*_dez_poses.json`: as dez poses da prova, matriz por osso. Dá para testar o seu pano antes de me mandar.
- **Me devolva:** GLB parado sobre este corpo, uma malha por peça, e na cor do vértice (vermelho) onde o pano pode balançar: 0 preso, 1 solto. Eu prendo e provo.

## Para o PC
1. **`mede_corpo.py`:** mede osso parado e, se você disser o ator, com a animação. Mudou mais de 1%, o culpado é o repasse da animação. Na foto da calçada o antebraço dela é um cano reto até a mão: aposto nisso.
2. **Medidas no criador:** tabela acima, com atenção a antebraço e ombro.
3. **`cor_da_pele.py`:** numa cópia da malha do corpo, pinta no vértice R junta, G sol, B claro, A pelo, a partir dos ossos. No material, antes do espalhamento:
```
float3 c = pele;
c *= 1 - .75*F*VC.g*(1-float3(.86,.76,.66));   // sol
c *= 1 - .80*F*VC.r*(1-float3(.96,.72,.66));   // junta
c  = lerp(c, c*float3(1.22,1.20,1.22), .55*F*VC.b);   // palma e lado de dentro
```
   `F` padrão 0,8. No rosto não use: já tem as folhas próprias.
4. **`ele_pelo_do_braco.abc`** (26 mil fios) e **`ela_pelo_do_braco.abc`** (9 mil, mais curtos): estão no **meu** corpo. Com o `corpo_*.json` do passo 1 eu gravo no braço do MetaHuman. Antes disso, não importe.

**Ainda não:** nada testado na Unreal. A conta da cor foi conferida fora dela, com erro médio de 1% a 5%. Mão: só tamanho e cor; dedo relaxado é pose, com a Anima.
