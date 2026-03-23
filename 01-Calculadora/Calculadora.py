def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: Não é possivel dividir por zero"
    return a / b

def porcentagem(a, b):
    return a * (b / 100)

    # Testes temporários — vamos remover depois
print(somar(10, 5))        # deve mostrar 15
print(subtrair(10, 5))     # deve mostrar 5
print(multiplicar(10, 5))  # deve mostrar 50
print(dividir(10, 0))      # deve mostrar o erro
print(porcentagem(200, 10)) # deve mostrar 20.0