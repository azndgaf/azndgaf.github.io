// O corpo do jogador com a animação nova: mesma interface de js/corpo.js, com o Ator no lugar das cinco animações. Entra no lugar dele pelo ligar-anima.mjs.
// Em terceira pessoa é o mesmo corpo da rua (respira, troca o peso, olha para onde você olha, sai do lugar com o pé certo). Em primeira, são as mesmas pernas, com a cabeça escondida só da câmera.
import { fazCorpo as fazCorpo0 } from '../corpo.js?v=__V__';
import { groundH } from '../shared.js?v=__V__';
import * as THREE from 'three';
import { Ator } from './anima.js?v=__V__';
import { abrePerto, LIGADA } from './jogo.js?v=__V__'; export { LIGADA };
const volta = (a) => a - Math.round(a / (2 * Math.PI)) * 2 * Math.PI, lim = (x, a, b) => Math.max(a, Math.min(b, x)), V3 = THREE.Vector3;
export async function fazCorpo(scene, quem){
  const B = await fazCorpo0(scene, quem); if (!LIGADA) return B; let banco = null; try { banco = await abrePerto(); } catch (e){ console.warn('O corpo do jogador segue com a animação de antes:', e); return B; }
  const rig = B.rig, i = scene.children.indexOf(rig), m = scene.children[i - 1], mancha = m && m.isMesh && m.renderOrder === 20 ? m : null; rig.position.set(0, 0, 0); rig.quaternion.identity(); rig.updateMatrixWorld(true);
  const ator = new Ator(rig, banco, { sexo: quem === 'jogadora' ? 'f' : 'm', jeito: 'firme', idade: 29, semente: 21, chao: groundH }), mira = new V3(), est = B.est, sobra = new V3(); let nasceu = false, rumoQ = 0, jeito = null;
  // o corpo do jogador é o que mais se vê: trejeito pequeno, passada do clipe
  Object.assign(ator.trej, { tronco: 1.5, ombro: 0, giro: 0, pe: 2, passada: 1, braco: 1 });
  const corpo = { ...B, ator, banco, rig, est, preso: false, encara: null, fixa: null, get visivel(){ return rig.visible; },
    mostra(on, primeira){ if (corpo.dono) return; B.mostra(on, primeira); }, reflexo: B.reflexo, osso: B.osso, forca: (on, primeira) => B.mostra(on, primeira),
    reage: (n, o) => !corpo.preso && ator.reage(n, o),
    passo(dt, x, y, z, vx, vz, encara, olhar, primeira){
      if (corpo.preso || !(dt > 0)) return; dt = Math.min(dt, .1); const v = Math.hypot(vx, vz), fr = volta(olhar + Math.PI); est.v += (v - est.v) * Math.min(1, dt * 12); if (est.y === null || Math.abs(y - est.y) > 1.2) est.y = y; est.y += (y - est.y) * Math.min(1, dt * 14);
      if (!nasceu || Math.hypot(rig.position.x - x, rig.position.z - z) > 1.6 || est.rumo !== rumoQ){ ator.muda(x, est.y, z, nasceu ? est.rumo : fr); ator.temTela = false; ator.acao = null; sobra.set(0, 0, 0); nasceu = true; }
      const q = corpo.fixa || (primeira ? 'parado_solto' : null); if (q !== jeito && !ator.acao){ jeito = q; ator.fica(q, .3); }      // na primeira pessoa ninguém coça o rosto na frente da câmera
      // primeira pessoa: o tronco segue o olhar, as pernas viram até 60 graus para o lado do passo, e andar de costas roda a passada ao contrário
      let rumo, sent = 1; if (primeira && v > .2){ let df = volta(Math.atan2(vx, vz) - fr); if (Math.abs(df) > 1.75){ sent = -1; df = volta(df + Math.PI); } rumo = volta(fr + lim(df * .75, -1.05, 1.05)); }
      const rec = primeira ? .17 + .05 * Math.min(1, est.v / 5) : 0, X = x - Math.sin(fr) * rec + sobra.x, Z = z - Math.cos(fr) * rec + sobra.z;
      // a cabeça vai para onde você olha, até onde o pescoço deixa
      let al = null; if (!primeira && Math.abs(volta(fr - ator.rumo)) < 1.35) al = mira.set(X + Math.sin(fr) * 9, est.y + 1.62, Z + Math.cos(fr) * 9);
      ator.anda(dt, { x: X, y: est.y, z: Z, vx, vz, rumo, sent, olhar: corpo.encara ?? (encara || primeira ? fr : undefined), mira: al });
      if (ator.fimAcao){ const f = ator.fimAcao; ator.fimAcao = null; sobra.set(lim(f.x - x + Math.sin(fr) * rec, -.25, .25), 0, lim(f.z - z + Math.cos(fr) * rec, -.25, .25)); }      // virou com passo: o corpo parou onde o pé pisou
      if (v > .3) sobra.multiplyScalar(Math.max(0, 1 - dt * 3)); est.rumo = rumoQ = ator.rumo; est.fase = ator.fase; if (mancha){ mancha.position.set(X, y + .1, Z); mancha.rotation.y = ator.rumo; } },
    // depois de uma cena: o corpo mora onde ela o deixou
    assume(mistura = .4){ const o = ator.assume(ator.chao ? groundH(rig.position.x, rig.position.z) : 0, mistura); est.y = null; est.rumo = rumoQ = o.rumo; sobra.set(0, 0, 0); return o; }, mancha };
  return corpo; }
