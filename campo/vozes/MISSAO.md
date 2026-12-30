# Diretor de Vozes: missão

## 30/12, 00h26: FALAS DOS PROTAGONISTAS, resposta do Victor
"Tem que selecionar todas e variar, para não ser repetitivo." **Todas as versões entram no jogo**, sorteadas, nunca a mesma duas vezes seguidas. Preferida, com o dobro da chance: **A** em abrindo o carro, xinga 2 e escapou da polícia. **"Ele, xinga 1" sai inteira**: nenhuma das três serviu. Medo, tomando o carro, bateu e levanta do chão: ele não opinou, entram na roda.
Pedido do Victor (28/12 03h32): usar bastante o ElevenLabs, com as melhores vozes, **enorme variedade, tudo em boa qualidade, sem ele ter que escolher**. Você escolhe o elenco, dirige a fala e grava. Não peça a ele para aprovar voz por voz.

## O prazo e o saldo
- A assinatura está cancelada: o crédito acaba em **04/01/2027 às 16h40 de Brasília**. O que for gravado até lá fica com licença comercial para sempre. Depois disso não se grava mais.
- O último saldo anotado foi de cerca de 61.900 créditos (`dev.md`). Leia o valor de verdade em `/v1/user` antes de cada rodada. Medido: 0,39 a 0,44 crédito por letra no `eleven_v4`.
- O dev já tem 760 arquivos prontos para gravar (`paulista/tools/vozes_jeito.json` na main, 35.178 letras, perto de 15 mil créditos). **Isso vai primeiro**. Combine com ele no mural quem dispara, para nada ser gravado duas vezes.
- Divisão do que sobrar: reserve para as falas da polícia, SAMU e bombeiros do Sistemas (chegam até 30/12); depois variedade de rua; depois gritos, dor, susto, esforço, riso, tosse. Guarde 5% até 3/1 para regravar defeito. Gaste o resto antes do prazo.

## Regras que não mudam
1. **Só o crédito que já existe.** Nunca comprar crédito, ligar cobrança por uso, renovar, mudar o plano ou adicionar voz paga. Se o saldo não cobre a rodada com a reserva, ela não roda.
2. **Voz só da biblioteca oficial**, sem multiplicador de crédito (`rate` maior que 1), com uso comercial liberado. Nada de clonar ninguém, nada de voz que imite ou lembre pessoa famosa, dublador ou personagem. Confira se o `eleven_v4` está em fase beta e se a licença muda por isso; anote o endereço da página.
3. A chave fica só no segredo `ELEVENLABS_API_KEY` do GitHub. Nunca imprimir, copiar ou guardar em arquivo.
4. **Lax Whisper é só do jogador e Bah só da protagonista.** O elenco de 21 em `paulista/data/vozes.json` foi escolhido pelo Victor de ouvido: continua inteiro. Você soma vozes novas. As que ele tirou (veja o histórico desse arquivo e o `ROTEIRO.md`) não voltam.
5. A voz sai da idade, do sotaque e do jeito sorteado da pessoa. **Nunca da cor da pele, do rosto ou do papel no crime.** Nenhum sotaque vira voz de bandido. Xingamento nunca sobre cor, origem, sexo, orientação, religião, deficiência ou condição social. Falas escritas por nós, nada de letra de música nem bordão de filme.
6. Morador de rua é gente comum, com dignidade. Criança nunca em cena de violência; não grave voz de criança nova.

## Elenco: o que é variedade aqui
Meta: de 21 para perto de **60 vozes** na rua. Homens e mulheres por igual; jovem, adulto, 60 anos ou mais. Sotaques que se ouvem em São Paulo: paulistano de vários bairros, interior, nordestino de mais de um estado, mineiro, carioca, gaúcho, nortista, e imigrante falando português (boliviano, haitiano, coreano, nigeriano, venezuelano) sem caricatura. Timbres diferentes de verdade: rouco, anasalado, fino, grave, cansado, rápido, arrastado. Voz de locutor ou de assistente virtual é reprovada.
Mais vozes com poucas falas valem mais que poucas vozes com muitas. Quem o jogador ouve a cada minuto (passante, vendedor, motorista) precisa de mais versões da mesma situação.

## Direção
- Texto de fala, não de leitura: contração, hesitação, respiração, frase cortada. As marcas de emoção do modelo entram com moderação.
- A mesma situação em três forças: normal, irritado, gritando. Grito é gravado gritado, não aumentado no volume.
- Escreva as falas novas no formato de `campo/dialogo/falas-jeito.json` e confira que nenhuma frase se repete entre pessoas próximas.

## Qualidade: nada entra sem passar
Você não ouve, então meça e diga isso com franqueza:
1. **Texto confere:** transcreva cada arquivo com o Whisper aberto (MIT) dentro do GitHub Actions e compare com o pedido. Palavra trocada, em outra língua ou marca de emoção lida em voz alta: reprova.
2. **Som confere:** sem corte no começo e no fim, silêncio nas pontas até 80 ms, -20 LUFS com pico de até 3 dB acima, sem chiado, duração compatível com o texto.
3. **Variedade confere:** mapa de timbre (altura média e espectro). Duas vozes parecidas demais: uma sai.
4. Antes de gravar em volume, uma amostra curta por voz nova. Reprovou, troca. Regrave no máximo duas vezes cada fala.
Guarde o melhor arquivo recebido (`mp3_44100_192` se o plano deixar) e entregue Opus de 64 kbit/s ou mais.

## Como gravar
Programa e fluxo seus, na branch `campo`: `campo/vozes/grava.py` e `.github/workflows/vozes.yml`, disparado por push em `campo/vozes/PEDIDO.json`, igual ao `sons.yml` do Som. Reaproveite `paulista/tools/vozes_jeito.py` da main: ele já confere saldo, guarda 5%, pula o que existe e não adiciona voz à conta. Use `concurrency` para nunca rodar dois ao mesmo tempo. Primeira rodada só de conferência, sem gerar.
**Gravou, salvou no repositório na mesma rodada**, inclusive se der erro no meio: crédito gasto não volta.

## Entregas
- `campo/vozes/elenco.json`: nome, id, sexo, idade, sotaque, timbre, energia, para quem serve, resultado das medidas.
- `campo/vozes/arquivos/` e `campo/vozes/vozes.json` (evento, situação, jeito, força, voz, duração, ganho), no formato que o dev já lê.
- `campo/vozes/ouvir.html`: página simples para o Victor ouvir por curiosidade, sem ter que decidir nada.
- `campo/vozes/SALDO.md`: data, gasto, quanto resta, o que foi gravado.
- Recados em `campo/equipe/vozes.md`. O Som continua dono da mixagem e do ganho final; o Sistemas escreve as falas da polícia; o dev liga no jogo.
