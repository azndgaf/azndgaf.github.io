# Levantamento de campo

Anotações do que existe em cada rua, lote a lote, feitas olhando o Street View e o mapa. É a camada de acabamento que entra por cima do mapa gerado por dados abertos.

## Regras

- É só referência de forma, medida, material e cor da arquitetura. **Nenhuma imagem do Google é guardada aqui** nem vira textura.
- Marcas de empresa não são registradas: no jogo elas são fictícias, com cores próprias. Museu, parque, metrô e órgãos públicos mantêm o nome.
- Mural e grafite entram como "há um mural aqui"; a arte no jogo é original.
- Medidas são estimativas pela proporção com portas e pessoas. A posição final de cada lote vem dos contornos do mapa aberto.

## Arquivos

| Arquivo | Conteúdo | Cobertura |
|---|---|---|
| `paulista.json` | Avenida Paulista, lote a lote, dos dois lados | de 640 m antes do MASP (parcial até 300 m) até 790 m depois, sentido Consolação |
| `comercios-paulista.json` | 470 pontos do OpenStreetMap ao longo de toda a Avenida Paulista: tipo de comércio ou equipamento, posição em metros e coordenada | a avenida inteira, 85 m para cada lado |
| `vestuario.json` | Guarda-roupa do pedestre: peças por temperatura, chuva, hora, dia e perfil de pessoa | a cidade toda |
| `sinalizacao-e-pixo.md` | Placa de rua no padrão da CET, nome da rua na tela, minimapa giratório e regras da pixação com grupos inventados | a cidade toda |
| `menu/` | Título, capa e menu do jogo: especificação (`LEIA.md`) e protótipo que roda (`index.html`) | o jogo |
| `fisica-rodas-agua.md` | Rodas, capacete, pintura, asfalto com relevo e poças, física de pessoas e veículos | o jogo |
| `interacao-celular-armas.md` | Voz do jogador, diálogo em três etapas, gente ao telefone, celular com aplicativos, denúncia de crime, armas e comerciante | o jogo |
| `relevo-paulista.json` | Altitude e inclinação: Paulista e quatro linhas perpendiculares (Augusta, museu, Brigadeiro, Consolação), primeira estimativa | 1,5 km para cada lado da avenida |
| `primeira-pessoa-controles-radio.md` | Primeira pessoa com corpo, mira e mouse, rádio do carro e aplicativo de música | o jogo |
| `fisica-musculos.md` | Músculos, equilíbrio, limites anatômicos, formas de colisão, custo e conserto dos pontos fracos da v39 | o jogo |
| `dano-veiculos.md` | Carro em peças independentes, lataria que amassa por energia e rigidez, dano funcional, etapas e testes | o jogo |
| `som.md` | Som de motor por modelo e por carro, buzinas únicas, pneu, batida, espaço e custo | o jogo |
| `cabelo-e-roupa-ao-vento.md` | Física de cabelo e roupa: vento, chuva, molhado, custo e teste | o jogo |
| `dano-pessoas.md` | Atropelamento, soco, chute, queda, lesão e objetos de rua físicos e destrutíveis | o jogo |
| `vida-na-rua.md` | Quantidade de pedestres, concentrações por hora e chance, variedade por pessoa | o jogo |
| `LOTE-PENDENTE.md` | O que ainda não foi enviado ao Claude que programa (lote em formação) | |
| `PENDENTE.md` | O que falta levantar, na ordem | |

## Formato de um lote

- `rua`, `lado` (`par` ou `impar`)
- `x0_m`, `x1_m`: começo e fim do lote em metros ao longo do eixo da rua, a partir da origem dada em `georreferencia`
- `centro_lat`, `centro_lng`: coordenada aproximada do meio do lote, para achar no mapa
- `tipo`: o que é o térreo ou o lote (torre recuada, loja, parque, rua transversal...)
- `tem_loja_de_rua`: se há loja abrindo para a calçada
- `descricao`: forma, altura, material, cor, marquise, o que há no recuo e na calçada
- `visto_em`: data da observação
- `confianca`: `alta` (visto de perto), `media` (visto do eixo da rua), `baixa` (visto de longe ou encoberto)

## Como consultar

No repositório do jogo: `git fetch origin campo` e `git show origin/campo:campo/paulista.json`.
| `dirigibilidade-e-motos.md` | Carro quicando na guia, dirigibilidade, motos pilotáveis (3 tipos, nomes fictícios) |
| `rodas-medidas.md` e `ferramentas/roda_check.py` | Medida do desalinhamento de cada roda em cada modelo (Voyage: dianteiras esterçadas 30° na origem) e conserto |
| `distancia-e-sumico.md` | Carros ao longe: degraus de modelo, troca sem corte, sumiço distante |
| `expansao-cidade.md` | Ordem para expandir: blocos, Consolação, Brigadeiro, Paraíso, Augusta |
| `qualidade-blender.md` | Esteira do Blender: capacete, carros, texturas assadas, portão de qualidade |
| `sons-reais.json` | 67 gravações reais em domínio público (motor, freio, pneu, ônibus, moto, cabine, batida) |
| `personagem.md` | Criação de personagem realista, com rosto esculpido ao vivo |
| `gente-ao-longe.md` | Pessoas distantes com caminhada de verdade, limite de 300 pessoas |
