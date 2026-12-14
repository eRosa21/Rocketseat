class MinhaClasse:
    valor = 10

    def __init__(self, nome):
        self.nome = nome

    def metodo_instancia(self):
        return f"Método da instancia chamdo para {self.nome}"
    
    @classmethod
    def metodo_classe(cls):
        return f"Método de classe chamado para {cls.valor}"

    @staticmethod
    def metodo_estatico():
        return "Metodo estatico chamado"




obj = MinhaClasse(nome ="Exemplo")
print(obj.metodo_instancia())
print(MinhaClasse.metodo_classe())
print(MinhaClasse.metodo_estatico())


