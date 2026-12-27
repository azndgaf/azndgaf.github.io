// Vozes na rua: as falas gravadas (assets/voz, escritas por nós e geradas com vozes brasileiras; ver CREDITOS.md) tocam presas a quem fala, com volume e lado pela distância e
// pela direção de quem ouve. Ambulante grita o pregão, gente ao telefone passa falando, duplas que andam juntas conversam. A voz sempre combina com o sexo do avatar.
// No máximo 3 vozes ao mesmo tempo; tudo passa pelo botão Som.
const DIR = 'assets/voz/';
const MAX = 3, ALCANCE = 24;                  // vozes ao mesmo tempo; distância máxima (m) para alguém começar a falar

export function fazVozes(AC, saida, life, env){
  const estado = { pronto: false, tocadas: 0, erros: 0, tocando: 0, ultima: '', carregados: 0 };
  let M = null; const buffers = new Map(), fontes = [], descanso = new Map();        // descanso: quando cada pessoa pode falar de novo
  fetch(DIR + 'manifest.json').then((r) => r.json()).then((j) => { M = Object.entries(j.arquivos).map(([arq, v]) => ({ arq, ...v })); estado.pronto = true; }).catch(() => { estado.erros++; });
  const baixa = (arq) => { if (!buffers.has(arq)) buffers.set(arq, fetch(DIR + arq).then((r) => r.arrayBuffer()).then((b) => AC.decodeAudioData(b)).then((b) => { estado.carregados++; return b; }).catch((e) => { estado.erros++; buffers.delete(arq); return null; })); return buffers.get(arq); };
  const agora = () => AC.currentTime, sorteia = (l) => l[Math.floor(Math.random() * l.length)];
  // toca um arquivo preso a uma ou duas pessoas; a posição do som acompanha quem fala
  async function toca(item, quem){
    const vaga = { item, quem, no: null, pan: null, fim: agora() + 60 }; fontes.push(vaga);              // reserva a vaga já, para não passar do limite enquanto o arquivo baixa
    const buf = await baixa(item.arq); if (!buf){ fontes.splice(fontes.indexOf(vaga), 1); return; }
    const src = AC.createBufferSource(); src.buffer = buf; const pan = AC.createPanner(); pan.panningModel = 'equalpower'; pan.distanceModel = 'inverse'; pan.refDistance = 2.2; pan.rolloffFactor = 1.4; pan.maxDistance = 60;
    const g = AC.createGain(); g.gain.value = item.tipo === 'ambulante' ? 1.25 : 1; src.connect(g).connect(pan).connect(saida);
    vaga.no = src; vaga.pan = pan; vaga.fim = agora() + buf.duration; posiciona(vaga); src.start(); estado.tocadas++; estado.ultima = item.arq;
    src.onended = () => { const k = fontes.indexOf(vaga); if (k >= 0) fontes.splice(k, 1); };
  }
  function posiciona(f){ if (!f.pan) return; let x = 0, z = 0; for (const p of f.quem){ x += p.x; z += p.z; } x /= f.quem.length; z /= f.quem.length;
    if (f.pan.positionX){ const t = agora() + .2; f.pan.positionX.linearRampToValueAtTime(x, t); f.pan.positionY.linearRampToValueAtTime(1.6, t); f.pan.positionZ.linearRampToValueAtTime(z, t); } else f.pan.setPosition(x, 1.6, z); }
  let tProx = 0;
  return {
    estado,
    // ganho que o navegador aplica a uma voz a d metros (modelo "inverse"): serve para conferir que o volume cai com a distância
    ganhoA(d){ return 2.2 / (2.2 + 1.4 * (Math.max(d, 2.2) - 2.2)); },
    update(cam){
      if (!M || !life.people || !life.people.assado) return;
      const L = AC.listener, cx = cam.position.x, cy = cam.position.y, cz = cam.position.z, fx = -Math.sin(cam.rotation.y), fz = -Math.cos(cam.rotation.y);
      if (L.positionX){ const t = agora() + .2; L.positionX.linearRampToValueAtTime(cx, t); L.positionY.linearRampToValueAtTime(cy, t); L.positionZ.linearRampToValueAtTime(cz, t); L.forwardX.linearRampToValueAtTime(fx, t); L.forwardZ.linearRampToValueAtTime(fz, t); }
      else { L.setPosition(cx, cy, cz); L.setOrientation(fx, 0, fz, 0, 1, 0); }
      for (const f of fontes) posiciona(f);
      estado.tocando = fontes.length;
      const t = agora(); if (t < tProx || fontes.length >= MAX) return; tProx = t + 2.5;
      const peds = life.peds, n = life.pessoasNaRua, chuva = env.state ? env.state.rain > .3 : false, sexo = (i) => life.people.sexo(i), livre = (i) => (descanso.get(i) || 0) < t && !fontes.some((f) => f.quem.includes(peds[i]));
      const perto = []; for (let i = 0; i < n; i++){ const p = peds[i], d = Math.hypot(p.x - cx, p.z - cz); if (d < ALCANCE) perto.push([d, i]); } perto.sort((a, b) => a[0] - b[0]);
      for (const [d, i] of perto){ const p = peds[i]; if (!livre(i)) continue;
        // 1) dupla andando junta: conversa inteira (de 22 a 27 s) ou fala curta de dupla, com as vozes na ordem dos sexos dos dois
        if (p.lider !== undefined && p.lider < n && livre(p.lider)){ const s2 = [sexo(p.lider), sexo(i)], bate = (it) => it.sexos.length === 2 && ((it.sexos[0] === s2[0] && it.sexos[1] === s2[1]) || (it.sexos[0] === s2[1] && it.sexos[1] === s2[0]));
          const ops = M.filter((it) => (it.tipo === 'conversa' || it.tipo === 'dupla') && bate(it) && (chuva || !(it.contexto || []).includes('chuva')) && !(it.contexto || []).includes('ponto_onibus')); if (!ops.length) continue;
          const it = sorteia(ops); descanso.set(i, t + 70 + Math.random() * 60); descanso.set(p.lider, t + 70 + Math.random() * 60); toca(it, [p, peds[p.lider]]); return; }
        // 2) ambulante: pregão a cada 15 a 35 s (o de guarda-chuva só quando chove)
        if (p.vendedor){ const ops = M.filter((it) => it.tipo === 'ambulante' && it.sexos[0] === sexo(i) && ((it.contexto || []).includes('chuva') ? chuva : !chuva || Math.random() < .3)); if (!ops.length) continue;
          descanso.set(i, t + 15 + Math.random() * 20); toca(sorteia(ops), [p]); return; }
        // 3) alguém que passa falando ao telefone (uma em cada seis pessoas que chegam perto)
        if (p.v > 0 && p.lider === undefined && d < 14){ descanso.set(i, t + 90 + Math.random() * 90); if (Math.random() > .17) continue;
          const ops = M.filter((it) => it.tipo === 'telefone' && it.sexos[0] === sexo(i)); if (!ops.length) continue; toca(sorteia(ops), [p]); return; }
      }
    },
  };
}
