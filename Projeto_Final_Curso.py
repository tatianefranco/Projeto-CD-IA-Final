# %% 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import preprocessing
import statsmodels.api as sm
import jupyter  # Apenas para garantir que o pacote esteja disponível


# %% 
# 🔹 Lista de arquivos (ajuste o caminho conforme necessário)
arquivos = [
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\ProjetoCiênciasDadosII_Aplic-20252-1\bases\Preços semestrais - AUTO_2025.01.csv',
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\ProjetoCiênciasDadosII_Aplic-20252-1\bases\Preços semestrais - AUTO_2024.01.csv',
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\ProjetoCiênciasDadosII_Aplic-20252-1\bases\Preços semestrais-AUTO_2023.01.csv'
]

# 🔹 Colunas desejadas
colunas_desejadas = [
    'AnoSem', 'Regiao - Sigla', 'Estado - Sigla', 'Municipio',
    'Revenda', 'Produto', 'Data da Coleta', 'Valor de Venda',
    'Unidade de Medida', 'Bandeira'
]

# 🔹 Lista para armazenar os DataFrames
lista_df = []

# %% 

##TRATAMENTO DOS DADOS

# 🔹 Leitura e filtragem de cada arquivo
for caminho in arquivos:
    df = pd.read_csv(caminho, sep=';', encoding='utf-8', on_bad_lines='skip', low_memory=False)
    df = df[colunas_desejadas].copy()
    lista_df.append(df)

# 🔹 Consolida todos os arquivos em um único DataFrame
df_consolidado = pd.concat(lista_df, ignore_index=True)

# 🔹 Corrige vírgulas decimais e converte para float
df_consolidado['Valor de Venda'] = df_consolidado['Valor de Venda'].astype(str).str.replace(',', '.', regex=False)
df_consolidado['Valor de Venda'] = pd.to_numeric(df_consolidado['Valor de Venda'], errors='coerce')


#Corrige o campo AnoSem de float64 para string
df_consolidado['AnoSem'] = df_consolidado['AnoSem'].astype(str)

print(df_consolidado.dtypes)

# 🔹 Filtra apenas Produto = ETANOL
df_filtrado = df_consolidado[df_consolidado['Produto'].str.upper().str.strip() == 'ETANOL']

# 🔹 Agrupa por Regiao - Sigla, Produto e calcula a média
df_agrupado = df_filtrado.groupby(['AnoSem','Regiao - Sigla'], as_index=False)['Valor de Venda'].mean()

# 🔹 Renomeia a coluna de média
df_agrupado.rename(columns={'Valor de Venda': 'Média do Valor de Venda'}, inplace=True)

# 🔹 Exibe as primeiras linhas da nova tabela
print(df_agrupado.head(20))


# %% 
# VERIFICAR TODAS AS PRINCIPAIS MÉTRICAS DA BASE DE DADOS

# describe() é uma função do pandas que fornece um resumo 
# estatístico das colunas numéricas (ou categóricas, se solicitado) de um DataFrame.
print(df_agrupado.describe(include='all'))

# %% 


## GRÁFICOS 
#VISUALIZAÇÃO DO GRÁFICO DA MÉDIA DE PREÇOS POR SEMESTRE AO NOS ANOS DE 2023 A 2025

# Ordena os semestres para garantir sequência correta no eixo X
df_agrupado = df_agrupado.sort_values('AnoSem')
print(df_agrupado.dtypes)

# Cria o gráfico
plt.figure(figsize=(12, 6))

# Gera uma linha para cada região com rótulos nos pontos
for regiao in df_agrupado['Regiao - Sigla'].unique():
    dados_regiao = df_agrupado[df_agrupado['Regiao - Sigla'] == regiao]
    plt.plot(dados_regiao['AnoSem'], dados_regiao['Média do Valor de Venda'], marker='o', label=regiao)
    
    # Adiciona rótulos de valor em cada ponto
    for x, y in zip(dados_regiao['AnoSem'], dados_regiao['Média do Valor de Venda']):
        plt.text(x, y, f'{y:.2f}', ha='center', va='bottom', fontsize=8)

# Personaliza o gráfico

plt.xlabel('Ano e Semestre')
plt.ylabel('Média do Valor de Venda (R$)')
plt.title('Preço Médio do Etanol por Região ao Longo dos 3 Semestres (2023-2025)')
plt.legend(title='Região')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



# %%

##Variação percentual 
# 🔹 Pivot para transformar semestres em colunas
df_pivot = df_agrupado.pivot(index='Regiao - Sigla', columns='AnoSem', values='Média do Valor de Venda').reset_index()

# 🔹 Renomeia colunas para facilitar leitura
df_pivot.columns.name = None  # remove o nome do eixo de colunas
df_pivot = df_pivot.rename(columns={
    '2023/01': '2023/01',
    '2024/01': '2024/01',
    '2025/01': '2025/01'
})

# 🔹 Calcula variações percentuais
df_pivot['Variação % Anual 24 - 23'] = ((df_pivot['2024/1'] - df_pivot['2023/1']) / df_pivot['2023/1']) * 100
df_pivot['Variação % Anual 25 - 24'] = ((df_pivot['2025/1'] - df_pivot['2024/1']) / df_pivot['2024/1']) * 100

# 🔹 Exibe o novo DataFrame
print("\n📊 Comparativo de preço médio do Etanol por região e variações anuais:")
print(df_pivot)

# %%

# 🔹 Importação correta do MinMaxScaler
from sklearn.preprocessing import MinMaxScaler

# 🔹 Seleciona apenas as colunas de preço por semestre
colunas_precos = ['2023/1', '2024/1', '2025/1']
df_normalizado = df_pivot.copy()

# 🔹 Aplica MinMaxScaler
scaler = MinMaxScaler()
df_normalizado[colunas_precos] = scaler.fit_transform(df_normalizado[colunas_precos])

# 🔹 Exibe os dados normalizados
print("\n📊 Preços normalizados entre 0 e 1 por região:")
print(df_normalizado[['Regiao - Sigla'] + colunas_precos])

# %% 🔹 Gráfico de preços normalizados por semestre e região

plt.figure(figsize=(12, 6))

# Gera uma linha para cada região
for regiao in df_normalizado['Regiao - Sigla'].unique():
    dados = df_normalizado[df_normalizado['Regiao - Sigla'] == regiao]
    plt.plot(['2023/1', '2024/1', '2025/1'], dados[['2023/1', '2024/1', '2025/1']].values.flatten(),
             marker='o', label=regiao)
    
    # Adiciona rótulos de valor em cada ponto
    for i, valor in enumerate(dados[['2023/1', '2024/1', '2025/1']].values.flatten()):
        plt.text(i, valor, f'{valor:.2f}', ha='center', va='bottom', fontsize=8)

# Personalização do gráfico
plt.xlabel('Ano e Semestre')
plt.ylabel('Preço Normalizado (0 a 1)')
plt.title('Evolução dos Preços Normalizados do Etanol por Região (2023–2025)')
plt.xticks(ticks=[0, 1, 2], labels=['2023.01', '2024.01', '2025.01'])
plt.legend(title='Região')
plt.grid(True)
plt.tight_layout()
plt.show()
