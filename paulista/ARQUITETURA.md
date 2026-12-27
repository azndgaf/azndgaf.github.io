# Arquitetura

Página estática, sem servidor e sem etapa de build: `index.html` carrega `js/main.js`
como módulo e o three.js 0.160.0 pelo jsDelivr (WebGL 2).

## Como rodar e publicar

- **Rodar no computador**: abrir um servidor de arquivos na pasta `paulista/` (por exemplo `python3 -m http.server`) e abrir `http://localhost:8000/`. Abrir o `index.html` direto do disco não funciona, porque módulos precisam de servidor.
- **Publicar**: qualquer commit na branch `main` que mexa em `paulista/` é publicado pelo GitHub Pages em https://azndgaf.github.io/paulista/ em cerca de um minuto.

## Ferramentas de teste

Parâmetros no endereço (podem ser combinados):

| Parâmetro | Efeito |
|---|---|
| `ir=masp` | começa num ponto de teleporte: `masp`, `vao`, `fiesp`, `trianon`, `aerea` |
| `num=1811` | vai para a calçada em frente a esse número da avenida, olhando para a fachada (ímpar = lado do Trianon, par = lado do MASP) |
| `x=`, `y=`, `z=` | posição em metros **da cena** (ver o sistema de coordenadas); `y` é opcional. Atenção: o x da cena é o inverso do x dos dados brutos do OpenStreetMap |
| `yaw=`, `pitch=` | direção do olhar **em graus, não em radianos** (dentro do código o valor é convertido). `yaw=0` olha para o lado do Trianon (z negativo); `yaw=180` olha para o lado do MASP; `yaw=90` olha para x negativo; `pitch` positivo olha para cima |
| `drone=1` | começa voando |
| `modo=` | `noite`, `vivo`, ou um teste: `sol`, `nublado`, `garoa`, `temporal`, `tarde`, `seca`, `neblina` |
| `hora=14:30` | hora simulada de São Paulo para a posição do sol (vale no Ao vivo e nos testes) |
| `q=low` / `med` / `ultra` | trava o preset |
| `res=100` | trava a resolução nessa porcentagem (sem resolução dinâmica) |
| `auto=0` | desliga a qualidade automática |
| `entrar=1` | pula a tela inicial |
| `hud=0` | esconde os painéis (para captura de tela) |
| `debug=1` | abre o painel de depuração |
| `bench=1` | roda o benchmark ao abrir |
| `diag=1` | roda o diagnóstico ao abrir |
| `sem=folhas,msaa` | desliga partes para medir o custo: `reflexo`, `bloom`, `efeitos`, `aa`, `pos`, `chuva`, `halos`, `ceu`, `folhas`, `troncos`, `fachadas`, `carros`, `pedestres` |
| `mouse=livre` | nunca trava o ponteiro; arrastar gira a câmera e os botões ficam sempre clicáveis |

Exemplo: `?entrar=1&mouse=livre&debug=1&x=-88&z=-15.5&yaw=29&modo=seca&q=ultra&res=100`

Teclas: WASD anda, **setas giram a câmera**, Shift corre, F drone, Q/E desce e sobe, 1 a 5
teleporte, N noite de chuva, L ao vivo, C próximo clima de teste, O/P hora -1/+1, T trava ou
destrava a qualidade, 7/8/9 Baixa/Média/Ultra, G painel de depuração, B benchmark, H esconde
os painéis, U grava na barra do navegador o endereço da vista atual, M ou Esc solta o mouse,
Shift+B roda o diagnóstico.

Benchmark (tecla B ou `bench=1`): passa pelos cinco pontos de teleporte em Ultra, Média e
Baixa, com a resolução travada em 100%; cada ponto aquece 1,3 s e mede 3,6 s. Mostra fps
médio, fps mínimo (pior 1% dos quadros) e, quando o navegador permite, o tempo de GPU por
quadro, que é o número certo para comparar quando o fps encosta na taxa do monitor. Se a aba
perder o foco durante o teste, o resultado sai marcado como inválido. Os números ficam
também em `window.__bench`.

