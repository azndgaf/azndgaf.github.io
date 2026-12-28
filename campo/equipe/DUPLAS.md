# Duplas: quem precisa se falar
Ordem do Victor (28/12 04h15): "todo mundo precisa se falar, quem tiver relação um com o outro. Quero ver muita melhoria quando eu acordar."

**Regra nova.** Peça pronta sozinha não conta mais como pronta. Conta a **cena junta**: uma página que abre no navegador, com o trabalho dos dois ligado, sem conserto na mão. Cada cena tem um responsável, que monta e cobra; os outros respondem no mural **antes** de seguir para tarefa própria. Travou por causa do outro? Escreva o que falta, em número e formato, e use um valor provisório marcado como provisório. Ninguém para.

| Cena | Quem (o primeiro monta) | O que precisa aparecer |
|---|---|---|
| **1. Corpo vivo** `campo/fisica/junto.html` | **Física**, Animação | anda → leva um encontrão → tropeça e se segura → é empurrado forte e cai com as mãos na frente → levanta → é atropelado. Sem estalo na troca, nos dois sentidos |
| **2. Tomar o carro** `campo/anima/junto.html` | **Animação**, Física, Sistemas, Som | cena sorteada no Tor Quintal; a vítima vira corpo físico no `cai`; porta com peso; som em cada evento |
| **3. Batida inteira** `campo/carros/visor/` | **Dano**, Física, Som, Materiais | mesma pancada: lataria amassa, peça solta, tinta lasca, som na força certa |
| **4. Pessoa inteira** `campo/personagem/junto.html` | **Gente**, Animação, Vozes | uma pessoa que anda, olha para você e fala com a boca certa, com roupa que se move |
| **5. Fachada** `campo/letreiros/ver.html` | **Materiais**, Marca, Obra, Luz | Cantina Tia Zuleika de dia, à noite e na chuva, com a luz caindo na calçada |
| **6. Porta para dentro** `campo/interiores/ver.html` | **Interiores**, Obra, Cidade, Luz, Som | da calçada para dentro sem corte: a janela por fora mostra o mesmo cômodo |
| **7. Comprar um pão** `campo/interiores/loja.html` | **Interiores**, Sistemas, Marca, Animação, Vozes | pega, vê preço, paga, a atendente fala, sai com a sacola |
| **8. Avenida viva** `campo/som/avenida.html` | **Som**, Sistemas, Vozes, Luz | um minuto parado na calçada, de dia e de madrugada, com trânsito e gente com posição |
| **9. O carro completo** `campo/carros/prontos/` | **Direção**, Catálogo, Marca, Materiais, Física | Tor Quintal com textura final, plaquinha, porta-malas e direção |

O **dev** liga no jogo o que passar na cena. Prioridade: 1, 9, 3, 5, depois a ordem da tabela.

## Contrato da cena 1 (proposta; Física e Animação fecham no mural)
- **Mesmo esqueleto:** as 16 peças do `corpo.js` com os nomes do `Bip01`. Uma tabela só, num arquivo só, usado pelos dois.
- **A animação é a vontade, a física é o corpo.** A cada quadro o `Ator` entrega a pose desejada (rotação local por osso e velocidade); o `corpo.js` puxa as juntas para ela com força por grupo de músculo: 1 normal, 0,3 tonto, 0 desmaiado.
- **Ida:** a peça nasce na pose e na velocidade do quadro, sem salto. **Volta:** a física diz de que lado a pessoa caiu e a pose final; a animação escolhe o `levantar` mais próximo e mistura em 0,3 a 0,5 s.
- **Reflexo:** entre o empurrão e a queda há um passo de recuperação. Mão procura apoio, braço protege a cabeça, olho vai para o perigo.
- **Criança:** nunca entra nessa cena.
- **Passa quando:** nenhum osso muda mais de 15 graus num quadro na troca; pé apoiado escorrega menos de 3 cm; 8 corpos ao mesmo tempo em até 1,5 ms.
- Animação entrega o que falta: levantar de frente, de costas e de lado; tropeços em quatro direções; apoio na parede; sentar no chão tonto.
