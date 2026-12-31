// "Chegou no bairro": decide QUANDO o letreiro toca. C++ puro. Mapa em prontos/letreiros-bairro/zonas-8m.png.
// A cada quadro (ou 5 vezes por segundo): int n = Vigia.Passa(...); se n > 0: ComImagem mostra o letreiro n (1 a 22) na versao Vigia.Versao; ComSom toca o som dele.
#pragma once
#include <cmath>
#include <cstdint>
#include <vector>
namespace Crime {
enum class EMostra : uint8_t { PrimeiraVez = 0, Sempre = 1, Nunca = 2 };      // menu, duas linhas com as mesmas tres escolhas: "Nome do bairro ao chegar" e "Som do bairro ao chegar"
enum class EVersao : uint8_t { Inteira, Curta };
struct Zonas { const uint8_t* px = nullptr; int larg = 0, alt = 0; double x0 = 0, y1 = 0, passo = 8;   // metros; x leste, y norte
	int Em(double x, double y) const { const int c = int(std::floor((x - x0) / passo)), l = int(std::floor((y1 - y) / passo)); return (px && c >= 0 && l >= 0 && c < larg && l < alt) ? px[l * larg + c] : 0; } };
class VigiaBairro {
public:
	Zonas Mapa; EMostra Opcao = EMostra::PrimeiraVez, OpcaoSom = EMostra::PrimeiraVez; bool ComImagem = false, ComSom = false; EVersao Versao = EVersao::Inteira;
	double PrecisaEntrar = 40, PrecisaFicar = 6, EsperaRepetir = 180, EsperaCalma = 4;   // m, s, s, s
	uint32_t Descobertos = 0;                                                            // vai no arquivo salvo: 1 bit por bairro
	int Atual = 0;
	bool Descoberto(int n) const { return n > 0 && (Descobertos >> (n - 1)) & 1u; }
	// ocupado: perseguicao, tiroteio, cena, menu aberto, morto. teleporte: carregou jogo ou viagem rapida.
	int Passa(double dt, double x, double y, bool ocupado, bool teleporte = false) {
		T += dt; Calma = ocupado ? 0 : Calma + dt; const int z = Mapa.Em(x, y); if (primeiro || teleporte) { ex = x; ey = y; primeiro = false; }
		if (z != Cand) { Cand = z; ex = x; ey = y; Ficou = 0; } else Ficou += dt;
		if (Cand && Cand != Atual && (std::hypot(x - ex, y - ey) >= PrecisaEntrar || Ficou >= PrecisaFicar)) { Atual = Cand; Fila = Atual; }   // entrou de verdade, nao so raspou na divisa
		if (!Fila) return 0; if (Fila != Atual) { Fila = 0; return 0; }
		const bool novo = !Descoberto(Fila); const bool img = Quer(Opcao, novo), som = Quer(OpcaoSom, novo);   // imagem e som sao independentes: da para ter so um deles
		if (!img && !som) { if (novo) Marca(Fila); Fila = 0; return 0; }
		if (!novo && T - Ultima[Fila] < EsperaRepetir) { Fila = 0; return 0; }
		if (Calma < (ocupado ? 1e9 : Interrompido ? EsperaCalma : 0)) { Interrompido = Interrompido || ocupado; return 0; }
		const int n = Fila; Fila = 0; Interrompido = false; ComImagem = img; ComSom = som; Versao = novo ? EVersao::Inteira : EVersao::Curta; Marca(n); return n; }
private:
	static bool Quer(EMostra o, bool novo) { return o == EMostra::Sempre || (o == EMostra::PrimeiraVez && novo); }
	double ex = 0, ey = 0, Ficou = 0, Calma = 1e6, T = 0, Ultima[33] = {}; bool primeiro = true, Interrompido = false; int Cand = 0, Fila = 0;
	void Marca(int n) { Descobertos |= 1u << (n - 1); Ultima[n] = T; }
};
}
