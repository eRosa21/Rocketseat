class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def saudacao(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos"


#objeto
pessoa1 = Pessoa("João Daniel", 23)
mensagem = pessoa1.saudacao()
print(mensagem)

pessoa2 = Pessoa("Thuram", 17)
mensagem = pessoa2.saudacao()
print(mensagem)