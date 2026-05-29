def calcular_media(notas):
    '''
    recebe uma lista de notas floats e retorna o seu valor médio.
    trata o caso extremo de lista vazia para evitar erros de divisão por 0

    Args:
        notas (list): uma lista contendo as notas (floats) do estudante.

    Returns:
        float: a média aritmética das notas arredondada em 2 casas decimais.
    '''

    if not notas:
        return 0.0
    return round(sum(notas) / len(notas), 2)

def verificar_aprovacao(media, media_minima = 7.0):
    '''
    recebe a média obtida e a média mínima de corte (7.0)
    e retorna string 'aprovado' ou 'reprovado

    Args:
        media (float): a média final calculada do estudante.
        media_minima (float): a nota de corte da instituição (padrão 7.0).

    Returns:
        str: a string 'aprovado' ou 'reprovado'.

    '''
    if media >= media_minima:
        return 'aprovado'
    else:
        return 'reprovado'
    
def gerar_relatorio(alunos):
    '''
    recebe a lista completa de dicionários dos alunos, processa os dados em bloco e
    exibe um relatório formatado e alinhado no terminal.

    Args:
        alunos (list); lista de dicionários contendo os dados dos estudantes.
    '''

    #caso extremo: lista de alunos vazia
    if not alunos:
        print('\n' + '=' * 55)
        print('   AVISO: Nenhum registro acadêmico encontrado no sistema.  ')
        print('=' * 55)
        return
    
    #cabeçalho do relatório formatado com linhas divisórias
    print('\n' + '=' * 60)
    print('    RELATÓRIO ACADÊMICO INSTITUCIONAL    ')
    print('-' * 60)
    #alinhamento das colunas: nome (20 caracteres), média (6 caracteres), situação (12 caracteres)
    print(f"{'ESTUDANTE':<20} | {'MÉDIA':<6} | {'SITUAÇÃO':<12}")
    print('-' * 60)

    #interação (loop) sobre a lista de dicionários de alunos
    for estudante in alunos:
        nome = estudante['nome']
        notas = estudante['notas']

        #funções lógicas codificadas na atividade anterior
        media = calcular_media(notas)
        situacao = verificar_aprovacao(media)

        #exibe linha do aluno perfeitamente alinhado com as colunas do cabeçalho
        print(f"{nome:<20} | {media:<6.2f} | {situacao:<12}")

    print('=' * 60 + '\n')

    