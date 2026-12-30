# Portaria principal do Residencial Palm Lame (blocos A, Rua do Conjunto)
**Modelada e exportada; o passe de foto parou no meio** porque a Direção me passou para a roupa. Só há foto do fim de tarde, no Blender. **Não vi na Unreal, nem de noite, nem na chuva.** A ADM ainda não começou.
- Origem do `conjunto.json`, igual aos blocos da base. Sai `portaria_principal` de `conjunto-entrada/provisorio`.
- `estrutura`, `azulejo`, `ferragem`, `miudo`, `vidro`, `luz`: ficam parados. `mexe`: cancelas, portas, janelas, portinhola e catraca, com pivô e eixo em `portaria.json`. `solto`: 24 coisas, com massa.
- **`letreiro.gltf` (novo, 30/12):** a chapa pintada de 1979, no lugar das letras soltas, que saíram de `ferragem.gltf`. Mesmo quadro das outras peças. Feito em `campo/marca/letreiro-palm-lame/`.
- **Cor vezes Vertex Color**: a oclusão e a sujeira estão no vértice. Texturas repetem em metros; a UV já está pronta.
- 1,19 milhão de triângulos, 43 MB de malha.
- **Esconderijo:** o azulejo bege solto no painel da palmeira (`azulejo_solto`).
- Pó sem história não tem: a pancada na laje é do caminhão de mudança, e está no livro do Gilson às 21:04.
- Tudo gerado por nós em código, `campo/interiores/blender/portaria/`. Letras OFL.
