# Entrar, sair e dirigir
`carro-m.glb` e `carro-f.glb`: esqueleto Biped (54 ossos animados), um corpo cinza só para o importador aceitar, e três animações: `carro_entrar` (4,2 s), `carro_sair` (3,6 s) e `carro_ao_volante` (laço de 10 s). `carro.json` tem a porta quadro a quadro, os eventos e qual mão segura o quê. Feitas por nós sobre o esqueleto Rocketbox (MIT, crédito em `campo/anima/CREDITOS.md`). Conferidas no Blender com o `tor-quintal-l0` (`prova.jpg`), não na Unreal.
- **O corpo já vem posicionado em relação ao carro.** Não zere a posição da raiz: ela é o caminho até o banco.
- Ainda não perfeito: ao sair, a mão esquerda passa um pouco da borda do vidro. A mão por IK resolve.