Diagnóstico (Shift+B ou `diag=1`): em dois pontos (MASP e Trianon), no preset atual e com a
resolução em 100%, mede a cena inteira e depois com **uma parte desligada por vez**. A queda
no tempo de GPU de cada linha é o custo daquela parte. Mostra também o tempo de CPU por
quadro e a mediana do intervalo entre quadros. Os números ficam em `window.__diag`.

"100%" de resolução significa a imagem interna do preset: até 2,07 megapixels (1080p) no
Ultra, 1,45 na Média e 0,95 na Baixa, qualquer que seja a densidade do monitor. Acima disso a
imagem é ampliada pelo navegador, com filtro de nitidez no último passe.

## Sistema de coordenadas

- Unidade: 1 = 1 metro. Eixo **y** para cima.
- Eixo **x** ao longo da avenida, crescendo de Paraíso para Consolação (rumo de 312 graus a partir do norte). **x = 0 é o centro do MASP** (número 1578).
- A numeração da avenida é métrica: `x = número do imóvel - 1578`, com erro de poucos metros.
- Eixo **z** atravessa a avenida: **z > 0 é o lado do MASP** (números pares, Bela Vista); **z < 0 é o lado do Trianon e da FIESP** (ímpares, Jardins).
- Os dados brutos do OpenStreetMap chegam com o x invertido (x do dado = -x da cena); a conversão é feita uma vez, em `fromOSM()`. Exemplo: o Parque Trianon vai de -118 a 45 nos dados e de -45 a 118 na cena; o café e a ótica que nos dados estão em x = 60 a 105 ficam em x = -60 a -105 na cena (números 1518 a 1473, lado ímpar).
- De pé no MASP olhando para o Trianon, a Consolação (x positivo, números maiores) fica à direita, como na avenida real.
- Faixas do eixo z (constante `L` em `js/shared.js`): canteiro central até 2 m, pista até 13,8 m, calçada até 24 m (linha dos prédios).

## Módulos

| Arquivo | Papel |
|---|---|
| `js/shared.js` | Constantes do trecho (medidas, ruas transversais, cruzamentos, parque, MASP), pontos reais (`POIS`, `BANCAS`, `METRO`, `BUS`), uniforms globais `U` (tempo, neblina, sol, chuva, vento), trechos de GLSL compartilhados (ruído, luz de poste, LED, neblina) e utilitários de geometria |
| `js/osm.js` | Plantas dos prédios do OpenStreetMap, como texto |
| `js/city.js` | Atlas de marcas fictícias, shader de fachada (janelas com interior mapping, térreos de loja, letreiros), prédios a partir das plantas, MASP, FIESP, Trianon, mobiliário, árvores |
| `js/ground.js` | Chão: reflexo plano do asfalto, poças, faixas, calçadas e canteiro elevados |
| `js/atmos.js` | Céu, halos de luz, cones dos postes, chuva em camadas, respingos, vapor |
| `js/life.js` | Semáforos, veículos, pedestres, helicóptero |
| `js/env.js` | Hora e tempo: posição do sol, modos fixos, modo Ao vivo (Open-Meteo), transição suave e envio para os shaders |
| `js/main.js` | Renderizador, pós-processamento, qualidade e resolução dinâmica, jogador (a pé e drone), som, laço principal, textos da tela |

Fluxo de um quadro: `env.update` (ambiente) → relâmpago → jogador → `life.update` →
`atmos.update` → `composer.render` (cena, limite de brilho, bloom, efeitos de lente, saída).

## Formato dos dados

