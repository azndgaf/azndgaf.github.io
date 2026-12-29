# Folhas de pele: servem em qualquer rosto

Foto: `../fotos/pele-de-perto.jpg` (seis pedaços de 5 cm, sem rosto, luz lisa de frente). Normais em **OpenGL**: marque *Flip Green Channel*. Máscara e rugosidade: desligue sRGB.

| Folha | Tamanho real | Onde |
|---|---|---|
| `poro_aberto_normal` + `_altura_cavidade_rugosidade` | repete a cada 4 cm | rosto todo; força pela máscara de poro (0,12 na testa a 1 no nariz) |
| `espinha_antiga_normal` + `_cor_alfa` | repete a cada 8 cm | mandíbula e têmpora dele, máscara de espinha, força 0,5 |
| `sarda_cor_alfa` | repete a cada 8 cm | ombro, colo, mão; no rosto use a máscara de sarda, que já segue nariz e maçã |
| `cicatriz_sobrancelha_*` | carimbo de 4 x 2 cm | decalque; `_sem_pelo` (branco = tem pelo) apaga os fios da sobrancelha |
| `labio_ressecado_*` | carimbo de 6 x 3 cm | a linha da boca passa no meio; estique até os cantos da boca |
| `frente_ele_multiplica`, `frente_ela_multiplica` | 20,48 x 25,6 cm | **a mais fácil:** multiplique pela cor da pele. Já traz sol, olheira, vasinho, asa do nariz, sarda e lápis |
| `frente_mascaras_1/2/3` | igual | cada coisa num canal: 1 sol, olheira, brilho; 2 poro, espinha, lábio; 3 sarda, **barba falhada**, lápis |

## Como assentar sem mexer no UV
As folhas de frente são projetadas de frente, por **posição antes do osso** (*Pre-Skinned Local Position*), então grudam no rosto quando ele fala. 100 pixels = 1 cm. Marcas fixas na folha (x, y): pupilas (704, 1000) e (1344, 1000), base do nariz 1450, boca 1660, queixo 2100.
Num nó *Custom* (HLSL), com `P` = posição em cm no quadro da cabeça (x = lado, z = altura; confira os eixos no seu esqueleto) e os números medidos no rosto escolhido:
```
// Olho, Nariz, Boca, Queixo = altura z de cada um; Pup = distancia entre as pupilas; Meio = x do meio do rosto
float v = P.z > Nariz ? lerp(1000, 1450, (Olho - P.z) / (Olho - Nariz))
        : P.z > Boca  ? lerp(1450, 1660, (Nariz - P.z) / (Nariz - Boca))
        :               lerp(1660, 2100, (Boca - P.z) / (Boca - Queixo));
return float2((1024 + (P.x - Meio) * 640 / Pup) / 2048, v / 2560);
```
Apague a folha de lado: multiplique a força por `saturate(N.frente * 2 - 0.3)`, com a normal antes do osso.

## Quanto usar: pouco (regra de 29/12, 17h42: primeiro bonito, depois marcado)
Todo material tem um parâmetro **Forca**, com padrão **0,25**: `cor = lerp(pele, pele x folha, Forca)`; no relevo, multiplique XY da normal por Forca. **Uma ou duas marcas por rosto, nunca seis.**

| | sol no nariz | cicatriz pequena | sarda | poro | olheira | lápis | o resto |
|---|---|---|---|---|---|---|---|
| Ele, bonito | 0,25 | 0,6 | 0 | 0,35 | 0 | 0 | 0 |
| Ele, bonito e judiado | 0,45 | 0,7 | 0 | 0,5 | 0,25 | 0 | espinha 0,15 |
| Ela, linda | 0 | 0 | 0,25 | 0,25 | 0 | 0,35 | 0 |
| Ela, linda e cansada | 0,15 | 0 | 0,25 | 0,3 | 0,35 | 0,5 | 0 |
| Gente da cidade | até 0,8 | até 1 | até 0,9 | até 1 | até 0,8 | até 0,8 | até 0,6 |

Se der para apontar qual folha foi usada, volte 30%. **Não testei na Unreal.**
