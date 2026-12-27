# Som dos veículos e da rua: cada carro com a sua voz, nada repetido (27/12/2026, 14:55)

Pedido do Victor: efeitos sonoros melhores, som de motor realista por carro, buzina única por carro, nada se repete. Caminho sem custo e sem risco de licença: sintetizar no navegador, com parâmetros por modelo e uma semente por carro; amostras gravadas só de domínio público (CC0), e poucas. Números de partida para calibrar de ouvido (o Claude não ouve; quem aprova é o Victor).

## 1. Motor
- Perfil por MODELO: número de cilindros (3 ou 4 nos carros de passeio, 6 a diesel no ônibus, 1 na moto de 150 a 160 cc), cilindrada, giro de marcha lenta (850 a 950 rpm), giro máximo, tipo de escapamento.
- Frequência base = giro ÷ 60 × cilindros ÷ 2. Timbre = harmônicos dessa frequência, mais ruído de admissão e de escapamento com ressonâncias próprias do modelo.
- A carga muda o som: acelerando forte fica cheio e áspero; aliviando o pé, abafa; freio-motor ronca; troca de marcha dá a queda de giro.
- Semente por CARRO (cada exemplar soa diferente): afinação de mais ou menos 3%, marcha lenta mais ou menos irregular, escapamento furado em carro velho, correia chiando, tuchos batendo, ventoinha, lata vibrando.
- Moto de entrega com escapamento barulhento em parte delas; ônibus com ronco grave, turbina, freio a ar soltando pressão e porta.

## 2. Buzina
| Veículo | Tom de partida |
|---|---|
| Carro pequeno | um tom, 420 a 480 Hz |
| Carro médio e SUV | dois tons juntos, perto de 400 e 500 Hz |
| Moto | um tom fraco e agudo, 500 a 700 Hz |
| Ônibus e caminhão | dois tons graves, perto de 300 e 370 Hz, com ataque de ar |
- Cada carro sorteia os seus tons dentro da faixa, com leve desafinação e ataque próprio: não há duas buzinas iguais.
- O jeito de buzinar vem da personalidade do motorista: toque curto, dois toques, buzinada longa de raiva.

## 3. Pneu e rodagem
- Chiado de rodagem pela velocidade e pelo piso; no molhado, o silvo da água; na poça, respingo.
- Cantada de pneu pelo escorregamento real da roda (freada, arrancada, curva), não por tecla.
- Batida seca em guia, tampa de bueiro e buraco, pela suspensão.

## 4. Batida
- Som montado em camadas pelo que bateu e com que energia: chapa amassando, vidro (comum, temperado, laminado), plástico rachando, peça arrastando com faísca, peça caindo no asfalto.
- Cada evento sorteia altura, filtro, duração e mistura das camadas: nunca sai igual.

## 5. Detalhes que dão vida
Partida do motor (carro velho custa a pegar), porta batendo, seta, limpador, freio de mão, alarme disparando depois de batida em carro parado, bipe de ré em van e caminhão, sirene quando houver viatura.

## 6. Espaço
- Efeito Doppler em quem passa; som abafado atrás de prédio; eco de rua entre prédios altos; chuva cobrindo os agudos.
- Dentro do carro: mundo de fora abafado, motor pelo painel, chuva no teto.
- Fundo da cidade por hora do dia (trânsito distante, mais vazio de madrugada).

## 7. Custo
- Motor sintetizado completo para os 6 veículos mais próximos; os outros, um ronco simples com passagem.
- No máximo 24 sons ao mesmo tempo, os mais próximos primeiro.

## 8. Página de teste
`som.html`: lista de modelos, botão de ligar, acelerar e buzinar cada um, e cinco exemplares do mesmo modelo lado a lado para ouvir a diferença entre eles.

## 9. Freada e som de dentro do carro (pedido do Victor, 27/12, 16:48, v46)

Hoje o carro só tem motor (duas ondas), batida e buzina. Frear é mudo, e a câmera de dentro só muda o volume do motor para 80%.

**Freada, em camadas que somam:**
- pastilha no disco: chiado grave e contínuo, volume pela força do freio e pela velocidade; some junto com o carro parando, com o "nhec" curto do fim;
- pneu perto do limite: canto que sobe com o escorregamento (700 a 1.100 Hz no seco), só a partir de 15% de escorregamento;
- roda travada ou freio de mão: arrasto áspero e contínuo, mais grave, junto da marca no asfalto; no molhado vira chiado de água, sem canto;
- antitravamento: pulsação de 10 a 15 vezes por segundo; carro velho não tem e trava;
- ônibus e caminhão: freio a ar, com o sopro ao soltar; moto: disco fino, mais agudo;
- peso: suspensão rangendo de leve e objetos mexendo na freada forte;
- cada carro com desgaste próprio sorteado: uns poucos assobiam ao frear devagar.
Os carros do trânsito também freiam com som, pela distância.

**De dentro (câmera do banco):**
- a rua entra abafada: corte dos agudos perto de 900 Hz com vidro fechado, 3.500 Hz com o vidro aberto, transição de 0,2 s ao trocar de câmera;
- somam: ronco grave do motor pelo painel, rodagem conforme o piso, vento a partir de 50 km/h, chuva batendo no teto e no para-brisa, limpador, estalo da seta, ventilador, plástico rangendo em carro velho, cinto e porta ao entrar;
- carro popular isola pouco, SUV isola mais; rádio só se ouve cheio de dentro, e abafado de fora.

**Critério:** gravar 10 s de freada de 60 a 0 no seco e no molhado e conferir pelo gráfico de frequências: as camadas aparecem na ordem certa e nada estala nem corta seco. De fora para dentro, queda de pelo menos 15 dB acima de 2 kHz. Zero arquivo pago.

## 10. Interior visível dos carros

O pedido também pode ser lido como o interior em si. Conferir na câmera do banco (V): painel com velocímetro e conta-giros que funcionam, volante que gira com as mãos do motorista, bancos com tecido, retrovisor mostrando o que está atrás. Entra na esteira do Blender (`qualidade-blender.md`), começando pelo HB20.
