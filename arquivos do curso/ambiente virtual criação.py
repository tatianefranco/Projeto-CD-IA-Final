# 🔹 1. Ative o ambiente virtual
# No terminal do VS Code, dentro da pasta do projeto:

# bash
# .\.venv\Scripts\activate
# 🔹 2. Instale a extensão Python (se ainda não tiver)
# No VS Code, vá em Extensões (ícone de quadrado ou Ctrl+Shift+X)

# Procure por Python (da Microsoft)

# Clique em Instalar

# 🔹 3. Selecione o interpretador Python do ambiente virtual
# Pressione Ctrl+Shift+P para abrir a paleta de comandos

# Digite: Python: Select Interpreter

# Escolha a opção que contém o caminho para .venv, algo como:

# Código
# .\Projeto do Curso...\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\.venv\Scripts\python.exe
# Se não aparecer, clique em Enter interpreter path > Find e navegue até:

# Código
# C:\Users\tatia\OneDrive\...\Projeto do Curso...\Projeto do Curso Ciências de Dados II Aplicação - 20252-1\.venv\Scripts\python.exe
# 🔹 4. Crie ou edite o arquivo de configuração do VS Code
# Crie (ou edite) o arquivo .vscode/settings.json dentro da pasta do projeto com o seguinte conteúdo:

# json
# {
#   "python.defaultInterpreterPath": ".venv\\Scripts\\python.exe",
#   "python.terminal.activateEnvironment": true
# }
# Isso garante que o VS Code sempre use o ambiente virtual correto ao abrir o terminal ou rodar o script.

# 🔹 5. Teste o ambiente
# No terminal do VS Code:

# bash
# python --version
# E:

# bash
# pip list
# Você deve ver a versão do Python do .venv e os pacotes que instalou.