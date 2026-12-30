# Som da rua: ficha para o PC
**58 sons aprovados pelo Victor em 29/12** (30 grupos). Só use os que têm `aprovado` na coluna Estado. `esperando` ainda vai ao ouvido dele.

1. **Importar:** arraste `chuva/` e `rua/` para o Content. Se o FLAC não entrar, converta para WAV 48 kHz 16 bits. Marque **Looping** onde Laco é True.
2. **Tabela:** `som-rua.csv` vira Data Table. Volume = 10^(GanhoDb / 20).
3. **Distância:** até `DistPertoM` cheio, em `DistLongeM` zero, curva natural. **0 e 0 = som 2D**, sem posição. Som com posição toca em mono.
4. **Um valor de chuva de 0 a 1** (o mesmo do chão molhado), com passagem de 4 s:
| Chuva | Fundo 2D ou perto do jogador | Nos objetos |
|---|---|---|
| garoa, até 0,3 | `garoa` | `garoa-folha` na árvore |
| chuva, 0,3 a 0,7 | `chuva-asfalto-media`, `chuva-poca` a 40% | `chuva-toldo`, `chuva-carro`, `chuva-lata`, `chuva-folha`, `chuva-sarjeta`, `chuva-calha` |
| temporal, 0,7 a 1 | `chuva-asfalto-forte`, `chuva-beirada` | `chuva-toldo-zinco`, `chuva-carro-forte`, `chuva-folha-forte` |
| parou | `pingando-rua` | `pingando-arvore`, `goteira-1` a `10` ao acaso, cada 0,7 a 2,6 s |
5. **Trovão:** longe a cada 28 a 60 s na chuva; perto só no temporal, a cada 16 a 38 s. O clarão vem antes: 3 s para cada quilômetro.
6. **Noite:** `cama-madrugada` ou `cama-noite` com `vozes-longe-noite`. Por cima, sorteados: carro, moto, ônibus, cachorro, sirene, e o apito do guarda só de madrugada.
7. **Entrar numa loja:** a rua toda passa por um filtro. Porta fechada: corta acima de 450 Hz e baixa 16 dB. Aberta: 3.500 Hz e 5 dB. Passagem de 0,5 s.

Crédito de cada gravação: `som-rua.json` e `campo/som/CREDITOS.md`. As CC BY precisam aparecer nos créditos do jogo.
Para ouvir: `ouvir-rua.html` (aprovados) e `ouvir-novos.html` (esperando nota).
