// A abertura do jogo (assets/abertura, vinda de campo/menu/abertura) roda num quadro isolado, por cima de tudo, enquanto a cidade carrega por trás.
// Enquanto ela passa, o jogo NÃO desenha a 60 quadros: desenha uma vez para aquecer os shaders, só em momento sem filme, e para. O jogador só é solto depois do título.
const quadro = document.getElementById('abertura');
export const abre = { ativa: !!quadro, tocou: false, acabou: false };
let fim; export const terminou = quadro ? new Promise((ok) => { fim = ok; }) : Promise.resolve('sem abertura');
const API = () => { try { return quadro && quadro.contentWindow && quadro.contentWindow.ABERTURA; } catch (e) { return null; } };
export function fase(){ const a = API(); return !abre.ativa ? 'fim' : a ? a.fase : 'espera'; }
export function progresso(p){ const a = API(); if (abre.ativa && a) a.progresso(p); }
export function pronto(){ const a = API(); if (abre.ativa && a) a.pronto(); }
export function cala(){ const a = API(); if (a && abre.tocou) a.cala(2); setTimeout(() => quadro && quadro.remove(), 2300); }      // a música do título segue no menu e some quando ele entra na rua
function acaba(porque){ if (!abre.ativa) return; abre.ativa = false; abre.acabou = true; document.body.classList.remove('abrindo'); if (quadro){ quadro.classList.add('some'); setTimeout(() => { quadro.style.display = 'none'; }, 1300); } fim(porque); }
if (quadro){
  window.__abertura = { tocando(p){ abre.tocou = true; p.then(() => acaba('título')); }, get fase(){ return fase(); }, get ativa(){ return abre.ativa; }, acaba };
  // se a página da abertura não abrir (arquivo faltando, navegador antigo), o jogo segue sem ela
  quadro.addEventListener('error', () => acaba('erro')); setTimeout(() => { if (!API()) acaba('não carregou'); }, 25000);
}
