def soma(a, b):
    return a + b

def multiplica(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Divisão por zero não é permitida."
    return a / b    

def subtrai(a, b):
    return a - b

def media(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)
