import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# FILTRANDO POR RIO DE, MES, ANO E CRIME

try:
    ENDEREÇO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencia = pd.read_csv(ENDEREÇO_DADOS, sep= ';', encoding= 'iso-8859-1')
    
    df_estelionato = df_ocorrencia[['estelionato', 'mes_ano']]

    print('\nDelimitando Ocorrências')
    
    print(df_estelionato)
    
except Exception as e:

    print('Erro ao obter dados')


# AGRUPANDO MES A MES, DO MAIOR PRO MENOR

try:
    df_estelionato_mensal = (
        df_estelionato
        .groupby(['mes_ano'])
        .sum('estelionato')
        .reset_index()    
    )

    df_estelionato_mensal = df_estelionato_mensal.sort_values(
        by='estelionato',
        ascending=False
    )

    print(df_estelionato_mensal)

except Exception as e:
    print(f'Erro ao obter dados {e}')


# MAIOR E MENOR NUMERO DE CASOS
try:
    array_estelionato = np.array(df_estelionato_mensal['estelionato'])

    indice_max = np.argmax(array_estelionato)

    maior_caso = df_estelionato_mensal.iloc[indice_max]

    indice_min = np.argmin(array_estelionato)

    menor_caso = df_estelionato_mensal.iloc[indice_min]

    print('\nMaior número de casos de estelionato:')
    print(f"Ano e Mes: {maior_caso['mes_ano']}")
    print(f"Quantidade: {maior_caso['estelionato']}")

    print('\nMenor número de casos de estelionato:')
    print(f"Ano e Mes: {menor_caso['mes_ano']}")
    print(f"Quantidade: {menor_caso['estelionato']}")
    
except Exception as e:

    print(f'Erro ao obter dados {e}')

##### DADOS DISCREPANTES

# QUARTIS

try:
    q1 = np.quantile(array_estelionato, 0.25)
    q2 = np.quantile(array_estelionato, 0.50)
    q3 = np.quantile(array_estelionato, 0.75)

    
    print('\nDados Discrepantes:')
    print(f'Q1: {q1}')
    print(f'MEDIANA: {q2}')
    print(f'Q3: {q3}')

except Exception as e:

    print('Erro ao obter dados {e}')

# IQR

try:
    iqr = q3 - q1

    print(f'\nIQR: {iqr}')

except Exception as e:
    
    print(f'Erro a obter dados {e}')

# LIMITE INFERIOR E SUPERIOR

try:
    limite_inferior = q1 - (1.5 * iqr)
    limite_superior = q3 + (1.5 * iqr)

    if limite_inferior < 0:

        print('\nNão existem outliers inferiores')
    else:

        print(f'\nLimite inferior: {limite_inferior}')

    print(f'Limite superior: {limite_superior}')

except Exception as e:

    print(f'Erro ao obter dados {e}')


# OUTLIERS SUPERIORES E INFERIORES

try:
    outliers_inferiores = df_estelionato_mensal[
        df_estelionato_mensal['estelionato'] < limite_inferior
    ]
    
    print('\nMes/Ano com dados abaixo do padrão: ')

    if len(outliers_inferiores) == 0:

        print('\nNão há meses/anos abaixo do padrão.')

    else:
        print(outliers_inferiores)
    
    
    outliers_superiores = df_estelionato_mensal[
        df_estelionato_mensal['estelionato'] > limite_superior
    ]
    
    print('\nMes/Ano com dados acima do padrão:')

    if len(outliers_superiores) == 0:

        print('Não há meses acima do padrão')
    else:

        print(outliers_superiores.sort_values(by='estelionato', ascending=False))

except Exception as e:

    print(f'Erro ao obter dados: {e}')

