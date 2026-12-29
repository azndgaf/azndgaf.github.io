# 48x, Chaveco, Cidadão e Grisalho destruídos por física
Um por pasta: `../48x/`, `../chaveco/`, `../cidadao/`, `../grisalho/`. Em cada uma: `<carro>-destruicao.glb` (66 a 78 MB, 278 a 334 mil triângulos), `<carro>-destruicao.json`, `<carro>.jpg` com as 26 batidas fotografadas e `energia.txt` com a conta de cada uma. **Visto no Blender, não na Unreal.**

**Mesmas 25 formas do Tor, mais `poste_65_teto`.** Mesmos nomes, mesma escolha por `dv`, mesma mistura, mesma UV `dano`: vale o `../LEIA.md` inteiro (inclusive *Recompute Normals*). Peças, nomes e pivôs iguais aos do `-l0.glb` de cada carro.

| | massa | amassa a 15 / 30 / 56 km/h | poste a 65 | por trás a 50 |
|---|---|---|---|---|
| 48x | 1430 kg | 7 / 20 / 47 cm | 105 cm | 47 cm |
| Chaveco | 880 kg | 6 / 23 / 51 cm | 99 cm | 58 cm |
| Cidadão | 1290 kg | 6 / 23 / 58 cm | 102 cm | 66 cm |
| Grisalho | 1420 kg | 5 / 21 / 60 cm | 103 cm | 68 cm |

**Energia, a 30 km/h na parede:** entram 30 a 49 kJ, sobram 0,5 a 1,2 no fundo da batida, e o carro volta de ré com 4 a 8 (o Chaveco é o de 4). A massa e a força da chapa são **[estimativa]** por classe de carro; a força foi ajustada para o amassado cair perto do real.

## O que muda do Tor
- **Porta-malas de sedã:** a tampa tem dobradiça na frente e fecho atrás; nos quatro ela dobra e levanta.
- **Cupês (48x, Chaveco):** lateral traseira é carroceria, não porta. O 48x não tem coluna no vidro, então a dele para na cintura.
- **Estrutura a mais:** longarina de cima, torre do amortecedor, bandeja da roda, coluna do para-brisa e travessa do painel. Sem elas a frente subia e a coluna estourava na batida de poste.
- **Rodas na altura de descanso, sem inclinar:** só andam para trás (ou para a frente, na batida traseira), até 15 cm. O quanto está em `_rodas` no JSON, em metros, Z do jogo. **Se a roda gira na malha, zere a forma dela e mova o osso com esse número**; senão ela roda torta.
- Roda, motor, bateria, espelho, escudo e letras não esticam: andam inteiros. O motor desce em vez de furar o capô.
- A ponta que não bateu volta ao lugar: capô não salta em batida traseira.
- `poste_65_teto`: a queda gravada do Tor (`cai-tor.txt`), levada para a altura e o comprimento de cada carro. Uso igual: troque de `poste_65` para ela em 0,12 s.

## Conferido
- `atravessa.py`: 302 / 187 / 123 / 119 pontos (48x, Chaveco, Cidadão, Grisalho), somadas as 26 formas; a maior parte é radiador à mostra pelo buraco.
- `confere.py` (lata dentro do pneu): 28 / 7 / 24 / 6 pontos em 26 formas, todos os grupos maiores em peça escondida atrás da roda, até 19 mm. Pneu abaixo do chão: zero.
- As 104 fotos olhadas uma a uma.
- **Fica para o jogo resolver:** vidro só entorta na forma; ele tem de virar caco, como no Tor. Placa some para dentro nas quinas a 45: solte antes, a 30.

**Refazer:** `export CARRO=48x FEIXE=/tmp/feixe`; `python3 monta.py`; `g++ -O3 -march=native feixe.cpp -o $FEIXE/feixe`; `python3 todos.py`; `python3 energia.py`; `python3 exporta.py`. Uns 8 minutos por carro em dois núcleos. Tudo que é de cada carro está em `FICHA`, no `comum.py`.
