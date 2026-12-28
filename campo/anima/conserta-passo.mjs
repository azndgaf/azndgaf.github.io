// Conserta o andar torto das pessoas da rua. Uso: node campo/anima/conserta-passo.mjs <pasta paulista>
// Pode rodar de novo sem estragar. Explicação em campo/anima/ANDAR-TORTO.md
import { readFileSync, writeFileSync } from 'node:fs';
const P = process.argv[2]; if (!P){ console.error('diga a pasta paulista'); process.exit(1); }
function troca(arq, de, para, marca){ const f = `${P}/${arq}`; let t = readFileSync(f, 'utf8'); if (t.includes(marca)){ console.log('já estava:', arq); return; } const n = t.split(de).length - 1; if (n !== 1){ console.error(`ERRO em ${arq}: esperava 1 trecho, achei ${n}`); process.exitCode = 1; return; } writeFileSync(f, t.replace(de, () => para)); console.log('gravado:', arq); }
// 1) só é apoio o pé que está parado no mundo: baixo E andando para trás na velocidade do corpo
troca('js/gente.js', '      tb.push({ clipe: cl, dur, D, T, v: D / dur, C, ap });',
`      if (minY){ const velho = ap.slice(), z = (r, c) => C[((r + NF) % NF) * 12 + c * 2 + 1];      // pé baixo que ainda vai para a frente não é apoio: travar ali puxava as pernas para trás
        for (let r = 0; r < NF; r++) for (let s = 0; s < 2; s++){ const c = velho[r * 2 + s]; if (c >= 0 && Math.abs((z(r + 1, c) - z(r - 1, c)) / 2 * NF + D) > .3 * D) ap[r * 2 + s] = -1; } }
      tb.push({ clipe: cl, dur, D, T, v: D / dur, C, ap });`, 'não é apoio: travar ali');
// 2) na faixa o corpo não é mais puxado a 4 m/s para alcançar a regra: no máximo 25% acima do passo da pessoa
troca('js/rua/jogo.js', 'mz = (g.lad ? 5 : Math.abs(p.z) > 14.4 ? 1.1 : 4) * dt', 'mz = /* passo de gente */ Math.max(1.1, v * 1.25) * dt', '/* passo de gente */');
// 3) de perto: pé que não cruza a linha do corpo, quadril que não rebola. Vale para o anima.js do jogo e para o da pasta campo
troca('js/anima/anima.js', '  pes(anda, dt){ const y0',
`  // andando, cada pé pousa do seu lado (5 cm ou mais da linha do corpo), a bacia inclina metade e balança 40% menos. O tronco e a direção do pé não mudam
  naLinha(){ if (this.nivel > 0 || this.acao) return; const w = lim((this.v - .25) / .45, 0, 1); if (w <= 0) return; const O = this.O, e = this.rig.scale.y, R = this.rumo, o = this.rig.position, P = O('Pelvis'), C = this.corpo, f = new V3(Math.sin(R), 0, Math.cos(R)), s = new V3(Math.cos(R), 0, -Math.sin(R)), qp = new Qt(), poe = (x, q) => { x.parent.getWorldQuaternion(qp); x.quaternion.copy(qp.invert().multiply(q)); x.updateMatrixWorld(true); };
    const pe = ['L', 'R'].map((L) => { const p = O(L + '_Foot'); return [p, p.getWorldPosition(new V3()), p.getWorldQuaternion(new Qt())]; }), lp = P.getWorldPosition(new V3()).sub(o).dot(s); C.position.copy(C.parent.worldToLocal(C.getWorldPosition(new V3()).addScaledVector(s, -lp * .4 * w))); C.updateMatrixWorld(true);
    const l = O('L_Thigh').getWorldPosition(new V3()), r = O('R_Thigh').getWorldPosition(new V3()), rola = Math.asin(lim((l.y - r.y) / l.distanceTo(r), -1, 1)), filhos = O('L_Thigh').parent.children.filter((x) => x.isBone).map((x) => [x, x.getWorldQuaternion(new Qt())]); poe(P, P.getWorldQuaternion(new Qt()).premultiply(new Qt().setFromAxisAngle(f, -rola * .5 * w))); for (const [x, q] of filhos) poe(x, q);
    pe.forEach(([p, a, q], i) => { const L = i ? 'R' : 'L', g = i ? -1 : 1, x = a.clone().sub(o).dot(s) * g / e, m = .05, k = .018, n = m + k * Math.log(1 + Math.exp((x - m) / k)); a.addScaledVector(s, g * (n - x) * e * w); alcanca(O(L + '_Thigh'), O(L + '_Calf'), p, a); poe(p, q); }); }
  pes(anda, dt){ if (anda) this.naLinha(); const y0`, 'naLinha(){');
