# 📦 Importação de bibliotecas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing
import streamlit as st


# 🔹 Lista de arquivos (ajuste o caminho conforme necessário)
arquivos = [
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\bases de dados\Preços semestrais - AUTOMOTIVOS_2025.01.csv',
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\bases de dados\Preços semestrais - AUTOMOTIVOS_2024.01.csv',
    r'C:\Users\tatia\OneDrive\Cursos e aprendizado\Graduação em Ciência de Dados\Módulo 8 - ago a dez 25\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\bases de dados\Preços semestrais - AUTOMOTIVOS_2023.01.csv'
]

# 🔹 Colunas desejadas
colunas_desejadas = [
    'AnoSem', 'Regiao - Sigla', 'Estado - Sigla', 'Municipio',
    'Revenda', 'Produto', 'Data da Coleta', 'Valor de Venda',
    'Unidade de Medida', 'Bandeira'
]

# 🔹 Lista para armazenar os DataFrames
lista_df = []

print(df.dtypes)