- **Planta de prédio** (`osm.js`): registros separados por `;`, cada um `nome|andares|altura|x,z x,z ...` (vértices do contorno, em metros).
- **Ponto de comércio** (`POIS`): `[x, lado, categoria, meia largura, marca opcional]`. Categorias: 0 banco, 1 bar ou restaurante, 2 farmácia, 3 roupa, 4 loja geral, 5 café ou doce, 6 lanchonete, 7 serviços, 8 portaria. Lado: 1 = MASP, -1 = Trianon.
- **Mobiliário** (`BANCAS`, `METRO`, `BUS`): `[x, lado]`.
- **Marca** (`BRANDS` em `city.js`): `[nome, cor de fundo, cor da marca, símbolo]`. Os 32 primeiros índices são 4 por categoria; do 32 em diante a categoria é `(índice - 32) mod 8`.
- **Estado do tempo** (`env.js`): altura e azimute do sol, nuvens, chuva, chão molhado, vento, neblina, trovoada. Tudo o que a cena mostra é derivado desse estado.
- **Assets baixados** (`assets/manifest.json`): um registro por arquivo, com origem, autor e licença.

## Caminho de expansão: a grade da cidade

Decidido pelo Victor em 27/12/2026 e ainda **não implementado**; fica aqui para que nada
novo seja construído contra isso.

- **Grade**: plano métrico local ancorado no MASP (leste e norte, em metros), dividido em chunks quadrados de tamanho fixo (250 m como referência). Identificador do chunk pela posição na grade, por exemplo `c_+02_-01`.
- **Arquivo por chunk**: `dados/<id>.json` com prédios, ruas, pontos, árvores e mobiliário, sempre gerado pelo mesmo script a partir do OpenStreetMap.
- **Sistema da avenida** (x ao longo, z atravessado, girado 312 graus em relação ao norte): passa a ser só uma transformação sobre a grade, usada pelo que é próprio da Paulista (numeração, canteiro, postes).
- **Manifesto por bairro**: limites, hero assets, registro de marcas, perfil de movimento por horário, checklist de fidelidade.
- **Três anéis de carregamento**: perto com tudo; meio com LODs e sem interiores; longe só com volumes e luzes.
- **Prova do caminho**: um chunk de teste da Alameda Santos, só com volumes, para validar grade e streaming antes de qualquer bairro novo.
- **Ordem**: avenida inteira (Praça Oswaldo Cruz à Rua da Consolação); paralelas e transversais imediatas; Jardins e Bela Vista; Paraíso e Higienópolis; Centro, Liberdade, Ibirapuera e Pinheiros. Um bairro só abre quando o anterior fecha com benchmark dentro do orçamento e checklist conferido.

## Preparação para crescer (pedido 7)

O que já ajuda:
- Todo o trecho é descrito por dados (`shared.js` e `osm.js`); o código que constrói não tem coordenada de prédio escrita à mão, fora os hero assets (MASP, FIESP, Trianon, Pietro Maria Bardi).
- As marcas são um registro único, escolhido por posição ao longo da calçada, e servem para qualquer rua.
- Luz dos postes, neblina e tempo são globais, calculados no shader; não dependem do tamanho do mapa.

O que falta, e o que não fazer para não atrapalhar:
- **Chunks**: hoje a cidade é montada de uma vez em poucas malhas grandes. Para outros bairros, cada chunk (por exemplo 200 x 200 m) precisa montar e descartar as próprias malhas por distância. Regra desde já: nada novo deve depender de `x` entre -340 e 340.
- **Gerador de trecho**: script que recebe um retângulo de latitude e longitude, consulta o OpenStreetMap e escreve os arquivos de dados de um chunk no formato acima.
- **Chão**: o shader do chão tem o parque e a praça do MASP escritos dentro dele; isso precisa virar dado (máscaras por chunk).
- **Postes**: a luz assume postes a cada 32 m numa avenida reta ao longo de x; ruas em outras direções vão precisar de uma lista de luzes por chunk.
- **Hero assets por região**: Paulista (MASP, FIESP, Trianon, Pietro Maria Bardi, entradas do metrô, bancas, pontos de ônibus). As próximas regiões entram nesta lista.
