# O Cidadão do Everaldo · passe de vida (30/12)
Nenhuma malha, pivô ou UV do carro mudou. São objetos e textura por cima; o carro sem dono continua na pasta de cima.

**Montar:** `presos.gltf`, `soltos.gltf` e `vidro.gltf` no mesmo zero do carro. Pele: troque as texturas de `M_cid_painel`, `M_cid_volante` e `M_simbolo` pelas `T_eve_*` de mesmo nome. `cidadao-interior-gasto.gltf` já vem trocado, mas usa a malha da pasta de cima (`../`). Relevo OpenGL: inverta o verde. `M_eve_tela` é a tela acesa do celular.

**DANO, o que é preso e o que voa** (tudo em `vida.json`: massa, pivô, a que peça se prende):
- **Preso:** capa de bolinha, tapete, juta, areia, carregador, pote de bala, celular. O celular solta da garra em batida forte.
- **Pêndulo:** sapatinho (pivô no retrovisor) e chaves (pivô na ignição).
- **Voa:** marmita (850 g), garrafa (300 g), almofada, caderno, os dois chinelos, flanela, recibo, papéis de bala.

**O gasto e a causa:** couro liso e escuro onde a mão esquerda para, às dez e meia; pouco na direita, que vive no celular. Sol no topo do painel. Círculo da ventosa antiga, que caiu e virou garra. Pó só na fresta, e menos do lado do passageiro. Risco de chave na coluna. Volume, vento e *atender* meio apagados. No vidro, película com o arco da flanela, dedo e meio adesivo, longe da frente dele.

**Peso:** 175 mil triângulos, 6 MB de malha, 14 MB de textura em disco. **Só a capa de bolinha tem 90 mil:** esconda além de 4 m ou com o carro em movimento por fora. Somado ao painel (128 mil), dá 303 mil dos 350 mil do carro: falta versão leve.

**Provado:** Blender, com os arquivos daqui, dia e noite. **Não vi na Unreal, não medi na placa, não testei o balanço.** Contato conferido no olho, não por medida.

**Não passa ainda:** bancos, portas e carpete são os do carro antigo, lisos: sem amassado, sem cotovelo no tecido, sem bolso na porta. Isso é forma; espera Carros.

**Fonte:** `campo/interiores/blender/everaldo/`: `arte_e.py`, `pele.py`, `vida.py monta`, `../farmacia/assa.py miudas`, `exporta_e.py`, `prova_e.py`, com `KTMP=/tmp/cv/`.
