# Pele do rosto, pescoço e peito, em folhas projetadas
Uma pasta por pessoa: `ele2/`, `ele3/`. **Provado só no molde** (cabeça neutra CC0), com estas mesmas folhas. No MetaHuman: **não provado**.

## O que há em cada pasta
Três vistas: `frente`, `esq` (o lado esquerdo **dele**), `dir`. **Os dois lados são diferentes de propósito: não espelhe.**
| Arquivo | R | G | B |
|---|---|---|---|
| `T_*_mse` | melanina | sangue | veia, olheira e sombra da barba |
| `T_*_opp` | óleo | poro | quanto pelo nasce ali (barba e raspado) |
| `T_*_ccl` | fundo do sulco | lábio | ponto de cada raiz de pelo |
| `T_*_n` | normal DirectX, a da frente em 4096 x 8192 | | |
Tudo **sem sRGB**. A cor nasce de `mapas/T_pele_lut.png`, como na mão: leia o `LEIA.md` ao lado.

## Onde a folha cai no rosto
Meça nele, na pose de referência, em cm: `Olho`, `Nariz` (base), `Boca`, `Queixo` (alturas), `Pup` (distância entre as pupilas), `Meio`, `PontaNariz` e `Orelha` (profundidade). Posição **antes do osso** (*Pre-Skinned Local Position*), senão a pele escorrega quando ele fala.
```hlsl
float E = 640/Pup;
float v = 200 + (P.z>Nariz ? lerp(1000,1450,(Olho-P.z)/(Olho-Nariz)) : P.z>Boca ? lerp(1450,1660,(Nariz-P.z)/(Nariz-Boca))
        : P.z>Queixo ? lerp(1660,2100,(Boca-P.z)/(Boca-Queixo)) : 2100+(Queixo-P.z)*E);
float2 uvFrente = float2(1024+(P.x-Meio)*E, v)/float2(2048,4096);        // x cresce para a esquerda dele
float2 uvLado   = float2(200+(P.f-PontaNariz)*930/(Orelha-PontaNariz), v)/float2(2048,4096);   // P.f = profundidade
float wFrente = smoothstep(.12,.62, dot(Npre,FrenteDoRosto));            // o resto é lado; esq ou dir pelo sinal de P.x-Meio
```
**Já medido:** `ele2/pontos.json` e `ele3/pontos.json`. É a régua de `prontos/gente/pele`, 200 px mais baixa e mais comprida: vai do alto da cabeça até a regata. **Rosto e corpo usam as mesmas folhas e o mesmo material:** é isso que acaba com a divisa no pescoço. Na malha do corpo, use os mesmos números medidos na cabeça.

## O jeito mais rápido: assar no UV dele
1. Exporte da Unreal a cabeça (e depois o corpo) em OBJ, na pose de referência.
2. `python fonte/assa_no_metahuman.py cabeca.obj ele2 ele2/pontos.json saida 4096`. Leva segundos.
3. Saem `saida_cor`, `_normal`, `_orm` e `_pelo`, já no UV dele. Corpo e mão: mesmo comando, mesmos pontos, **mesma melanina** (`ficha.json`).
Testado aqui em OBJ do molde. Se o eixo do seu OBJ for outro (y para cima, por exemplo), mude `lado`, `cima` e `frente` no `pontos.json`.

## Material
O mesmo *Custom* da mão, com três trocas: `vul.r` vira `mse.b`; some meia-lua e unha; no fim, a raiz do pelo:
```hlsl
c *= 1 - ccl.b*float3(.46,.44,.38);
```
Roughness `.63-.25*opp.r`; o resto igual. **Forca 1:** estas folhas **substituem** a cor do MetaHuman, não multiplicam. A normal **soma** à dele com força 0,7, para não perder a forma.

## Olho
- **O branco nunca é branco:** cor base linear (0,56; 0,47; 0,41), mais rosa no canto de dentro (0,55; 0,30; 0,26) e mais escuro embaixo da pálpebra de cima: multiplique por 0,55 numa faixa de 2 mm que esfuma em 3.
- **Linha d'água:** faixa de 0,7 mm, cor (0,50; 0,24; 0,20), roughness 0,08.
- **Vasinho:** `olho/T_olho_branco.png`, força 0,5. Mais no canto; quase nada junto da íris.


## As voltas
**1 (molde).** Vermelho da bochecha parecia alergia; risco do lábio a lápis; colar do pescoço num fio só; barba em pontos soltos.
**2.** Corrigidos. A barba tinha contorno de máscara, o lado da folha estourava, e a bochecha se separava do resto.
**3.** Barba some por sorteio; folha sob medida para cada um; o poro da bochecha esticava em risco vertical, conserto feito; divisa do cabelo larga e torta (esta última, só vista na folha, sem foto).
**Aviso:** as folhas do envio `d342ead0` saíram quebradas (faixa no meio, resto vazio). Agora o programa se recusa a gravar folha assim.
**Ainda me incomoda:** a testa está lisa demais entre as rugas; a orelha quase não tem desenho próprio; o tom foi escolhido a olho pelas fotos do PC, não medido.
