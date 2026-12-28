# Gerador aleatório de NPC + diálogos

Um número (semente) → uma pessoa inteira, sempre a mesma. Ninguém é escolhido "pela cara".

## Ordem do sorteio (importa)
1. **Lugar e hora** (quarteirão, calçada, dia da semana, chuva) → pesos dos grupos de estilo.
2. **Grupo de estilo** → `jeito` de falar (`falas.py` / `falas-jeito.json`): quebrada, raul, clt, escritorio, boteco, dona, augusta, doutor, corre, mooca.
3. **Idade** (18–80; pesos do grupo), corpo, altura.
4. **Rosto e pele**: sorteio INDEPENDENTE do grupo, do criador de personagem. Pele, traço e cabelo nunca entram no peso de jeito, de papel nem de crime.
5. **Roupa** do grupo (vestuario.json) + estado (nova, usada, molhada) + acessório (fone, sacola, mochila, boné, capacete).
6. **Postura e passo**: gingado, apressado, arrastado, reto, cansado; velocidade ±15%.
7. **Voz**: uma das 21 aprovadas para a rua, por idade/timbre; mesma voz só volta depois de 6 pessoas diferentes por perto.
8. **Temperamento**: calmo, pavio curto, medroso, zoeiro, curioso → decide a reação (foge, xinga, filma, encara, liga 190).

## Mais NPC "vida loka"
Quebrada, raul e corre somam ~22% de dia e ~38% à noite na Augusta; ~12% / 25% na Paulista. São gente da rua: a maioria só está vivendo, indo e voltando, rindo com amigo.
`raul` = golpista digital, ostentação de celular e gíria própria. Só conversa: nunca ensina golpe.

## Fala
- Situações: as 20 de `falas-jeito.json`. Escolhe por jeito + situação + temperamento.
- Anti-repetição: a linha volta só depois de 12 min E de todas as outras do mesmo jeito/situação.
- Cenas ouvidas: 13 conversas de duas pessoas; a gente passa e escuta o pedaço. Param quando algo acontece perto.
- Telefone: um lado só, com pausas de 0,8 a 2,5 s.
- Até 2 vozes ao mesmo tempo num raio de 12 m; o resto é murmúrio.
- Boca mexe com o volume do áudio; olhar vai para quem fala.
- Insulto nunca por cor, origem, sexo, orientação, religião, deficiência ou condição social. Criança nunca é alvo.

## API sugerida
`gera(semente, {lugar, hora, chuva}) → {grupo, jeito, idade, corpo, rosto, roupa, passo, voz, temperamento}`
Teste: `?teste=npc&n=24` (24 pessoas em grade, botão "sortear", clique = fala).
