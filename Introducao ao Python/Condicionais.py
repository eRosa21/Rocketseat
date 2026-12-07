## if, elif e else

## if

idade = int(input("Qual a sua idade? "))

if idade >= 18:
    print("Você é maior de idade")
elif idade >=12:
    print("Você é um adolescente")
else:
    print("Você é menor de idade")
    

## mensagem

mensagem = "Pode tirar habilitação" if idade >= 18 else "Você não pode tirar habilitação"
print (mensagem)



