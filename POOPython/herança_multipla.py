class Animal:
    def __init__(self, nome):
        self.nome = nome
    def emitir_som(self):
        return

class Mamifero(Animal):
    def amamentar(self):
        return f"{self.nome} esta amamentando seu filhote"


class Ave:
    def amamentar(self):
        return f"{self.nome} esta voando"


class Morcego(Mamifero,Ave):
    def emitir_som(self):
        return f"Morcego esta emitindo som ultrassonico"

morcego = Morcego(nome="Pattison")

print("Nome: ", morcego.nome)
print("Som: ", morcego.emitir_som())
