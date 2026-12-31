// Sangue do Cr1me Hed1ondo: a conta da gelatina v7 em C++ puro, sem depender da Unreal. Metros, segundos, Z para cima.
// Vale para qualquer superfície: parede, chão, teto, porta de carro. Quem chama só diz onde bateu e a normal.
//   1. Leque()  cria as gotas do tiro.   2. A cada quadro, Lugar(g, t) de antes e de agora: trace uma linha entre os dois.
//   3. Bateu? Marca(g, t, normal) devolve a mancha.   4. O volume da mancha entra em Escorrido::Junta; Passa(dt) faz descer.
#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <functional>
#include <unordered_map>
#include <vector>
namespace Crime {
struct V3 { double x = 0, y = 0, z = 0;
	V3 operator+(V3 b) const { return {x + b.x, y + b.y, z + b.z}; } V3 operator-(V3 b) const { return {x - b.x, y - b.y, z - b.z}; } V3 operator*(double k) const { return {x * k, y * k, z * k}; } };
inline double Dot(V3 a, V3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
inline V3 Cruz(V3 a, V3 b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
inline double Tam(V3 a) { return std::sqrt(Dot(a, a)); }
inline V3 Uni(V3 a) { const double l = Tam(a); return l > 1e-12 ? a * (1 / l) : V3{0, 0, 1}; }
inline double Lim(double v, double a, double b) { return std::min(b, std::max(a, v)); }
// sorteio com semente: o mesmo tiro dá a mesma mancha (repetição, rede, prova)
struct Sorte { uint64_t s; explicit Sorte(uint64_t semente = 1) : s(semente * 0x9E3779B97F4A7C15ull + 0x632BE59BD9B4E019ull) {}
	double operator()() { s ^= s >> 12; s ^= s << 25; s ^= s >> 27; return double((s * 0x2545F4914F6CDD1Dull) >> 11) * (1.0 / 9007199254740992.0); } };
constexpr double Pi2 = 6.283185307179586, G = 9.81;

struct Gota { V3 P, D; double v0, K, r, tom; };                    // K: freio do ar por metro; r: raio no ar (m); tom: -1 escuro a 1 claro
struct Mancha { V3 lugar, eixo; double raio, estica, tom, mm3; };  // eixo: para onde ela se alonga, já deitado na superfície; estica: 1 redonda a 5 risco

// Regra de quanto vai para onde: 75% saída, 15% volta, 10% lados. Sem saída: metade das gotas e nada atrás.
inline void Leque(std::vector<Gota>& sai, V3 P, V3 d, int n, double vel, double abre, double tom, Sorte& rnd) {
	d = Uni(d); const V3 l = Uni(Cruz(std::fabs(d.z) < .9 ? V3{0, 0, 1} : V3{1, 0, 0}, d)), c = Cruz(d, l); double lob[5][2]; for (auto& b : lob) { b[0] = rnd() * Pi2; b[1] = .5 + rnd() * .8; }
	sai.reserve(sai.size() + n);
	for (int k = 0; k < n; k++) {
		const bool jato = rnd() < .42; const double* j = jato ? lob[std::min(4, int(rnd() * 5))] : nullptr; const double a = j ? j[0] + (rnd() - .5) * .34 : rnd() * Pi2;
		double q; if (j) q = abre * j[1] * std::pow(rnd(), .7); else { q = std::pow(rnd(), 1.25); if (rnd() < .16) q *= 1.4 + rnd() * 1.1; q *= abre; }
		double r = .00020 + .0024 * std::pow(rnd(), 6.5) * (1.45 - std::min(1., q / abre)); if (rnd() < .025) r += .0012 * rnd();
		const V3 D = Uni(d + l * (std::cos(a) * q) + c * (std::sin(a) * q)); sai.push_back({P, D, vel * (.35 + .65 * rnd()), 2.1e-4 / r * .55, r, tom}); }
}
inline void Tiro(std::vector<Gota>& sai, V3 entra, V3 sai_, V3 d, int n, bool temSaida, Sorte& rnd) {
	d = Uni(d); const V3 lado = Uni(Cruz(std::fabs(d.z) < .9 ? V3{0, 0, 1} : V3{1, 0, 0}, d)); if (!temSaida) n /= 2; const int tras = int(n * (temSaida ? .15 : .7)), lados = int(n * (temSaida ? .10 : .3));
	if (temSaida) Leque(sai, sai_, d, n - tras - lados, 9, .42, .25, rnd); Leque(sai, entra, d * -1, tras, 3.2, .8, .1, rnd); Leque(sai, entra, lado, lados / 2, 2.6, .7, .1, rnd); Leque(sai, entra, lado * -1, lados - lados / 2, 2.6, .7, .1, rnd);
}
inline V3 Lugar(const Gota& g, double t) { const double S = std::log1p(g.K * g.v0 * t) / g.K; V3 p = g.P + g.D * S; p.z -= .5 * G * t * t; return p; }
inline V3 Veloc(const Gota& g, double t) { V3 v = g.D * (g.v0 / (1 + g.K * g.v0 * t)); v.z -= G * t; return v; }
inline Mancha Marca(const Gota& g, double t, V3 lugar, V3 normal) {
	normal = Uni(normal); const V3 v = Veloc(g, t); const double vn = std::fabs(Dot(v, normal)); const V3 tg = v - normal * Dot(v, normal); const double vt = Tam(tg);
	const double est = Lim(std::hypot(vt, vn) / (vn + .05), 1, 5), We = 1055 * (vn * vn + .3) * 2 * g.r / .06;
	return {lugar, vt > 1e-6 ? tg * (1 / vt) : Uni(Cruz(normal, std::fabs(normal.z) < .9 ? V3{0, 0, 1} : V3{1, 0, 0})), g.r * Lim(.72 * std::pow(We, .25), 1.1, 3.6), est, g.tom, 4.18879 * g.r * g.r * g.r * 1e9}; }

// Uma superfície plana onde o sangue junta e desce. "baixo" é a gravidade DO MUNDO deitada nela: por isso nunca escorre de cabeça para baixo.
struct Folha { V3 O, N, baixo, lado; double ladeira;               // ladeira: 1 parede em pé, 0 chão (não escorre)
	Folha(V3 origem = {}, V3 normal = {1, 0, 0}) : O(origem), N(Uni(normal)) { const V3 g{0, 0, -1}, b = g - N * Dot(g, N); ladeira = Tam(b); baixo = ladeira > .02 ? b * (1 / ladeira) : Uni(Cruz(N, std::fabs(N.x) < .9 ? V3{1, 0, 0} : V3{0, 1, 0})); lado = Cruz(baixo, N); }
	void Para2D(V3 p, double& x, double& y) const { x = Dot(p - O, lado); y = -Dot(p - O, baixo); }   // y cresce para cima
	V3 Para3D(double x, double y) const { return O + lado * x - baixo * y; } };
struct Traco { double x, y, meia, t; };
struct Fio { double x, y, V, Vc, tom, s, x0, espera, passo, meia; bool vivo; int n; std::vector<Traco> pts; };
class Escorrido {
public:
	Folha F; std::vector<Fio> Fios; double Fim; std::function<void(double x, double mm3, double tom)> ChegouNoFim; int MaxFios;
	Escorrido(Folha f, double fim /* y onde a superfície acaba, m */, uint64_t semente, int maxFios = 10) : F(f), Fim(fim), MaxFios(maxFios), rnd(semente) {}
	static double Cabeca(double V) { return .72 * std::cbrt(std::max(V, 1.) / 1.136) * .001; }
	void Junta(double x, double y, double V, double tom, double r = .003) {
		if (F.ladeira < .15) return; const auto k = Chave(x, y, .012); auto it = monte.find(k); if (it == monte.end()) it = monte.emplace(k, Monte{0, x, y, 0, 19 + rnd() * 17}).first;
		Monte& b = it->second; if (V > b.m) { b.m = V; b.x = x; b.y = y - r * .8; } b.V += V; if (b.V > b.lim / F.ladeira) { Nasce(b.x, b.y, b.V, tom, b.lim / F.ladeira); b.V = b.m = 0; b.lim = 24 + rnd() * 22; } }
	bool Passa(double dt) {                                        // devolve se algo mexeu: se não, não redesenhe a folha
		T += dt; bool mudou = false;
		for (size_t i = 0; i < Fios.size(); i++) { Fio& f = Fios[i]; if (!f.vivo) continue; mudou = true; if ((f.espera -= dt) > 0) continue; const double falta = f.V / f.Vc - 1; if (falta <= 0) { f.vivo = false; continue; }
			const double v = Lim(.055 * std::pow(falta, .75), .0035, .24) * F.ladeira; if (falta < 1.1 && rnd() < dt * 2.6) { const double e = rnd(); f.espera = .08 + e * e * 1.3; continue; }
			const double dy = v * dt; f.y -= dy; f.meia = Cabeca(f.V); const double alvo = f.x0 + (std::sin(f.y * 61 + f.s * 7) * .5 + std::sin(f.y * 137 + f.s * 13) * .3 + std::sin(f.y * 23 + f.s * 3) * .6) * .0011; f.x += (alvo - f.x) * std::min(1., dy * 90);
			double gasta = 1; for (int q = -1; q <= 1; q++) { auto it = trilha.find(Chave(f.x + q * .004, f.y, .004)); if (it != trilha.end() && it->second.n != f.n) { const double p = std::min(1., dy * 160); f.x += (it->second.x - f.x) * p; f.x0 += (it->second.x - f.x0) * p; gasta = .30; break; } } trilha[Chave(f.x, f.y, .004)] = {f.n, f.x};
			const double ht = std::max(.00070, f.meia * .52); f.V -= dy * 1000 * ht * 2000 * .055 * gasta; if (f.pts.back().y - f.y > f.passo) { f.pts.push_back({f.x, f.y, ht * (gasta < 1 ? .9 : 1), T}); if (f.pts.size() > 134) { size_t w = 0; for (size_t a = 0; a < f.pts.size(); a += 2) f.pts[w++] = f.pts[a]; f.pts.resize(w); f.passo *= 2; } }
			auto b = monte.find(Chave(f.x, f.y, .012)); if (b != monte.end() && b->second.V > 2) { f.V += b->second.V * .8; b->second.V = 0; }
			for (Fio& o : Fios) if (&o != &f && !o.vivo && o.V > 0 && std::fabs(o.x - f.x) < f.meia + o.meia * .6 && f.y > o.y && f.y - o.y < f.meia + o.meia * 1.4) { f.V += o.V * .85; o.V = 0; }
			if (f.y < Fim + .001) { if (ChegouNoFim) ChegouNoFim(f.x, f.V, f.tom); f.V = 0; f.vivo = false; } }
		return mudou; }
private:
	struct Monte { double V, x, y, m, lim; }; struct Rastro { int n; double x; }; std::unordered_map<int64_t, Monte> monte; std::unordered_map<int64_t, Rastro> trilha; Sorte rnd; double T = 0; int conta = 0;
	static int64_t Chave(double x, double y, double c) { return (int64_t(std::llround(x / c)) << 32) ^ (int64_t(std::llround(y / c)) & 0xffffffffll); }
	void Nasce(double x, double y, double V, double tom, double Vc) { if (int(Fios.size()) >= MaxFios) { size_t p = 0; double m = 1e9; for (size_t i = 0; i < Fios.size(); i++) { const double d = std::hypot(Fios[i].x - x, Fios[i].y - y); if (Fios[i].vivo && d < m) { m = d; p = i; } } if (m < .05) Fios[p].V += V; return; }
		const double m = Cabeca(V); Fio f{x, y, V, Vc * .82, tom, rnd() * 40, x, .05 + rnd() * .5, .006, m, true, conta++, {}}; f.pts.push_back({x, y + m * .8, m * .30, T}); Fios.push_back(f); }
};
}
