# Freio, aceleração e direção com os números reais (27/12)

Medido em Node com `veiculo.js` da v53 e jolt-physics 1.1.2, pista plana e seca, passo de 1/120 s. Para repetir: `node medir.mjs ./veiculo-proposto.js`.

## Antes e depois

| carro | 0 a 100 (s): v53, proposto, **real** | máxima (km/h): v53, proposto, **real** | 100 a 0 (m): v53, proposto |
|---|---|---|---|
| Uno Mille 1.0 | 19,3 / 15,4 / **14,7** | 131 / 152 / **151 a 156** | 49,5 / 55,5 (sem ABS, trava) |
| Voyage 1.6 | 11,9 / 10,2 / **9,8** | 163 / 196 / **191** | 50,2 / 41,7 |
| HB20 1.0 | 19,1 / 15,3 / **14,5 a 15,4** | 138 / 158 / **158 a 161** | 48,3 / 42,1 |
| Logan 1.6 | 12,4 / 11,3 / **11,6** | 162 / 180 / **180** | 50,4 / 42,2 |
| Corolla Cross 2.0 | 11,2 / 9,7 / **9,8** | 188 / 200 / **195** | 52,8 / 40,5 |
| Creta 1.0 turbo | 13,1 / 12,0 / **11,6** | 167 / 179 / **175** | 55,8 / 40,7 |
| Civic | 11,9 / 10,5 / geração a definir | 171 / 203 / a definir | 52,8 / 40,1 |

Referência de freada: SUVs compactos atuais medidos pela imprensa param de 100 km/h em cerca de 35 a 39 m. O nosso número inclui a subida do pedal. Não achei medição confiável para cada um destes modelos.

## O que estava errado
1. **Atrito escondido**: a biblioteca aplica por padrão um amortecimento nas rodas e no motor (`mAngularDamping`) que comia potência. Por isso todos eram fracos e a final ficava baixa.
2. **Mesmo freio para todos** (1700 N·m). O Corolla Cross de 1,5 t freava com o freio do Uno.
3. **ABS que soltava demais** e pneu passando do ponto: 50 a 56 m para parar.
4. **Barra estabilizadora 20 a 40 vezes dura demais**: o carro fazia curva quase sem inclinar (0,4 a 0,7 grau por g). Agora inclina 3,4 a 4,8 graus por g.
5. **Aderência lateral de 1,04 g em todos**, número de esportivo. Agora fica entre 0,76 (Uno, Logan) e 0,82 (Civic). Estes valores são estimativa minha por categoria.
6. A aderência efetiva é a raiz de (pneu x piso): para obter 0,80 g o número da ficha é 0,64.

## O que aplicar
`veiculo-proposto.js` é o arquivo inteiro com as mudanças, e `veiculo-v53.diff` mostra só o que mudou. Mudanças: fichas; `mAngularDamping`; `freiaRodas()` (freio por roda pelo peso em cima dela, com ABS); força do freio calculada pelo peso; barra por carro (`arb`). Freio de mão e zigue-zague a 70 km/h testados: derrapa 25 graus e volta, e não capota. **Não testei**: molhado, carro batido, ônibus, subida e os carros fora desta tabela.

Regra do Uno: sem ABS, então trava, canta pneu e segue reto se frear com tudo. É de propósito.

## Efeitos ligados ao freio (usar o que a física já devolve)
- Marca no asfalto só com escorregamento acima de 18%, largura do pneu do carro, mais escura com mais carga; com ABS, tracejada e fraca.
- Fumaça só com a roda travada ou patinando há mais de 0,25 s, no seco. No molhado, spray e nenhuma fumaça.
- Som: chiado de pneu pelo escorregamento, e no ABS um tranco repetido de 8 a 12 vezes por segundo na cabine e no pedal.
- Frente mergulha de 2,6 a 3 graus na freada forte e volta com um balanço só. A câmera acompanha 40% disso.
- Luz de freio acende em 0,1 s. Volante e motorista inclinam junto.

Fontes: fichacompleta.com.br, vrum.com.br, hyundai.com.br, autoentusiastas.com.br, webmotors.com.br.
