# A planta da Farmácia Anchieta. Metros: X para a direita de quem olha da rua, Y para dentro, Z para cima. A frente dá para a Rua do Conjunto, no Palmeiral, lado norte.
X0, X1, Y0, YF, YE, PD = -5.973, 3.627, .36, 8.80, 13.20, 3.40      # paredes, frente, divisória, fundo, pé-direito (laje pintada)
XC = (X0 + X1) / 2      # meio da frente: é a origem dos arquivos
VAOS = ((-5.62, -2.80), (-2.42, .38), (.76, 3.34)); VH, YG = 2.72, .20      # três vãos com grade de enrolar, altura, eixo da grade
PORTA_SALA = (-1.42, -.62, 2.10); PORTA_ESTOQUE = (-3.10, -2.26, 2.10); FUGA = (12.10, 12.95)      # FUGA: porta dos fundos, que dá na viela de serviço
BALCAO = (-.55, 2.85, 6.50, 7.06, .985); PASSA = (2.85, 3.60); ARM = (.02, 2.74, 8.785, 2.58); GEL = (3.225, 8.775, .62, .58, 1.86); BAL = (3.30, 5.28); TABUA = 5.86; GLOBOS = ((-.05, 6.62), (1.15, 6.62), (2.35, 6.62)); CALHAS = ((-3.6, 2.3), (-3.6, 5.6), (.9, 2.3), (.9, 4.75))
LADR = (-2.173, 3.20)      # o ladrilho da farmácia velha cobre de x > e y >; o resto é vermelhão
GONDOLAS = ((-3.75, 1.75, 4.75), (-1.35, 1.55, 4.55)); EST = (1.10, 7.30)      # gôndolas (x, y0, y1); estante da parede esquerda (y0, y1)
COFRE = (3.20, 11.35); MACA = (1.35, 9.35)
# por fora
YA, ZC, YG0 = .11, -.09, -2.55      # face da frente, calçada junto da parede, guia
XE = -7.33      # beira esquerda: o corredor da escada de quem mora em cima vai de XE a X0 - .15
ZL, ZTB = 3.62, 6.55      # piso do sobrado, beiral
XS = .46      # o sobrado vai de XE a XS; daí para a direita é laje aberta
