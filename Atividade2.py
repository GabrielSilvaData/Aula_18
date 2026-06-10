# python -m venv venv
# source ./venv/Scripts/activate
# pip install pandas numpy

import pandas as pd
import numpy as np

# Obtendo os dados
try:
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(
        ENDERECO_DADOS,
        sep=';',
        encoding='iso-8859-1'
    )

    # Selecionando as colunas necessárias
    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    # Agrupando por mês/ano e somando os registros
    df_estelionato = (
        df_estelionato
        .groupby('mes_ano', as_index=False)['estelionato']
        .sum()
        .sort_values(by='estelionato', ascending=False)
    )

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

# Obtendo informações estatísticas
try:
    print('\nObtendo informações acerca dos estelionatos...')

    array_estelionato = np.array(df_estelionato['estelionato'])

    # Medidas de tendência central
    media_estelionato = np.mean(array_estelionato)
    mediana_estelionato = np.median(array_estelionato)

    distancia = abs(
        (media_estelionato - mediana_estelionato)
        / mediana_estelionato * 100
    )

    print('\nMedidas de Tendência Central')
    print(40 * '=')
    print(f'Média: {media_estelionato:,.2f}')
    print(f'Mediana: {mediana_estelionato:,.2f}')
    print(f'Distância entre média e mediana: {distancia:.2f}%')

    # Quartis
    q1 = np.quantile(array_estelionato, 0.25)
    q2 = np.quantile(array_estelionato, 0.50)
    q3 = np.quantile(array_estelionato, 0.75)

    print('\nMedidas de Posição')
    print(40 * '=')
    print(f'Q1: {q1:,.2f}')
    print(f'Q2: {q2:,.2f}')
    print(f'Q3: {q3:,.2f}')

    # Períodos abaixo do primeiro quartil
    df_estelionato_menores = (
        df_estelionato[df_estelionato['estelionato'] < q1]
        .sort_values(by='estelionato')
    )

    # Períodos acima do terceiro quartil
    df_estelionato_maiores = (
        df_estelionato[df_estelionato['estelionato'] > q3]
        .sort_values(by='estelionato', ascending=False)
    )

    print('\nPeríodos com Mais Estelionatos (Acima de Q3)')
    print(40 * '=')
    print(df_estelionato_maiores)

    print('\nPeríodos com Menos Estelionatos (Abaixo de Q1)')
    print(40 * '=')
    print(df_estelionato_menores)

    # Total geral
    total_estelionatos = df_estelionato['estelionato'].sum()

    # Maior ocorrência
    maior_ocorrencia = df_estelionato.loc[
        df_estelionato['estelionato'].idxmax()
    ]

    # Menor ocorrência
    menor_ocorrencia = df_estelionato.loc[
        df_estelionato['estelionato'].idxmin()
    ]

    # Percentuais
    percentual_maior = (
        maior_ocorrencia['estelionato']
        / total_estelionatos * 100
    )

    percentual_menor = (
        menor_ocorrencia['estelionato']
        / total_estelionatos * 100
    )

    print('\nMaior Ocorrência de Estelionato')
    print(40 * '=')
    print(f"Mês/Ano: {maior_ocorrencia['mes_ano']}")
    print(f"Quantidade: {maior_ocorrencia['estelionato']:,}")
    print(f"Percentual do total: {percentual_maior:.2f}%")

    print('\nMenor Ocorrência de Estelionato')
    print(40 * '=')
    print(f"Mês/Ano: {menor_ocorrencia['mes_ano']}")
    print(f"Quantidade: {menor_ocorrencia['estelionato']:,}")
    print(f"Percentual do total: {percentual_menor:.2f}%")

except Exception as e:
    print(f'Erro ao calcular as informações: {e}')



