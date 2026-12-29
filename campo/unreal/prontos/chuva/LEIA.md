# A chuva que se vê: pingo no chão, conta d'água na lata, gota no vidro
Feito do zero (`gera.py`), nada de terceiros. Tudo emenda sem costura. Normal OpenGL: **inverta o verde** na importação.
**`prova-rua.jpg` é o alvo do chão**, com o nosso asfalto e o Tor Quintal: os prédios são caixas lisas e mesmo assim parece foto. É o chão e a bruma que fazem isso.

| Arquivo | Tamanho real | Uso |
|---|---|---|
| `T_pingo_normal_4x4` | 1 m | 16 quadros a 30 por segundo, em volta. Anel que abre até 9 cm. **Só onde há água** (máscara da poça) e a 35% no asfalto molhado. Duas leituras: uma a 1 m, outra girada 37° a 1,4 m e meio segundo depois |
| `T_pingo_batida_4x4` | 1 m | o instante da batida: some 0,3 à cor clara ali. É o pontinho branco que se vê na filmagem |
| `T_gota_lata_normal` e `_mascara` | 0,40 m | lataria, orelhão, guarda-chuva, tampo de mesa |
| `T_gota_vidro_normal` e `_mascara` | 0,60 m | vidro lateral e vitrine; escorrido para baixo |

**Lata:** projeção por três lados na posição **local** do carro (senão a gota escorrega quando ele anda). Na máscara: rugosidade 0,04, cor x 0,85. Entre as gotas, rugosidade 0,12. Teto e capô com força 1; lateral 0,5; embaixo da linha do para-choque, zero. No *Clear Coat*, ligue a normal na **camada de cima** também, senão some. Além de 12 m, apague e ponha rugosidade 0,2.
**Andando:** acima de 50 km/h a gota do capô estica para trás e some aos poucos até 90.
**Vidro:** a gota desvia o que está atrás (*Refraction* pela normal) e pega a luz. Para-brisa: o limpador zera a máscara no arco dele e ela volta em 2 s.
**Custo:** nenhuma partícula. São três leituras a mais por material. 1K basta na lata se a memória apertar.
**Pronto quando:** foto com a câmera a 1 m do capô, luz de poste por trás, e outra a 40 cm de uma poça com anel abrindo.
