# Revisão do som que está no jogo (main, v60)

**Como foi feita.** Medi todos os arquivos (nível em LUFS, pico real, ataque, cauda, espectro, fundo de ruído). Os sons gerados por código eu renderizei fora do jogo, com os mesmos números do código, e medi o resultado. **Não ouvi nada.** As notas julgam o que a medida e o código permitem julgar: nível, origem, variedade e adequação. Timbre e emoção são do Victor.

## Placar
| Som | Onde | Nota | Conserto |
|---|---|---|---|
| Motor | `dirigir.js` | **1** | trocar por gravação em faixas de giro |
| Buzina | `dirigir.js` | **1** | trocar por gravações, uma por carro |
| Freada e canto de pneu | `som_carro.js` | **2** | trocar por gravação |
| Mistura do pneu (a lógica) | `som_pneu.js` | **8** | manter; só faltam os arquivos |
| Pastilha, assobio, ABS | `som_carro.js` | **3** | trocar por gravação |
| Cabine a 100 km/h | `som_carro.js` | **3** | trocar por gravação |
| Filtro de dentro do carro | `montaRua` | **6** | manter a ideia, ajustar por carro |
| Chuva | `main.js` | **2** | gravação por superfície |
| Cidade ao fundo | `main.js` | **1** | gravação por lugar e hora |
| Multidão | não existe | **0** | criar |
| Pneu no molhado (trânsito) | `main.js` | **2** | uma fonte por carro, no lugar dele |
| Trovão | `main.js` | **2** | gravação, com atraso pelo raio |
| Batida, lata e vidro | `som_batida.js` | **5** | mais variações, níveis de força |
| Peça raspando no chão | `som_batida.js` | **2** | gravação em laço |
| Vozes: gravação | `assets/voz` | **7** | manter |
| Vozes: volume entre arquivos | `assets/voz` | **3** | tabela de ganho, pronta |
| Vozes no espaço | `vozes.js`, `dialogo.js` | **5** | parede, eco da rua, perda de agudo |
| Abertura: música | `tema.mp3` | **7** | baixar 1,2 dB no pico |
| Abertura: efeitos | `abertura/index.html` | **4** | trocar os gerados por gravação |
| Celular tremendo | `dica.js` | **5** | serve por enquanto |
| Drone | `main.js` | **3** | baixa prioridade |

## Os cinco defeitos que mais pesam
1. **O motor some na caixa do notebook.** Em marcha lenta mede -40,7 LUFS e quase toda a energia está abaixo de 93 Hz, onde caixa pequena não toca. A 6.000 rpm são -26,4 LUFS e nada relevante acima de 600 Hz. São duas ondas de sintetizador: não há cilindro, admissão nem escapamento.
2. **A cidade sem chuva é um ronco de 94 Hz.** 85% da energia fica abaixo de 158 Hz. Em notebook ou celular, a Paulista seca está muda.
3. **As vozes variam 16 dB entre si.** A mais baixa mede -29,6 LUFS (`g10_f_ia1`) e a mais alta -13,4 (`roubo_vitima_f`). Das 1.365, 421 estão a mais de 3 dB da meta. O jogador ouve uma pessoa sussurrar e a seguinte gritar, sem motivo na cena.
4. **Tudo sai do mesmo ponto.** Chuva, cidade, trânsito, batida e motor não têm direção nem parede. Só a voz tem posição.
5. **Uma buzina para a frota inteira:** 415 e 523 Hz, onda quadrada, sempre igual.

## Medidas

### Gerados por código
| Som | LUFS | Pico | Centro do espectro | 85% abaixo de |
|---|---|---|---|---|
| Motor 900 rpm | -40,7 | -26,9 | 63 Hz | 93 Hz |
| Motor 3.000 rpm, pé embaixo | -28,6 | -18,8 | 215 Hz | 304 Hz |
| Motor 6.000 rpm, pé embaixo | -26,4 | -17,8 | 385 Hz | 603 Hz |
| Freada seca, roda travada | -31,0 | -18,2 | 753 Hz | 1.242 Hz |
| Freada seca, no limite | -37,1 | -22,7 | 561 Hz | 914 Hz |
| Freada com ABS | -39,6 | -25,4 | 323 Hz | 492 Hz |
| Freada molhada | -25,1 | -15,4 | 4.641 Hz | 7.435 Hz |
| Cabine a 100 km/h | -24,7 | -10,5 | 157 Hz | 246 Hz |
| Chuva na rua | -21,7 | -8,5 | 3.951 Hz | 12.802 Hz |
| Cidade sem chuva | -26,5 | -11,7 | 94 Hz | 158 Hz |
| Trovão | -21,2 | -1,4 | 163 Hz | 304 Hz |
| Buzina | -17,5 | -10,2 | 672 Hz | 1.242 Hz |

