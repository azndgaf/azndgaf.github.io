# Trem da linha 9 · um pedaço de 6 m por dentro (29/12)
Desenho nosso, com cara de trem de São Paulo: sem marca de operadora e sem copiar um modelo. Medida de base pública (carro de 3,05 m, porta de 1,30, piso a 1,335 do trilho).

**Arquivo:** `trem-pedaco-6m.gltf` + `.bin` + texturas. Metros, +X norte (sentido Osasco), +Y cima. **Zero no piso, no meio do carro inteiro**; este pedaço vai de x 1 a 7. Trilho em y = -1,335. Relevo OpenGL (inverta o verde). `orm`: oclusão, rugosidade, metal.

**O que mexe** (nó, pivô, eixo e curso em `trem.json`): quatro folhas de porta, 0 a 0,615 m; bandeiras das janelas, 0 a 24 graus; 16 alças que balançam, 25 graus. Vidro de janela em nó próprio, para a paisagem passar atrás. Lâmpadas em nós próprios, para piscar.

**Materiais:** seis assados (`piso`, `parede`, `teto`, `porta`, `bancos`, `miudos`) e à parte `M_vidro_trem` (risco em alfa), `M_arte`, `M_adesivo`, `M_letreiro`, `M_aceso_luz`, `M_aceso_porta`, `M_pet`, `M_preto`. Ponha uma luz retangular fria (~5.000 K) embaixo de cada faixa. O texto do letreiro é imagem: troque a textura por estação.

**De perto:** o assado tem 0,5 a 1 ponto por mm. A segunda UV repete a cada 10 cm para somar detalhe (`carros/comum/T_det_plastico_normal.jpg` em banco e parede, força 0,2).

**Peso:** 354 mil triângulos, 17 MB de malha, 23 MB de textura. **É pesado:** ligue Nanite no que é opaco; vidro e adesivo ficam fora.

**A história:** o Júnior levava o bolo de 70 anos da vó Cida, dormiu, acordou no Palmeiral e desceu correndo. Ficou a caixa no banco amarelo com o bilhete da mãe: "NÃO DORMIR, Júnior". Em volta: jornal, guarda-chuva, garrafa, bilhete, recado de caneta, nome riscado no vidro.

**Conferido no Blender, pelo próprio `.gltf`:** de dia, de noite, porta abrindo. **Não vi na Unreal** nem medi na placa. A paisagem das fotos é só para a foto.

**Falta:** as pontas estão abertas (é um corte); o vão da porta aberta ainda não tem a lataria de fora; o carro inteiro, o lado de fora, a passagem entre carros e a versão leve vêm em seguida.

**Crédito:** estações da linha 9 pelo nome público; Palmeiral é nossa. Cartazes, adesivos e nomes inventados. Letras Barlow Condensed (OFL). Nada foi baixado.

**Fonte:** `fonte/`: `python3 arte.py`, `pronto.py assa piso` (e os outros), `pronto.py junta`, `prova.py trem-pedaco-6m fundo 1100 saida.jpg noite`.
