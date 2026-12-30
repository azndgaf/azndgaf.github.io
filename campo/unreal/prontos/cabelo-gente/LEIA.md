# Cabelo dos dois: seco e úmido

**Desde 29/12, 19h45, estes são opção do cabeleireiro.** O cabelo dos dois na estreia está em `../cabelo-escolhidos/`.

Fotos em `fotos/`, num manequim sem rosto, luz macia de lado e contorno por trás.

| Arquivo | O que é |
|---|---|
| `ela_cabelo_seco.abc`, `ela_cabelo_umido.abc` | longo (40 cm), escuro, solto; raiz levantada, onda larga, franja comprida que abre no olho e volta na maçã, fio solto caindo no rosto. 42 mil fios + 6 mil curtos |
| `ele_cabelo_seco.abc`, `ele_cabelo_umido.abc` | cheio, 9 a 11 cm em cima, lateral de 2 a 4 cm sem raspar, jogado para trás com o dedo, umas mechas na testa. 47 mil fios + 4 mil curtos |

Seco e úmido saem das **mesmas guias**: troque um pelo outro na chuva sem mudar o penteado. A linha do cabelo já nasce **1,2 cm mais baixa**, com fio fino na borda.

## Importar
Plugins *Groom* e *Alembic Groom Importer*; rotação 0, escala 1 (cm, x lado, y frente, z alto, origem no meio dos olhos). Se vier deitado, X = 90. Grupo 0: cabelo; grupo 1: fio curto e solto (sem sombra, se pesar). A guia a Unreal gera.

## Adaptar à cabeça do MetaHuman
1. Escala do groom = largura do crânio dele, acima da orelha, dividida por **13,3 (ela)** ou **15,0 (ele)**, em cm. Origem no meio dos olhos.
2. Crie o *Groom Binding* com a cabeça: ele assenta cada raiz no couro. Uma folga de até 5 mm some; acima disso o fio boia ou some.
3. **Para ficar exato:** rode `mede_cranio.py` na cabeça escolhida e mande o `.json` (só distâncias) para `campo/gente/`. Eu refaço os quatro sobre aquele crânio, com a mesma forma.

## Couro
Escureça a pele debaixo do cabelo com a cor dele, uns 50%, sumindo 1 cm antes da linha. Sem isso a risca aparece branca e o cabelo parece ralo.

## Material
| | melanina | vermelho | rugosidade | brilho |
|---|---|---|---|---|
| Ela, seco / úmido | 0,92 | 0,30 | 0,32 / 0,18 | baixo / médio |
| Ele, seco / úmido | 0,88 | 0,35 | 0,36 / 0,20 | baixo / médio |

No úmido, escureça a cor uns 20%. Física: só no grupo 0 e só na ponta; raiz com rigidez alta, senão o volume cai.

**Ainda não:** nada testado na Unreal, nem o eixo nem o custo. Se pesar na RTX 2060, baixe a densidade do grupo 0 para 60% e engrosse o fio 1,3 vez. Feito por conta, sem foto de ninguém; couro do Human Base Meshes 1.4.1 (CC0).
