

def salve(nome):
    print(f"Salve, {nome}!")

salve("Esthéfano")
salve("João Daniel")

def quadrado(numero):
    resultado = numero **2
    return resultado

numero = int(input("Digite um numero para elevar ao quadrado: "))
resultado = quadrado(numero)
print("O quadrado de", numero, "é:",resultado)