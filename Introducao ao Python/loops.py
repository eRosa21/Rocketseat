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