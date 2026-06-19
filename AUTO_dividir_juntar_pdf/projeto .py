import os
import PyPDF2

pasta = 'arquivos'


def listar_pdfs():
    if not os.path.isdir(pasta): #Caso não colocar  o pdf dentro da pasta "arquivos", o programa irá informar que a pasta não foi encontrada.
        raise FileNotFoundError(f"A pasta '{pasta}' não foi encontrada, coloque os arquivos  na pasta 'arquivos no canto superior esquerdo'.")

    lista_arquivos = sorted(os.listdir(pasta))
    pdfs = [arq for arq in lista_arquivos if arq.lower().endswith('.pdf')]
    return pdfs


def unir_pdfs():
    pdfs = listar_pdfs()
    if not pdfs:
        print('Nenhum arquivo PDF encontrado na pasta. Coloque os PDFs dentro da pasta "arquivos".')
        return

    merger = PyPDF2.PdfMerger()
    for arquivo in pdfs:
        caminho = os.path.join(pasta, arquivo)
        print(f'Adicionando: {caminho}')
        merger.append(caminho)

    saida = 'arquivo_final.pdf'
    merger.write(saida)
    merger.close()
    print(f'PDFs unidos em: {saida}')


def dividir_pdf():
    pdfs = listar_pdfs()
    if not pdfs:
        print('Nenhum arquivo PDF encontrado na pasta. Coloque um PDF dentro da pasta "arquivos".')
        return

    print('Escolha o PDF para dividir:')
    for idx, arquivo in enumerate(pdfs, start=1):
        print(f'{idx} - {arquivo}')

    escolha = input('Número do PDF: ').strip()
    if not escolha.isdigit() or not (1 <= int(escolha) <= len(pdfs)):
        print('Escolha inválida.')
        return

    arquivo_escolhido = pdfs[int(escolha) - 1]
    caminho = os.path.join(pasta, arquivo_escolhido)

    leitor = PyPDF2.PdfReader(caminho)
    num_paginas = len(leitor.pages)
    print(f'O arquivo tem {num_paginas} páginas.')

    print('Opções de divisão:')
    print('1 - Dividir em arquivos separados por página')
    print('2 - Extrair intervalo de páginas para um novo PDF')
    print('3 - Remover páginas e salvar o restante em um novo PDF')
    modo = input('Modo (1, 2 ou 3): ').strip()

    if modo == '1':
        base, _ = os.path.splitext(arquivo_escolhido)
        for pagina in range(num_paginas):
            escritor = PyPDF2.PdfWriter()
            escritor.add_page(leitor.pages[pagina])
            nome_saida = f'{base}_pagina_{pagina + 1}.pdf'
            with open(nome_saida, 'wb') as f_out:
                escritor.write(f_out)
            print(f'Criado: {nome_saida}')
        print('Divisão concluída.')

    elif modo == '2':
        entrada = input('Intervalos de páginas para manter (ex.: 1,2-3): ').strip()
        if not entrada:
            print('Entrada inválida.')
            return

        intervalos = []
        for parte in entrada.split(','):
            parte = parte.strip()
            if '-' in parte:
                inicio_str, fim_str = parte.split('-', 1)
                if not (inicio_str.isdigit() and fim_str.isdigit()):
                    print('Intervalos inválidos.')
                    return
                inicio = int(inicio_str)
                fim = int(fim_str)
            else:
                if not parte.isdigit():
                    print('Intervalos inválidos.')
                    return
                inicio = fim = int(parte)

            if inicio < 1 or fim > num_paginas or inicio > fim:
                print('Intervalo inválido.')
                return

            intervalos.append((inicio, fim))

        base, _ = os.path.splitext(arquivo_escolhido)
        for idx, (inicio, fim) in enumerate(intervalos, start=1):
            escritor = PyPDF2.PdfWriter()
            for pagina in range(inicio - 1, fim):
                escritor.add_page(leitor.pages[pagina])

            if len(intervalos) == 1:
                nome_saida = f'{base}_{inicio}_a_{fim}.pdf'
            else:
                nome_saida = f'{base}_parte{idx}_{inicio}_a_{fim}.pdf'

            with open(nome_saida, 'wb') as f_out:
                escritor.write(f_out)
            print(f'Arquivo criado: {nome_saida}')

    elif modo == '3':
        entrada = input('Páginas a remover (ex.: 1,3-4): ').strip()
        if not entrada:
            print('Entrada inválida.')
            return

        paginas_remover = set()
        for parte in entrada.split(','):
            parte = parte.strip()
            if '-' in parte:
                inicio_str, fim_str = parte.split('-', 1)
                if not (inicio_str.isdigit() and fim_str.isdigit()):
                    print('Intervalos inválidos.')
                    return
                inicio = int(inicio_str)
                fim = int(fim_str)
            else:
                if not parte.isdigit():
                    print('Intervalos inválidos.')
                    return
                inicio = fim = int(parte)

            if inicio < 1 or fim > num_paginas or inicio > fim:
                print('Intervalo inválido.')
                return

            paginas_remover.update(range(inicio - 1, fim))

        escritor = PyPDF2.PdfWriter()
        for idx_pagina in range(num_paginas):
            if idx_pagina not in paginas_remover:
                escritor.add_page(leitor.pages[idx_pagina])

        if len(paginas_remover) >= num_paginas:
            print('Não é possível remover todas as páginas.')
            return

        base, _ = os.path.splitext(arquivo_escolhido)
        nome_saida = f'{base}_sem_paginas_{entrada.replace(" ", "")}.pdf'
        with open(nome_saida, 'wb') as f_out:
            escritor.write(f_out)
        print(f'Arquivo criado: {nome_saida}')

    else:
        print('Modo inválido.')


if __name__ == '__main__':
    print('Escolha uma opção:')
    print('1 - Unir PDFs da pasta "arquivos"')
    print('2 - Dividir um PDF da pasta "arquivos"')
    opcao = input('Opção: ').strip()

    if opcao == '1':
        unir_pdfs()
    elif opcao == '2':
        dividir_pdf()
    else:
        print('Opção inválida. Execute novamente e escolha 1 ou 2.')
