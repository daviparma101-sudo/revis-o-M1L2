def tarefa1():
    for i in range(6):
        print("*" * i)

def tarefa2():
    nome = input("Digite um nome: ")
    print("*" * (len(nome) + 2))
    print("*" + nome + "*")
    print("*" * (len(nome) + 2))
def tarefa3():
    n = int(input("Digite um número: "))
    soma = 0

    for i in range(1, n + 1):
        soma += i

    print(soma)

tarefa3()
