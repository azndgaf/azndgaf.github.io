# Levar a animação de um corpo para o outro sem esticar o braço
A regra: **o osso guarda o tamanho dele; da animação vem só o giro.** Só a bacia recebe posição. Meta: osso animado e osso parado com menos de 1% de diferença. Menus conferidos na documentação da Epic (5.8); não rodei nada na 5.9.

## 1. O que o PC já provou (29/12, 23h25)
Osso parado e andando deram **o mesmo número, 0%**. O braço de ET dela era grossura no criador, não animação. Esta ficha é para **continuar em 0%** ao trazer estes clipes. `mede-osso.py` confere todos os ossos, dedo incluído. **Acima de 1% em algum:** passos 2 e 3.

## 2. No esqueleto do MetaHuman
Skeleton Tree, *Show Retargeting Options*:
1. Na raiz, botão direito: *Recursively Set Translation Retargeting Skeleton*. Tudo vira *Skeleton*.
2. `pelvis`: *Animation Scaled*. `root`: *Animation*.
3. Osso `ik_*`, se houver: *Animation*.

## 3. No IK Retargeter (fonte: `anima-ele` ou `anima-ela`; destino: o MetaHuman do mesmo)
| Onde | Como fica |
|---|---|
| *FK Chains*, todas | *Translation Mode* = **None**. *Rotation Mode* = *Interpolated*; dedos, *One to One* |
| Nunca | *Stretch Bone Length* (as duas), *Absolute* ou *Globally Scaled* em braço, mão e dedo |
| *Pelvis Motion* | bacia `pelvis` nos dois |
| Raiz | cadeia só do `root`, com *Translation Mode* = *Globally Scaled*, senão o avanço some |
| IK | pés ligados. Mãos: ligadas nos parados, desligadas no andar |

**Cadeias:** coluna `spine_01` a `spine_05`; pescoço `neck_01` a `neck_02`; `head`; `clavicle`; braço `upperarm` a `hand`; perna `thigh` a `ball`; cada dedo do `metacarpal` ao `_03`; polegar `thumb_01` a `_03`. **Deixe fora os `*_twist_*`:** o MetaHuman tem os dele.

## 4. A pose de base decide tudo
*Edit Retarget Pose* no destino, até casar com a fonte, vista de frente, de lado e de cima: ombro, cotovelo, **palma virada para o mesmo lado** e cada dedo com a mesma dobra. Dedo aberto na base sai aberto no jogo: é daí que vem a mão mole. Não mova osso, só gire.

## 5. Prove
1. `mede-osso.py` de novo: PASSA nos dois.
2. Olho, com a mão no bolso: cotovelo na cintura, punho na altura da virilha.
3. Um corpo para o outro (a dele nela): mesma ficha. O tamanho do passo muda com a perna: velocidade nova = velocidade × perna dela ÷ perna dele, que nas nossas figuras é 0,88.

**Braço diferente do meu:** as minhas figuras têm 59 e 53 cm do ombro ao punho; os corpos novos pedem 60 e 55,5. Osso nenhum estica por isso, mas a mão chega fora do lugar: 1 cm nele, 2,5 nela. O IK de mão do `LEIA.md` corrige.
**Mande de volta o `mede-osso.json`** quando os corpos fecharem: com os ossos de verdade eu regravo as poses e as pegas para a mão exata dos dois.
