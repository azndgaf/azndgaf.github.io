# ELE 2
**Melanina 0,275**, no rosto, pescoço, peito, braço e mão. Está escuro ou claro na sua luz? Mude **só esse número**, em todo lugar de uma vez.
**Pôr:** `../ROSTO.md`. Conferido em cima da `limpa-ele2.jpg` (`../fotos/rosto/folhas-em-cima-dos-dois.jpg`): olho, nariz, boca, barba e orelha caem no lugar. **Não provado na Unreal.**

**O que você já acertou, mantenha:** cor de sobrancelha, bigode e barba, e o rosto torto. Se o lábio de hoje estiver melhor que o meu, segure o seu: `ccl.g` é a máscara dele.
1. **Ruga da bochecha, paralela demais:** multiplique a força da normal **dele** por `lerp(.25, 1, ruído)`, com ruído de 0,6 a 1,5 cm, diferente em cada lado. Em repouso, metade disso; inteira só na careta.
2. **Contorno escuro na mandíbula:** é raiz de fio amontoada na beira da malha. Encolha o fio até sumir onde `opp.b` < 0,25 e baixe a densidade junto com ele. A raiz pintada (`ccl.b`) já some por sorteio, não por linha.
3. **Têmpora reta:** use `opp.b` como densidade do raspado. Ele acaba torto, numa faixa de 1 a 1,5 cm. Nessa faixa, fio com 40% do comprimento e 60% da grossura, em direções soltas (até 25° de erro).
4. **Olho:** `../ROSTO.md`, "Olho", e `../olho/T_olho_branco.png`.
5. **De um lado só:** cicatriz clara e sem pelo no lado direito do queixo; três pintas; falha de barba diferente em cada lado. Já estão nas folhas.
6. **Óleo:** `opp.r`. Testa no meio, nariz e queixo brilham; bochecha não.
**Bolsa do olho:** não mexi, a cor dali está em 55%.
**Pelo:** cabelo, sobrancelha, bigode e barba com melanina 0,965 e vermelho 0,35. Um fio em cada 40 grisalho na barba.
