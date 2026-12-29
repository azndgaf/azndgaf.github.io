# O Tor Quintal que se destrói por física
`tor-quintal-destruicao.glb`: mesmas peças, nomes e pivôs do `tor-quintal-l0.glb`, 267 mil triângulos e **25 batidas** como *morph targets*, todas em 0. Foto: `prova.jpg`. **Visto no Blender, não na Unreal.**

**De onde vêm:** nenhuma foi desenhada. O carro virou 17 mil pontos com massa (985 kg) e 232 mil hastes que esticam, amassam de vez e rompem, com longarina, soleira, coluna, motor de 150 kg e bloco das rodas (`monta.py`). `feixe.cpp` bate ele em parede, poste e outro carro, em 6 mil passos por batida; `veste.py` leva o resultado para a lata. É o princípio do BeamNG, com código nosso.
**Confere:** a energia cinética some no amassado (34 kJ viram menos de 2 a 30 km/h); amassa 13 cm a 15 km/h, 28 a 30 e 64 a 56. Um carro real dessa classe costuma ficar perto de 50 a 60 cm a 56 km/h **[estimativa]**: o nosso está um pouco mole, o que no jogo é bom.

| Forma | Batida |
|---|---|
| `frente_15` `_30` `_56` | parede ou carro de frente |
| `quina_e_25` `_45`, `quina_d_25` `_45` | só metade da frente |
| `poste_25` `_45` `_65` | poste no meio |
| `poste_e_45`, `poste_d_45` | poste no farol |
| `tras_25` `_50`, `tras_e_40`, `tras_d_40` | levou por trás |
| `porta_e_30` `_50`, `porta_d_30` `_50` | levou na porta |
| `paralama_e_40` `_d_40`, `roda_tras_e_40` `_d_40` | lateral na frente ou atrás |
| `capotou` | teto |

O número é a velocidade em km/h. `e` é o lado esquerdo do motorista.

## Como escolher e misturar
1. No choque, some o impulso de 0,15 s e divida pela massa: isso é a mudança de velocidade `dv`. Pegue o ponto e a direção no referencial do carro.
2. **Escolha a linha** pelo ponto: frente larga, frente de um lado, coisa estreita (menos de 40 cm: poste), traseira, lateral por terço, teto.
3. **Misture as duas velocidades vizinhas.** `dv` 22 numa parede: `frente_15` e `frente_30` com 0,53 e 0,47. Abaixo da menor, só ela, com peso `dv / menor`. Acima da maior, peso 1.
4. **Anima em 0,10 s**, mais rápido no começo. Peso nunca desce. Segunda batida na mesma ponta: fique com o maior de cada forma, não some.
5. **Peças soltas**, por `dv`: para-choque pende de um lado a 25 e cai a 45; placa cai a 30; capô destrava a 25; retrovisor cai na lateral a 30; lente vira caco a 15; para-brisa em teia a 40; vidro da porta estoura na lateral a 25. Radiador pinga e solta vapor a partir de 30.
6. **Roda** entra na forma: a colisão da roda acompanha o osso, com a mesma distância.

- **Normais das formas não vão no arquivo** (seria o dobro). Ligue *Recompute Normals* na importação e, na malha, *Recompute Tangents* no *Skin Cache*. Sem isso o amassado fica com brilho de lata lisa.
- UV `dano`: U = quanto aquele ponto pode sofrer na pior batida. Multiplique pelo peso total daquela ponta para tinta arrancada; corte duro com ruído esticado, no máximo 15%.
- **Só no carro que bateu.** De longe e intacto, use o `-l0`.
- `atravessa.py`: poucas centenas de pontos em 400 mil raios, quase todos radiador e motor à mostra pelo buraco, como tem de ser.

**Refazer ou fazer outro carro:** `monta.py` → `g++ -O3 feixe.cpp` → `todos.sh` → `exporta.py`. Sete minutos.
**Ao vivo, um dia:** com compilador C++, 500 pontos por carro cabem num núcleo do Ryzen; aí cada batida é única.

## Forma 26: `poste_65_teto` (29/12, 8h)
A batida a 65 no poste **e depois** o poste em cima do carro, na mesma simulação, com a queda gravada pela Obra (`rua-quebra/poste/queda-no-carro.json`). O teto afunda uns 25 a 40 cm no formato exato do poste, as portas abrem barriga, o forro desce no vidro. Foto: `prova-poste-no-teto.jpg`.
**Uso:** quando o tronco encosta no teto (1,25 s depois da batida), passe de `poste_65` para `poste_65_teto` em 0,12 s: um peso desce de 1 a 0 enquanto o outro sobe. Nunca os dois em 1. O vidro de trás e os laterais estouram nessa hora. O alarme dispara 0,5 s depois.
`feixe2.cpp` é o simulador com esse segundo golpe (`cai.txt` é a trajetória no eixo do carro).
