# Ferida de bala com fundura de verdade, sem mexer na malha (Direção, 31/12, 02h50)
Victor: **"faltou volumetria, profundidade nos ferimentos a bala."** Estampa em cima da pele nunca resolve: quando a câmera anda, o fundo do buraco tem de andar diferente da beira. É isso que o olho lê como fundo.

**A ideia:** cada furo é uma cuia cavada para dentro do corpo. Para cada ponto da pele dentro da beira, o material segue o olhar até bater na parede da cuia e pinta **aquele** ponto: cor, brilho, sombra e relevo da parede, não da pele. Custa uma conta por furo, sem laço e sem textura nova.

**Nó Custom (HLSL).** Tudo em centímetros, no espaço do osso, igual à lista de marcas do soco. Escrevi e conferi no papel, **não rodei na Unreal**.
```hlsl
// entra: P ponto da pele, V olhar (da camera para o ponto, normalizado), C centro, D para dentro do corpo (normalizado), R raio, H fundura, Id numero do furo
float3 X = normalize(cross(D, abs(D.z) < .9 ? float3(0,0,1) : float3(1,0,0))), Y = cross(D, X);
float3 q = float3(dot(P-C,X), dot(P-C,Y), dot(P-C,D)), v = float3(dot(V,X), dot(V,Y), dot(V,D));
float a = atan2(q.y, q.x);
float Rb = R * (1 + .16*sin(a*3 + Id*7) + .09*sin(a*7 + Id*13) + .05*sin(a*13 + Id*3));   // beira torta
Mascara = 1 - smoothstep(.90, 1., length(q.xy) / Rb);
float3 s = float3(1/Rb, 1/Rb, 1/H), o = q*s, d = v*s;
float A = dot(d,d), B = dot(o,d), K = dot(o,o) - 1;
float t = max(0, (-B + sqrt(max(0, B*B - A*K))) / A);      // onde o olhar bate na parede da cuia
float3 h = q + v*t;
Fundo = saturate(h.z / H);                                  // 0 na beira, 1 no fundo
float3 n = -normalize(h*s*s);  Normal = n.x*X + n.y*Y + n.z*D;
Sombra = lerp(1, .12, pow(Fundo, .7));                      // oclusao: o fundo recebe pouca luz
Recuo = t;                                                  // vai no Pixel Depth Offset: sombra e sangue encostam certo
```
**Cor pela fundura (`Fundo` com um pouco de ruído somado):** 0 a .12 pele escura e fina · .12 a .22 fio de gordura, só onde o lugar tem gordura · .22 a .75 músculo com fibra, riscado no sentido de `D` · acima disso quase preto de tão vermelho (.070, .0055, .0048). Molhado: aspereza .10 a .13 dentro, com o brilho quebrado pelo ruído.

**Tamanho na V9:** entrada `R` .45 a .55 cm, `H` 1,6 a 2,2. Saída `R` .9 a 1,4, `H` 1,0 a 1,5, beira bem mais torta. Na cabeça, `H` menor com osso claro na faixa do meio.

**A beira também tem volume:** anel de 2 a 3 mm em volta, com a normal virando para dentro na entrada e para fora na saída, arroxeado e inchando devagar. Sangue enche a cuia por baixo: um plano escuro e liso que sobe até transbordar pelo lado de baixo, como no corte.

**No pano:** o mesmo furo, mas a cuia mostra a pele e a ferida embaixo, 3 a 6 mm atrás, com fiapo na beira.

**A prova que me convence:** três fotos do mesmo furo, câmera de frente, a 45 e a 70 graus, a 25 cm. **O fundo tem de sumir atrás da beira quando a câmera vai para o lado.** Ao lado, `gelatina/fotos/antes-e-depois-miolo.jpg`. E o custo em milésimos com dez furos na tela.
