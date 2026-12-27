# Física do boneco: músculos, equilíbrio e os pontos fracos da v39 (27/12/2026)

O Victor leu as ressalvas da v39 e quer tudo isso melhorado, em nível de jogo grande. Cada ponto fraco declarado no defeito 61 tem aqui o conserto proposto. Os números são valores de partida tirados de referências gerais de biomecânica, para calibrar no laboratório, não medidas nossas.

## 1. Músculos (o boneco desaba)
- Motor de posição em toda junta, perseguindo a pose da animação (no Jolt: guiar o boneco à pose pelos motores), com mola de 6 a 10 Hz e amortecimento crítico em pé; mais mole no tronco e nos braços (3 a 5 Hz) para o corpo ceder ao esbarrão.
- Força máxima por junta, proporcional ao que um corpo humano faz. Partida para homem adulto de 76 kg (escalar pela massa, e por um traço "força" da ficha de 0,7 a 1,3; mulher média 0,65; idoso 0,6):

| Junta | Torque máximo (N·m) |
|---|---|
| Quadril (extensão) | 250 |
| Joelho (extensão) | 220 |
| Tornozelo (ponta do pé) | 140 |
| Coluna lombar e torácica | 250 |
| Pescoço | 40 |
| Ombro | 80 |
| Cotovelo | 70 |
| Punho | 15 |

- "Tônus" de 0 a 1 multiplica tudo: 1 alerta, 0,6 relaxado, 0,2 atordoado, 0 desacordado. Pancada derruba o tônus do membro atingido e ele volta em 0,5 a 3 s. Lesão deixa o membro fraco por minutos (manca, segura o braço).

## 2. Ficar em pé e não cair à toa
- Centro de massa sobre a área dos pés. Três estratégias em ordem: tornozelo (perturbação pequena), quadril e braços (média), passo de recuperação (grande).
- Onde pisar: ponto de captura = posição do centro de massa + velocidade × raiz(altura do centro de massa ÷ gravidade). Se o ponto sai da área dos pés, dar um passo até ele; se sai do alcance de um passo (uns 70% do comprimento da perna), a queda começou.
- Ajuda numérica permitida: força de equilíbrio na bacia de no máximo 10 a 15% do peso, que vai a zero quando a queda começa. Sem isso o boneco treme; com mais do que isso ele parece boneco de mola.
- Queda: mãos buscam o chão na direção da queda, queixo no peito, corpo gira para cair de lado, tônus cai ao bater e volta para levantar.

## 3. Andar
- Não tentar caminhada puramente física (é pesquisa, não produto). Híbrido: pernas e bacia seguem a animação com motor forte e velocidade guiada; tronco, braços e cabeça ficam com motor mais mole e reagem de verdade. Perturbação grande solta tudo para a física; depois, levantar pela animação mais parecida com a pose caída, com transição por inercialização.
- Cinemática inversa nos pés para guia, degrau e ladeira (o relevo real vem aí).

## 4. Limites de junta anatômicos (os cones simétricos)
Amplitudes de partida, em graus. Para junta assimétrica, girar o eixo do cone para o meio da faixa e usar cone elíptico.

| Junta | Movimento |
|---|---|
| Ombro | flexão 180, extensão 50; abdução 180, adução 30; rotação 80 para cada lado |
| Cotovelo | 0 a 145 (dobradiça); antebraço gira 85 para cada lado |
| Punho | flexão 70, extensão 70; desvio 25 e 35 |
| Quadril | flexão 120, extensão 20; abdução 45, adução 25; rotação 40 |
| Joelho | 0 a 140 (dobradiça) |
| Tornozelo | ponta do pé 45, peito do pé 20; inversão 30, eversão 20 |
| Lombar e torácica juntas | flexão 60, extensão 25; inclinação 25; rotação 40 |
| Pescoço | flexão 50, extensão 60; inclinação 45; rotação 80 |
Exemplo: quadril com eixo do cone 50 graus à frente e meia abertura de 70.

## 5. Formas de colisão (corpo deitado flutua)
- Trocar as caixas por cápsulas afiladas ou por casco convexo gerado da própria malha: no Blender, o casco dos vértices que pesam mais de 0,5 para cada osso, simplificado para até 24 vértices.
- Pé em duas peças (pé e dedos, com junta), para apoio estável e empurrão do passo; total de 17 peças. Mão continua uma peça; dedos só por animação (fecham ao agarrar).

## 6. Pele dobrando estranho no ombro e no quadril
- Distribuir a torção ao longo do braço e do antebraço (osso de torção a 50%).
- Pesos de pele por quatérnio duplo nessas juntas, se a biblioteca permitir; senão, limitar a pose do boneco físico aos limites da tabela antes de aplicar na pele.

## 7. Junta estourando em pilha (13 graus)
- Mais iterações do resolvedor e limite com mola rígida; meta de até 5 graus.
- Corpos que param dormem.

## 8. Custo (20 bonecos não cabem)
- Boneco completo só para até 8 pessoas ao mesmo tempo, as mais próximas do jogador (até 25 m); de 25 a 60 m, boneco de 5 peças; além disso, queda por animação.
- Fila: se mais gente precisa cair do que o limite, os mais distantes usam a versão simples.
- Testar a física numa thread separada (Web Worker), trocando só as posições das peças a cada passo.
- Medir no notebook e na 2060; a física é de processador, então a medida da máquina de teste já vale como primeira referência.

## 9. Conversa pela tecla E (defeito 55)
- Boca: gerar a movimentação labial a partir de cada arquivo de áudio nos Actions (há ferramenta livre para isso, a Rhubarb Lip Sync, licença MIT; conferir o desempenho em português) e guardar um JSON de tempos ao lado do áudio; no jogo, abrir a mandíbula e trocar entre poucas formas de boca. Reserva: abrir a boca pelo volume do áudio.
- Gestos de quem fala, tirados das animações que os avatares já têm.
- Cada pessoa com UMA voz fixa (da ficha), e as falas dela gravadas nessa voz, para poder responder várias vezes.
- A dica "E falar" só aparece olhando para a pessoa a menos de 2,4 m por mais de 0,3 s, parado ou andando devagar.

## 10. Régua de qualidade
Cada etapa só conta como pronta com: página de teste, números esperados e medidos, sequência de fotos, o que ficou fraco dito com clareza, e o teste no computador do Victor.
