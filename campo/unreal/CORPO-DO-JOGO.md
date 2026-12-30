# Casar o corpo que reage com os personagens do jogo

## 30/12, 17h09, a régua do Victor: os nossos bonecos têm que ficar melhores que os protagonistas do GTA 6 na física
Não dá para ganhar em tamanho de equipe. **Dá para ganhar em profundidade de corpo**, com poucos personagens muito bem feitos. "Melhor" aqui é prova lado a lado, não opinião:
1. **Peso:** arranca, freia, vira e desce escada sem o pé escorregar. Pé plantado anda menos de 1 cm.
2. **Contato:** a mão fecha na maçaneta, no corrimão e na arma; o corpo encosta na parede e no balcão, não atravessa.
3. **Reação sem repetir:** dez empurrões iguais, dez reações diferentes, todas com sentido.
4. **Dano por dentro:** camada, órgão e osso; manca, segura o ferimento, perde força.
5. **Carne, roupa e cabelo:** balançam depois do corpo, molham, sujam e rasgam.
6. **Corpos diferentes:** `BIOTIPOS.md`; cada um anda do seu jeito.
7. **Humano real:** `HUMANO-REAL.md`, com olho, ombro, perda de sangue e a lista de reprovação.
8. **Aparência** (Victor, 17h09, "na aparência também"): pele viva, corte, ferimento e roupa com sangue, em `PELE-E-ROUPA.md`.
**Prova:** vídeo nosso de 10 segundos por item, visto quadro a quadro. Perdeu, volta. Os dois protagonistas passam primeiro; o povo da rua herda.

## 30/12, 17h07, decisão do Victor: o corpo do teste de tiro é a BASE de todos os bonecos do jogo
Um corpo só para todo mundo: protagonista, quem passa na rua, ladrão e polícia. Muda altura, peso, idade, roupa e rosto; o esqueleto, as juntas, os músculos e a resposta ao tiro são os mesmos. A `gelatina/` é o laboratório: a regra se acerta lá e depois passa para a Unreal. **Refino sem pressa, uma volta de cada vez, nesta ordem:**
1. **Esqueleto:** clavícula (o ombro sobe com o braço), dedos que fecham e soltam, coluna em mais partes, pescoço e cabeça de gente. Corpos diferentes: alto, baixo, magro, pesado, idoso, conforme `BIOTIPOS.md`.
2. **Caminho da bala:** velocidade, queda com a distância e desvio; perde força no que atravessa, muda de rumo no osso, ricocheteia em ângulo raso, e o que sai do outro lado ainda acerta quem está atrás. O risco no ar aparece pouco e só em munição que tem isso. Números do jogo, não de arma real.
3. **Física da reação:** correndo, sentado, na escada, encostado na parede, dentro do carro. Tropeça, se segura no que estiver perto, rasteja, perde a força aos poucos.
4. **Roupa:** o furo rasga e desfia, o pano puxa com o corpo e encharca.
5. **Casar com o personagem de rua** (letras A a D, abaixo) e medir os 60 quadros na RTX com vários ao mesmo tempo.
**Cada volta:** filme quadro a quadro, crítica por escrito e só então o Victor vê.

**Victor, 30/12, 15h26:** "já ir casando esse design de física e tal com os bonecos do jogo, as aparências deles, ir refinando com o designer de interiores."
A prova está em `gelatina/ver.html`. **O corpo de dentro é um só. Muda a casca: rosto, corpo, roupa, cabelo.**

## Como casa
1. **Esqueleto:** os 14 ossos da prova viram os ossos do personagem (bacia, barriga, peito, cabeça, braço, antebraço, coxa, canela, pé). As posições da tabela `JUNTA` em `gelatina/src/corpo.js` são trocadas pelas do esqueleto de cada um.
2. **Medida:** a tabela de órgãos estica com o corpo: altura, largura do ombro e do quadril (`gente/corpo_Ele.json`, `gente/corpo_Ela.json`). Alto, baixo, magro, gordo e forte usam a mesma tabela; muda a camada de gordura e de músculo.
3. **Pele:** a do personagem fica. No buraco, uma máscara esconde a pele e aparece o miolo. **Nunca** um adesivo redondo por cima.
4. **Roupa:** fura separado do corpo, com borda desfiada, e encharca a partir do furo. Jaqueta grossa demora mais que camiseta. Pano solto acompanha o rasgo.
5. **Reação:** músculo de verdade com Physical Animation e Physics Control. Nada de animação pronta de "morreu".
6. **Peso:** corpo inteiro acordado só em quem está perto e levou tiro, no máximo 4. O resto é personagem comum. Meta: 2 ms no quadro do tiro.

## Ordem para o PC (depois do Pátio, prova 4)
- **A.** Um personagem de rua comum, **nunca os dois protagonistas ainda**, com esqueleto físico e músculo: três fotos em sequência levando pistola no ombro.
- **B.** Buraco com camada no peito e no braço, e a camiseta encharcando.
- **C.** Sangue no chão e na parede perto dele, com as contas de `gelatina/src/sangue.js`.
- **D.** Parede do Pátio com cratera por arma (`../armas/MARCAS-DE-TIRO.md`) e as quatro cápsulas.

## Designer de interiores 1
Volta de beleza a cada letra, ao lado da foto do PC: pele, pano molhado, miolo e brilho. Referência de líquido e de carne de açougue serve. **Nunca foto de vítima.**

## Regras que não mudam
Não há criança no jogo. Nível 5 de violência só para 18+, e dá para desligar. Papel de bandido ou de vítima nunca ligado a cor de pele, rosto ou origem.
