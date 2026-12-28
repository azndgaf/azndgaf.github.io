# Direção de som: Cr1me Hed1ondo

**Uma frase:** São Paulo gravada, não desenhada. O ouvido tem de acreditar na rua antes de o olho procurar defeito.

## Como a cidade soa
- **De dia, é massa.** Um tapete grave de ônibus e motor que nunca para. Por cima dele, coisas curtas e próximas: moto no corredor, buzina de meio segundo, freio a ar, obra, conversa. Nada fica em primeiro plano por mais de 3 segundos.
- **De noite, é distância.** O tapete cai uns 10 dB e aparecem os sons isolados, com o eco do prédio em volta: um carro a três quadras, salto na calçada, sirene que não chega. A Augusta é a exceção: gente e grave vazando de porta.
- **Domingo aberta:** sai o motor da avenida, entram pé, roda, voz e criança. O trânsito fica nas transversais.
- **Chuva** é superfície, não chiado. Asfalto, teto de carro, guarda-chuva, marquise e poça têm sons próprios. Entrou debaixo do vão, a chuva vai para longe.
- **Silêncio** é ferramenta. Antes da violência, o tapete recua devagar. Depois dela, a rua demora a voltar.

## Tiro (a referência é *Heat*)
O que assusta em *Heat* não é o estampido. É a rua respondendo. Aqui o tiro tem quatro partes, sempre nesta ordem:
1. **Estalo**: seco, 1 a 3 ms de ataque, sem reverb. É o único som que encosta no teto da mixagem.
2. **Corpo**: 80 a 200 Hz, até 150 ms. É o que se sente.
3. **Prédio**: a primeira parede volta em `2 × distância ÷ 343` segundos. Rua estreita, 40 a 70 ms; Paulista, 180 a 250 ms.
4. **Cauda**: 2 a 4 s rolando quarteirão abaixo, mais escura a cada volta.

De longe, o estalo some antes do corpo, e o som chega atrasado (100 m são 0,29 s). Nunca duas gravações iguais seguidas. Sem "pew", sem subgrave de trailer.

## Carro
- Motor é gravação por faixa de giro, com pé embaixo e aliviando em camadas separadas. Popular 1.0 é áspero e se esforça; o de 6 cilindros é liso e grave; o diesel bate; o elétrico é quase só pneu.
- Pneu não é nota musical. É borracha agarrando e soltando.
- De dentro, a rua perde agudo e o carro ganha corpo. Popular isola pouco.
- Batida: pancada, chapa, vidro, coisa caindo. O silêncio logo depois faz parte do som.

## Voz e música
- A fala manda. Com alguém falando perto, a rua abaixa 4 a 6 dB sem ninguém notar.
- Música só na abertura, no menu, no rádio e em momento escolhido. A rua não tem trilha.
- Interface: cliques mecânicos gravados, curtos e baixos. Nada de bipe.

## Metas de mixagem
| O quê | Meta |
|---|---|
| Saída, média de 10 min de jogo | -20 LUFS, ±2 |
| Teto da saída | -1 dBTP, sem distorcer |
| Fala perto, a âncora | -20 LUFS |
| Paulista de dia, parado na calçada | -28 LUFS |
| Paulista de madrugada | -38 LUFS |
| Motor do jogador, por fora, em giro de cruzeiro | -24 LUFS |
| Tiro perto, instantâneo (400 ms) | 14 a 18 dB acima da rua |
| Rua depois do tiro perto | cai 12 dB em 20 ms, volta em 1,5 s |
| Rua durante fala perto | cai 5 dB em 120 ms, volta em 600 ms |
| Música do menu | -20 LUFS |

**Arquivos:** laço a -20 LUFS; som curto com pico em -1,5 dBFS (o volume relativo fica em `jogo.json`, não no arquivo). 48 kHz. FLAC para som de impacto, porque compressão com perda suja o ataque; MP3 para laço e ambiente. Os dois abrem no Chrome e no Safari. Laço tem 60 ms de folga repetida em cada ponta, então não estala mesmo se o navegador comer o começo do arquivo.

## Regras
1. Só gravação real CC0, com crédito. O que é gerado por cálculo (eco da rua, zumbido no ouvido) fica escrito como gerado.
2. Nada toca igual duas vezes seguidas.
3. Se não dá para dizer de onde vem um som, ele sai.
4. Número não aprova som. O Claude mede e não ouve; quem aprova é o Victor, em `ouvir.html`.
