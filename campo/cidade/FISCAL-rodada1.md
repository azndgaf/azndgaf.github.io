# Fiscal da imagem: MASP e Augusta contra foto real
28/12/2026, 06h10. Compare sempre a mesma câmera de `campo/luz/prova/cameras.json`. As referências são fotos de licença livre, só olhadas e medidas; endereços no fim.

**O que eu olhei:** `campo/obra/fotos/no-jogo.jpg` (05h51), `campo/luz/prova/masp-*-15h.jpg` (05h41) e, para a Augusta e a noite, fotos que eu tirei da cena da Obra no commit `a3daae1`, com a luz do `ver.html`, sem a Luz por cima. As câmeras da Augusta ainda não existem na prova da Luz.
**Como medi:** luz linear, dividida por um branco ou pelo asfalto da mesma imagem. A curva da câmera entra na conta: confie na ordem de grandeza, não na segunda casa.

## Os cinco que mais denunciam, no conjunto
1. **Faixa de concreto no meio da fachada do MASP: não existe.** O vidro real sobe contínuo e só uma barra escura fina separa os dois andares; a laje fica atrás do vidro. (Obra)
2. **Montante claro.** O real é grafite quase preto: 0,01 do branco. O nosso é cinza-claro e some. É ele que desenha a fachada. (Obra)
3. **Noite ao contrário.** Na foto a rua é clara e o céu e as janelas são escuros. No nosso é o oposto: ver `dados/noite-paulista.json`. (Luz)
4. **Mata baixa e rala.** Vê-se o horizonte entre os troncos. A real é parede verde fechada, mais alta que a laje do museu. Dado pronto em `masp-arvores.json`. (Obra)
5. **Rua sem gente, carro e coisa.** Nas fotos reais não há um quadro sem pessoa. (Gente, Sistemas)

## MASP
### 1. Frente
1. Tirar a faixa de concreto entre os andares; pôr barra de 8 a 10 cm, grafite, e a laje atrás do vidro.
2. Montante e barra em grafite `#17181a`, com 7 a 9 cm de frente e uns 15 de fundo, para fazer sombra no vidro.
3. Persiana: a cor clara está certa. O recorte não: na foto ela desce **inteira por painel**, e o vizinho está ou não aberto. Em degraus a meia altura parece remendo.
4. O vidro reflete **um prédio e nuvem de verdade**, com quina que atravessa vários painéis. O nosso reflete fumaça sem forma.
5. Grade de ventilação preta em 3 ou 4 painéis na base do andar de baixo.
### 2. Canteiro
1. Falta o mastro de luz, o totem de semáforo e o de nome de rua. São as maiores verticais da foto real.
2. **Vermelho: tábua HORIZONTAL**, de 20 a 25 cm, emenda saltada que pega luz, tinta com brilho. A Obra está certa, e a tábua vertical do Materiais não. Mas o nosso relevo é fraco demais e tem escorrido escuro vertical que a foto não mostra: tire o escorrido, triplique o relevo, rugosidade por volta de 0,35.
3. (Luz) Sol e sombra no pilar: na foto a sombra tem 8% da claridade do sol; na cena da Obra, de 7 a 11%, certo; com a Luz, 22%, lavado. A sombra perdeu força no assado.
4. Asfalto liso demais e com remendos de contorno preto, iguais. O real tem trilha escura de óleo no meio da faixa e pneu claro dos lados.
5. Prédio de fundo com janela em grade: a ficha dos 80 resolve.
### 3. Vão
1. Chão claro e azulado. O real é paralelepípedo marrom-escuro: 6% do branco, contra 18% na Luz e 28% no jogo. Tom quente, vermelho > verde > azul.
2. Forro frio. O real é **ocre**, da luz que volta do chão: `#ad9077`, contra `#776d69` nosso. A tábua do forro está ótima.
3. Fora da sombra, na esplanada: musgo e grama na junta, mancha escura úmida, giz colorido.
4. Vidro do elevador com mancha verde grande: parece defeito. Real é vidro limpo com adesivo e reflexo.
5. Vazio: falta gente sentada na mureta e no chão, vigia, fila.
### 4. Vão para a rua
1. A linha de árvores tem a mesma altura, a mesma forma e o céu por baixo.
2. Verde-limão e claro no fundo, por estar queimado pela exposição; na foto a mata é escura, com três ou quatro copas ao sol.
3. Falta tudo entre a mureta e a mata: carro, ônibus, ponto, gente. O fundo da foto é movimento.
4. Balizadores iguais, um a cada passo, sem nenhum torto.

## Augusta
### 5. Esquina de cima (571; 17)
1. **Duas caixas lisas e um tapete sem textura no chão.** É a borda da cena de teste. No jogo, a cidade antiga cobre? Alguém precisa olhar daqui. (Dev)
2. Meio da rua vazio. A foto da mesma esquina tem mais de dez pessoas, ônibus, carros e placa em todo canto.
3. Poste só com fio: faltam adesivo, transformador, semáforo de dois focos, placa dobrada.
4. Parede cinza sem térreo do lado direito.
### 6. Cantina
1. De dia a fachada na sombra está escura demais, parece noite. Falta a luz do céu e do chão.
2. **Pessoas borradas dentro**, com rastro. É a primeira coisa que o olho acha. (Interiores)
3. Loja real grita: cardápio em cavalete, preço, adesivo no vidro, toldo com marca, fio, câmera, alarme. A nossa tem um letreiro.
4. Laterais da vitrine em branco chapado.
5. **Calçada:** mosaico em zigue-zague preto e branco. As fotos deste trecho mostram bloco cinza-escuro de 20 x 10 cm, com guia de granito gasta. Já estava em `calcada-inventario.json`.
### 7. Calçada
1. O mosaico acima, em primeiro plano.
2. Rua vazia, e as portas de aço todas do mesmo tamanho.
3. Asfalto com um remendo por carro de distância, todos retangulares.
4. O lado de lá tem árvore demais, igual e alinhada.
### 8. Esquina de baixo
1. Parede azul cega de 6 m de altura na esquina. Térreo de esquina em São Paulo é bar, farmácia ou banco, com porta nas duas ruas.
2. Cortina branca toda igual e rasgada nas janelas do sobrado.
3. Tapume verde e fim de rua à mostra.
4. Falta: semáforo de pedestre, placa azul de rua na altura do olho, orelhão ou caixa com cartaz, gente esperando.
**Certo aqui:** asfalto. Dividido pela faixa branca dá 0,28 na foto e 0,28 no nosso.

## O que já convence
Forro do vão, volume e posição do museu, concreto da laje, asfalto da Augusta, tampas da calçada e a cor da persiana.

## Fotos olhadas (Wikimedia Commons; nenhuma está no repositório)
MASP 2009 (Rodrigo Soldon, CC BY 2.0) · Vão Livre 02 e 03, 2014 (andre savastano, CC BY-SA 2.0; a 03 tem filtro quente, pesei menos) · MASP-Noite 2015 (Kaio Guedes, CC BY-SA 4.0) · Avenida Paulista 33, 2017 (Wilfredo Rodríguez, CC BY-SA 4.0) · Rua Augusta 2015 e 2017 e banca 2016 (Wilfredo Rodríguez, CC0) · Augusta esq. Luís Coelho 2009 (FrancisW, CC BY-SA 3.0) · Rua Augusta 2017 (Guilherme B Alves, CC BY-SA 4.0) · e as já citadas no CREDITOS.md.
