# %% 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing
import jupyter  # Apenas para garantir que o pacote esteja disponível


# %%
# ANÁLISE DE CORRELAÇÃO ENTRE PRODUTIVIDADE DA CANA-DE-AÇÚCAR E PREÇO DO ETANOL
import statsmodels.api as sm

# 🔹 Carregar os dados do arquivo Excel
df = pd.read_excel(r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\bases de dados\Estatísticas_Cana-de-acucar_cidade.xlsx')

# 🔹 Criar coluna de produtividade (se não existir)
df['Produtividade_kg_ha'] = df['Produção_ton'] * 1000 / df['Área_Colhida_ha']

# 🔹 Correlação entre produtividade e preço do etanol
correlacao = df['Produtividade_kg_ha'].corr(df['Preço_Médio_região'])
print(f'Correlação entre produtividade e preço do etanol: {correlacao:.2f}')

# 🔹 Regressão linear simples
X = df['Produtividade_kg_ha']
y = df['Preço_Médio_região']
X = sm.add_constant(X)
modelo = sm.OLS(y, X).fit()
print(modelo.summary())

# 🔹 Gráfico de dispersão
sns.scatterplot(data=df, x='Produtividade_kg_ha', y='Preço_Médio_região', hue='Cidade')
plt.title('Relação entre produtividade da cana e preço do etanol')
plt.xlabel('Produtividade (kg/ha)')
plt.ylabel('Preço Médio do Etanol (R$)')
plt.tight_layout()
plt.show()