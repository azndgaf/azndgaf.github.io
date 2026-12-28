# Parkour: o formato entre a Física e a Animação

A Física escolhe o movimento e marca os pontos. A Animação dobra o clipe até eles. **Um plano é um objeto simples, em metros e no mundo do jogo** (`y` para cima, `rumo = atan2(dx, dz)`, o mesmo do `Ator`).

```js
plano = {
  mov: 'parede_1',            // nome em MOVIMENTOS (campo/parkour/movimentos.json)
  base: [x, y, z],            // pé do obstáculo, na face, na linha por onde o corpo passa
  rumo: 0.0,                  // direção do movimento, perpendicular à face
  alt: 2.5,                   // altura da borda acima da base (na queda: quanto se cai)
  depois: 0,                  // chão do outro lado, em relação à base (só para quem passa por cima)
  v: 4.4,                     // velocidade ao chegar, m/s
  cansaco: 0,                 // 0 a 1
  atrito: 1,                  // 0 a 1, da sola na face
  ancoras: { mao_e: [x, y, z], mao_d: [x, y, z], parede1: [x, y, z] },   // só as que diferem do padrão
  desiste: null,              // instante (s do clipe) em que solta e cai, se a conta de atrito disser que não segura
};
```

**Cada movimento diz o que precisa** em `movimentos.json`: altura mínima e máxima, velocidade mínima e máxima, `sai` (distância do último pé até a face), `pe` que sai do chão, duração, e as âncoras com nome, membro, instante em que encosta e em que solta, e o ponto padrão no referencial do obstáculo (`+z` para dentro, `+x` para a esquerda de quem anda). `folga` é quanto cada âncora aceita sair do padrão.

**O que cada um garante**
- Física: a âncora está em cima da borda de verdade, há apoio para o pé, e o caminho até `sai` está livre.
- Animação: mão a até 1,5 cm da âncora no contato, pé que não desliza, corpo fora da parede, e a passada ajustada nos dois ou três passos antes de `sai`.

**Quem chama o quê**
```js
const p = novoParkour(banco, { ator, plano, aviso });   // campo/anima/parkour.js
p.prepara(dt, estado);   // enquanto anda até lá: corrige a passada. Devolve true quando o pé certo pisou no ponto
p.passo(dt);             // depois disso, todo quadro
p.t, p.fase, p.pronto, p.saida   // saida = { x, y, z, rumo, v }: de onde o jogo continua
p.desiste();             // só até o pé sair do chão; devolve false depois
aviso({ tipo: 'pega' | 'parede' | 'voo' | 'topo' | 'chao' | 'rola' | 'de_pe', membro, p })   // para som, pó e dano
```
