##FOR

lista = [1,2,3,4,5]

print("\nEXEMPLO DE FOR COM LISTA")
for elemento in lista:
    print(elemento)

tupla = (6,7,8,9,10)

print("\nEXEMPLO DE FOR COM TUPLA")
for elemento in tupla:
    print(elemento)

pessoa = {"nome":"Roger","idade":30,"genero":"masculino"}
print("\nFor utilizando dicionario - chaves")
for chave in pessoa.keys():
    print(chave)

print("\nFor utilizando dicionario - valores")
for valor in pessoa.values():
    print(valor)

print("\nFor utilizando dicionario - chaves + valores")
for chave, valor in pessoa.items():
    print(f"{chave}:{valor}")

# range  --> retorna um intervalo numerico em formato de lista
#range(0,21)  #0 = valor inicial, 21 = valor final

print("\nPrint Range")
for numero in range(5): ## automaticamente começa no zero
    print("Numero:", numero)


#Len   --> Mostra a quantidade de itens em uma lista
for indice in range(0,len(lista)):
    print ("Indice:", indice)
    print ("Elemento do indice:", lista[indice])
    if indice ==3:
        lista[indice] = 5
print (lista)


## enumerate()

lista_enumerate = ["a", "b","c", "d"]
for indice, valor in enumerate(lista_enumerate):
    print(f"{indice}: {valor}")



#WHILE