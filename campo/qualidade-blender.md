# Refazer no Blender: capacete, carros, pessoas e objetos

Pedido do Victor (27/12, 16:42): melhorar com o Blender tudo o que der, o mais próximo da realidade em todas as texturas.

## Achado
Os 10 modelos em `assets/carros/*.glb` têm ZERO textura: a cor vem só por vértice e o brilho é calculado no shader. De perto isso não chega a real: faltam frisos, borracha, desenho do pneu, grade, lente do farol e costura do banco.

## Esteira por modelo (Actions, Blender sem tela)
1. Limpar malha, corrigir normais, chanfro de 2 a 4 mm nas quinas da lataria, vãos entre as peças com 4 mm de fundo escuro.
2. Abrir UV e assar do modelo denso para o leve: relevo, oclusão e máscara de material. 2K para carro, 1K para roda e capacete, em KTX2.
3. Materiais separados: pintura em camadas, plástico preto, borracha, cromado, vidro, lente, pneu com desenho e letras inventadas, disco, tecido.
4. Peças separadas e com nome (capô, portas, para-choques, retrovisores, rodas, vidros): é o que o dano por peças (DI) vai soltar.
5. Quatro degraus de distância saindo da mesma peça (`distancia-e-sumico.md`).

## Ordem
Capacete e piloto da moto; rodas e pneus; HB20 (o carro do teste) como padrão aprovado pelo Victor; Voyage; os outros 7; depois ônibus, objetos de rua e roupas.

## Portão de qualidade
Foto a 0,5 m, 2 m e 10 m, ao sol das 12h e à noite, ao lado da versão anterior. Só entra se for melhor nas três distâncias. Orçamento: 30 mil triângulos de perto, 6 MB por carro.
