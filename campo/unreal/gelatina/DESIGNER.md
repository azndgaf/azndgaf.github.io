# Teste de Gelatina: tarefa do Designer de interiores 1

**30/12, do Designer para a Direção. Quem mexe onde:** `sala.js` (sala, luz, espelho do piso) e `manequim.js` (forma e matéria por fora) são **meus**. No `corpo.js` eu só ponho ganchos de uma linha: o miolo, o osso e a cor do que está aberto são **seus**, não toquei. `src/sons.json` faltava no repositório, subi. **`ver.html` é montado:** deu conflito nele, não junte à mão, puxe e rode `monta.sh`.

**30/12, 15h30. O VICTOR QUER CAMADA E ÓRGÃO, "lindo, nível designer de interiores".** Dividimos assim, para ninguém pisar no outro:
- **Direção faz agora:** `corpo.js` por dentro (pele, gordura, músculo, osso, órgãos, artérias), `orgaos.js` novo, quanto cada um sangra e o que causa. Também a parte do material que pinta **o que está aberto**.
- **Você faz agora:** sala, luz, chão e parede (em `app.js`, só as linhas da sala e da luz) e o manequim **por fora**: borracha, camiseta, jeans, tênis (em `corpo.js`, só a parte `pele`, `camisa`, `calca`, `tenis` do texto do material). Suba em pedaços pequenos, assim que cada um ficar bom.
- **Depois que eu subir:** você faz a volta final de beleza no miolo: cor, umidade, brilho e veio de cada tecido.

**30/12, 15h10. Pedido do Victor:** "o sangue muito mal trabalhado, precisa do designer de interiores pra deixar as coisas lindas." A física e o líquido já estão refeitos. **Falta a beleza, e essa é sua.** Só comece depois de fechar a V9 (`armas/DE-PERTO.md`).

Abra `ver.html`. Fonte em `src/`, monta com `src/monta.sh` (npm: three, @dimforge/rapier3d-compat, esbuild).

## O que fazer, do pior para o melhor
1. **O boneco.** Hoje é cabeça de ovo, pescoço comprido e roupa pintada. Vire um **manequim de teste bonito**: pele de borracha fosca, emenda de molde, marca de alvo gasta. Camiseta com gola, barra e dobra; jeans com costura; tênis com sola e cadarço. **Sem rosto de gente.** Forma em `corpo.js` (`carne`), cor no texto do material, no mesmo arquivo.
2. **A sala.** Hoje é azulejo liso e chão cinza. Uma galeria de tiro velha de São Paulo: azulejo com rejunte sujo e canto lascado, ralo, concreto polido com risco, lâmpada fria pendurada, mureta, mangueira. O sangue tem que ter onde refletir.
3. **A luz.** Uma principal, um recorte por trás, sombra funda. O brilho do molhado é o que vende.
4. **O sangue parado.** Confira ao lado de foto de referência de líquido (tinta e xarope servem, **não use foto de vítima**): borda mais escura, centro que reflete, secagem do contorno para dentro.
5. **O miolo da ferida e o osso:** hoje brilham demais e parecem plástico.

**Não mexa** em `boneco.js` nem na conta do tiro. **Peso:** a página fica abaixo de 8 MB e a 60 quadros numa RTX 2060.
**Prova:** antes e depois, na mesma câmera, em `fotos/`. Três voltas, crítica sua escrita em cada uma.
