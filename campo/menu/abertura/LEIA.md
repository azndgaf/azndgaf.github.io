# Abertura (pedido do Victor, 27/12, 22:42 a 22:59). Substitui `campo/menu/carregamento`

Sequência: tela preta; "Escrito por Victor Asen" pichado letra por letra em branco, com som de spray; sirene e clarão vermelho e azul passam; ele foge cruzando na frente das letras; a latinha cai, rola e para com o rótulo "Produção: Asen Studios"; a batida do tema cai em 20 s e entram as artes com zoom leve de 4,5 s e fade preto, em ordem sorteada sem repetir; quando tudo carregou, o logo com as duas munições.

## Uso no jogo
- Um clique antes é obrigatório (o navegador só libera som assim). `await ABERTURA.toca()` termina com o logo na tela.
- `ABERTURA.progresso(0 a 1)` enche o pente. `ABERTURA.pronto()` só quando tudo carregou E a primeira cena já foi desenhada.
- `window.JOGO = 1` antes do script desliga a demonstração. Carregar o jogo em paralelo com a abertura; se pesar, segurar o trabalho grande até os 20 s.
- `tema.mp3` ainda não está aqui: é "Midnight Rain on the Avenida", o Victor vai mandar. O código acha sozinho a virada da batida e encaixa em 20 s.

## Origem das peças
- Letras: eixo dos traços da fonte Pixo Reto SP, de Bruno Corrente, SIL OFL. Pôr em CREDITOS.md.
- Corredor: avatar e corrida capturada da Microsoft Rocketbox (MIT), a mesma biblioteca das pessoas do jogo. Capuz, mochila e latinha feitos aqui.
- Queda da latinha: simulada no Jolt (`lata.mjs`) e gravada.
- Artes: Gemini, com escudos e jaqueta corrigidos aqui para não lembrar marca de verdade. As de cenário completo com moldura foram reprovadas pelo Victor: não usar.
- `gera.py` monta o index.html. Som todo sintetizado; não ouvi, falta o ouvido do Victor.
- Testado em placa simulada, 640x360 e 1280x720. Falta medir quadros por segundo nos computadores do Victor; a página baixa a resolução sozinha se pesar.
