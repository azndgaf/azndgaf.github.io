# Rodas, capacete, pintura, asfalto molhado e física (27/12/2026)

Pedido do Victor depois de testar a v38 no notebook. O que eu vi na v38 (dia, 15 h, qualidade Média):
- Capacete do piloto: bola vermelha lisa, bem maior que a cabeça, sem viseira nem queixeira legíveis.
- Piloto: roupa branca comprida (parece túnica), pés soltos abaixo das pedaleiras, não é roupa de motociclista.
- Rodas dos carros: disco cinza claro com cinco furos, sem profundidade, pneu sem perfil; pinça e disco de freio não existem.
- Rodas da moto: raios como textura plana clara.
- Pintura: branco fosco, como giz; sem verniz nem reflexo do céu; facetas visíveis no para-lama do hatch.
- `?carro=hb20&parte=roda`: a câmera para dentro do capô, não mostra a roda.

## 1. Rodas refeitas do zero (roteiro de Blender, sem modelo de terceiro)
- Medidas pelo pneu de cada carro. Exemplo 175/65 R14: largura 175 mm, flanco 114 mm, aro 356 mm, diâmetro 583 mm. 185/60 R15: 185, 111, 381, 603 mm. Moto 150 cc: dianteiro 80/100-18 (diâmetro 617 mm), traseiro 90/90-18 (619 mm). Ônibus 275/80 R22.5 (999 mm).
- Peças separadas: pneu (perfil com ombro arredondado, flanco com leve barriga, sulcos longitudinais e blocos em mapa de relevo), aro (calota plástica de 5 ou 6 pontas nos populares; liga leve de 5 raios duplos nos mais novos; aro de aço preto com tampa central em táxi e carro velho), disco de freio ventilado e pinça (não giram), parafusos.
- 3 níveis de detalhe: cerca de 3.000, 800 e 200 triângulos por roda.
- Materiais: borracha rugosidade 0,85 a 0,95, sem metal; calota plástica 0,45; liga leve metal 1, rugosidade 0,25 a 0,40; disco metal 1, rugosidade 0,5; poeira de freio escurecendo o aro dianteiro em carro sujo.
- Eixo da malha: origem no centro exato do cubo, eixo de giro = eixo lateral da roda. Roda espelhada do outro lado sem escala negativa.

## 2. Giro correto
- Velocidade angular = velocidade do ponto de contato dividida pelo raio. Conferência: em 10 m andados, uma roda de raio 0,30 m gira 33,3 rad (5,31 voltas).
- Vista de lado, o topo da roda anda para a frente do carro, nos dois lados. Roda dianteira: primeiro esterça em torno do eixo vertical, depois gira em torno do próprio eixo.
- A roda gira pela velocidade DELA, não pela do carro: trava em freada forte sem ABS, patina em arrancada no molhado, para quando o carro está no ar.
- Efeito de roda girando ao contrário: a 60 quadros por segundo, uma roda de 5 raios parece voltar para trás acima de cerca de 6 voltas por segundo (uns 40 km/h). Acima de 4 voltas por segundo, trocar o aro pela versão borrada em círculo (ou desfoque de movimento na roda).
- Página de teste: `carros.html?roda=1` com uma marca pintada no pneu, contador de voltas esperado e medido, câmera lenta, para cada um dos modelos, incluindo moto, ônibus e micro-ônibus.

## 3. Capacete
- Candidatos com licença de só crédito no Sketchfab (conferir licença e tirar marca antes de usar): "motorcycle helmet classic" (zeleniy89, 3.560 faces), "off road helmet" (Badboy17Aiden, 3.386), "Vintage Motorcycle Helmet" (gozdemrl, 25.696), "motorcycle HELMET" (djengala, 27.416), "Motorcycle_helmet" (zakyora, 54.828). Se nenhum servir, fazer por roteiro.
- Do zero: casca externa perto de 25 cm de largura, 33 cm de comprimento e 26 cm de altura (fechado); viseira transparente curva com reflexo; queixeira; entradas de ar; borracha na borda; forro visível por baixo. Três tipos: fechado, aberto com viseira (comum em motoboy), articulado. Faixas refletivas adesivas na casca.
- Encaixe: medir a cabeça do avatar (osso da cabeça e caixa da malha) e escalar a casca para sobrar 2 a 3 cm de forro; esconder o cabelo; queixo dentro da queixeira.
- Física: o capacete é um corpo à parte preso à cabeça por uma junta que representa a cinta. Cinta fechada em 92% dos pilotos; na queda, com cinta fechada o capacete sai em 3% dos casos (só com pancada forte na cabeça); com cinta aberta, em 60%. Solto, rola e quica com massa de 1,4 kg.
- Piloto: jaqueta, calça comprida, tênis ou bota, mãos no guidão e pés nas pedaleiras por cinemática inversa, inclina com a moto. Motofrete: baú com faixa refletiva, antena corta-pipa no guidão e protetor de pernas (conferir a regra do motofrete antes).

## 4. Pintura e brilho
- Tinta em camadas: base com rugosidade 0,5 e flocos; verniz com intensidade 1 e rugosidade 0,03 a 0,08 em carro novo, 0,15 a 0,30 em carro velho; reflexo do céu e dos prédios na mesma força do resto da cena.
- Vidro com reflexo e leve tom; cromado metal 1, rugosidade 0,05 a 0,15; plástico preto 0,6; borracha 0,9; farol com lente e refletor.
- Normais suavizadas com ângulo de 30 a 40 graus para sumir com as facetas, mantendo os vincos.
- Na chuva: rugosidade do verniz cai, gotas em relevo, filetes escorrendo nos vidros.

