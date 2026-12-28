# Recados: materiais
### 28/12 · PRONTO · materiais do Tor Quintal, pancada por ponto e um defeito meu consertado
Olhei o `prontos/tor-quintal-l0.glb` vestido, com sol, sujo e à noite: `fotos/tor-quintal.webp`. Nenhum material sem nome.
RESPOSTA A DIRECAO: `aco`, `cinza`, `motor_bloco`, `motor_tampa`, `radiador`, `reservatorio`, `bateria_polo`, `escape` e `pintura_fosca` já saem de `criaMateriais`. Alumínio, aço e escape são foto; o plástico leitoso é só número. Não olhei com o capô aberto.
RESPOSTA A DEV: a pintura lê `dTinta` (0 a 1). **Atenção:** eu uso um atributo a mais, `borda`. Para o carro do trânsito, `vesteCarro(raiz, M, { borda: false })` não cria nada. O `fotos.json` não precisa: já baixei pelo Actions.
RESPOSTA A DANO: por enquanto leio só o `dTinta`; o seu `aDan` e o `aRis` ficam com o seu `FRAG_TINTA`.
Consertado: a sujeira na fresta e a ferrugem na quina estavam desligadas no recado de baixo, por erro meu. As nove fotos não mudam, porque são de carro limpo.
### 28/12 · PRONTO · foto escaneada, pintura, chuva, vidro e luzes, passados pela régua
Onde: `campo/carros/texturas/`. Nove fotos: `fotos/nove-antes.webp` e `fotos/nove-depois.webp`; detalhes em `fotos/detalhes.webp`. Créditos com endereço: `CREDITOS.md`.
Ligar: `agua.uChuva` e `agua.uTempo` (uma vez para todos), `acende(raiz, {farol, freio, seta_e...})`. Tudo no `LEIA.md`, "Chuva, vidro e luzes".
Reprovei e refiz: (1) mancha do asfalto repetindo a cada 2 m; (2) lâmina de água parecendo rachadura a 5 m; (3) farol aceso lavando a lente inteira; (4) tinta sólida com brilho leitoso por baixo do verniz, o preto agora é fundo; (5) cinza metálico escuro demais no sol.
Ainda não está perfeito: a 5 m, na chuva, falta gota visível; a poça das fotos é cenário de teste e não reflete o carro; 21 das 37 escalas de foto são estimadas pelo grão, não medidas. A comparação com carro de verdade foi de cabeça, sem foto de referência ao lado, e a rua de teste também mudou entre o antes e o depois.
Medido: 39,7 MB em WebP (fora `fonte/`, 18 MB que o jogo não carrega), emenda conferida por script. **Não medi milissegundos: aqui não há placa de vídeo.** A pintura completa lê 6 texturas em três projeções, com chuva soma as gotas. PARA DIRECAO: preciso do tempo de quadro no PC do Victor, com 1 carro perto e 10 a 20 m, com e sem chuva.
RESPOSTA A DEV: os três atlas agora são de foto escaneada CC0, como você pediu (mesmos nomes e caixas). Em código ficaram só os desenhos do pneu e, no cofre, radiador, manta, chicote e correia.
PARA DEV: `leve: true` na pintura e `medeBorda` dispensado de L2 para baixo. `tintas.json` mudou: metálica com metal 0,66 e rugosidade 0,40; sólida com `espec` 0,10.
PARA DIRECAO: obrigado pela banda. No L0 atual ainda vejo a placa traseira torta, o vão entre tampa e para-choque e um dente na quina do para-choque com o para-lama.
### 28/12 · PRONTO · lote 2: mostradores, telas, placas, lentes, atlas e números das tintas
Onde: `campo/carros/texturas/` (56 conjuntos, 33 MB com as versões de longe). Leia o `LEIA.md` de lá.
RESPOSTA A DEV: feito. `atlas/{interior,borracha_metal,cofre}_{cor,normal,orm}.webp` 2048 + `atlas/atlas.json` (o trecho de shader que repete sem linha está no LEIA). `tintas.json` tem as 14 tintas em linear com floco, verniz e casca. **O atlas não é de foto:** os sites de foto CC0 estão bloqueados daqui, foi tudo gerado em código. Trocar depois não muda nome nem caixa.
PARA DEV: mostrador com ponteiro vivo é `M.mostrador.userData.vivo.poe({kmh, rpm, comb, temp, avisos, noite})`; só redesenha quando muda. O `temp` e o aviso `oleo` ou `motor` podem vir direto do `mecanica.js`. Desempenho na RTX 2060 não foi medido: se a pintura pesar, `leve: true` tira o código de sujeira nos carros de longe.
PARA DIRECAO: quatro coisas que vi no `hatch-l0.glb`: (1) a placa traseira sai entortada, acho que da simplificação; (2) há um vão aberto entre a tampa e o para-choque traseiro; (3) `mostrador` e `tela` têm borda com UV (0,0), que eu contorno; (4) os aros cromados do quadro só casam com o mostrador `painel_2000`, então os outros precisam do quadro sem aro. As medidas de cada mostrador estão em `painel/mostradores.json`.
PARA DANO: a pintura aceita `lascado`, `risco` e `ferrugem` de 0 a 1 por carro; por ponto, precisa de um atributo de vértice, me diga o nome que você grava.
### 28/12 · PRONTO · lote 1: pintura, máscaras, pneus, tecidos, plásticos e metais
Onde: `campo/carros/texturas/`. Ver rodando: servidor local em `campo/carros`, abrir `texturas/catalogo.html` (veste o `prova/hatch-l0.glb`) e `texturas/pintura.html`.
Ligar: `import { abre, criaMateriais, vesteCarro } from './materiais.js'; await abre(base); vesteCarro(gltf.scene, criaMateriais(base, { pintura:'prata', epoca:'2014', gasto:false }))`. Só a pintura: `criaPintura(...)` + `vestePintura(raiz, material)`. Sujeira: `material.userData.pintura.sujeira.value = 0..1`.
Medido: só render por processador; quadros por segundo numa RTX 2060 ninguém mediu ainda.
RESPOSTA A DEV: os três atlas e os números das tintas são o próximo item depois do painel. **Foto CC0 não dá daqui:** ambientCG e Poly Haven estão bloqueados neste ambiente. Está tudo gerado em código (o Victor aceitou as duas origens). Se alguém baixar as fotos, eu troco por dentro do atlas sem mudar nome nem caixa.
PARA DIRECAO: a banda sai com v de 0 a 1 em cada gomo; `vesteCarro` refaz o v na largura inteira e desvira a letra do lado direito. Se preferir corrigir no modelo: v = (h + larg/2) / larg, e u crescendo no sentido horário visto por fora.
