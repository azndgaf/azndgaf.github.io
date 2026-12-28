# Quatro hatches que parecem o mesmo carro: coluna, vidro e capô

`quatro-iguais.png` põe os quatro perfis de hoje um sobre o outro. A Cidade tem razão: três são quase a mesma linha.

**Hoje** foi medido na malha, em milímetros. **Alvo** é estimativa minha: olhei fotos dos carros reais em três quartos, sem régua e sem vista lateral pura. Serve para separar as silhuetas, não como medida de ficha.

## 1. Linha de baixo do vidro (altura do chão: frente / coluna B / fim)

| Carro | Hoje | Alvo | O que se vê a 20 m |
|---|---|---|---|
| `tor-quintal` | 977 / 1016 / 1031 | 970 / 1000 / 1045 | sobe pouco e dá um gancho para cima na janelinha |
| `tor-terceirao` | 945 / 978 / 997 | 945 / 950 / 955 | reta, na horizontal: carro mais velho e mais baixo de cintura |
| `druida` | 947 / 986 / 1008 | 940 / 955 / 990 | quase reta, com o canto de trás arredondado |
| `421` | 995 / 1042 / 1076 | 985 / 1040 / 1110 | sobe forte até o fim: o vidro de trás fica pequeno |

## 2. Coluna de trás (do fim do vidro lateral à traseira, a 1.150 mm do chão)

| Carro | Hoje | Alvo | Janelinha depois da porta |
|---|---|---|---|
| `tor-quintal` | 362 | 330 | sim, pequena, em gancho |
| `tor-terceirao` | 338 | 240 | sim, grande e em pé: é o mais envidraçado |
| `druida` | 350 | 520 | **não**: o vidro acaba dentro da porta e a coluna é larga e lisa |
| `421` | 598 | 600 | não: já está certo |

## 3. Capô (altura no meio, a 100 / 400 / 700 mm do bico)

| Carro | Hoje | Alvo | Desenho |
|---|---|---|---|
| `tor-quintal` | 716 / 846 / 906 | 735 / 860 / 915 | alto e redondo |
| `tor-terceirao` | 695 / 809 / 857 | 700 / 785 / 835 | baixo, comprido e chapado |
| `druida` | 688 / 815 / 870 | 660 / 800 / 880 | curto, cai de uma vez no bico |
| `421` | 744 / 884 / 934 | 765 / 895 / 945 | o mais alto dos quatro |

## Se só der para mexer numa coisa em cada um

1. `druida`: tirar a janelinha e engrossar a coluna. É a maior diferença e hoje está errada na minha ficha.
2. `tor-terceirao`: pôr a linha do vidro na horizontal.
3. `421`: levantar o fim da linha do vidro.
4. `tor-quintal`: não mexer; ele é a referência do molde.

## Onde cada coisa mora

- Linha do vidro: `curvas['capo']` entre o para-brisa e a traseira, porque `cint` em `monta` lê essa curva. É por isso que os quatro saem iguais: `projeta` só estica a mesma curva do molde.
- Fim do vidro e janelinha: `dlo` (`fim`, `ponta`, `quebras`), na ficha.
- Capô: a mesma `curvas['capo']`, da base do para-brisa para a frente.

Fotos olhadas (Wikimedia Commons): `VW Gol 2009 front.jpg`, `VW Gol G3 and G4 Argentina.jpg`, `Volkswagen Gol 1.6.jpg`, `Chevy Celta 5dr facelift.jpg`, `Hyundai HB20 06 2016 BSB 2593.jpg`.
