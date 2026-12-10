while True:
    try:
        numero = int(input("Digite um número inteiro: "))
        resultado = 10 / numero
        print(f"O resultado é: {resultado}")
    except Exception as e:
        print(f"Erro: {e}")


