import pandas as pd

try:
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # Lendo o arquivo CSV
    df_ocorrencias = pd.read_csv(
        ENDERECO_DADOS,
        sep=';',
        encoding='iso-8859-1'
    )

    # Remove espaços extras dos nomes das colunas
    df_ocorrencias.columns = df_ocorrencias.columns.str.strip()

    print('\nColunas encontradas:')
    print(df_ocorrencias.columns.tolist())

    # Seleciona apenas as colunas desejadas
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]

    print('\nPrimeiras linhas:')
    print(df_roubo_veiculo.head())

    # Agrupa por município e soma os roubos de veículos
    df_roubo_veiculo = (
        df_roubo_veiculo
        .groupby('munic', as_index=False)['roubo_veiculo']
        .sum()
    )

    # Ordena do maior para o menor
    df_roubo_veiculo = df_roubo_veiculo.sort_values(
        by='roubo_veiculo',
        ascending=False
    )

    print('\nMunicípios com mais roubos de veículos:')
    print(df_roubo_veiculo.head(10))

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

    # Obtendo informações
import numpy as np

try:
    print('Obtendo informações sobre roubos de veículos')

    array_roubo_veiculo = np.array(
        df_roubo_veiculo['roubo_veiculo']
    )

    media = np.mean(array_roubo_veiculo)
    mediana = np.median(array_roubo_veiculo)

    # Obtendo os quartis
    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)

    print(f'Média: {media:.2f}')
    print(f'Mediana: {mediana:.2f}')
    print(f'Q1:{q1}')
    print(f'Q2:{q2}')
    print(f'Q3:{q3}')


except Exception as e:
    print(f'Erro ao obter dados: {e}')