## 5. Asfalto com relevo e poça só onde afunda
- Mapa de altura da pista (1 texel a cada 5 cm perto da câmera): abaulamento de 2% do eixo para as guias, trilhas de roda afundadas de 5 a 15 mm (mais fundas na faixa de ônibus), remendos com degrau de até 1 cm, tampas de bueiro 1 a 3 cm abaixo, sarjeta junto à guia, buraco raro de 3 a 8 cm.
- Água por regra física: a chuva (mm por hora, do tempo ao vivo) molha tudo com um filme fino, escoa pelo caimento até a sarjeta e só fica parada onde existe bacia fechada. Calcular a profundidade da poça enchendo as bacias do mapa de altura até a cota de transbordo (algoritmo de preenchimento de depressões). Poça só aparece onde a bacia tem 1 cm ou mais.
- Três estados pelo que há de água: úmido (até 0,5 mm: asfalto 30 a 40% mais escuro, rugosidade 0,9 para 0,6, sem espelho); filme (0,5 a 2 mm: rugosidade 0,25 a 0,35, relevo ainda aparece); poça (mais de 2 mm: superfície plana, rugosidade 0,05, reflexo com Fresnel de água, ondas das gotas, fundo mais escuro com a profundidade).
- Secagem: filme some em 10 a 30 min com sol e 1 a 2 h à noite; poça dura de 1 a 6 h conforme a profundidade.
- Perto da câmera, relevo por paralaxe; a borda da poça segue o relevo.
- Interação: roda na poça levanta água conforme velocidade e profundidade, molha quem está na calçada (a pessoa reage), deixa rastro escuro por 10 a 20 m; aderência cai (seco 0,9 a 1,0; molhado 0,5 a 0,7); aquaplanagem em água parada acima de cerca de 6,35 × raiz da pressão do pneu em kPa, em km/h (uns 94 km/h com 220 kPa).

## 6. Física de pessoas: o que o Euphoria fazia, e o que somar de mais novo
O Euphoria rodava por cima do motor de física: cada personagem era um corpo articulado com músculos (motores nas juntas) e comportamentos que decidiam o que os músculos tentavam fazer (equilibrar, cambalear, proteger a cabeça, agarrar, amortecer a queda), misturando animação e simulação. É proprietário e saiu do mercado em 2017; fazemos o nosso.

Camadas:
1. **Motor:** avaliar o Jolt Physics para JavaScript (licença MIT, feito para um jogo de mundo aberto): tem boneco articulado com motores que perseguem a pose da animação, juntas de ombro e quadril próprias, mapeamento do esqueleto detalhado para o do boneco, veículo com motor, câmbio, diferencial e suspensão, e moto. Um motor só para pessoas e veículos. Medir tamanho do download e custo por boneco no notebook e na 2060.
2. **Referência de movimento:** a animação normal continua mandando; a escolha do trecho de animação por "motion matching" (procura o quadro que melhor continua o movimento atual) entra quando houver banco de capturas de licença livre.
3. **Boneco ativo:** o corpo físico persegue a pose da animação com motores de força limitada, por junta. Quanto mais forte o motor, mais animação; mais fraco, mais física. Método sem aprendizado de máquina (controle proporcional-derivativo), que roda no navegador.
4. **Equilíbrio:** ponto de captura (onde pisar para não cair), passo de recuperação, braços abrindo, tronco compensando.
5. **Reações:** impacto vira impulso no osso atingido; a força dos músculos daquele membro cai e volta em curva; antecipação (vê o carro vindo: olha, ergue os braços, tenta sair); proteção da cabeça e mãos à frente na queda; rolar sobre o capô.
6. **Transições:** entrada e saída da física por inercialização (sem estalo), levantar escolhendo a animação mais parecida com a pose caída.
7. **Pés e mãos:** cinemática inversa de corpo inteiro para pisar no relevo (guia, degrau) e apoiar a mão em parede, carro ou corrimão.
8. **Lesão:** membro machucado fica com músculo fraco por um tempo (manca, segura o braço).
9. **Custo:** boneco ativo completo só para até 8 pessoas a menos de 25 m; o resto em cápsula com esbarrão simples; passo fixo de 120 Hz.

## 7. Física de veículos, em níveis
- Suspensão independente por roda: mola pela frequência natural (1,2 a 1,6 Hz em carro de passeio), amortecedor com razão de 0,3 a 0,4, curso de 15 a 20 cm, barra estabilizadora; a carroceria rola, mergulha na freada e agacha na arrancada por transferência de peso real.
- Pneu com curva de aderência (pico e queda ao escorregar), diferente no seco, no molhado e na poça.
- Freio: distribuição de 65% na frente, ABS nos carros novos e travamento nos velhos, luz de freio, disco parado em relação à pinça.
- Motor e câmbio: curva de torque, marchas, freio-motor, ruído pelo giro.
- Direção com geometria de Ackermann; volante gira junto.
- Moto: inclina na curva pelo equilíbrio de forças, garfo dianteiro com curso, cai abaixo de certa velocidade se tocada.
- Dano: como já pedido (deformação por energia do impacto, peças soltas).
- Página de teste com números esperados para cada item, como na `fisica.html` atual.
