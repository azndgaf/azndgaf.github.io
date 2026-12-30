# O sobrado, em metros por dentro (campo/palmeiral/SOBRADO.md). x da esquerda para a direita de quem entra, y da rua para o fundo.
W, FUNDO, H, H2, Z2 = 3.40, 8.00, 2.58, 2.50, 2.70      # largura, fundo, pé-direito de baixo e de cima, piso de cima (laje de 12 cm)
YS, YC = 4.75, 4.90      # fim da sala, começo da cozinha
PF, JF = (.30, 1.10, 2.10), (2.10, 3.10, 1.02, 2.06)      # rua: porta e janela
VC = (.25, 1.20, 2.10)      # vão sem porta da sala para a cozinha
PZ, JZ = (.34, 1.14, 2.10), (1.60, 2.70, 1.42, 2.04)      # fundos: porta e janela da cozinha
ES = dict(x0=2.60, x1=3.40, y0=.95, n=15, e=.18, p=.23)      # escada: 15 espelhos de 18, 14 pisos de 23
YE = ES['y0'] + 14 * ES['p']      # 4,17: onde a escada chega
YL = 1.46      # beira da laje em cima do começo da escada: 10 cm antes da planta, para sobrar 2,05 m no terceiro degrau
CH = .08      # chanfro de baixo dessa beira
XQ, YQ, YN = 2.50, 3.40, 1.36      # quarto da frente: parede da escada, parede do corredor, fundo do nicho
YB0, YB1, XB, XC = 3.54, 5.00, 1.45, 1.60      # banheiro e corredor
YF = 5.15      # quarto dos fundos começa
PQ1, PQ2, PBN = (1.66, 2.42, 2.10), (2.30, 3.06, 2.10), (4.19, 4.85, 2.10)      # portas de cima: quarto da frente, quarto dos fundos (em x) e banheiro (em y)
JQ1, JQ2 = (.70, 2.10, 1.00, 2.10), (1.15, 2.15, 1.02, 2.06)      # janelas de cima: rua (a janela em si é da Obra, prontos/palmeiral-frente/janela_cima) e quintal (z do piso de cima)
CL = (.38, 1.08, 3.92, 4.62)      # claraboia do banheiro
YM = 12.35      # muro do fundo do quintal
