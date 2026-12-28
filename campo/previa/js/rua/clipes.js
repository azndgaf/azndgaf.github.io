// Clipes da Animação que o jogo ainda não leva no banco do jogador (mira e parkour). Entram no Ator quando alguém pede, uma vez, só do sexo do corpo.
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { Clipe } from '../anima/anima.js?v=66';
const pedidos = new Map();
// devolve true quando todos os clipes pedidos já estão no Ator. Se o banco do jogo já os trouxer, usa os dele
export function bancoDe(ator, parte, nomes = null){ const s = ator.sexo === 'f' ? 'f' : 'm', k = `${parte}-${s}`; let q = pedidos.get(k); if (nomes && nomes.every((n) => ator.C[n])) return true;
  if (!q){ pedidos.set(k, q = { L: null }); const u = (f) => new URL(`./clipes/${f}`, import.meta.url).href; Promise.all([fetch(u('fichas.json')).then((r) => r.json()), new GLTFLoader().loadAsync(u(k + '.glb'))]).then(([F, G]) => { q.L = G.animations.map((a) => new Clipe(a, F[k][a.name])); }).catch((e) => { q.erro = e; console.warn('Clipes da Animação não abriram:', k, e.message); }); }
  if (!q.L) return false; for (const c of q.L) ator.C[c.nome] ||= c; return true; }
