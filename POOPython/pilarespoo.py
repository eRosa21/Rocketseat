##HERANÇA E POLIMORFISMO
print("EXEMPLO DE HERANÇA E POLIMORFISMO")
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        pass

    def andar(self):
        print("O {self.nome} andou")
        return    

class Cachorro(Animal):
    def emitir_som(self):
        return "au, au"


class Gato(Animal):
    def emitir_som(self):
        return "miau"


cachorro = Cachorro(nome = "Tobias")
gato = Gato(nome = "Bigode")
animais = [cachorro, gato]

for animal in animais:
    print(f"{animal.nome} faz: {animal.emitir_som()}")


##ENCAPSULAMENTO
print("\nEXEMPLO DE ENCAPSULAMENTO")

class ContaBancaria:
    def __init__(self,saldo):
        self.__saldo = saldo ## atributo privado

    def deposito(self, valor):
        if valor > 0:
            self.__saldo += valor

    def saque(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor

    def consulta_saldo(self):
        return self.__saldo


conta = ContaBancaria(saldo =1000)
print(f"Saldo = {conta.consulta_saldo()}")
conta.deposito(valor= 500)
print(f"Saldo = {conta.consulta_saldo()}")
conta.saque(valor = 398)
print(f"Saldo = {conta.consulta_saldo()}")


print("\nEXEMPLO DE ABSTRAÇÃO")
from abc import ABC, abstractmethod

class Veiculo(ABC):

    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass

class Carro(Veiculo):
    def __init__(self):
        pass

    def ligar(self):
        return "VAI TOMANDO O RONCO"
    def desligar(self):
        return "MORREU"
    
fusca = Carro()
print(fusca.ligar())
print(fusca.desligar())