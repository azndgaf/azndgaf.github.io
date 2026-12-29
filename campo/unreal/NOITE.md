# A noite de verdade (Victor, 29/12: "onde realmente é escuro, o quanto a lua ilumina, o quanto cada luz ilumina")
Direção. Três fontes: uma foto real de esquina paulistana na chuva, que o Victor mandou (medida ponto a ponto; não vai para o repositório porque não sabemos de quem é), a pesquisa sobre olho e luz, e o que se publicou sobre o GTA 6. **[F]** tem fonte, no fim. **[M]** eu medi. **[E]** é estimativa minha: ajuste no olho.

## 1. O que está errado hoje [M]
| | Foto real | Nossa noite |
|---|---|---|
| **Cor do asfalto aceso** (R:G:B) | 1 : 0,93 : 0,90, quase cinza | **1 : 0,56 : 0,26, caramelo** |
| Vermelho sobre azul na parte escura | 1,55, e só por causa de um semáforo vermelho | 2,3 a 2,9 sem semáforo nenhum |
| **Quanto o brilho do chão molhado se quebra** | **0,87** | 0,36 na calçada, 0,48 na rua |
| Tela quase preta (abaixo de 10%) | 35% | 25% a 69%, muda demais de foto para foto |
| Meio da imagem (mediana linear) | 0,018 | 0,004 a 0,023 |

**A nossa noite é marrom.** Parte é erro da Direção: a ordem 2 pediu nuvem laranja, que é a cidade da lâmpada de sódio. Hoje a luz é LED: **nuvem cinza neutra**. Prova na nossa própria foto, só trocando a cor: `fotos/noite-cor-antes-depois.jpg` (a de baixo passou um pouco do azul; o alvo fica entre as duas, mais perto da de baixo).

## 2. Quanto cada luz ilumina
Ponha **valor físico em tudo e uma exposição só**. Se estoura, mexa na exposição, **nunca** na lâmpada: baixar uma por uma (os 4,5% da quitanda) quebra a proporção, e é a proporção que o olho reconhece.

| Fonte | No chão ou na superfície | Cor | |
|---|---|---|---|
| Noite sem lua, céu limpo, fora da cidade | 0,002 lux | | [F] |
| **Lua cheia, céu limpo** | **0,1 a 0,3 lux** | 4100 K; o azul é do olho, não dela | [F] |
| **Nuvem de cidade grande, chovendo** | **0,3 a 1 lux, mais que a lua** | cinza neutro | [F] |
| Rua local, entre dois postes | 1 a 4 lux | | [F] |
| Rua pequena, média | 3 a 5 lux | | [F] |
| **Rua da demo, debaixo do poste** | **20 a 30 lux** | **4000 K; um em cada seis, velho, 2200 K** | [F]/[E] |
| Avenida bem acesa | 30 lux | 4000 a 5000 K | [F] |
| Loja popular, dentro | 300 a 500 lux | 4000 a 6500 K | [E] |
| Calçada em frente à vitrine | 30 a 80 lux, cai pela metade a cada 1,5 m | a da loja | [E] |
| Apartamento aceso visto da rua | 50 a 150 lux dentro | 2700 a 6500 K misturado; TV azulada tremendo | [E] |

| O que brilha (nits) | | |
|---|---|---|
| Farol baixo halógeno, 4300 K no vidro | 5.000 a 9.000 | [F] |
| Farol baixo LED, 5000 a 6500 K | 10.000 a 20.000 | [F] |
| Lanterna / freio | 1.000 a 3.000 / 3.000 a 8.000 | [F] |
| Semáforo | 3.100 a 5.000 | [F] |
| Letreiro de lona com luz atrás | 150 a 400 | [E] |
| Lâmpada do poste, olhando para ela | mais de 20.000 | [E] |

- **A lua não aparece na chuva.** Só serve no mapa de noite limpa, e lá ela é **80 vezes mais fraca** que o poste: só se nota onde não chega lâmpada (terreno, beco, quintal, laje).
- **Farol:** 700 a 1.200 lm por lâmpada halógena [F]. Facho com corte reto em cima e degrau à direita; ilumina a rua até uns 40 m, **não** a parede toda.