- **Freada:** pisar fundo (-31 a -40) sai mais baixo que a chuva (-22). A freada seca é quase muda e a molhada é ruído branco filtrado.
- **Chuva:** ruído contínuo, sem gota. É a mesma no asfalto, no carro e na marquise; só o volume muda no vão do MASP.
- **Trovão:** ataque fixo e um único rolo de 5 s, igual em todos os raios. O atraso é sorteado (0,9 a 2,7 s) e não acompanha a distância.

### Batida (`assets/sons/batida`)
| Arquivo | LUFS | Pico | Ataque | Nota | Observação |
|---|---|---|---|---|---|
| 237375 batida | -20,4 | +0,2 | 12 ms | 6 | boa base; estoura de leve antes do ganho |
| 592388 batida com vidro | -13,5 | +2,3 | 93 ms | 5 | o golpe demora; serve mais como vidro |
| 151624 chapa | -12,6 | +3,8 | 7 ms | 5 | 0,5 s, muito saturado, corta seco |
| 73198 calota | -26,0 | -4,8 | 148 ms | 6 | bom para peça rolando |
| 321482 metal | -24,2 | -5,5 | 6 ms | 6 | limpo |
| 669718 vidro | -29,6 | -5,0 | 3 ms | 6 | os 8 s de chutes antes foram bem pulados |

O código iguala os picos antes de tocar, então o pico acima de zero não estoura na saída. O problema é **variedade**: duas gravações de batida para o jogo todo.

### Vozes
| Grupo | Arquivos | LUFS mediano | Mais baixo | Mais alto |
|---|---|---|---|---|
| Jogador | 272 | -19,2 | -22,3 | -16,7 |
| Jogadora | 272 | -21,5 | -27,7 | -15,7 |
| Respostas | 717 | -21,1 | -29,6 | -13,6 |
| Soltas (rua, telefone, conversa, outras) | 104 | -21,3 | -27,7 | -13,4 |

- Dois arquivos passam de 0 dB de pico real e 63 passam de -1.
- Uns 17 arquivos não têm nada acima de 15 kHz, quase todos do grupo `g10_m`. Não atrapalha na rua.
- 146 têm fundo mais alto que -55 dB. Vale o Victor ouvir `g09_m_cm` e `g09_m_cg`, os dois piores.

### Abertura (50 s renderizados)
| Trecho | LUFS | Pico |
|---|---|---|
| 0 a 13 s, pichação | -14,6 | -5,5 |
| 13 a 21 s, sirene e corrida | -15,0 | -2,4 |
| 21 a 26 s, lata no chão | -18,7 | -1,6 |
| 26 s em diante, título e música | -13,2 | -0,9 |

O momento mais dramático (a lata) é o mais baixo, e quem chega à rua sai de -13 para uns -26 LUFS: metade do volume some. O spray, a lata, os passos e a sirene são gerados, e já existem gravações dos três primeiros em `campo/som/fonte/`. A música mede -12,1 LUFS com pico em +0,2 dB: baixar 1,2 dB no pico e tocar o menu a -20 LUFS.

### Pneu em `campo/som/pneu`
`canto-curto` (1,2 s) e `freada-longe` (1,1 s) são curtos demais para laço: nota 4 os dois. `derrapagem-kenney`: nota 3, tem fundo alto (-26 dB) e a licença não foi conferida. **Não usar.**

## Compatibilidade
Todos os arquivos do jogo são Opus em Ogg. Pelo que sei, o Safari só abre isso a partir da versão 18.4; não tenho Safari aqui para testar. O material novo sai em FLAC e MP3, que funcionam também nos antigos.
