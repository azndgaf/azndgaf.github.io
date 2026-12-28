# Oficina
Scripts que cortam as gravações de `../fonte/` e da Free Firearm Sound Library e geram `../arquivos/`, `../jogo.json` e `../CREDITOS.md`. Rodam em Python com numpy, scipy, openpyxl e ffmpeg. Os caminhos são os da máquina do Claude do som: ajuste `RAIZ`, `G` e `REG` em `oficina.py` antes de usar em outro lugar.

Ordem: `armas.py`, `motores2.py`, `lote3.py`, `lote4.py`, `junta.py`. Um som novo: `curto(...)` para som curto, `direto(...)` ou `textura(...)` para laço, e `junta.py` no fim.
