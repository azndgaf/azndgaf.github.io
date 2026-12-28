# Lataria na rua e película de frota
`node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista` (`--confere` só testa). Antes ou depois do `encaixa.mjs` do Dano. Com a frota nova, rode `ligar-frota.mjs` antes deste. Se um trecho mudou, avisa e não grava nada. Rodar de novo não faz mal.

**O que muda**
- **Reflexo da rua** (`ruaVista`): asfalto, calçada, prédio com janela, mata do Trianon, vitrine e poste, por conta, sem textura. Vale para a lataria, o vidro e o carro inteiro. `UREF.uRefLiga.value = 0` volta ao de antes. Outra rua: `rua({ x, z, rumo, fachada, calcada, altura, poste, mata })`, ponto no eixo e ângulo.
- **Cor**: tinta lisa quase não brilha por si, só o verniz. Era isso que deixava o vermelho rosa.
- **Sujeira**: até a maçaneta, forte na soleira, atrás das rodas e no para-choque; pó de freio no aro, mais na frente; arco do limpador; um em cada cinco com risco na lateral ou canto raspado. A sujeira e a idade são as que o jogo já sorteia.
- **Chapa que parecia amassada**: o sedã branco tinha 23% da pintura com a normal errada em mais de 25 graus. Refeita na carga; modelo bom (menos de 8%) não é tocado. Aba de fresta escurecida.

**Película** (`../pelicula.js`, arte em `campo/carros/peliculas/`, do Marca)
- Uma textura em camadas: uma camada por carro, com o número dele. Fica por baixo do risco e da sujeira e acompanha a chapa amassada.
- Sai sozinha nos Jaçanãs do trânsito: táxi, entrega e tráfego, no máximo 6; polícia não, que é do Sistemas. `?pelicula=nao` desliga.
- À mão: `await cars.ligaPeliculas([{ id: 'taxi', numero: 7 }])`, depois `cars.vestePelicula(c, 1)`. `c.pel = 0` tira.
- No ateliê: `criaPintura({ ..., pelicula: { ...await montaPeliculas([...], { lado: 2048, dados: true }), camada: 1 } }, tex)`. Aí entram relevo e refletivo (`uVolta`).

**Trava de ponto inválido** (`../limpo.js`): `nOk`, `pOk` e `rOk` no lugar de `normalize`, `pow` e `sqrt`; `limpa(material)` é a última linha, posta depois da teia do Dano, e também corta valor acima de 60. Prova: `?teste=nan` pinta de rosa o que o filtro pegar.

**Conta**: 8 texturas no carro da rua e 13 no carro inteiro (limite 16). Película: cerca de 12 MB de vídeo por carro vestido em 1536, 5 MB no celular (1024). **Quadros por segundo: não medi**, aqui não há placa de vídeo.

**Falta**: Voyage do pacote antigo não tem para-brisa no modelo, e o Logan tem para-brisa opaco, então neles não há arco do limpador. O reflexo é da rua genérica: não aparecem o MASP nem os outros carros.
