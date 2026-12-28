// só para teste: imita a placa que compila em paralelo. O programa "fica pronto" 150 a 900 ms depois de pedido
(() => { const G = WebGL2RenderingContext.prototype, ge = G.getExtension, lk = G.linkProgram, gp = G.getProgramParameter, gl = G.getProgramInfoLog, q = new WeakMap(); window.__cedo = 0; window.__cedoOnde = {};
  G.getExtension = function (n){ return n === 'KHR_parallel_shader_compile' ? { COMPLETION_STATUS_KHR: 0x91B1 } : ge.call(this, n); };
  G.linkProgram = function (p){ lk.call(this, p); q.set(p, performance.now() + 150 + Math.random() * 750); };
  const cedo = (p) => { const t = q.get(p); if (t && performance.now() < t){ window.__cedo++; const e = new Error().stack.split('\n').filter((l) => !/three\.module|naotrava|<anonymous>/.test(l)).slice(1, 4).map((l) => l.trim().replace(/http:\/\/localhost:\d+\//, '')).join(' < '); window.__cedoOnde[e] = (window.__cedoOnde[e] || 0) + 1; q.delete(p); } };      // quem usou antes de ficar pronto: na placa de verdade seria um bloqueio
  G.getProgramParameter = function (p, k){ if (k === 0x91B1) return performance.now() >= (q.get(p) || 0); cedo(p); return gp.call(this, p, k); }; G.getProgramInfoLog = function (p){ cedo(p); return gl.call(this, p); }; })();

// e diz que é a placa do Victor
{ const G = WebGL2RenderingContext.prototype, gp = G.getParameter; G.getParameter = function (k){ return k === 37446 ? 'ANGLE (NVIDIA, NVIDIA GeForce RTX 2060 (0x00001F08) Direct3D11 vs_5_0 ps_5_0, D3D11)' : k === 37445 ? 'Google Inc. (NVIDIA)' : gp.call(this, k); }; }
