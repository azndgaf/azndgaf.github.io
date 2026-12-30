# Rua do Conjunto: dez comércios e a estação
Veja `fotos/as-onze.jpg`, `fotos/rua-norte-noite.jpg`, `fotos/rua-sul-dia.jpg` e as `perto-*`.

| Comércio (planta) | Nome | Quem mandou fazer pediu |
|---|---|---|
| Farmácia | **Farmácia Anchieta** | chapa esmaltada de 1958, com ferrugem no parafuso |
| Padaria | **Panificadora Ponto Final** | caixa de acrílico queimada, com um tubo morto |
| Barbearia | **Barbearia Pezinho** | adesivo no vidro, já raspado |
| Salão e açaí | **Kelly & Mãe** e **Açaí Até a Borda** | letra de PVC com uma solta; adesivo com o canto descolado |
| Mercado e caixa | **Mercadinho Dois Cunhados** | lona, com o telefone antigo tampado |
| Tabacaria | **Tabacaria Nuvem Baixa** | tubo de LED, um apagado |
| Tatuagem | **Quintal do Tição** | tábua de porta velha |
| Loja de tudo | **Bazar Chega Quinta** | lona com a lista do que vende |
| Bar com sinuca | **Bar Última Ficha** | pintado à mão na parede |
| Borracharia | **Borracharia do Seu Olavo** | tábua e pneu pintados |
| Estação | **Estação Palm Lame** | placa de entrada, de plataforma e de saída |

## O que usar
- `rua_do_conjunto.gltf`: 20 malhas `rc_*`, 33 mil triângulos ao todo, em metros, frente para +Z, costas em zero, pivô no meio da face. Todas estão no zero, uma sobre a outra: use uma de cada vez.
- `texturas/T_rc_*`: cor, normal (OpenGL) e orm. `padaria_luz` é o que acende: multiplique de noite, zero com a loja fechada.
- `rua.json`: lugar de cada peça na frente, cor da parede e da barra, história, defeito e três coisas do dono para pôr em cena.
- `vetor/`: a arte limpa, sem estrago e com a letra em contorno.

## Cuidados
- **As frentes das fotos são estudo.** Parede, porta, prateleira e caixote servem só para julgar o letreiro na altura certa. A frente boa é da Cidade e dos Interiores; copie cor, barra e posição.
- Barbearia, copo de açaí, bar e pneu têm transparência: ficam a 1,5 mm da parede ou do vidro. No motor, use decalque se piscar.
- Mercadinho (6,5 m²), bazar (5,2 m²) e bar (5,1 m²) passam de qualquer limite da Cidade Limpa. É de propósito.
- Placa de estação: grafite, casinha e verde são nossos. Não entra marca de operadora.
- Tabacaria: aviso de 18 anos na porta, sem marca de fumo.

## O que falta provar
Só foi visto no Blender, de dia e de noite. Falta a Unreal, falta chuva e falta alguém que não seja eu aprovar. Dos nomes, uma busca rápida não achou negócio igual. São palavras comuns e pode haver um. Nada disso é registro de marca.

Fontes OFL em `campo/marca/letras/`. Refazer: em `gera/`, `artes_rua.py`, `gasta_rua.py`, `linhas.py`, `monta_rua.py -- exporta`, `escreve.py`.
