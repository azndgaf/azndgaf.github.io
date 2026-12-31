# Feridas do rosto: corte, roxo, inchaço e sangue que escorre
Prova: `tres-momentos.jpg` (poucos socos, meio da briga, nariz quebrado). **É pintura em cima da foto limpa do ELE 2, não é jogo:** serve de alvo. No 3D não foi provado.

## As folhas (mesma régua da vista `frente` das folhas de pele, `../pele-viva/ROSTO.md`; 2048 x 4096, sem sRGB)
| Arquivo | R | G | B |
|---|---|---|---|
| `T_ferida_corte_roxo_inchaco` | profundidade do corte | roxo | inchaço (1 = 8 mm) |
| `T_ferida_sangue_nariz`, `_boca`, `_supercilio` | espessura (1 = 0,8 mm) | **hora em que o sangue chega ali** (0 a 1) | corte daquela parte |

**Uma folha faz a briga inteira.** Guarde por pessoa, para cada parte, dois números: `pancada` (0 a 1, soma a cada soco) e `correu` (0 a 1, sobe com o tempo só depois que abriu).
- **Corte:** `c = saturate((R-(1-pancada))/pancada)`. Abre do meio para as pontas.
- **Sangue:** `e = R*0.8*saturate((correu-G)/0.05)`. Ele desce sozinho pelo caminho. Primeiros 5 cm em 3 a 5 s, o resto em 20 a 40 s, depois quase para.
- **Quem abre primeiro:** nariz perto de 0,3; boca 0,5; supercílio 0,6; nariz torto 0,85 e só com soco de lado.

## A cor (linear), o que faz parecer sangue
```hlsl
pele *= exp(-roxo*float3(.58,1.18,1.02));                       // roxo escurece a pele, não pinta por cima
cor   = pele*exp(-e*float3(3.3,14,14)) + float3(.044,.0017,.0015)*(1-exp(-e*9));   // fino vermelho, grosso quase preto
```
- **Relevo:** normal tirada da própria espessura, borrada 0,3 mm, para o fio ter volume. **Roughness 0,08** molhado; seca pela borda (`SANGUE.md`, parte 3). Sem metal e sem brilho próprio.
- **Fundo do corte:** (0,115; 0,012; 0,010), mais escuro na borda de cima; pele em volta 25% mais vermelha.
- O sangue em volta do fio é um véu bem fino: não corte abaixo de 0,012, ou vira adesivo.

## O que mexe na forma (no osso ou em morph, não na folha)
- **Olho:** a pálpebra de cima desce uns 6 mm e a de baixo sobe 3. Sobra uma fresta.
- **Nariz quebrado:** o meio do osso vai 4 mm para o lado oposto ao soco, a ponta 2,5, a raiz volta 1,5 para o outro. É um S, não um giro. Passa a respirar pela boca.
- **Maçã do rosto** 4 mm e **lábio** 3 mm, pelo canal B.

## Limites
Só a vista `frente`: no lado, da têmpora para trás, o sangue não continua. O soco vem da direita de quem bate, então tudo pega no lado esquerdo **dele**; para o outro lado, espelhe o `u`. O caminho serve para a cabeça em pé: caiu no chão, o sangue muda de rumo e tem de ser o escorrido vivo do jogo. Troque de rosto e o caminho precisa acompanhar os pontos dele (`pontos.json`).
Tudo sai de `fonte/ferida.py` em segundos.
