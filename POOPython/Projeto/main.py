class Personagem:
    def __init__(self, nome, vida, nivel):
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel

    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida
    
    def get_nivel(self):
        return self.__nivel
    
    def exibir(self):
        return f"Nome: {self.get_nome()} \n Vida: {self.get_vida()} \n Nivel: {self.get_nivel()}"

class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
          super().__init__(nome, vida, nivel)
          self.__habilidade = habilidade
        
    def get_habilidade(self):
        return self.__habilidade

    def exibir(self):
            return f"{super().exibir()} \n Habilidade: {self.get_habilidade()}"

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
          super().__init__(nome, vida, nivel)
          self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo
    
    def exibir(self):
        return f"{super().exibir()} \n Tipo: {self.get_tipo()}"

heroi = Heroi(nome ="Heroi", vida = "50", nivel = "2", habilidade= "Atirar queijo pelas mãos")
print(heroi.exibir())
inimigo = Inimigo (nome ="Chupisco", vida = "30", nivel = "5", tipo= "Noturno")
print(inimigo.exibir())