## 3. Exposição
Travada, **a mesma para a rua toda**, com alvo na imagem e não no número: mediana 0,015 a 0,02; 95% em 0,20 a 0,25; 99% em 0,5 a 0,6; estourado abaixo de 0,3%; 35% da tela abaixo de 10% (linear na mediana, sRGB nos 10%). Comece em EV100 perto de 4 (faixa citada para rua à noite: 3 a 5 [F]). Vitrine estourando: *Local Exposure* em realce perto de 0,75.
- **Balanço de branco da câmera em 4300 K.** Em 6500 K, toda lâmpada quente vira caramelo. Confira se a cor da luz não está sendo aplicada duas vezes (temperatura **e** Light Color) e se a cor do asfalto e do concreto é cinza: a lâmpada diz 4000 K e o chão está saindo com 2200 K.
- **Entrar e sair da loja:** só aí a exposição anda, até 1,5 EV, em 0,6 s para o claro e 1,5 s para o escuro.
- **Farol na cara:** véu claro na tela toda e contraste baixo; volta em **0,8 s** [F]. É o tempo medido para gente jovem. Nada de 20 s cego.

## 4. O olho no escuro
O olho de rua à noite trabalha no meio do caminho entre cor e cinza (0,005 a 5 cd/m²) [F]. Um material de pós-processo só:
- Abaixo de uns 0,1 cd/m², **a cor some aos poucos**, até 60% no mais escuro. Vermelho apaga primeiro, azul fica [F].
- O escuro puxa de leve para o azul: 0,86 / 0,98 / 1,22. Se der para perceber que é azul, passou.
- No mais escuro, **perde detalhe fino**, sem borrão visível. **Preto de verdade existe:** vão de porta, embaixo de carro, copa de árvore. Não levante sombra para "ficar jogável"; quem ajuda é silhueta contra chão molhado.
- Sem grão de câmera, sem vinheta, sem aberração.

## 5. Chão molhado: o que mais vende a noite
Na foto, o asfalto **na mancha** do poste é **43 vezes** mais claro que o asfalto fora dela [M]. Molhado não é "mais claro": é **mais preto em volta e mais aceso na mancha**.
- **A mancha é comprida, na sua direção, e feita de milhares de pontinhos**, porque cada pedra aponta para um lado. A nossa é uma poça lisa. Pedra de fora da água: rugosidade 0,25 a 0,45 com a normal forte. Água parada só no fundo: 0,03. Misture pela **altura** da textura.
- Semáforo vermelho pinta uns 8 m de rua. Freio, 4 a 5 m. Letreiro também. **A cor da noite vem do chão.**
- Faixa de pedestre molhada quase não brilha: fica cinza-claro fosca no meio do espelho.
- Correnteza rasa na sarjeta, com o brilho andando. Gota cria coroa e anel; perto do poste, centenas.

## 6. O ar
Embaixo do poste a chuva sai **10 vezes** mais clara que o céu ao lado [M]: um cone de riscos finos. Fora dele, invisível. Halo macio na lâmpada, um pouco esticado; quanto mais longe, mais névoa. **Lâmpadas até o horizonte:** a foto tem nove postes seguidos sumindo na rua, e quem analisou o GTA 6 destacou a mesma coisa [F]. A nossa acaba num tapume. Ponha mais 10 a 15 pontos de luz de mentira (só brilho e reflexo comprido, sem luz de verdade), farol e lanterna ao longe, e prédio com 8% das janelas acesas, cada uma de uma cor. Custa quase nada.

## 7. O que o GTA 6 faz e o que dá para nós
Pelo que se publicou da análise da Digital Foundry (li resumos, não vi o vídeo): luz que rebate e reflexo por *ray tracing* em todos os consoles; no PS5 comum a sombra direta ainda é mapa de sombra; cerca de 1440p a 30 quadros; e ainda assim tem ruído quando a porta abre para sala escura, e uma atualização teve de consertar sombra piscando.
- **O nosso Lumen é a mesma ideia.** O que falta é proporção, cor e chão, e isso não custa placa.
- **Teste de uma hora: *MegaLights*.** Feito para muita luz com sombra; se rodar na 2060 a menos de 3 ms e sem ferver, **acaba com a troca de sombra entre postes**. Se não, fique com os quatro em rampa. Meça e escreva.
- Nada dele se copia: nem cena, nem placa, nem cor de Miami. Nossa noite é branca de LED, com ilhas quentes e vermelho no asfalto.

## Pronto quando
Uma foto da esquina, sem carro nosso, com poste, semáforo vermelho e vitrine, cujos números caiam na coluna "foto real" da tabela 1 (`campo/unreal/mede-noite.py foto.jpg`), e outra de um ponto **sem** poste, onde só se vê silhueta. Perda máxima: 4 fps.

**Fontes:** documentação de iluminação do BeamNG (nits, lux, EV); Reeves, Grayhem e Hwang 2018, *Rapid Adaptation of Night Vision*, PMC5787096; polab.se, *Mesopic photometry*; Kyba e outros sobre luz da lua e céu de cidade; NBR 5101 e Manual de Desenho Urbano de SP; resumos da Digital Foundry em neogaf.com e ben3d.ca. Parte lida só em trecho de busca.
