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
    
    def receber_ataque(self, dano):
        self.__vida -= dano
        if self.__vida < 0:
            self.__vida = 0


    def ataque(self, alvo):
        dano = self.__nivel * 1.67
        alvo.receber_ataque(dano)
        print(f"{self.get_nome()} atacou {alvo.get_nome()} e tirou {dano} pontos de vida")
        print(alvo.exibir())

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

class Jogo():
    #""Classe orquestradora do jogo""
     def __init__(self):
          self.heroi = Heroi(nome ="Heroi", vida = 50, nivel = 2, habilidade= "Atirar queijo pelas mãos")
          self.inimigo = Inimigo (nome ="Chupisco", vida = 30, nivel = 5, tipo= "Noturno")
          
     
     def iniciar_batalha(self):
        ##"Inicio da gestão da batalha"
        print("Iniciando batalha")
        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() >0:
            print("\n Informações")
            print(self.heroi.exibir())
            print(self.inimigo.exibir())

            input("\nPressione Enter para atacar")
            escolha = input("\n Escolha: \n1 - Ataque Normal \n2- Ataque Especial \n ")
            ##"Escolha do tipo do ataque"
            if escolha == "1":
                self.heroi.ataque(self.inimigo)
                print("Inimigo atingido com ataque normal")
            else:
                print("Inválido")
                
            #  elif escolha == 2:
            #     print("INIMIGO ALÉRGICO A QUEIJO, MORREU")   
        if self.heroi.get_vida() > 0:            #       
            print("Parabens por ganhar a batalha") 
        else: 
            print("Você foi derrotado")
          
jogo = Jogo()
jogo.iniciar_batalha()