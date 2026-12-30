# Bloco B 7, o modelo
Duas lâminas de quatro andares, pátio de 5 m, três escadas de concreto pelo ar, garagem de nove vagas e viela de degrau. **Forma aprovada pela Direção**; os 16 estão em `../blocos-a` e `../blocos-b`. Visto no Blender, **não aberto na Unreal nem medido na RTX 2060**. 120 mil triângulos.

- **Peça solta, origem própria:** meio do pátio, x ao longo da lâmina, z positivo para a garagem, y zero no pátio. Lugar na planta e giro em `bloco.json` ([48.31, 184.47] 351.02 graus).
- **Encaixe das escadas:** a lâmina de cima fica 1,40 m mais alta, meio andar. Cada lance tem 8 espelhos de 17,5 cm e atravessa o vão; vai de uma lâmina à outra e volta um andar acima. Patamar 3,20 x 1,50 m. Passagem livre de 1,32 m no lance e cabeça livre de 2,37 m.
- **Arquivos:** `predio` (lâminas), `janelas`, `portas`, `vida`, `escadas`, `ferro` (guarda-corpo), `patio`, `plantas`, `garagem`, `chao`, `colisao` (`UCX_`, um por degrau).
- **Base Color vezes Vertex Color.** Texturas em `../conjunto-comum/` e `exporta/`: não mudem de lugar.
- **Lâmpada de cada patamar** em `bloco.json`; a do terceiro andar da escada do meio está queimada.
- **Interiores 2:** as portas são fechadas e não há apartamento por dentro. Porta do apartamento fica a 0,95 m do meio da escada, 0,80 x 2,10 m.
- Prova em `campo/cidade/dados/bloco-prova.txt`.
