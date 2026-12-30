# Cidadão · painel e volante (29/12)
Painel, relógios, torre do meio, porta-luvas, coluna, hastes e volante. **Só o que se vê dirigindo**; o resto do carro ainda é o de `exporta/carros/cidadao-l0.glb`.

**Como montar:** importe `cidadao-interior.gltf` no mesmo zero do carro e esconda os nós `painel`, `centro`, `quadro` e `volante` do antigo. Metros, +Y cima, +Z frente, +X esquerda. Relevo OpenGL (inverta o verde na Unreal). `orm`: R oclusão, G rugosidade, B metal, sem sRGB.

**O que mexe** (nó próprio, pivô no zero da malha; eixo e curso em `carro.json`): volante, 4 ponteiros, porta-luvas (62 graus, com caixa por dentro), hastes de seta e limpador, botões de farol, volume e clima. Velocidade: 270 graus = 220 km/h, linear. Giro: 270 graus = 8.000 rpm.

**Materiais:** `M_cid_painel` (4K, orm 2K), `M_cid_volante` (2K), `M_mostrador`, `M_tela`, `M_simbolo` (recorte), `M_aceso_ponteiro`, `M_vidro_painel`, `M_preto`. À noite, suba a emissão de mostrador, tela e ponteiro; `T_cid_simbolo_cor.png` também serve de luz dos botões.

**Detalhe de perto:** a segunda UV repete a cada 10 cm. Some `comum/T_det_plastico_normal.jpg` no painel e `T_det_couro_normal.jpg` no volante, força 0,3 a 0,5. As fotos são **sem** esse detalhe.

**Peso:** 128 mil triângulos, 6,5 MB de malha, 10 MB de textura.

**Conferido no Blender, pelo próprio `.gltf`:** montado no carro, porta-luvas aberto, ponteiros a 60 km/h, 2.300 rpm. **Não vi na Unreal** nem medi na placa.

**Falta:** a tela não muda sozinha (é uma imagem); o puxador do porta-luvas aparece por dentro da tampa; versão leve. Do carro: câmbio, pedais, bancos, cintos, portas por dentro, tapetes, objetos do dono e todo o lado de fora. Com 350 mil no total, sobram 222 mil.

**Fonte:** `fonte/` e `../comum/`. `python3 pronto.py assa volante`, depois `assa painel`, depois `junta`; `prova.py` fotografa. Tudo desenhado por nós; letras Barlow Condensed (OFL).
