# Letreiro de cada bairro (Direção, 31/12, 04h20)
Aparece **no alto, no meio, pequeno**, quando o jogador entra no bairro. **Só o nome e o desenho, sem frase** (regra do Victor; a Liberdade leva o nome em japonês). Cada um com uma animação que é só dele. Abra `pagina/index.html`.
Entra em até uns 3 segundos, fica 2, some subindo em 0,65. Uns 27% da largura da tela, no máximo 430 px em 1080.

| bairro | ideia | bairro | ideia |
|---|---|---|---|
| Grajaú | pixo riscado na hora, traço por traço (**aprovado**) | Pinheiros | **teste 31/12:** uma linha só desenha casarão, árvore, prédio, mural e bar, e acende o varal (a araucária antiga está em `pinheiros_antes`, no `bairros2.py`; animação no histórico do git) |
| Jardins | hera crescendo embaixo do nome | Ibirapuera | antes o parque é de todo mundo (mato, pipoqueiro, gente no papelão, caramelo); a redoma desce, poda tudo que passa da borda e vira bandeja chique (31/12, ideia do Victor). As pessoas são varridas inteiras, nunca cortadas |
| Brás | cartaz de oferta escrito no canetão, com a caneta em cena (31/12) | Morumbi | pedra, e a luz acende letra por letra |
| Capão | bomb sendo feito: risco claro, spray gordo em vai e volta letra por letra, degradê, traço grosso, filete, X e escorrido (31/12) | Paraisópolis | laje sobre laje, janela acendendo |
| Paulista | a letra I é a antena: sobe, o nome sai de trás dela, os faróis correm embaixo (31/12) | Heliópolis | sol nasce, pipa passa |
| Faria Lima | torres de vidro crescem e puxam a seta; o pingo do i é a alta da bolsa (31/12) | Ipiranga | balaústre do centro para fora |
| Augusta | neon velho: letra S falha e solta faísca, A cansado, metade do risco queimada (31/12) | Mooca | futebol de bairro: muro de estádio velho, torcida, bandeira grená e a bola de capotão que crava e vira o O (31/12). Sem escudo nem nome de clube |
| Centro | leque de latão, pombos, e embaixo da marquise quem mora na rua: barracas, gente dormindo, cachorro, carroça (31/12). Pequeno e quieto, sem piada | Santo Amaro | o ônibus chega lotado, freia, a turma vai junto, e o nome corre no letreiro dele (31/12). Pintura nossa, sem empresa nem número de linha |
| Liberdade | as três luminárias acendem | Interlagos | cinco luzes vermelhas e largada |
| Perdizes | placa enferrujada pendurada direito; o parafuso cede, ela cai, a borda torta vira ladeira e o bairro sobe nela, com o estudante a pé (31/12) | Santana | asas abrem |
| Diadema | solda correndo | Baixada | sol se pondo no mar |

**Letra:** pixo e bomb são nossos (`fonte/pixo.py`, `fonte/bomb.py`); as outras são fontes livres (OFL), com o nome delas em `letreiros.py`. **Falta:** passar para a Unreal, o som de cada um (lata chacoalhando, zumbido do neon, solda) e Tatuapé, se quiser separado.

## Quando aparece (Victor, 31/12, 11h56)
É a **descoberta do bairro**: a primeira vez que o jogador entra no lugar. No menu, em Jogo:
**Nome do bairro ao chegar:** `Só na primeira vez` (padrão) · `Sempre` · `Nunca`
- O jogo salva a lista de bairros descobertos em cada partida salva.
- *Proposta da Direção:* em `Sempre`, a primeira visita toca inteira e as outras tocam uma versão curta, de 1,5 s. Só conta como entrada depois de 40 m para dentro, e o mesmo bairro espera 3 minutos para repetir, para não piscar andando na divisa.
- Não aparece durante perseguição, tiroteio ou cena: espera acalmar.
- `Nunca` também marca o bairro como descoberto no mapa.

## Letra e matéria (31/12, 13h)
O Victor: *"as tipografias ainda tão pobres"*. Regra: **fonte pronta é só o osso.** Cada nome é deformado, cortado ou costurado com o desenho: a antena da Paulista é o I, o sol de Heliópolis é o Ó, o pneu de Interlagos é o O, as lâmpadas de Pinheiros são os pingos do i, o pingo de Lima é a alta da bolsa. Letras em `fonte/letra4.py`; matéria do Designer de Interiores em `materia/`.

**Segunda volta (31/12, 13h20), com "olhar de diretor da Rockstar":** o letreiro é **uma coisa que só existe naquele bairro**, e o nome é feito dela. Baixada: prédios tortos da orla. Mooca: era cantina com pizza no O; trocada no mesmo dia por futebol de bairro (`fonte/rua6.py`). Centro: letra de portaria de 1935, com pombo. Ipiranga: a espada do grito é o I. Liberdade: romano escrito com a construção do ideograma. Jardins: hera aparada, cerca elétrica e câmera que vira para você. Augusta: caixa de lata com seta de lâmpadas, metade queimada. Paraisópolis: nome pintado nas paredes. Fonte em `fonte/rua5.py`.

**Terceira volta (31/12, 13h30).** O Victor aprovou Baixada, Jardins e Brás; viraram a régua: **as letras são a coisa, e alguma coisa acontece.** Santana: o teco-teco escreve o nome com fumaça. Faria Lima: cada letra é uma torre de vidro e a seta sobe de topo em topo. Pinheiros: lousa de bar, o giz desenha a rua. Interlagos: pedaço da pista, o carro larga e deixa borracha no nome. Fonte em `fonte/rua6.py`.


## Régua do Victor (31/12, 14h47)
**"O único que eu real gostei foi a Augusta."** Letreiro bom = um objeto só que existe na rua, com luz própria, um defeito e matéria de verdade. Sem boneco, sem cena, sem historinha. Os outros 21 são rascunho até passarem ao lado da Augusta. Ideias dele que ficam: Centro chique dos anos 50 que decaiu e foi ocupado; Ipiranga no grito heroico; Liberdade de filme japonês; Mooca de futebol, não cantina.
