 # Automação de PDF

Este projeto permite unir e dividir arquivos PDF usando Python.

## O que ele faz
- Une todos os PDFs encontrados na pasta `arquivos` em um único arquivo chamado `arquivo_final.pdf`.
- Divide um PDF específico da pasta em arquivos menores, por página ou por intervalo de páginas.

## Como usar
1. Coloque os arquivos PDF dentro da pasta `arquivos`.
2. Abra um terminal na pasta do projeto.
3. Instale a dependência:
   ```bash
   pip install pypdf2
   ```
4. Execute o script:
   ```bash
   python "projeto .py"
   ```
5. Escolha a opção desejada no menu:
   - `1` — unir PDFs
   - `2` — dividir um PDF

## Estrutura de arquivos
- `projeto .py` — script principal que une e divide PDFs.
- `arquivos/` — pasta onde você deve colocar os PDFs de entrada.
- `README.md` — instruções para usar o projeto.

## Publicar no GitHub
1. Crie um repositório novo no GitHub.
2. No projeto local, execute:
   ```bash
   git init
   git add .
   git commit -m "Primeiro commit - automação de PDF"
   git branch -M main
   git remote add origin <URL-do-repositório>
   git push -u origin main
   ```
3. No GitHub, atualize o README e adicione imagens ou exemplos se desejar.

## Dica para portfólio
- Use este projeto como exemplo de automação.
- Explique o que faz, a tecnologia usada e o resultado esperado.
- Atualize o README com capturas de tela ou exemplos de uso, se quiser.
