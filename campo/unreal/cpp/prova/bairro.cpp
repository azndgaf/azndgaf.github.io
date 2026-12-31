// g++ -O2 -std=c++17 -I.. bairro.cpp -o b && ./b zonas.raw 1948 2806 x0 y1
#include "Bairro.h"
#include <cstdio>
#include <cstdlib>
#include <string>
using namespace Crime; int F = 0; void ok(bool c, const char* s) { std::printf("%s %s\n", c ? "ok   " : "FALHA", s); F += !c; }
int main(int, char** a) {
	const int W = atoi(a[2]), H = atoi(a[3]); std::vector<uint8_t> P(W * H); FILE* f = fopen(a[1], "rb"); ok(fread(P.data(), 1, P.size(), f) == P.size(), "mapa lido"); fclose(f); Zonas Z{P.data(), W, H, atof(a[4]), atof(a[5]), 8};
	{ VigiaBairro v; v.Mapa = Z; std::string s; int n; for (double y = 5000; y > -7400; y -= 14 * .2) if ((n = v.Passa(.2, 200 - (5000 - y) * .13, y, false))) s += std::to_string(n) + " "; std::printf("      de Santana ao Grajau, a 50 km/h: %s\n", s.c_str()); ok(s.size() > 8, "atravessar a cidade descobre varios bairros"); }
	uint8_t q[2] = {1, 2}; Zonas M{q, 2, 1, -1000, 1000, 1000}; auto ir = [](VigiaBairro& v, double a_, double b, bool oc = false) { int r = 0; const double p = a_ < b ? 2 : -2; for (double x = a_; p > 0 ? x <= b : x >= b; x += p) { const int n = v.Passa(.2, x, 500, oc); if (n) r = r * 10 + n; } return r; };
	{ VigiaBairro v; v.Mapa = M; ok(ir(v, -200, 200) == 12, "primeira vez: toca os dois"); ok(v.Versao == EVersao::Inteira, "primeira vez e inteira"); ok(ir(v, 200, -200) == 0, "voltar nao repete"); }
	{ VigiaBairro v; v.Mapa = M; ir(v, -200, -100); int r = 0; for (int i = 0; i < 40; i++) r += ir(v, -20, 20) + ir(v, 20, -20); ok(r == 0, "raspar na divisa nao dispara"); }
	{ VigiaBairro v; v.Mapa = M; v.Opcao = EMostra::Sempre; ok(ir(v, -200, 200) == 12, "sempre: primeira"); ok(ir(v, 200, -200) == 0, "sempre: espera 3 minutos"); for (int i = 0; i < 1000; i++) v.Passa(.2, -200, 500, false); ok(ir(v, -200, 200) == 2 && v.Versao == EVersao::Curta, "sempre: depois repete na versao curta"); }
	{ VigiaBairro v; v.Mapa = M; v.Opcao = v.OpcaoSom = EMostra::Nunca; ok(ir(v, -200, 200) == 0 && v.Descoberto(1) && v.Descoberto(2), "nunca: nao toca, mas marca no mapa"); }
	{ VigiaBairro v; v.Mapa = M; v.Opcao = EMostra::Nunca; ok(ir(v, -200, 200) > 0 && !v.ComImagem && v.ComSom, "imagem nunca, som na primeira vez: so o som"); }
	{ VigiaBairro v; v.Mapa = M; v.OpcaoSom = EMostra::Nunca; ok(ir(v, -200, 200) > 0 && v.ComImagem && !v.ComSom, "som nunca: so a imagem"); }
	{ VigiaBairro v; v.Mapa = M; v.OpcaoSom = EMostra::Sempre; ir(v, -200, 200); ir(v, 200, -200); for (int i = 0; i < 1000; i++) v.Passa(.2, -200, 500, false); ok(ir(v, -200, 200) == 2 && !v.ComImagem && v.ComSom, "som sempre, imagem so na primeira: repete so o som"); }
	{ VigiaBairro v; v.Mapa = M; ir(v, -200, -100); ok(ir(v, -100, 300, true) == 0, "em perseguicao nao toca"); int n = 0, k = 0; while (!n && k++ < 100) n = v.Passa(.2, 300, 500, false); ok(n == 2 && k * .2 >= 3.9, "toca uns 4 s depois que acalma"); }
	std::printf("%d falhas\n", F); return F; }
