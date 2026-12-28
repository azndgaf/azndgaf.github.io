# Abertura (pedido do Victor, 27/12, 22:42 a 22:59). Substitui `campo/menu/carregamento`

Sequência: tela preta; "Escrito por Victor Asen" pichado letra por letra em branco, com som de spray; sirene e clarão vermelho e azul passam; ele foge cruzando na frente das letras; a latinha cai, rola e para com o rótulo "Produção: Asen Studios"; a batida do tema cai em 25,4 s e entram as artes com zoom leve de 4,5 s e fade preto, em ordem sorteada sem repetir; quando tudo carregou, o logo com as duas munições.

## Uso no jogo
- Um clique antes é obrigatório (o navegador só libera som assim). `await ABERTURA.toca()` termina com o logo na tela.
- `ABERTURA.progresso(0 a 1)` enche o pente. `ABERTURA.pronto()` só quando tudo carregou E a primeira cena já foi desenhada.
- `window.JOGO = 1` antes do script desliga a demonstração. Carregar o jogo em paralelo com a abertura; se pesar, segurar o trabalho grande até os 25 s.
- `tema.mp3` é o tema oficial, "Midnight Rain on the Avenida" (2:44), feito pelo Victor no Gemini e aprovado por ele. A batida entra em 25,40 s e a cena foi casada com isso: letras até 14,4 s, sirene, latinha aos 16,5 s no trecho quieto, câmera chega com as cordas, primeira arte na batida. Confirmar os termos do Google antes de vender o jogo.

## Origem das peças
- Letras: eixo dos traços da fonte Pixo Reto SP, de Bruno Corrente, SIL OFL. Pôr em CREDITOS.md.
- Corredor: avatar e corrida capturada da Microsoft Rocketbox (MIT), a mesma biblioteca das pessoas do jogo. Capuz, mochila e latinha feitos aqui.
- Queda da latinha: simulada no Jolt (`lata.mjs`) e gravada.
- Artes: Gemini, com escudos e jaqueta corrigidos aqui para não lembrar marca de verdade. As de cenário completo com moldura foram reprovadas pelo Victor: não usar.
- `gera.py` monta o index.html. Som todo sintetizado; não ouvi, falta o ouvido do Victor.
- Testado em placa simulada, 640x360 e 1280x720. Falta medir quadros por segundo nos computadores do Victor; a página baixa a resolução sozinha se pesar.
